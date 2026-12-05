# maxgfr/s6-nano

## Resumen

s6-nano es un modelo de decisión de tipo "system one" desarrollado por maxgfr, diseñado específicamente para responder preguntas tipadas (`choice`, `score`, `noul`) sobre estados de juego representados como texto. Con 1.486.225 parámetros según la model card (609.153 parámetros reportados en los metadatos de safetensors), se distribuye en formato GGUF con pesos ternarios y una huella de tan solo 715 KB, lo que lo convierte en uno de los modelos funcionales más pequeños publicados en Hugging Face. No es un modelo generativo: es un clasificador de texto que realiza un forward pass por pregunta y devuelve probabilidades calibradas.

El modelo forma parte del ecosistema skycmd, un proyecto de investigación en Rust (100 % del código) que explora modelos de decisión ultraligeros para videojuegos y tareas de enrutamiento. s6-nano juega cuatro juegos del ecosistema (Flappy Drone, Rescue Run, Obstacle Dodge y un juego tipo Doom) al nivel del oráculo en varios de ellos, y responde preguntas tipadas en texto libre. Su relevancia radica en que demuestra que un modelo de 715 KB con pesos ternarios puede superar la clase mayoritaria en un benchmark de decisiones tipadas, aunque con matices importantes que el propio autor documenta con transparencia inusual.

La model card es explícita sobre las limitaciones: el modelo pasó su puerta de publicación pre-registrada, pero la puerta no medía si el modelo "lee" las preguntas. Una respuesta constante por tarea (la respuesta de entrenamiento más frecuente) obtiene 0.4815 frente al 0.4805 del modelo, lo que relativiza considerablemente el resultado. El autor lo indica claramente: el modelo es útil para los juegos de skycmd y las preguntas tipadas de las demos, no para preguntas de texto libre en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red de decisión tipo "system one" con grafo s3 a escala de lenguaje (tag GGUF `skycmd-s2`), 4 pasadas de bloque con salida temprana configurable |
| Parámetros totales | 1.486.225 según model card; 609.153 según metadatos de safetensors |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Pesos ternarios (formato GGUF) |
| Idiomas soportados | Inglés, francés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamaño del archivo | 715 KB |
| Pipeline | Text classification |
| Tareas de salida | `choice`, `score`, `noul` con probabilidades calibradas |

## Arquitectura y entrenamiento

s6-nano utiliza el grafo s3 a escala de lenguaje (etiquetado internamente como `skycmd-s2` en el GGUF), con cuatro pasadas de bloque y un mecanismo de salida temprana tras cada pasada. Las tres puertas de salida (`skycmd-s2.exit_threshold.{choice,score,noul}`) están fijadas a 1 en el archivo distribuido, lo que fuerza al modelo a ejecutar las cuatro pasadas completas ("full depth") en todas las inferencias. El control de riesgo conformal (α = 0.02) había seleccionado umbrales más tempranos, pero estos provocaban que Rescue Run cayera al 93 % y que los vetos de Dodge subieran de 23 a 1.016, por lo que fueron rechazados según la regla pre-registrada que permite un 2 % de degradación. Los umbrales pueden modificarse en tiempo de ejecución mediante `setExitThreshold`.

El entrenamiento se realizó sobre cinco datasets del ecosistema skycmd: `skycmd-decisions`, `skycmd-glm-labels`, `skycmd-games`, `skycmd-numeric` y `skycmd-text`. La model card indica que los datos de entrenamiento en francés consisten únicamente en dos tareas de sí/no, lo que explica el bajo rendimiento en MASSIVE francés (0.239). El modelo se evaluó contra una puerta de publicación fijada antes del entrenamiento, que exigía superar la clase mayoritaria de `typed_decisions_bench` (0.398). No se menciona uso de RLHF ni DPO; el entrenamiento parece ser supervisado sobre etiquetas de decisión. Una innovación destacable es la implementación en Rust con compilación a WASM, que permite ejecutar el modelo en el navegador con latencias de 0.44 ms por frame en Flappy y unos 15 ms en estados JSON largos bajo Node.

## Capacidades

- Clasificación de texto para preguntas tipadas: devuelve `choice` (elección entre opciones), `score` (puntuación numérica) y `noul` (sin respuesta / nulo) con probabilidades calibradas (ECE de 0.0479 sobre todas las fuentes).
- Juego autónomo en cuatro juegos del ecosistema skycmd: Flappy Drone (200/200 tuberías, 0 colisiones), Rescue Run (100 %), Obstacle Dodge (87 %, igual al oráculo, con 23 vetos de reflejo) y un juego tipo Doom (100 % de niveles, tasa de kills de 0.772, igual al oráculo).
- Inferencia en un solo forward pass por pregunta, con salida temprana configurable en tiempo de ejecución.
- Ejecución nativa y en WASM con paridad numérica (diferencia de 9.5e-7 en 200 preguntas del bench, misma respuesta en las 200).
- Soporte de dos idiomas: inglés y francés (francés limitado a dos tareas de sí/no en entrenamiento).
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido. Es un clasificador de decisión, no un modelo generativo.

## Casos de uso

- Agentes de juego en tiempo real: el modelo puede controlar personajes en los cuatro juegos de skycmd con latencias de 0.44 ms por frame en WASM, lo que permite bucles de decisión a más de 2.000 FPS en el navegador. Es adecuado porque el modelo fue entrenado y evaluado específicamente en esos entornos con resultados al nivel del oráculo.
- Demos interactivas en el navegador: el Space de Hugging Face permite editar preguntas tipadas y ver las probabilidades calibradas del modelo. El tamaño de 715 KB y la compilación a WASM hacen viable cargarlo en el cliente sin backend.
- Enrutamiento de decisiones simples en pipelines Rust: el modelo puede integrarse como una etapa de clasificación de bajo coste (mediana de 1.488 µs por decisión en nativo) para preguntas con opciones discretas, siempre que no se espere comprensión semántica profunda.
- Investigación sobre modelos ultraligeros: sirve como referencia reproducible (puerta pre-registrada, código en Rust, resultados publicados incluyendo fallos) para estudiar el límite inferior de parámetros necesarios para tareas de decisión.
- Clasificación de intenciones en inglés con contexto controlado: con 0.425 en MASSIVE intents inglés, puede usarse en prototipos donde la latencia y el tamaño sean críticos, aunque el rendimiento es bajo para producción.
- Benchmarking de calibración: con un ECE de 0.0479 sobre todas las fuentes, el modelo es útil para estudiar técnicas de calibración de probabilidades en modelos ternarios extremadamente pequeños.
- Educación y divulgación: el modelo y su documentación (informe técnico, pre-registro, resultados con fallos incluidos) constituyen un caso de estudio sobre honestidad en la publicación de resultados y sobre los peligros de las puertas de evaluación mal diseñadas.

## Benchmarks y rendimiento

Conjuntos de test, máximo 2.000 preguntas por fuente, a profundidad completa:

| Conjunto | s6-nano | Referencia |
|---|---:|---|
| `typed_decisions_bench` | 0.480 | Clase mayoritaria 0.398; respuesta de entrenamiento más frecuente 0.4815; s3-pico 0.382; s4-micro 0.352; s5-lite 0.696 |
| MASSIVE intents, inglés | 0.425 | s3-pico 0.187 |
| MASSIVE intents, francés | 0.239 | s3-pico 0.117 |
| When2Call (test de una fuente entrenada) | 0.404 | s3-pico 0.368 |
| NOTAM subject / NOTAM multi (nunca entrenado) | 0.055 / 0.493 | s3-pico 0.163 / 0.319 |
| ECE sobre todas las fuentes | 0.0479 | La puerta permite 0.08 |

Bucle cerrado (`sky-arena`, 30 episodios por juego, mismas semillas que s3-pico, profundidad completa):

| Juego | Resultado |
|---|---|
| Flappy Drone | 200/200 tuberías, 0 colisiones |
| Rescue Run | 100 % |
| Obstacle Dodge | 87 % (= oráculo), 23 vetos de reflejo |
| Tipo Doom | 100 % de niveles, tasa de kills 0.772 (= oráculo) |

Latencia: mediana de 1.488 µs por decisión en nativo sobre las fuentes de test; en WASM bajo Node, unos 15 ms en los estados JSON largos del bench y 0.44 ms por frame de Flappy (dos preguntas más el paso de física).

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 MB para los pesos (715 KB en GGUF ternario); el consumo real depende del runtime y del estado de entrada.
- GPU recomendadas: no requiere GPU. El modelo cabe en CPU, microcontroladores y navegador. Cualquier GPU consumer (RTX 4090, RTX 3060, integradas) puede ejecutarlo sin despeinarse.
- Cabe en cualquier GPU consumer y en la mayoría de entornos embebidos; también en WASM en el navegador.
- Opciones de despliegue: el runtime nativo es el del proyecto skycmd (Rust, 100 % del código); compilación a WASM para navegador y Node. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, y es poco probable que estos frameworks lo soporten dado que no es un transformer generativo estándar.
- Latencia y throughput: mediana de 1.488 µs por decisión en nativo; 0.44 ms por frame de Flappy en WASM; unos 15 ms en estados JSON largos bajo Node. El throughput depende del tamaño del estado de entrada y del número de preguntas por estado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | `typed_decisions_bench` | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| s6-nano | 1.486.225 (609.153 en safetensors) | No disponible | 0.480 | Apache 2.0 | GGUF en HF, código Rust en GitHub |
| s5-lite | No disponible | No disponible | 0.696 | No disponible | Ecosistema skycmd |
| s3-pico | No disponible | No disponible | 0.382 | No disponible | Ecosistema skycmd |
| s4-micro | No disponible | No disponible | 0.352 | No disponible | Ecosistema skycmd |
| Baseline "respuesta más frecuente" | 0 | No aplica | 0.4815 | No aplica | No aplica |
| Baseline lineal (≤715.136 bytes) | No disponible | No disponible | 0.703 (validación de las mismas 20 tareas) | No disponible | Estudio en docs/s6-nano2-study.md |

La comparativa más relevante es interna al ecosistema skycmd. s5-lite supera a s6-nano en `typed_decisions_bench` (0.696 frente a 0.480), y el baseline lineal descrito en el estudio alcanza 0.703 en validación, además de 0.947/0.944 en MASSIVE inglés/francés tras entrenarse en MASSIVE. El propio autor señala que s6-route-nano (una segunda versión como enrutador de herramientas) falló su puerta: 0.8395 en herramientas no vistas frente a 0.8500 de BM25, con 38.9 ms por petición en WASM frente a 2 ms de BM25.

## Limitaciones y advertencias

- El modelo no "lee" las preguntas: una respuesta constante por tarea (la más frecuente en entrenamiento) obtiene 0.4815 frente al 0.4805 del modelo en `typed_decisions_bench`. En 17 de las 20 tareas del bench, da la misma respuesta a al menos el 95 % de los ítems.
- Las tareas del bench representaron solo el 0.4 % de los datos de entrenamiento en decisiones, lo que sugiere un desajuste entre evaluación y distribución de entrenamiento.
- Los datos de entrenamiento en francés son únicamente dos tareas de sí/no, lo que explica el 0.239 en MASSIVE francés.
- NOTAM no tiene datos de entrenamiento: 0.055 en subject y 0.493 en multi, resultados cercanos al azar en la primera tarea.
- En When2Call, `tool_call` es el 13.9 % del split de entrenamiento y el 35 % del test, y el modelo lo predice solo 39 veces en 2.000, lo que indica un sesgo severo hacia la clase mayoritaria.
- No es un modelo generativo: no produce texto libre, no soporta tool calling, agentes multi-paso, visión ni audio.
- La puerta de publicación pre-registrada se superó, pero el autor reconoce que la puerta no medía comprensión; el resultado debe interpretarse con cautela.
- La segunda versión (s6-route-nano, enrutador de herramientas) falló su puerta contra BM25 y con latencia 19 veces superior en WASM.
- Licencia Apache 2.0 permite uso comercial, pero el rendimiento en tareas fuera de los juegos de skycmd es bajo o cercano al azar.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de calibración engañosa: probabilidades calibradas globalmente (ECE 0.0479) pueden no reflejar incertidumbre por tarea.
- El modelo no debe usarse para preguntas de texto libre en producción, según indica explícitamente el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxgfr/s6-nano
- Demo (Space): https://huggingface.co/spaces/maxgfr/s6-nano
- Space general de skycmd: https://huggingface.co/spaces/maxgfr/skycmd
- Código fuente (Rust): https://github.com/maxgfr/skycmd
- Página de resultados (incluye fallos): https://maxgfr.github.io/skycmd/results/#s6-nano-passed-published-at-full-depth
- Informe técnico: https://maxgfr.github.io/skycmd/paper/
- Pre-registro: https://github.com/maxgfr/skycmd/blob/main/docs/s6-gen-prereg.md
- Estudio s6-nano2: https://github.com/maxgfr/skycmd/blob/main/docs/s6-nano2-study.md
- Resultado de s6-route-nano: https://github.com/maxgfr/skycmd/blob/main/BENCH.md#s6-route-nano-s6-nano-v2-a-tool-router-pre-registered-gate-failed
- Guía "Use it for real": https://maxgfr.github.io/skycmd/use/
- Dataset skycmd-decisions: https://huggingface.co/datasets/maxgfr/skycmd-decisions
- Dataset skycmd-glm-labels: https://huggingface.co/datasets/maxgfr/skycmd-glm-labels
- Dataset skycmd-games: https://huggingface.co/datasets/maxgfr/skycmd-games
- Dataset skycmd-numeric: https://huggingface.co/datasets/maxgfr/skycmd-numeric
- Dataset skycmd-text: https://huggingface.co/datasets/maxgfr/skycmd-text
- Dataset skycmd-zero-shot: https://huggingface.co/datasets/maxgfr/skycmd-zero-shot
