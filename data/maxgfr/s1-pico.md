# maxgfr/s1-pico

## Resumen

s1-pico es un modelo de decisión de tipo "system one" construido sobre un encoder ModernBERT y empaquetado en formato GGUF. Lo desarrolla maxgfr como parte del proyecto skycmd, un motor de decisión escrito íntegramente en Rust. Con solo 202.305 parámetros (f16), el modelo lee un estado de juego en texto y responde preguntas tipadas (`choice`, `score`, `noul`) con probabilidades calibradas en un único forward pass. No es un modelo generativo: es un clasificador de decisiones diseñado para controlar agentes en entornos de juego.

Su relevancia radica en la eficiencia extrema y en la compatibilidad. El archivo pesa 545 KB y se ejecuta tanto en el motor propio skycmd como en `llama-server` (con una diferencia máxima de probabilidad de 4.7e-4 respecto al motor nativo) y en wllama 3.8.1 (1.1e-4). En una Apple M5 la latencia es de 137,6 µs por pregunta de forma nativa y 588,6 µs por frame de Flappy en WASM, lo que lo hace viable para control reactivo en tiempo real.

El modelo se publicó sin una puerta de validación fija previa (el autor lo denomina "no-gate"), pero incluye resultados medidos en bucle cerrado sobre el entorno `sky-arena`. La arquitectura es un encoder ModernBERT con una cabeza de decisión ejecutada una vez por tipo de pregunta, un marcador `[MASK]` por opción y un `softmax(score / T)` con temperaturas calibradas por tipo y por cubo de número de opciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT encoder + cabeza de decisión por tipo de pregunta |
| Parametros totales | 202.305 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16 (encoder), f32 (cabeza); formato GGUF |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`modern-bert` architecture); safetensors en el repo base |
| Tamano del archivo | 545.280 bytes (s1-pico.gguf) |
| Pipeline | text-classification |
| Libreria | gguf |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 202.305 parámetros con una cabeza de decisión que se ejecuta una vez por cada tipo de pregunta (`choice`, `score`, `noul`). Cada opción se representa con un marcador `[MASK]` y la salida se normaliza con `softmax(score / T)`, donde las temperaturas se calibran por tipo de pregunta y por cubo de número de opciones. El archivo GGUF contiene el encoder en f16, la cabeza en f32, el tokenizador y las temperaturas.

El entrenamiento se realizó desde cero en Rust usando mlx-rs sobre Apple Silicon. El proceso incluye preentrenamiento con masked-language modeling, entrenamiento de decisión sobre objetivos suaves, Muon para las matrices del encoder y AdamW para el resto con un schedule WSD, calibración de temperaturas por tipo y rondas de DAgger sobre los juegos. Los datos provienen de conjuntos de decisiones tipadas, BoolQ, MNLI, ARC, CommonsenseQA y Banking77 convertidos a preguntas tipadas, además de SimpleStories, TinyStories y FineWeb para el preentrenamiento, y estados de juego etiquetados por oráculos exactos. Parte de los datos de entrenamiento se generaron con GLM-5.3-Flash. El modelo no usa etiquetas think ni dispone de modo de razonamiento explícito.

## Capacidades

- Clasificación de decisiones tipadas: responde preguntas de tipo `choice`, `score` y `noul` con probabilidades calibradas en un solo forward pass.
- Control de agentes en entornos de juego: lee estados en texto y selecciona acciones de forma reactiva.
- Inferencia de baja latencia: 137,6 µs por pregunta de forma nativa en Apple M5.
- Compatibilidad multiplataforma: se ejecuta en skycmd, en `llama-server` (`/v1/systemone`) y en wllama 3.8.1.
- Soporte de formato GGUF estándar con arquitectura `modern-bert`.
- Capacidad de veto reflexivo: el sistema registra "reflex vetoes" (1.026 en Obstacle Dodge), lo que sugiere un mecanismo de corrección sobre las decisiones del modelo.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni generación de texto libre.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Control reactivo de agentes en videojuegos: el modelo lee el estado del juego como texto y emite decisiones en menos de un milisegundo, lo que permite integrarlo en bucles de simulación a alta frecuencia sin cuello de botella de inferencia.
- Navegación de obstáculos en entornos 2D: en Obstacle Dodge alcanza un 83 % frente al 87 % del oráculo, con 1.026 vetos reflexivos, lo que lo hace adecuado para pilotos automáticos ligeros en juegos de plataformas o drones simulados.
- Evaluación de políticas en investigación de RL: al ser un modelo de decisión puro con resultados en bucle cerrado publicados (Flappy Drone 200/200, Rescue Run 100 %), sirve como baseline reproducible para comparar técnicas de imitación y DAgger.
- Despliegue en el navegador mediante WASM: con 588,6 µs por frame de Flappy en WASM, puede ejecutarse en el cliente sin backend, útil para demos interactivas o juegos web con IA embebida.
- Clasificación de decisiones en dominios tabulares o de texto corto: los datasets de entrenamiento incluyen BoolQ, MNLI, ARC, CommonsenseQA y Banking77 convertidos a preguntas tipadas, por lo que el enfoque es reutilizable para clasificación de intenciones en dominios acotados.
- Prototipado de sistemas de decisión de bajo coste: con 545 KB de peso y licencia Apache 2.0, se puede empaquetar en aplicaciones Rust o integrar en pipelines existentes de llama.cpp sin infraestructura GPU dedicada.
- Investigación en calibración de probabilidades: el uso de temperaturas por tipo y cubo de opciones, junto con la publicación de resultados fallidos, lo convierte en un caso de estudio para calibración en modelos minúsculos.

## Benchmarks y rendimiento

Resultados en bucle cerrado sobre `sky-arena`, 30 episodios por juego, semilla 7:

| Juego | Resultado |
|---|---|
| Flappy Drone | 200 / 200 tuberías, 0 colisiones |
| Rescue Run | 100 % |
| Obstacle Dodge | 83 % (oráculo 87 %), 1.026 vetos reflexivos |

Latencia medida en Apple M5:

| Entorno | Latencia |
|---|---|
| Nativo (`sky-bench`) | 137,6 µs por pregunta |
| WASM (Flappy, dos preguntas + paso de física) | 588,6 µs por frame |

Diferencias de probabilidad máxima frente al motor nativo: 4.7e-4 en `llama-server` y 1.1e-4 en wllama 3.8.1. Estas diferencias se midieron sobre el archivo s1-pico publicado antes de las rondas de DAgger, que tiene la misma arquitectura y formato.

Dato adicional de la model card: la primera versión de s1-pico etiquetaba correctamente el 82 % de los estados de test de Flappy y aun así colisionaba en los 30 episodios; la inclusión de holguras relativas en el texto del estado y dos rondas de DAgger lo llevaron a 200/200.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos (545 KB en f16/f32); el consumo real lo domina el runtime, no el modelo.
- GPU recomendadas: no requiere GPU; se ejecuta en CPU. El autor lo entrena y ejecuta en Apple Silicon (M5 medido).
- Cabe en cualquier GPU de consumo y en CPU convencional; también en navegador vía WASM (wllama).
- Opciones de despliegue: motor skycmd (`sky-serve`, `skycmd decide`), `llama-server` con el endpoint `/v1/systemone`, wllama 3.8.1. Ollama carga el archivo pero rechaza la codificación de decisión `laya`.
- Latencia y throughput: 137,6 µs por pregunta nativo en M5; 588,6 µs por frame de Flappy en WASM.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada. La model card menciona una comparación interna entre s3-pico, s2-nano y s1-pico (enlace BENCH.md), pero no se incluyen los valores de los otros modelos. Por categoría, los modelos comparables serían clasificadores de decisión minúsculos o políticas de imitación para entornos de juego, pero no se dispone de sus especificaciones en esta información.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| s1-pico | 202.305 | no disponible | apache-2.0 | Hugging Face, GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de decisión, no generativo: no produce texto libre ni mantiene conversaciones; solo responde preguntas tipadas predefinidas.
- Idioma limitado al inglés.
- Longitud de contexto no documentada; el diseño está pensado para estados de juego cortos en texto.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse con datos generados parcialmente por GLM-5.3-Flash y con datasets como BoolQ, MNLI o Banking77, puede heredar sesgos de esos corpus.
- Riesgo de alucinación: bajo en el sentido generativo, pero puede producir decisiones incorrectas con alta confianza si el estado de entrada se sale de la distribución de entrenamiento; el caso de Flappy (82 % de acierto por estado y 0/30 episodios completados) ilustra que la precisión por paso no garantiza el éxito en bucle cerrado.
- Publicado sin puerta de validación previa ("no-gate"): los resultados están medidos, pero no se fijó un criterio de aceptación antes de la evaluación.
- Ollama no soporta la codificación de decisión `laya`; el despliegue con Ollama no es funcional para este formato.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar `DATA_LICENSES.md` del repositorio para las obligaciones derivadas de los datasets de entrenamiento.
- Madurez: 40 descargas y 0 likes en el momento de la consulta; proyecto de investigación, no un componente con soporte de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxgfr/s1-pico
- Demo: https://huggingface.co/spaces/maxgfr/s1-pico
- Código (Rust): https://github.com/maxgfr/skycmd
- Historia técnica (capítulo 20, lecciones de DAgger): https://maxgfr.github.io/skycmd/tutorial/20-dagger-lessons
- Página de resultados: https://maxgfr.github.io/skycmd/results/
- BENCH.md: https://github.com/maxgfr/skycmd/blob/main/BENCH.md#s3-pico-vs-s2-nano-vs-s1-pico
- Informe técnico: https://maxgfr.github.io/skycmd/paper/
- Guía de instalación: https://maxgfr.github.io/skycmd/install/
- Space general de skycmd: https://huggingface.co/spaces/maxgfr/skycmd
- Dataset de decisiones: https://huggingface.co/datasets/maxgfr/skycmd-decisions
- Dataset de juegos: https://huggingface.co/datasets/maxgfr/skycmd-games
- Dataset numérico: https://huggingface.co/datasets/maxgfr/skycmd-numeric
- Dataset de texto: https://huggingface.co/datasets/maxgfr/skycmd-text
- Trayectorias de juego: https://huggingface.co/datasets/maxgfr/skycmd-trajectories
- Licencias de datos: https://github.com/maxgfr/skycmd/blob/main/DATA_LICENSES.md
