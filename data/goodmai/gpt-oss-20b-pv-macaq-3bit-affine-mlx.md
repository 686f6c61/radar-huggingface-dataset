# goodmai/gpt-oss-20b-PV-MACaQ-3bit-Affine-MLX

## Resumen

`goodmai/gpt-oss-20b-PV-MACaQ-3bit-Affine-MLX` es una cuantizacion de 3 bits del modelo `openai/gpt-oss-20b` realizada con la tecnica propietaria PV-MACaQ y empaquetada en formato MLX para su ejecucion en Apple Silicon mediante el runtime basalt (Swift 6.4 / MLX). El objetivo es reducir el peso del modelo base de 11,2 GB (MXFP4 de serie) a 9,40 GB manteniendo una calidad cercana, de modo que quepa con holgura en equipos Mac con 24 GB de memoria unificada.

La cuantizacion trata de forma diferenciada cada tipo de capa: los expertos enrutados (routed experts) se comprimen a 3 bits con cuantizacion afin y transformada de Walsh-Hadamard por bloques de 64, con `pre_scale` por experto y barrido de clipping; la atencion se cuantiza a 4 bits, y el embedding y `lm_head` a 4 bits afin. Router, attention sinks, normalizaciones y sesgos permanecen en BF16. El resultado declarado es un SQNR medio de 15,65 dB en expertos (frente a 13,49 dB de un 3 bits plano) y 22,08 dB en atencion.

Es relevante porque demuestra que es viable ejecutar un modelo MoE de 20B parametros en un portatil Apple con 24 GB a velocidades cercanas a las del build MXFP4 original (77,1 tok/s frente a 77,5 tok/s en decodificacion greedy), con un pico de GPU de 10,6 GB frente a 12,2 GB. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (gpt-oss-20b) cuantizado a 3 bits PV-MACaQ en expertos y 4 bits en atencion |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit affine PV-MACaQ (expertos enrutados, bloque-64 Walsh-Hadamard), 4-bit PV-MACaQ (atencion), 4-bit affine (embedding y lm_head), BF16 (router, attention sinks, norms, biases) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 2 shards, 9,40 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del `openai/gpt-oss-20b`, un transformer de mezcla de expertos (MoE). No se ha reentrenado: los pesos proceden del modelo base y se han transformado mediante PV-MACaQ. Los expertos enrutados, que en el modelo original estan en MXFP4, se desempaquetan y recomprimen a 3 bits con cuantizacion afin, aplicando una transformada de Walsh-Hadamard por bloques de 64 elementos, un `pre_scale` por experto y un barrido de clipping con paso V. La atencion se cuantiza a 4 bits con la misma familia de tecnica. El router, los attention sinks, las normalizaciones y los sesgos se mantienen en BF16 para preservar la estabilidad del enrutado.

El autor reporta que la cuantizacion mejora el SQNR medio de los expertos de 13,49 dB (3 bits plano) a 15,65 dB, y el de la atencion de 19,82 dB a 22,08 dB. El modelo base razona en formato Harmony y no permite desactivar el razonamiento; OpenAI recomienda temperatura 1,0 y top_p 1,0. No se dispone de informacion sobre el dataset de entrenamiento del modelo base en la documentacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en formato Harmony (modo razonamiento siempre activo, con `--reasoning-effort` configurable en basalt).
- Edicion de codigo y generacion de prosa (el autor mide velocidades especificas para "code edit" y "prose").
- Soporte de tool calling y function calling a traves de la API local compatible con OpenAI (`/v1/*`) y Anthropic (`/v1/messages`) que expone basalt.
- Soporte de agentes y MCP mediante `basalt serve --mcp`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente local en portatil Apple: ejecutar un MoE de 20B en un Mac con 24 GB de memoria unificada usando basalt, con un pico de GPU de 10,6 GB y 77 tok/s en decodificacion greedy, lo que permite uso interactivo sin GPU dedicada.
- Edicion de codigo asistida en local: el modelo soporta el formato Harmony y tool calling; con 63,2 tok/s en tareas de edicion de codigo (temperatura 0,7) es adecuado para integrarse en flujos de edicion de repositorios sin enviar codigo a la nube.
- Agentes con MCP: basalt expone `--mcp`, de modo que el modelo puede orquestar herramientas locales (ficheros, shell, APIs) en un bucle multi-paso con razonamiento activado.
- Servidor local compatible con OpenAI y Anthropic: `basalt serve --rest` levanta endpoints `/v1/*` y `/v1/messages`, permitiendo sustituir clientes existentes por un backend local en Apple Silicon.
- Prototipado de pipelines de IA en investigacion: al ser Apache 2.0 y ejecutarse en local, sirve para experimentar con modelos MoE de 20B sin costes de API ni requisitos de GPU NVIDIA.
- Evaluacion comparativa de cuantizacion: el repo incluye mediciones frente al build MXFP4 de serie y un enlace al build de 4 bits, lo que lo hace util para estudiar el compromiso tamano/calidad en cuantizacion de MoE.
- Despliegue en entornos con restricciones de memoria: el build ocupa 9,40 GB en 2 shards frente a 11,2 GB del MXFP4, lo que deja margen en equipos de 16-24 GB.

## Benchmarks y rendimiento

Mediciones del autor en un Apple M4 Pro con 24 GB, build `main` de basalt, un modelo a la vez, 256 tokens de decodificacion tras warm-up:

| Build | Tamano | Decode greedy | Decode code edit t=0.7 / prose t=1.0 | Pico GPU | Ladder warm-up / rungs |
|---|---|---|---|---|---|
| Este build (3-bit PV-MACaQ) | 9,40 GB | 77,1 tok/s (78,9 con `--experimental-q3-kernel`) | 63,2 / 70,5 tok/s | 10,6 GB | 3/3, 4/5 |
| `mlx-community/gpt-oss-20b-MXFP4-Q4` (MXFP4 de serie) | 11,2 GB | 77,5 tok/s | 63,7 / 71,3 tok/s | 12,2 GB | 3/3, 3/5 |

- Probe de carga: pass, perplejidad 3,70 sobre el texto de probe para el build de 3 bits.
- SQNR medio en expertos: 15,65 dB (frente a 13,49 dB de 3 bits plano). SQNR en atencion: 22,08 dB (frente a 19,82 dB).
- El ladder es `benchmarks/ladder` de basalt, 3 tareas de warm-up y 5 rungs graduados, una ejecucion a temperatura 0,2; el autor advierte que un rung esta dentro de la variabilidad entre ejecuciones.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: pico de GPU medido de 10,6 GB en Apple M4 Pro de 24 GB; el repo pesa 9,40 GB en 2 shards.
- GPU recomendadas: Apple Silicon (M4 Pro de 24 GB medido por el autor). No hay datos para NVIDIA A100, H100 ni RTX 4090, ya que el formato es MLX y el runtime basalt es exclusivo de Apple Silicon.
- Cabe en consumer GPU: si, en Mac con memoria unificada de 16-24 GB; no aplica a GPU NVIDIA consumer por el formato MLX.
- Opciones de despliegue: basalt (Swift 6.4 / MLX), con `basalt serve --model ... --rest` y `--mcp`. Requiere basalt posterior a v0.12.0 (el autor cita goodmai/basalt#651 y #652); en v0.12.0 las capas MACaQ tomaban la ruta lenta float32 x bfloat16 de MLX y la decodificacion caia a unos 36 tok/s.
- Latencia y throughput: 77,1 tok/s greedy (78,9 con kernel q3 experimental), 63,2 tok/s en code edit a t=0,7 y 70,5 tok/s en prosa a t=1,0, medidos en M4 Pro 24 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (decode greedy, M4 Pro) | Tamano | Licencia |
|---|---|---|---|---|---|
| `goodmai/gpt-oss-20b-PV-MACaQ-3bit-Affine-MLX` | no disponible (MoE 20B base) | no disponible | 77,1 tok/s; pico GPU 10,6 GB | 9,40 GB | Apache 2.0 |
| `mlx-community/gpt-oss-20b-MXFP4-Q4` | no disponible (MoE 20B base) | no disponible | 77,5 tok/s; pico GPU 12,2 GB | 11,2 GB | Apache 2.0 (base) |
| `goodmai/gpt-oss-20b-PV-MACaQ-4bit-Affine-MLX` | no disponible (MoE 20B base) | no disponible | no disponible en la informacion | 11,8 GB (2,4 GB mayor que el 3-bit) | Apache 2.0 |

El build de 4 bits del mismo autor ofrece 6 dB mas de SQNR en expertos a cambio de 2,4 GB adicionales de peso. El build MXFP4 de serie mantiene el throughput pero consume 1,6 GB mas de pico de GPU.

## Limitaciones y advertencias

- El modelo base razona siempre en formato Harmony y no permite desactivar el razonamiento; esto incrementa el consumo de tokens en tareas simples.
- Requiere basalt posterior a v0.12.0; en versiones anteriores el rendimiento cae a unos 36 tok/s por la ruta lenta float32 x bfloat16 de MLX en las capas MACaQ.
- Formato MLX y runtime basalt: no es desplegable en vLLM, llama.cpp, Ollama ni TGI, y no funciona en GPU NVIDIA.
- El recuento de parametros del repo no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- La cuantizacion a 3 bits introduce perdida de calidad frente al modelo base; el autor reporta SQNR de 15,65 dB en expertos, inferior al build de 4 bits (6 dB mas).
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada; son los heredados de `openai/gpt-oss-20b`.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0, pero el autor advierte de que cada repositorio de modelo lleva su propia licencia de pesos; consultar `LICENSE` y `USAGE_POLICY` del repo.
- El ladder de evaluacion tiene solo 5 rungs a temperatura 0,2 y una ejecucion; el autor advierte que un rung esta dentro de la variabilidad entre ejecuciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goodmai/gpt-oss-20b-PV-MACaQ-3bit-Affine-MLX
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Build de 4 bits del mismo autor: https://huggingface.co/goodmai/gpt-oss-20b-PV-MACaQ-4bit-Affine-MLX
- Runtime basalt (GitHub): https://github.com/goodmai/basalt
- Release basalt v0.23.0: https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Agent Index (llms.txt): https://bas-alt.vercel.app/llms.txt
- ModelScope Index: https://www.modelscope.ai/models/goodmai/Basalt
- 1-Click Launcher: https://goodmai-run-with-basalt.static.hf.space/
