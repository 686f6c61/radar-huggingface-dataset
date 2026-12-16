# exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ8e

## Resumen

NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ8e es una cuantizacion de 8 bits en formato oQ, distribuida en safetensors y orientada a la libreria MLX, del modelo NVIDIA Nemotron 3.5 Bolt 74B-A9B en BF16. El modelo original es un vision-language model con modo de razonamiento, disenado por NVIDIA para chat, generacion de codigo y flujos de trabajo con agentes. Su arquitectura es un hibrido Mamba-2/Transformer con mezcla de expertos (MoE) de 74.890 millones de parametros totales y 9.000 millones activos, con una ventana de contexto de 256.000 tokens.

La relevancia de esta variante concreta esta en la cuantizacion: reduce el peso en disco a 80,4 GB (74,89 GiB) manteniendo la torre de vision C-RADIO v4-H y su proyector en BF16, de modo que el modelo sigue siendo multimodal (texto, imagen y video de entrada) mientras se ejecuta en entornos con memoria unificada de Apple Silicon mediante MLX. La cuantizacion se calibro con imatrix sobre el conjunto `oqe_code_multilingual` (128 muestras de 512 tokens) con el cuantizador oMLX v0.8.6rc2.

El repo pertenece al usuario exa-quants, no a NVIDIA, y se construyo a partir de la publicacion BF16 oficial, no de la version de 2 bits de 24 GB. La licencia heredada es OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrido Mamba-2/Transformer con MoE (40 capas Mamba-2, 8 capas de atencion, 512 expertos enrutados por capa MoE) |
| Parametros totales | 74,89B (74.890 millones) |
| Parametros activos | 9B |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | 8-bit affine, grupo 64, con imatrix; routers, normas, torre de vision y proyector en BF16 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (heredada del modelo original) |
| Formato de pesos | safetensors (MLX) |

Desglose de la cuantizacion por componente:

| Componente | Parametros | Formato | Almacenamiento | Bits/peso |
|---|---|---|---|---|
| Expertos enrutados (512 por capa MoE, 40 capas) | 66,14B | 8-bit affine, grupo 64, ponderado por imatrix | 65,45 GiB | 8,50 |
| Mezcladores Mamba-2 (40 capas) | 4,39B | 8-bit affine, grupo 64; conv, A, D y normas en BF16 | 4,34 GiB | 8,50 |
| Experto compartido, proyecciones latentes MoE y atencion (8 capas) | 2,38B | 8-bit affine, grupo 64 | 2,35 GiB | 8,50 |
| Embeddings y cabeza de salida | 1,07B | 8-bit affine, grupo 64 | 1,06 GiB | 8,50 |
| Routers y normas | 0,06B | BF16 | 0,11 GiB | 16,00 |
| Torre de vision y proyector | 0,84B | BF16 | 1,57 GiB | 16,00 |
| Total | 74,89B | | 74,89 GiB | 8,59 |

## Arquitectura y entrenamiento

El modelo combina capas de mezclador de estado Mamba-2 con capas de atencion clasica y una mezcla de expertos de 512 expertos enrutados por capa sobre 40 capas MoE, con un experto compartido adicional. El total es de 74,89B de parametros, de los cuales 9B estan activos por token, lo que da una relacion de esparsidad cercana a 8:1. La torre de vision es C-RADIO v4-H con su proyector, lo que habilita la entrada de imagenes y video junto con texto. El modo de razonamiento viene activado por defecto y puede desactivarse por peticion mediante `chat_template_kwargs` con `enable_thinking: false`.

Sobre el entrenamiento del modelo original, esta ficha no dispone de informacion detallada: la model card de la cuantizacion remite a la de NVIDIA para datos de entrenamiento, benchmarks y uso previsto. Si se indica que la cuantizacion se calibro con imatrix sobre `oqe_code_multilingual` (128 muestras x 512 tokens) con oMLX v0.8.6rc2. El modelo no dispone de cabeza MTP; para decodificacion especulativa NVIDIA publica un drafter LiLiCorr, disponible en formato MLX en un repositorio separado, que requiere un motor con soporte de LiLiCorr.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de 256K tokens.
- Razonamiento explicito en modo thinking activado por defecto, desactivable por peticion.
- Generacion y asistencia de codigo, con calibracion de cuantizacion especifica para codigo multilingue.
- Entrada multimodal: texto, imagen y video (pipeline `image-text-to-text`).
- Orientado a tareas de agente y razonamiento multi-paso.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el repo no declara lista de idiomas.
- Decodificacion especulativa mediante drafter LiLiCorr externo (no integrado en el repo).

## Casos de uso

- Asistente de codigo en local sobre Apple Silicon: el modelo puede atender peticiones de generacion y revision de codigo con 256K tokens de contexto, usando MLX sobre memoria unificada y aprovechando que la cuantizacion se calibro con datos de codigo multilingue.
- Analisis de documentos con imagenes y video: al conservar la torre de vision C-RADIO v4-H en BF16, el modelo puede describir capturas, diagramas o fotogramas de video y responder preguntas sobre ellos en una misma conversacion.
- Flujos de agente con contexto largo: los 256K tokens permiten mantener el historial completo de una sesion de agente con multiples herramientas y pasos intermedios sin truncar el contexto.
- Razonamiento asistido en tareas tecnicas: con el modo thinking activo, el modelo expone su cadena de razonamiento antes de responder, util para depuracion de codigo, analisis de errores o planificacion de tareas.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto extenso y entrada de imagenes (por ejemplo, capturas de pantalla del usuario) para diagnostico de incidencias.
- Prototipado de aplicaciones de vision-lenguaje en estaciones de trabajo Mac: permite probar pipelines image-text-to-text sin GPU dedicada, cargando el repo en oMLX.
- Generacion de codigo en pipelines internos: integrable en herramientas de desarrollo en local para autocompletado y explicacion de codigo, dado el soporte de MLX y la licencia OpenMDW-1.1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 80,4 GB (74,89 GiB) en disco para los pesos en safetensors.
- Memoria: el repo no declara requisitos de VRAM ni de memoria unificada; con 74,89 GiB de pesos en 8 bits, la inferencia requiere del orden de esa cifra mas la cache KV de 256K tokens, que no se cuantifica en esta informacion.
- Entorno de ejecucion: libreria MLX, pensada para Apple Silicon con memoria unificada; el repo indica cargarlo desde la aplicacion oMLX.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el formato MLX no esta pensado para CUDA, y no se proporcionan datos de despliegue en GPU NVIDIA.
- Consumer GPU: no disponible; no hay datos sobre ejecucion en GPUs de consumo.
- Opciones de despliegue: oMLX (app y libreria MLX); vLLM, llama.cpp, Ollama y TGI no estan mencionados en la informacion disponible.
- Latencia y throughput: no disponible.
- Decodificacion especulativa: requiere un motor con soporte de LiLiCorr y el drafter MLX separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ8e (esta ficha) | 74,89B totales, 9B activos | 256K | Texto, imagen, video | OpenMDW-1.1 | Hugging Face, formato MLX |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16 | 74,89B totales, 9B activos | 256K | Texto, imagen, video | OpenMDW-1.1 | Hugging Face, BF16 |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-LiLiCorr-MLX | no disponible | no disponible | no disponible | no disponible | Hugging Face, MLX (drafter LiLiCorr) |

No se dispone de datos de benchmarks ni de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Repo de terceros: la cuantizacion la publica exa-quants, no NVIDIA; la model card remite a la de NVIDIA para benchmarks, datos de entrenamiento y uso previsto.
- Licencia OpenMDW-1.1: es una licencia "other" con nombre propio; conviene revisar sus terminos antes de uso comercial, ya que no es una licencia permisiva estandar como Apache 2.0 o MIT.
- Idiomas soportados no declarados: no se puede asumir cobertura multilingue concreta.
- Riesgo de alucinacion: no hay datos especificos publicados para esta cuantizacion; el modo thinking activado por defecto aumenta el coste de generacion.
- Cuantizacion de 8 bits: introduce perdida frente al BF16 original; no se publican evaluaciones comparativas entre esta version y el modelo base.
- Routers, normas, torre de vision y proyector se mantienen en BF16, por lo que el modelo no es homogeneamente 8 bits (8,59 bits/peso de media).
- Sin cabeza MTP: la decodificacion especulativa depende de un drafter externo y de un motor con soporte de LiLiCorr.
- Entorno MLX: la ejecucion esta orientada a Apple Silicon; no hay soporte documentado para GPUs CUDA en esta informacion.
- Contexto de 256K: la cache KV a esa longitud puede consumir una cantidad de memoria significativa que no se detalla en el repo.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion comunitaria.

## Enlaces

- Repo de la cuantizacion: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ8e
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Drafter LiLiCorr en MLX: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-LiLiCorr-MLX
- Cuantizador oMLX: https://github.com/jundot/omlx
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
