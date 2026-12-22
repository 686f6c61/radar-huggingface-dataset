# kingjones777/Qwen3.5-4B-ROCmFP4-GGUF

## Resumen

Qwen3.5-4B-ROCmFP4-GGUF es una cuantizacion en formato GGUF del modelo multimodal Qwen3.5-4B de Qwen, publicada por el usuario kingjones777. Emplea los formatos propietarios ROCmFP4 y ROCmFPX, desarrollados por el proyecto ROCmFPX, que aplican cuantizacion de 4 y 8 bits optimizada para GPUs AMD con soporte ROCm. El modelo base tiene 4.205.751.296 parametros y una ventana de contexto de 131.072 tokens, segun la configuracion de ejecucion documentada en la model card.

La relevancia de esta publicacion radica en que es la primera cuantizacion ROCmFP4/ROCmFPX de Qwen3.5-4B y esta especificamente ajustada para AMD Strix Halo (gfx1151), en concreto el Ryzen AI Max+ 395 con 128 GB de memoria unificada. El autor reporta velocidades de procesamiento de prompt de 2077,3 tok/s y generacion de 63,7 tok/s en ese hardware, medidas con el motor Super Roc 0.20.0. Se distribuyen cuatro variantes de cuantizacion (Q4_0, Q6_0 y dos Q8_0) junto con el proyector multimodal mmproj-BF16.gguf, todo bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-4B, multimodal image-text-to-text) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (configuracion documentada en Super Roc) |
| Tipos de cuantizacion | ROCmFP4 (ftype 102, Q4_0, 2,37 GiB), ROCmFPX Q6_0 (ftype 114, 3,67 GiB), ROCmFPX Q8_0 (ftype 111, 4,07 GiB), ROCmFPX Q8_0 AGENT (ftype 115, 4,12 GiB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con proyector multimodal mmproj-BF16.gguf) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base Qwen3.5-4B ni los detalles de su entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se especifica es que el modelo tiene embeddings atados (tied embeddings): no existe el tensor `output.weight`, por lo que la proteccion de la cabeza de salida debe hacerse mediante `--token-embedding-type` y no mediante `--output-tensor-type`, que resulta un no-op silencioso. El autor audito esta condicion por nombre exacto de tensor en cada artefacto publicado.

La innovacion tecnica de esta ficha reside en el stack de cuantizacion ROCmFPX, que adapta formatos de 4 y 8 bits a GPUs AMD mediante ROCm. Las cuantizaciones se generaron directamente desde el GGUF BF16 del Hub, sin reconversion intermedia. La variante Q4_0 ROCmFP4 usa token_embd en Q6_K, mientras que las variantes ROCmFPX usan token_embd en Q8_0. El modelo base no incluye drafter de decodificacion especulativa (MTP/EAGLE), de modo que la receta AGENT no aporta beneficio en este caso.

## Capacidades

- Generacion de texto conversacional en formato chat.
- Capacidad multimodal de entrada image-text-to-text, con el proyector mmproj-BF16.gguf incluido; no obstante, el autor indica que la vision no esta soportada por el build medido de Super Roc.
- Modo de razonamiento (thinking) desactivable por defecto y activable por peticion mediante `chat_template_kwargs.enable_thinking`.
- Soporte de tool calling: el autor reporta 7/8 llamadas correctas en modo required y 7/8 en modo auto.
- Cache de prompt: en la segunda vuelta se reutilizaron 6962 de 6986 tokens de prompt.
- Contexto largo de hasta 131.072 tokens cargados en el motor de inferencia.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en equipos con AMD Strix Halo: el modelo cabe en memoria unificada con cuantizacion Q4_0 (2,37 GiB) y ofrece 63,7 tok/s de generacion, adecuado para chat interactivo con contexto de hasta 131.072 tokens.
- Generacion de codigo asistida en local: el autor mide 64,5 tok/s en generacion de codigo (media de dos prompts), lo que permite usar el modelo en editores o CLIs de programacion sin depender de la nube.
- Agentes con tool calling: con 7/8 llamadas correctas en modo required y auto, el modelo puede integrarse en flujos de agente que invoquen funciones externas, aunque conviene validar el esquema de herramientas en produccion.
- Procesamiento de documentos largos: la ventana de 131.072 tokens y la cache de prompt (6962/6986 tokens reutilizados en la segunda vuelta) lo hacen apto para resumir o consultar documentos extensos en una sola sesion.
- Despliegue en infraestructura AMD sin CUDA: al estar cuantizado para ROCm y gfx1151, encaja en entornos con GPUs AMD RDNA 3, RDNA 3.5 o RDNA 4 (builds preview de Super Roc) donde no hay soporte NVIDIA.
- Prototipado de pipelines multimodales: el repo incluye mmproj-BF16.gguf para entrada de imagen, aunque el build medido no soporta vision, por lo que sirve para preparar integraciones que se habiliten en builds posteriores.
- Evaluacion comparativa de cuantizaciones: al ofrecer cuatro variantes con velocidades medidas (55,57 tok/s en Q4_0 frente a 37,13-37,25 tok/s en Q8_0), es util para estudiar el compromiso entre tamano, velocidad y fidelidad en hardware AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica mediciones de rendimiento de inferencia en Ryzen AI Max+ 395 (128 GB, Super Roc 0.20.0, una peticion a la vez, medidas el 2026-11-23):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 2 s |
| Prompt tok/s (p1k) | 2077,3 |
| Prompt tok/s (p8k) | 2086,9 |
| Generacion tok/s (p1k) | 63,7 |
| Generacion tok/s (p8k) | 57,03 |
| Generacion de codigo tok/s | 64,5 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 | 6962 / 6986 tokens |
| Contexto cargado | 131.072 tokens |
| Vision | no soportada por este build |
| Drafter | desactivado |

Mediciones por variante (300 tokens, warm-up descartado, mediana de 3, `-ngl 999 -c 4096 -fa on -fit off`):

| Variante | ftype | Tamano | Decode (tok/s) | Correctitud |
|---|---|---|---|---|
| Q4_0_ROCMFP4_COHERENT | 102 | 2,37 GiB | 55,57 | 3/3 |
| Q6_0_ROCMFPX_AGENT | 114 | 3,67 GiB | 37,13 | 3/3 |
| Q8_0_ROCMFPX | 111 | 4,07 GiB | 37,25 | 3/3 |
| Q8_0_ROCMFPX_AGENT | 115 | 4,12 GiB | 36,92 | 3/3 |

## Requisitos de hardware

- VRAM/memoria estimada: entre 2,37 GiB (Q4_0) y 4,12 GiB (Q8_0 AGENT) para los pesos, mas el proyector mmproj-BF16.gguf. En Strix Halo se usa memoria unificada de 128 GB.
- GPU objetivo principal: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151).
- Builds preview para otras GPUs AMD: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201). Si la GPU tiene menos memoria que el modelo, algunas capas pueden quedar en memoria del sistema a menor velocidad.
- No cabe en el flujo estandar de CUDA/NVIDIA: requiere un build de llama.cpp compatible con ROCmFPX, como Super Roc o el fork ROCmFPX. No carga en llama.cpp stock, Ollama ni LM Studio.
- Opciones de despliegue: Super Roc (`superroc serve ...`), Lemonade (con `llamacpp.rocm_bin=/opt/superroc/lemonade`), y builds de ROCmFPX en los toolboxes de Strix Halo de kyuz0.
- Latencia y throughput medidos en Ryzen AI Max+ 395: 2077,3 tok/s de prompt (p1k), 63,7 tok/s de generacion (p1k), 57,03 tok/s (p8k), 64,5 tok/s en codigo. No hay velocidades publicadas para otras GPUs AMD.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables de otros modelos en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, el modelo base es Qwen/Qwen3.5-4B (4.205.751.296 parametros, licencia Apache 2.0), y esta ficha se diferencia de las cuantizaciones GGUF convencionales por usar formatos ROCmFP4/ROCmFPX orientados a AMD en lugar de Q4_K_M/Q5_K_M/Q8_0 estandar.

## Limitaciones y advertencias

- Requiere un build de llama.cpp compatible con ROCmFPX (Super Roc, fork ROCmFPX o toolboxes de kyuz0); no funciona en llama.cpp stock, Ollama ni LM Studio.
- La vision no esta soportada por el build medido de Super Roc, pese a que el repo incluye mmproj-BF16.gguf y el pipeline declarado es image-text-to-text.
- El modelo base no incluye drafter de decodificacion especulativa (MTP/EAGLE), por lo que la variante Q6_0_ROCMFPX_AGENT no aporta la mejora esperada y el autor la desaconseja frente a Q4_0 o Q8_0.
- Las cuantizaciones de 4 bits pueden introducir degradacion de calidad frente a BF16; el autor reporta correctitud 3/3 en todas las variantes, pero no se han publicado evaluaciones academicas.
- Los embeddings estan atados (no hay `output.weight`), lo que hace que `--output-tensor-type` sea un no-op silencioso y exige usar `--token-embedding-type` para proteger la cabeza.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue mas alla de la del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero las dependencias del stack ROCmFPX y de llama.cpp/ggml (MIT) deben respetarse por separado.
- Las velocidades publicadas corresponden exclusivamente a Ryzen AI Max+ 395 con 128 GB y Super Roc 0.20.0; en otras GPUs AMD no hay mediciones y el rendimiento puede degradarse si parte de las capas residen en memoria del sistema.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.5-4B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Stack de cuantizacion ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build preview para otras GPUs AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Documentacion de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Issue de reportes de compatibilidad AMD: https://github.com/kingjones30/superroc/issues/4
