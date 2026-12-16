# Harsha001/flint-v1.1-ROCmFPX

## Resumen

Flint 1.1 ROCmFPX es una coleccion de cuantizaciones GGUF de baja precision del modelo Flint 1.1 de RecursiveSI, un modelo de mezcla de expertos (MoE) de 39,8 mil millones de parametros disenado para agentes de programacion. La cuantizacion la ha realizado el usuario Harsha001 y utiliza el formato ROCmFPX, un fork de llama.cpp que anade tipos de peso de bajo bit optimizados para GPU AMD mediante Vulkan y HIP/ROCm.

El modelo base emplea 256 expertos con 6 activos por token, lo que resulta en aproximadamente 2,5 mil millones de parametros activos por token. Esta es la segunda iteracion de Flint (la primera fue flint v1.0), y mantiene el codigo, la configuracion y la plantilla de chat de la version 1.0. El repositorio ofrece tres cuantizaciones (Q8, Q6 y Q4) con divergencia KL y perplejidad medidas frente a BF16.

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE de casi 40B en equipos con GPU AMD de gama consumer o en placas como Strix Halo, gracias a cuantizaciones de 23,3 GB (Q4) a 41,1 GB (Q8). No obstante, los archivos solo se han verificado en CPU y aun no se han probado en GPU AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; 256 expertos, 6 activos |
| Parametros totales | 39.785.323.895 (~39,8B) |
| Parametros activos | ~2,5B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0_ROCMFPX, Q6_0_ROCMFPX (expertos), Q4_0_ROCMFP4 (expertos); resto en Q8_0_ROCMFPX; embeddings Q6_K/Q8_0; salida Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (requiere fork ROCmFPX de llama.cpp) |

## Arquitectura y entrenamiento

Flint 1.1 es un modelo de mezcla de expertos con 256 expertos enrutados, de los cuales 6 se activan por token, lo que da unos 2,5B de parametros activos sobre un total de 39,8B. Los expertos enrutados concentran aproximadamente el 95% de los pesos; el resto (atencion, experto compartido, dos capas densas iniciales y capa de salida) es pequeno pero sensible a la cuantizacion, por lo que todas las cuantizaciones lo mantienen en 8 bits.

La cuantizacion se realizo con una matriz de importancia (imatrix) calculada sobre 64 fragmentos de 2048 tokens de conversaciones agenticas y de tool-calling renderizadas con la plantilla de chat del propio Flint. Se uso la opcion `LLAMA_ROCMFPX_TENSOR_SCALE=1`, que multiplica cada tensor de pesos por una potencia de dos antes de cuantizar y almacena la inversa en un tensor `.scale` que el runtime aplica, para evitar que el paso minimo fijo del bloque ROCmFPX destruya la precision de pesos muy pequenos. La model card no detalla datos de entrenamiento, tokens vistos ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y de codigo (etiquetado como `coding` y `agentic`).
- Soporte de tool calling y function calling, segun el uso de conversaciones agenticas en la imatrix.
- Razonamiento multi-paso y flujos de agente, con modo de pensamiento (etiquetas think) antes de la respuesta.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision o audio: no disponibles.
- Compatible con endpoints (`endpoints_compatible` en los tags).

## Casos de uso

- Asistentes de programacion en local: el modelo puede integrarse en editores o CLI para autocompletar y refactorizar codigo, aprovechando sus ~2,5B de parametros activos para mantener latencia baja en GPU AMD consumer.
- Agentes autonomos de tool calling: su entrenamiento orientado a conversaciones agenticas permite encadenar llamadas a herramientas (busqueda, ejecucion de comandos, APIs) en tareas de varios pasos.
- Generacion de scripts y one-liners de shell o Python: la model card verifica respuestas correctas a preguntas de codigo (por ejemplo, una funcion `merge_sorted(a, b)` o un one-liner bash para contar lineas de archivos `.py`).
- Despliegue en Strix Halo o GPUs AMD de 32-64 GB: la cuantizacion Q4 (23,3 GB) permite ejecutar el modelo completo en placas con memoria unificada o VRAM limitada, algo inviable con el modelo en BF16.
- Servidor de chat local con llama-server: se puede levantar un endpoint compatible con la API de llama.cpp usando Vulkan o HIP/ROCm para atender peticiones de desarrollo.
- Evaluacion de cuantizaciones de bajo bit: util para investigadores que quieran medir el impacto de ROCmFP4 frente a Q4_K_M en tareas de codigo y agentes.
- Prototipado de pipelines de CI/CD con asistencia de codigo: el modelo puede revisar diffs o generar tests en entornos sin acceso a la nube.

## Benchmarks y rendimiento

La model card proporciona metricas de calidad de cuantizacion (no de benchmarks de tareas como MMLU o HumanEval), medidas sobre 40 fragmentos de 512 tokens de WikiText-2 frente al GGUF BF16 (perplejidad BF16: 84,70):

| Archivo | Tamano | Divergencia KL vs BF16 (menor es mejor) | Mismo token top que BF16 | Perplejidad |
|---|---:|---:|---:|---:|
| `flint-v1.1-Q8_0_ROCMFPX.gguf` | 41,1 GB | 0,256 | 88,0% | 84,87 |
| `flint-v1.1-Q6_K_ROCMFPX.gguf` | 32,8 GB | 0,338 | 85,8% | 85,69 |
| `flint-v1.1-Q4_0_ROCMFP4_Q8BASE.gguf` | 23,3 GB | 0,568 | 79,5% | 85,73 |
| Referencia stock `Q8_0` (no subido) | 42,4 GB | 0,282 | 87,1% | no disponible |
| Referencia stock `Q4_K_M` (no subido) | 24,2 GB | 0,752 | 74,8% | no disponible |

Las cuantizaciones ROCmFPX mejoran a las stock de llama.cpp en divergencia KL y tamano (Q4: 0,568 vs 0,752 y 0,9 GB menos; Q8: 0,256 vs 0,282 y 1,2 GB menos). La perplejidad alta se explica en la model card porque Flint 1.1 es menos seguro en texto enciclopedico que Flint 1.0 (84,7 frente a 19,1). No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~23,3 GB para Q4, ~32,8 GB para Q6 y ~41,1 GB para Q8 (mas overhead de contexto y KV cache).
- GPU recomendadas: AMD con soporte ROCm/HIP o Vulkan; la model card menciona `gfx1151` (Strix Halo) y `gfx1100` (RX 7900) como objetivos de compilacion.
- Cabe en consumer GPU: si, en GPUs AMD con 24 GB o mas para Q4, y en placas Strix Halo con memoria unificada de 32-64 GB.
- Opciones de despliegue: exclusivamente el fork `HarshaVardhan3002/ROCmFPX` de llama.cpp (rama `qwen4`) con `llama-server`; llama.cpp stock, LM Studio y Ollama no cargan estos archivos.
- Latencia y throughput: no disponibles; los archivos solo se han verificado en CPU y no se han probado en GPU AMD.
- Configuracion de ejecucion sugerida: `-ngl 999 -fa on --jinja --temp 1.0 --top-p 0.95 --top-k 20`.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flint 1.1 ROCmFPX (este) | ~39,8B | ~2,5B | no disponible | Apache-2.0 | GGUF ROCmFPX |
| Flint 1.1 (base, RecursiveSI) | ~39,8B | ~2,5B | no disponible | Apache-2.0 | Hugging Face |
| Flint 1.0 (ROCmFPX) | no disponible | no disponible | no disponible | no disponible | GGUF ROCmFPX |
| Cuantizaciones stock de Flint 1.1 | ~39,8B | ~2,5B | no disponible | Apache-2.0 | GGUF llama.cpp (no subidas) |

No se dispone de datos suficientes para comparar con otros modelos MoE de tamano similar (por ejemplo, de la familia Qwen o DeepSeek) en parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Los archivos solo se han comprobado en CPU; no hay pruebas en GPU AMD, por lo que el rendimiento real en ROCm/Vulkan es desconocido.
- Requieren un fork especifico de llama.cpp (rama `qwen4`); no funcionan con llama.cpp stock, LM Studio ni Ollama.
- La perplejidad en texto enciclopedico es alta (84,7 en BF16), lo que sugiere menor solidez en dominios generales frente a tareas de codigo y agentes.
- La cuantizacion Q4 reduce el acuerdo con BF16 al 79,5% en el token top, con riesgo de degradacion en tareas sensibles.
- No es una release oficial de Recursive; el credito del modelo corresponde a sus autores.
- Riesgo de alucinacion no cuantificado en la informacion disponible; se recomienda validar salidas en produccion.
- Sesgos conocidos e idiomas soportados: no disponibles.
- Licencia Apache-2.0 permite uso comercial, pero la disponibilidad y el soporte del fork ROCmFPX no estan garantizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/flint-v1.1-ROCmFPX
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Fork ROCmFPX de llama.cpp: https://github.com/HarshaVardhan3002/ROCmFPX
- Repositorio de la primera version: https://huggingface.co/Harsha001/flint-ROCmFPX
- DeepSeek-V4.1-Flash-1214 para Strix Halo (mencionado en la model card): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
