# Kami0867/nemesis-gemma3-1b-boxing

## Resumen

Nemesis - Gemma 3 1B Boxing Red Policy es un modelo de 1B parametros derivado de google/gemma-3-1b-pt mediante un ajuste fino QLoRA. Lo desarrolla el usuario Kami0867 y su proposito no es la generacion de texto general, sino actuar como politica de decision (policy) para el jugador "Red" en un simulador de boxeo llamado Nemesis. El modelo lee 7 tokens de observacion por tick y elige una de 21 acciones posibles, sin ver nunca la accion actual del oponente ("Blue"), de modo que cada decision es una prediccion real.

El modelo no se distribuye como pesos completos en safetensors para uso generativo convencional, sino como cuantizaciones GGUF (Q4_K_M y Q8_0) pensadas para un servidor de juego en vivo mediante llama.cpp, mas un adaptador QLoRA para futuras fases de entrenamiento. Su interes es acotado pero tecnico: demuestra como un transformer pequeno puede sustituir a un profesor (teacher) en un entorno de refuerzo con estado simbolico, con latencias de pocos milisegundos por decision en una GPU de consumo.

Es un artefacto de investigacion muy especifico, no un modelo de proposito general. No hay datos publicados sobre idiomas soportados, composicion del dataset de entrenamiento ni evaluaciones fuera del simulador. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Gemma 3 1B), ajustado con QLoRA |
| Parametros totales | 999.885.952 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana fija de 380 tokens (2 de cabecera + 42 turnos x 9 tokens) |
| Tipos de cuantizacion | Q4_K_M (769 MB) y Q8_0 (1,0 GB); adaptador QLoRA en safetensors |
| Idiomas soportados | no disponible (el modelo opera sobre un vocabulario simbolico de 63 tokens, no sobre lenguaje natural) |
| Licencia | gemma |
| Formato de pesos | GGUF (llama.cpp) y safetensors (adaptador QLoRA) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-1b-pt, un transformer decoder de aproximadamente 1B parametros, y se ajusta mediante QLoRA en dos fases documentadas (fase 2 de entrenamiento y fase 3 de despliegue GGUF). La innovacion principal no esta en la arquitectura, sino en la interfaz: el autor define un vocabulario de 63 tokens (ids 0 a 62) mapeados de forma estricta a tokens `<unusedN>` de Gemma. Los grupos cubren movimientos (21 acciones: `M_IN`, `A_JAB`, `D_BLK_HI`, `F_FNT`, `N_IDL`, etc.), distancia, posicion en el ring, angulo, resistencia, estado, HP, reloj, estilo y control.

La ventana de entrada tiene un diseno fijo: 2 tokens de cabecera mas 42 turnos de 9 tokens cada uno, con el layout `dist ring angle stamina status hp_diff clock RED_ACT BLUE_ACT`. La mascara de perdida se activa solo en el token `RED_ACT`, de modo que el modelo aprende a predecir su propia accion condicionada al historial. La eviccion de contexto es preservando cabecera, en bloques de 9 tokens. El entrenamiento se plantea como reinforcement learning (pipeline declarado `reinforcement-learning`) con QLoRA, comparando contra un teacher y un mini-transformer de referencia. No se detalla el numero de tokens de entrenamiento ni la composicion del dataset mas alla de las metricas de evaluacion.

## Capacidades

- Prediccion de accion discreta: selecciona una de 21 acciones de boxeo a partir de 7 tokens de observacion por tick.
- Razonamiento secuencial sobre un historial de 42 turnos empaquetado en 380 tokens.
- Politica de refuerzo entrenada para jugar como "Red" sin acceso a la accion actual del oponente.
- Respeto de acciones ilegales: 0 movimientos gated ilegales cometidos en las evaluaciones reportadas.
- Lift de contra-adaptacion (adaptive counter lift) de 0,1864 en la variante de epoca completa.
- Inferencia de baja latencia via llama.cpp con enlace ctypes a `llama.dll`.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni capacidades multilingues en el sentido habitual: su dominio es exclusivamente el simulador Nemesis.

## Casos de uso

- Servidor de juego en vivo del simulador Nemesis: el modelo actua como oponente controlado por IA para el jugador "Red", con latencia media de 6,25 ms por decision en Q4_K_M y 6,63 ms en Q8_0 (medida TCP), adecuada para ticks en tiempo real.
- Evaluacion de politicas de refuerzo: sirve como baseline reproducible para comparar nuevas politicas contra un teacher y un mini-transformer, usando las metricas de win rate y precision top-1/top-3 ya publicadas.
- Destilacion de profesor a alumno: el adaptador QLoRA y los informes de fase 2 permiten reutilizar el modelo como alumno en experimentos de destilacion dentro del mismo entorno simbolico.
- Investigacion en entornos con estado discreto: el esquema de 63 tokens y la ventana fija de 380 tokens son un ejemplo reutilizable para otros simuladores con observaciones simbolicas y acciones acotadas.
- Despliegue en hardware de consumo: con Q4_K_M (769 MB) cabe en GPUs modestas y permite ejecutar partidas cerradas (closed-loop) en una RTX 5060 Ti segun el informe de fase 3.
- Pruebas de robustez de agentes: al no ver la accion del oponente, el modelo es util para medir como se degrada una politica cuando la observacion es parcial y hay que predecir el comportamiento rival.
- Docencia y demostraciones de QLoRA: el repositorio incluye el adaptador, el mapa de vocabulario y los informes, lo que facilita reproducir el pipeline completo en un curso o taller.

## Benchmarks y rendimiento

Fase 2 (QLoRA), comparativa contra teacher y mini-transformer:

| Metrica | Teacher | Mini-Transformer | QLoRA 80k | QLoRA epoca completa |
|---|---|---|---|---|
| Win rate Red (160 combates) | 0,7310 | 0,7375 | 0,6375 | 0,6750 |
| Adaptive counter lift | n/a | 0,1852 | 0,1284 | 0,1864 |
| Val masked CE (21 acciones) | n/a | 1,1709 | 1,2084 | 1,1757 |
| Val top-1 accuracy | n/a | 0,5227 | 0,5156 | 0,5215 |
| Val top-3 accuracy | n/a | 0,9492 | 0,9398 | 0,9479 |
| Movimientos gated ilegales | 0 | 0 | 0 | 0 |

Fase 3 (GGUF, RTX 5060 Ti, ventana de 380 tokens):

| Quant | Engine media ms | Engine p95 ms | TCP media ms | TCP p95 ms | Win rate Red |
|---|---|---|---|---|---|
| Q4_K_M | 7,01 | 7,79 | 6,25 | 6,81 | 0,7125 |
| Q8_0 | 7,16 | 7,91 | 6,63 | 7,21 | 0,7250 |

## Requisitos de hardware

- VRAM estimada: muy baja para los pesos (769 MB en Q4_K_M, 1,0 GB en Q8_0); el grueso del consumo es el contexto KV de 380 tokens, marginal.
- GPU recomendadas: cualquier GPU con soporte CUDA razonable; el autor reporta mediciones en una RTX 5060 Ti.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con al menos 2 GB de VRAM libre.
- Opciones de despliegue: llama.cpp es el unico soportado de forma explicita, con un enlace ctypes fijado a la build 13075 (commit `c0bdc415b`). Otras builds pueden cambiar los layouts de structs y romper el loader. No se documenta vLLM, TGI ni Ollama.
- Latencia y throughput: media de 7,01 ms (engine) y 6,25 ms (TCP) en Q4_K_M; p95 de 7,79 ms y 6,81 ms respectivamente. En Q8_0, media de 7,16 ms (engine) y 6,63 ms (TCP).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Win rate Red | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemesis Gemma 3 1B Boxing (este) | 1B | 380 tokens | 0,7125 (Q4_K_M) / 0,7250 (Q8_0) | gemma | GGUF + adaptador QLoRA |
| Teacher (referencia del autor) | no disponible | 380 tokens | 0,7310 | no disponible | solo referencia en el informe |
| Mini-Transformer (baseline del autor) | no disponible | 380 tokens | 0,7375 | no disponible | solo referencia en el informe |

No se dispone de comparaciones con modelos publicos de proposito general porque el dominio (simulador Nemesis) es propietario y no existen alternativas externas evaluadas con la misma metrica.

## Limitaciones y advertencias

- El modelo solo es util dentro del simulador Nemesis; no genera lenguaje natural ni responde a prompts convencionales.
- La ventana de contexto es fija (380 tokens) y la eviccion es en bloques de 9 tokens, lo que limita el historial a 42 turnos.
- El win rate en QLoRA (0,6375 y 0,6750) queda por debajo del teacher (0,7310) y del mini-transformer (0,7375); el modelo no supera a sus referencias.
- Dependencia critica de la build 13075 de llama.cpp: otras versiones pueden provocar caidas del loader por cambios en los structs de ctypes.
- No se documentan sesgos, idiomas soportados ni composicion del dataset de entrenamiento; la evaluacion se limita a 160 combates.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de la licencia Gemma de Google, que imponen restricciones y obligaciones de atribucion.
- Riesgo de alucinacion no aplica en el sentido clasico, pero si existe riesgo de predicciones suboptimas fuera de la distribucion de entrenamiento del simulador.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso externo ni validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Kami0867/nemesis-gemma3-1b-boxing
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Release de llama.cpp build 13075: https://github.com/ggml-org/llama.cpp/releases/tag/b13075
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
