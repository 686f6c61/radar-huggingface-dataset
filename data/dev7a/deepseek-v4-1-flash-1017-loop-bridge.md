# dev7a/DeepSeek-V4.1-Flash-1017-Loop-Bridge

## Resumen

DeepSeek-V4.1-Flash-1017-Loop-Bridge (nombre interno `hadal-dsv41-bridge-v1`) es un adaptador de profundidad recurrente publicado por el usuario dev7a sobre el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1017`. No es un modelo completo: es un conjunto de 40 tensores FP32 (10,24 millones de parametros, 39,1 MiB) que implementa cinco puentes cruzados entre pasadas (*cross-pass bridges*) de rango 64, sin LoRA dentro de las capas. Su funcion es permitir inferencia en modo "looped" (`T=2` o `T=3` pasadas por el nucleo `L24..L35` del transformer) manteniendo intactos los 40 pesos congelados del modelo base y el borrador especulativo `mtp.0`.

La relevancia del proyecto radica en que, segun las mediciones del autor, activar el modo `Looped` mejora la precision en tareas de codigo y razonamiento respecto al modo estandar (`T=1`) con menos tokens generados, y todo ello sobre el mismo modelo cargado en memoria. El adaptador esta disenado para ejecutarse de forma nativa en Hadal, un motor de inferencia para Apple Silicon (Metal) que aun no se ha publicado, y es portable a otros motores (PyTorch, vLLM, SGLang, MLX, llama.cpp) mediante la documentacion de portado incluida.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su tamano declarado es 0,0 GB, aunque la model card indica 39,1 MiB para el fichero de pesos. Es un proyecto de investigacion muy reciente (creado el 8 de diciembre de 2026) y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de profundidad recurrente (looped transformer) sobre DeepSeek-V4.1-Flash-1017; 5 puentes cruzados entre pasadas, sin LoRA en capas |
| Parametros totales | 10,24 M (FP32) en el adaptador; el modelo base no se especifica en la informacion disponible |
| Parametros activos | No aplica (no es MoE); el adaptador es denso |
| Longitud de contexto | No disponible en la informacion proporcionada (las evaluaciones usan ventanas de hasta 64k y 100k tokens sobre el modelo base) |
| Tipos de cuantizacion | El adaptador se distribuye en FP32; el modelo base soporta MXFP4, FP8, BF16 y F32 segun la model card |
| Idiomas soportados | No disponible |
| Licencia | MIT para el adaptador; el uso del modelo base se rige por la licencia de DeepSeek-V4.1-Flash-1017 |
| Formato de pesos | `bridges.safetensors` (39,1 MiB) + `bridge.json` (manifiesto con SHA-256), formato `hadal-dsv41-bridge-v1` |

## Arquitectura y entrenamiento

El adaptador implementa un esquema de profundidad recurrente sobre el modelo base: en lugar de ejecutar una sola pasada (`T=1`) por las 40 capas congeladas `L0..L39`, el modo `Looped` ejecuta dos o tres pasadas por el nucleo `L24..L35`, reinyectando el estado de salida de la pasada anterior en la pasada actual mediante cinco puentes firmados de rango 64. Un puente de reentrada se situa antes de `L24` y mezcla el estado de salida de `L35` de la pasada previa con el ancla de preludio de `L23`; los otros cuatro puentes se colocan despues de `L26`, `L29`, `L32` y `L35`. Todas las capas del modelo base y el borrador especulativo `mtp.0` permanecen sin modificar, de modo que la inferencia de una sola pasada es byte a byte identica al modelo original. Los modos `Standard`, `Fast` y `Looped` pueden ejecutarse concurrentemente sobre el mismo modelo cargado con caches de prompt aisladas.

El entrenamiento consistio en 320 pasos de SFT sobre un corpus 100% on-policy de 956 *stems* concisos (746 con compuerta espiral de hasta 14k tokens supervisados y 210 de retencion directa), con licencias permisivas (MIT, Apache-2.0, CC-BY-4.0, CC0). Se uso una funcion de perdida KL forward solo en la cola (`tail=128`), `anchor_dropout=0.0` y muestreo de profundidad 50/50 entre `T=2` y `T=3`. La arquitectura se atribuye al trabajo previo de Jason Titus sobre bucle de profundidad recurrente en DeepSeek-V4.1-Flash (`L24..35` con lectura congelada `L38..39` DSpark) y su diseno de puentes sin LoRA.

## Capacidades

- Generacion de texto y razonamiento multi-paso sobre el modelo base DeepSeek-V4.1-Flash-1017, con mejora medida en tareas de codigo y matematicas al activar `Looped`.
- Generacion de codigo: evaluado en LiveCodeBench v6 (`lcb53 @ 64k`), con 51/53 (96,2%) regradeado en modo `Looped` frente a 48/53 (90,6%) en `Standard`.
- Razonamiento matematico: 45/50 en `llmprobe --eval-suite hard` y 24/25 en AIME dentro de `core` en modo `Looped`.
- Soporte de agentes y tool calling: `llmprobe` reporta 8/8 en agentic y `tool-eval-bench` con 91-93 sobre 69 escenarios.
- Modo de profundidad variable: `Standard` (`T=1`), `Fast` y `Looped` (`T=2`/`T=3`) sobre el mismo modelo cargado.
- Decodificacion especulativa mediante el borrador `mtp.0` intacto del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en produccion: el adaptador mejora la tasa de acierto en LiveCodeBench v6 (96,2% frente a 90,6% en `Standard` con `temp=1.0`) y reduce un 8,1% los tokens medios generados, lo que lo hace adecuado para pipelines de generacion de codigo donde el coste por token importa.
- Razonamiento matematico asistido: el modo `Looped` obtiene 24/25 en AIME y 45/50 en el suite `hard` de `llmprobe`, util para tutoria o resolucion automatica de problemas con verificacion posterior.
- Agentes autonomos multi-paso: con soporte de tool calling (91-93 en `tool-eval-bench`) y 74/88 tareas agenticas en `llmprobe`, puede integrarse en flujos de agente que encadenan llamadas a herramientas.
- Asistentes de programacion en IDE: la reduccion de tokens (hasta un -25,1% en mediana con `temp=0.0`) y la mejora de precision en codigo lo hacen apto para autocompletado y refactorizacion asistida.
- Evaluacion comparativa de tecnicas de profundidad recurrente: el adaptador y su script `reference_loop_bridge.py` sirven como referencia reproducible para investigadores que quieran medir el efecto de `T=2` frente a `T=1` en un mismo modelo.
- Despliegue en Apple Silicon: disenado para Metal y Hadal, con 89,1 tok/s en decodificacion especulativa y 4.467 tok/s de prefill en un Mac Studio M5 Ultra de 512 GB, adecuado para entornos de desarrollo local sin GPU dedicada.
- Portado a otros motores: al contener solo 40 tensores FP32 y no modificar el modelo base, puede integrarse en vLLM, SGLang, MLX o llama.cpp siguiendo `PORTING.md`.

## Benchmarks y rendimiento

Los resultados proceden de la model card y se midieron con `hadal serve` sobre pesos nativos MXFP4/FP8/BF16/F32 del modelo base, con `mtp.0` sin tocar y `T=2` por defecto para `Looped`.

| Suite | Standard (`T=1`) | Looped (`T=2`) |
|---|---|---|
| LiveCodeBench v6 `lcb53 @ 64k`, `temp=1.0, top_p=1.0` (M3 Ultra) | 48/53 (90,6%) | 51/53 (96,2%) |
| LiveCodeBench v6 `lcb53 @ 64k`, `temp=0.0` (M5 Ultra) | 46/53 (86,8%) | 46/53 (86,8%) |
| `llmprobe` quick conformance | 100% (89/89) | 100% (89/89) |
| `llmprobe --full --no-bench` agentic (88 tareas) | 71-73/88 | 74/88 (84,1%) |
| `llmprobe --eval-suite hard` (50 preguntas) | 44/50 raw (45/50 math) | 43/50 raw (45/50 math) |
| `llmprobe --eval-suite core` (92 preguntas @ 16k) | 76-82/92 (21-22/25 AIME) | 82/92 (24/25 AIME) |
| `tool-eval-bench` (69 escenarios) | 91-92 | 91-93 |
| Decodificacion Metal `c=1`, greedy, `thinking=off` | 88,9 tok/s | 74,7 tok/s (84,0%) |

En `lcb53` con `temp=1.0`, la comparacion por pares `Looped` frente a `Standard` es `+3 / -0` (sin regresiones). En `llmprobe` default, `Looped` reporta 89,1 tok/s con especulacion (2,56x), 4.467 tok/s de prefill y 46,5x de cache.

## Requisitos de hardware

- VRAM del adaptador: 39,1 MiB en FP32, despreciable frente al modelo base; el requisito real viene determinado por DeepSeek-V4.1-Flash-1017.
- GPU recomendadas: las pruebas se hicieron en Apple Silicon (M3 Ultra y Mac Studio M5 Ultra de 512 GB) mediante Metal y Hadal; no se proporcionan datos para GPU NVIDIA.
- Cabe en GPU de consumo: no hay datos especificos para el adaptador; depende del modelo base, cuyo tamano no se detalla en la informacion disponible.
- Opciones de despliegue: Hadal (no publicado aun), y portado a PyTorch, vLLM, SGLang, MLX y llama.cpp/ggml segun `PORTING.md`.
- Latencia y throughput: 89,1 tok/s en decodificacion especulativa y 4.467 tok/s de prefill en M5 Ultra; en modo `Looped` sin especulacion, 74,7 tok/s frente a 88,9 tok/s en `Standard`.

## Comparativa con modelos similares

| Modelo | Parametros del adaptador | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Loop-Bridge (dev7a) | 10,24 M FP32 | No disponible | 51/53 en LCB v6 (`temp=1.0`) | MIT (adaptador) | Publico en HF, 0 descargas |
| Looped-DeepSeek-V4.1-Flash (sliderforthewin) | No disponible | No disponible | No disponible | No disponible | Publico en HF |
| DeepSeek-V4.1-Flash-1017 (base) | Modelo completo | No disponible | 48/53 en LCB v6 (`temp=1.0`) | Licencia DeepSeek | Publico en HF |

La comparativa se limita al modelo base y al trabajo previo de Jason Titus, que la model card cita como origen de la arquitectura. No hay datos suficientes para comparar con otros adaptadores de profundidad recurrente de la misma categoria.

## Limitaciones y advertencias

- Hadal, el motor para el que esta disenado el adaptador, no se ha publicado todavia; usarlo fuera de Hadal requiere portarlo manualmente siguiendo `PORTING.md` y el modulo de referencia.
- El rendimiento en decodificacion sin especulacion cae un 16% en modo `Looped` (74,7 frente a 88,9 tok/s), por lo que el beneficio depende de usar el borrador `mtp.0`.
- Con `temp=0.0` no se observa mejora en LiveCodeBench v6 (46/53 en ambos modos), solo reduccion de tokens; el beneficio en precision aparece con `temp=1.0`.
- El adaptador no modifica el modelo base, por lo que hereda todos sus sesgos, riesgos de alucinacion y limitaciones de idioma, que no se detallan en la informacion disponible.
- La licencia MIT cubre solo los pesos y metadatos del adaptador; el uso del modelo base queda sujeto a la licencia de DeepSeek-V4.1-Flash-1017.
- El repositorio tiene 0 descargas y 0 likes, y el tamano declarado (0,0 GB) no coincide con los 39,1 MiB indicados en la model card; conviene verificar los ficheros antes de usarlo en produccion.
- No hay informacion sobre idiomas soportados ni sobre el contexto maximo efectivo del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/dev7a/DeepSeek-V4.1-Flash-1017-Loop-Bridge
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Licencia del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017/blob/main/LICENSE
- Trabajo previo de Jason Titus (HF): https://huggingface.co/sliderforthewin/Looped-DeepSeek-V4.1-Flash
- Repositorio de entrenamiento: https://github.com/jasontitus/mlx-stq-trainer
- Repositorio de evaluacion: https://github.com/jasontitus/dsv41-loop-eval
- Perfil de GitHub de Jason Titus: https://github.com/jasontitus
- Perfil de Hugging Face de Jason Titus: https://huggingface.co/sliderforthewin
