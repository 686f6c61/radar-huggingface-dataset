# exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ6e

## Resumen

NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ6e es una cuantizacion de 6 bits del modelo NVIDIA Nemotron 3.5 Bolt 74B-A9B, un modelo de razonamiento vision-lenguaje desarrollado por NVIDIA para chat, programacion y tareas de agente. La cuantizacion la publica el usuario exa-quants dentro de la coleccion exa-quants y esta pensada para ejecutarse con oMLX, el motor MLX de Apple Silicon.

El modelo base es un MoE hibrido Mamba-2/Transformer de 74.000 millones de parametros totales y 9.000 millones activos por token, con una longitud de contexto de 256.000 tokens y capacidad de entrada de texto, imagen y video. Esta version oQ6e parte de la publicacion BF16 de NVIDIA (no de su build de 2 bits de 24 GB) y conserva la torre de vision C-RADIO v4-H y su proyector en BF16.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 74B con contexto de 256K en hardware Apple con un peso en disco de 63,8 GB, manteniendo los expertos enrutados a 6 bits y el resto de proyecciones a 8 bits. Es una alternativa intermedia entre las versiones oQ8e (mayor precision) y oQ4e/oQ2e (menor huella).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba-2/Transformer hibrido MoE (nemotron_h_omni) |
| Parametros totales | 74,89B (segun tabla de cuantizacion) |
| Parametros activos | 9B (9 expertos activos por token) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | oQ6e (6 bits en expertos enrutados, 8 bits en el resto, BF16 en routers, normas y vision) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (heredada del modelo original) |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida que combina capas Mamba-2 con capas de atencion y un bloque MoE. Segun la tabla de cuantizacion del repo, hay 40 capas con mezcladores Mamba-2 (4,39B de parametros), 8 capas de atencion (incluidas en el bloque de 2,38B junto con el experto compartido y las proyecciones latentes del MoE) y 13.824 expertos enrutados repartidos en 40 capas, con 240 a 496 expertos por capa y 9 activos por token (66,14B de parametros). El total asciende a 74,89B.

La cuantizacion oQ6e se genero con oMLX v0.8.6rc2 mediante precision mixta calibrada con imatrix sobre el conjunto oqe_code_multilingual (128 muestras de 512 tokens). Solo los expertos enrutados bajan a 6 bits (grupo 64, ponderacion imatrix); las mezcladores Mamba-2, atencion, experto compartido, embeddings y cabeza de salida se mantienen a 8 bits; routers, normas y la torre de vision C-RADIO v4-H con su proyector quedan en BF16. El modelo no dispone de cabeza MTP para decodificacion especulativa, pero NVIDIA ofrece un drafter LiLiCorr en formato MLX como alternativa.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto.
- Entrada multimodal: texto, imagen y video (pipeline image-text-to-text).
- Programacion y tareas de agente con razonamiento multi-paso.
- Capacidad de desactivar el modo thinking por peticion mediante chat_template_kwargs con enable_thinking en false.
- Vision mediante torre C-RADIO v4-H y proyector en BF16.
- Contexto largo de hasta 256K tokens.
- Soporte de decodificacion especulativa con el drafter LiLiCorr de NVIDIA (requiere motor compatible).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 256K tokens de ventana, manteniendo el historial completo de la interaccion sin truncar.
- Generacion de codigo en produccion: al ser un modelo de razonamiento con soporte de agente, puede integrarse en pipelines de revision de codigo y generacion asistida, aprovechando el modo thinking para tareas complejas.
- Analisis de documentos con imagenes: la torre de vision en BF16 permite procesar capturas, diagramas y documentos escaneados junto con texto, adecuado para extraccion de informacion estructurada.
- Procesamiento de video: la entrada de video permite resumir o etiquetar contenido audiovisual en flujos de moderacion o indexacion.
- Agentes autonomos en local: ejecutable en Apple Silicon via oMLX, sirve para prototipar agentes con razonamiento multi-paso sin depender de la nube.
- Asistencia a la investigacion: el contexto de 256K y el razonamiento permiten analizar articulos largos y comparar multiples fuentes en una sola pasada.
- Despliegue en estaciones de trabajo macOS: al estar en formato MLX, es adecuado para entornos de desarrollo en Mac con memoria unificada amplia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha de NVIDIA del modelo base para benchmarks, datos de entrenamiento y uso previsto.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 63,8 GB (59,38 GiB) en disco; en memoria unificada de Apple Silicon se necesita espacio equivalente mas overhead del motor, por lo que se recomienda al menos 64 GB de memoria unificada y idealmente 96 GB o mas.
- GPU recomendadas: no disponible para CUDA; el formato MLX esta orientado a Apple Silicon (series M con memoria unificada amplia).
- Cabe en consumer GPU: no en GPUs consumer convencionales de 24 GB; si en Mac Studio o MacBook Pro con 64 GB o mas de memoria unificada.
- Opciones de despliegue: oMLX (motor indicado por el autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponible.
- Decodificacion especulativa: disponible con el drafter LiLiCorr en MLX, requiriendo un motor con soporte LiLiCorr.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ6e (este) | 74,89B totales / 9B activos | 256K | OpenMDW-1.1 | safetensors (MLX) | Hugging Face, 72 descargas |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ8e | 74,89B totales / 9B activos | 256K | OpenMDW-1.1 | safetensors (MLX) | Hugging Face (mayor precision, mayor tamano) |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ4e | 74,89B totales / 9B activos | 256K | OpenMDW-1.1 | safetensors (MLX) | Hugging Face (menor precision y tamano) |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ2e | 74,89B totales / 9B activos | 256K | OpenMDW-1.1 | safetensors (MLX) | Hugging Face (menor precision y tamano) |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16 (base) | 74,89B totales / 9B activos | 256K | OpenMDW-1.1 | safetensors (BF16) | Hugging Face (referencia oficial) |

## Limitaciones y advertencias

- El modelo es una cuantizacion de terceros (exa-quants), no una publicacion oficial de NVIDIA; la fidelidad respecto al BF16 depende del esquema oQ6e y de la calibracion imatrix.
- Los expertos enrutados a 6 bits pueden introducir degradacion en tareas sensibles a precision numerica; para mayor fidelidad se recomienda oQ8e.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente utilizable en GPUs NVIDIA sin conversion.
- El modo thinking esta activado por defecto y aumenta el consumo de tokens y la latencia si no se desactiva explicitamente.
- La licencia OpenMDW-1.1 impone condiciones que deben revisarse antes de uso comercial; no es una licencia permisiva tipo Apache o MIT.
- Los idiomas soportados no estan documentados en la informacion disponible.
- El recuento de parametros y el tamano de pesos no deben inferirse del campo de parametros sin verificar; los datos de la tabla de cuantizacion son la referencia.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; se remite a la ficha de NVIDIA.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ6e
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Version oQ8e: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ8e
- Version oQ4e: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ4e
- Version oQ2e: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ2e
- Drafter LiLiCorr en MLX: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-LiLiCorr-MLX
- Repositorio oMLX: https://github.com/jundot/omlx
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
