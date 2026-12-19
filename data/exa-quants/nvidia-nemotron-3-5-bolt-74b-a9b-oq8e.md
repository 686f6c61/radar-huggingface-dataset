# exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ8e

## Resumen

NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ8e es una cuantizacion de 8 bits del modelo NVIDIA Nemotron 3.5 Bolt 74B-A9B, publicada por el usuario exa-quants mediante la herramienta oMLX v0.8.6rc2. El modelo original es un vision-language model de NVIDIA orientado a razonamiento, chat, programacion y tareas de agente, con una arquitectura hibrida Mamba-2/Transformer de tipo MoE, 74.890 millones de parametros totales y 9.000 millones activos por token.

La cuantizacion preserva integra la torre de vision (C-RADIO v4-H) y su proyector en BF16, y aplica cuantizacion 8-bit afina con grupo de 64 y calibracion por imatrix sobre el conjunto `oqe_code_multilingual` (128 muestras de 512 tokens). El resultado ocupa 80,4 GB en disco (74,89 GiB) y esta pensado para su uso con el runtime oMLX en Apple Silicon, ya que la libreria declarada es `mlx`.

Su relevancia radica en ofrecer una version cuantizada de un modelo de 74B con contexto de 256K y capacidad multimodal (texto, imagen y video) que reduce el peso en disco respecto al BF16 original manteniendo la torre de vision en precision completa, lo que facilita su despliegue en entornos con memoria unificada limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2/Transformer MoE (40 capas Mamba-2, 8 capas de atencion, 40 capas MoE) |
| Parametros totales | 74,89B (74.890 millones) |
| Parametros activos | 9B activos por token (9 de 240 a 496 expertos enrutados por capa; 13.824 expertos en total) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | oQ8e (8-bit affine, grupo 64, imatrix-calibrated); torre de vision, proyectores, routers y normas en BF16 |
| Idiomas soportados | No disponible (la model card no detalla la lista de idiomas) |
| Licencia | OpenMDW-1.1 (heredada del modelo original) |
| Formato de pesos | safetensors (libreria mlx) |
| Tamano en disco | 80,4 GB (74,89 GiB) |
| Bits por peso (media) | 8,59 |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16 (revision `e09a4ced`) |
| Cuantizador | oMLX v0.8.6rc2, oQ8e |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo original emplea una arquitectura hibrida que combina capas Mamba-2 (40 capas) con capas de atencion Transformer (8 capas) y capas MoE (40 capas). Cada capa MoE contiene entre 240 y 496 expertos enrutados, con 13.824 expertos en total y 9 activos por token. El desglose de parametros de esta cuantizacion es: 66,14B en expertos enrutados, 4,39B en mezcladores Mamba-2, 2,38B en experto compartido, proyecciones latentes MoE y atencion, 1,07B en embeddings y cabeza de salida, 0,06B en routers y normas, y 0,84B en la torre de vision C-RADIO v4-H y su proyector.

La cuantizacion se realizo a partir del release BF16 de NVIDIA (no de su build de 2 bits de 24 GB). Los expertos enrutados, los mezcladores Mamba-2, el experto compartido, las proyecciones latentes, la atencion y los embeddings se cuantizaron a 8-bit affine con grupo de 64 y ponderacion imatrix; las convoluciones, los parametros A y D, las normas, los routers y toda la torre de vision se mantuvieron en BF16. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; remite a la card de NVIDIA para esos datos.

## Capacidades

- Generacion de texto y razonamiento: el modelo razona por defecto (modo thinking activado), desactivable mediante `chat_template_kwargs` con `enable_thinking: false`.
- Procesamiento multimodal: acepta texto, imagen y video como entrada (pipeline image-text-to-text).
- Programacion y tareas de codigo: orientado a chat, coding y trabajo de agente segun la model card.
- Soporte de agentes y razonamiento multi-paso: disenado para flujos de trabajo de agente.
- Contexto largo de 256K tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Decodificacion especulativa: el modelo no tiene cabeza MTP propia, pero existe un drafter LiLiCorr de NVIDIA en formato MLX (NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-LiLiCorr-MLX) que requiere un motor con soporte de LiLiCorr.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 256K tokens de ventana, manteniendo el hilo de la conversacion y consultando historial extenso sin truncar.
- Generacion de codigo en produccion: al estar orientado a coding y agentes, puede integrarse en pipelines de CI/CD para revision de codigo, generacion de pruebas o explicacion de cambios, aprovechando el modo thinking para tareas de razonamiento complejo.
- Analisis de documentos con imagenes: al aceptar imagen y texto, puede extraer informacion de capturas, diagramas o documentos escaneados y combinarla con texto para responder preguntas.
- Procesamiento de video para resumenes: la entrada de video permite generar descripciones, resumenes o extraer eventos de clips, util en monitorizacion de contenido o accesibilidad.
- Agentes autonomos multi-paso: su soporte de razonamiento multi-paso y su contexto de 256K lo hacen adecuado para tareas que requieren planificacion y ejecucion encadenada de acciones sobre herramientas.
- Asistente de investigacion tecnica: combinando razonamiento, codigo y vision, puede analizar articulos con figuras, reproducir experimentos en codigo y resumir resultados en un unico flujo.
- Despliegue local en Apple Silicon: al estar en formato MLX, es una opcion para ejecutar un modelo de 74B cuantizado en equipos con memoria unificada amplia (por ejemplo, Mac Studio con 96 GB o superior), sin depender de GPUs NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la card de NVIDIA del modelo base para consultar benchmarks, datos de entrenamiento y uso previsto.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repo ocupa 80,4 GB (74,89 GiB) en disco; la memoria necesaria para cargar los pesos en inferencia sera de al menos ese orden, mas overhead de runtime y cache KV para el contexto.
- GPU recomendadas: no disponible en la informacion proporcionada; al ser un formato MLX, el runtime objetivo es Apple Silicon con memoria unificada.
- Cabe en consumer GPU: no disponible; el tamano de 80,4 GB excede la VRAM de GPUs consumer habituales (RTX 4090 con 24 GB), por lo que no cabe en una sola de ellas.
- Opciones de despliegue: oMLX (runtime declarado, libreria `mlx`); la model card no menciona vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponibles.
- Decodificacion especulativa: existe un drafter LiLiCorr en MLX que requiere un motor con soporte de LiLiCorr para acelerar la generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ8e (este) | 74,89B totales, 9B activos | 256K | OpenMDW-1.1 | safetensors MLX, 8-bit | Cuantizacion 8-bit, torre de vision en BF16, 80,4 GB |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16 (base) | 74,89B totales, 9B activos | 256K | OpenMDW-1.1 | safetensors BF16 | Version original sin cuantizar; mayor peso en disco |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ6e | No disponible | 256K (heredado) | OpenMDW-1.1 | safetensors MLX, 6-bit | Cuantizacion de menor precision del mismo modelo |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ4e | No disponible | 256K (heredado) | OpenMDW-1.1 | safetensors MLX, 4-bit | Cuantizacion de menor precision del mismo modelo |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ2e | No disponible | 256K (heredado) | OpenMDW-1.1 | safetensors MLX, 2-bit | Cuantizacion de menor precision del mismo modelo |

No se dispone de datos de benchmarks ni de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; se remite a la card de NVIDIA del modelo base.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo de razonamiento, requiere verificacion en produccion.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no esta disponible; el contexto maximo es de 256K tokens.
- Restricciones de licencia: licencia OpenMDW-1.1 heredada del modelo original; el texto de la licencia esta incluido en el repo. Es necesario revisar los terminos de OpenMDW-1.1 antes de uso comercial.
- Requisitos de memoria: 80,4 GB en disco y memoria de inferencia del mismo orden, lo que limita el despliegue a equipos con memoria unificada o VRAM amplia.
- Compatibilidad de runtime: el formato es MLX, por lo que no es directamente utilizable en runtimes basados en CUDA sin conversion.
- Decodificacion especulativa: el modelo no tiene cabeza MTP; la aceleracion depende de un drafter LiLiCorr externo y de un motor con soporte especifico.
- Cuantizacion: al ser una cuantizacion de terceros (exa-quants), la calidad puede diferir de la version BF16 original; se recomienda validar en el caso de uso concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ8e
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Cuantizacion oQ6e: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ6e
- Cuantizacion oQ4e: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ4e
- Cuantizacion oQ2e: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ2e
- Drafter LiLiCorr en MLX: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-LiLiCorr-MLX
- Repositorio oMLX: https://github.com/jundot/omlx
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
