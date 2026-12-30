# adpretko/celerity-504m-8k-103b-ld0p1

## Resumen

Celerity 504M 8K es un modelo de lenguaje experimental de aproximadamente 504 millones de parametros desarrollado por el usuario adpretko y publicado en Hugging Face. Corresponde al experimento `cp_504_msl8k_103b/ld_0.1_cbcore2.6.0`, entrenado sobre un conjunto de datos que el autor describe como "corregido" de 103 mil millones de tokens, con una longitud maxima de secuencia de 8K tokens. La nomenclatura indica un modelo de la familia Celerity, aparentemente una arquitectura propia con implementacion personalizada (`custom_code`).

El checkpoint final (`checkpoint_18608.mdl`) fue convertido a bfloat16 para inferencia y requiere cargarse con `trust_remote_code=True`, lo que implica ejecutar codigo remoto del repositorio. El repositorio ocupa 1.0 GB. Se trata de una publicacion de investigacion sin pipeline declarado, sin licencia especificada y sin informacion sobre idiomas soportados en los metadatos.

Su relevancia actual es limitada: no cuenta con descargas ni likes, no hay benchmarks publicados ni documentacion tecnica detallada en la model card, y el propio README remite a un fichero `training_provenance.json` para los detalles de entrenamiento. Es util principalmente como referencia para investigadores interesados en la serie Celerity y en experimentos de escala de 504M con contexto de 8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de la familia Celerity, con codigo personalizado `custom_code`) |
| Parametros totales | 504 millones (segun el nombre del modelo) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (8K, segun el nombre del modelo) |
| Tipos de cuantizacion | No disponible; el checkpoint publicado esta en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Pesos PyTorch (repositorio de 1.0 GB), convertidos a bfloat16; no se indica si son safetensors o `.bin` |
| Tamano del repo | 1.0 GB |
| Framework | PyTorch con `trust_remote_code=True` |
| Checkpoint | `checkpoint_18608.mdl` (revision del conversor `0e3d5d375695293479df9d2a3717f05f71a345b4`) |

## Arquitectura y entrenamiento

La informacion disponible no especifica la arquitectura interna del modelo. El identificador `celerity` y la etiqueta `custom_code` indican que se trata de una implementacion propia que requiere cargar codigo remoto desde el repositorio (`trust_remote_code=True`). El nombre del experimento `cp_504_msl8k_103b/ld_0.1_cbcore2.6.0` sugiere 504M de parametros, una longitud maxima de secuencia de 8K y un entrenamiento sobre 103B tokens, con una configuracion de "LD 0.1" y probabilidades maximas de dropout indicadas como ILD. El sufijo `cbcore2.6.0` apunta a una version interna de la libreria de entrenamiento del autor.

El README indica que el entrenamiento utilizo "LD 0.1" y que los valores ILD denotan probabilidades maximas de dropout, pero no se detalla la composicion del dataset, el numero exacto de tokens vistos, ni si hubo fases de ajuste (SFT, RLHF o DPO). Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. El orden de los archivos y detalles adicionales se encuentran, segun el autor, en `training_provenance.json`, que no ha sido incluido en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva basica en un modelo de 504M de parametros.
- Ventana de contexto de hasta 8192 tokens, segun la nomenclatura del modelo.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo de razonamiento explicito ni etiquetas think.
- No se documenta robustez de codigo, matematicas, vision, audio ni otras modalidades.
- Capacidades multilingues: no disponibles en la documentacion.
- La model card no describe casos de uso, prompt template ni formato recomendado de entrada.

## Casos de uso

- Experimentacion academica en la serie Celerity: el modelo sirve como punto de partida para estudiar el comportamiento de un transformer de ~504M entrenado con 103B tokens y contexto de 8K, replicando la configuracion publicada por el autor.
- Investigacion sobre escalado de datos frente a parametros: con 103B tokens para 504M de parametros, es un caso de estudio de "overtraining" en modelos pequenos, util para comparar curvas de perdida frente a modelos de tamano similar.
- Generacion de texto en entornos academicos o de laboratorio donde se pueda ejecutar `trust_remote_code=True` y evaluar personalmente la calidad del checkpoint.
- Base para fine-tuning experimental: al ser un modelo pequeno y en bfloat16, puede ajustarse en GPUs de 16-24 GB para tareas concretas de generacion de texto y comparar con otros modelos de la misma escala.
- Evaluacion de pipelines de inferencia personalizados: util para probar frameworks que aceptan modelos con `custom_code` y verificar la conversion a bfloat16 realizada por el autor.
- Benchmarking de herramientas de inferencia local: por su tamano, permite comprobar el soporte de `trust_remote_code` en entornos como transformers o vLLM con modelos pequenos y contexto de 8K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16 (like publicado), aproximadamente 1.0 GB de pesos mas memoria de estado y activaciones; con contexto de 8K, la KV cache de un modelo de 504M es moderada, del orden de unos cientos de MB, por lo que la inferencia completa cabria en GPUs de 4-8 GB.
- GPU recomendadas: cualquiera compatible con bfloat16, por ejemplo RTX 3090, RTX 4090, A10, A100 o H100; no se requieren GPUs de datacenter para el modelo en si.
- Cabe en GPUs de consumo: si, en tarjetas con al menos ~3-4 GB de VRAM para contexto corto y ~6-8 GB para el contexto maximo de 8K; no se dispone de mediciones directas del autor.
- Opciones de despliegue: la unica via documentada es PyTorch/transformers con `trust_remote_code=True` y `model.eval()`. No se ha confirmado soporte de llama.cpp, Ollama, vLLM ni TGI, y no se publica una version GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos comparativos en la informacion disponible. La model card no menciona modelos de referencia ni benchmarks. Como referencia estructural, un transformer de 504M con contexto de 8K se situa en la franja de modelos pequenos con ventana media, pero no hay datos de rendimiento que permitan compararlo con alternativas concretas de forma rigurosa.

| Modelo | Parametros | Contexto | Licencia | Datos de rendimiento |
|---|---|---|---|---|
| Celerity 504M 8K | 504M | 8K | No disponible | No disponibles |
| Alternativas de ~500M | No disponibles | No disponibles | No disponibles | No disponibles |

## Limitaciones y advertencias

- La model card no indica licencia: no se puede asumir uso comercial ni redistribucion sin consultar al autor.
- No se documentan idiomas soportados; no hay garantias sobre rendimiento en castellano ni en otros idiomas.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo arbitrario del repositorio; debe revisarse antes de ejecutarlo en produccion.
- Se trata de un checkpoint experimental sin evaluaciones publicadas; no hay evidencia de calidad en tareas concretas.
- No se especifica el dataset de entrenamiento, con lo que no se puede evaluar sesgo ni contaminacion de datos de evaluacion.
- No se indica si el checkpoint es compatible con safetensors ni existe una version cuantizada, lo que limita las opciones de despliegue eficiente.
- El estado de metadatos (0 descargas, 0 likes, creado el 2026-12-30) indica que el modelo es practicamente nuevo y sin validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-103b-ld0p1
- No se han encontrado otros enlaces relevantes en la informacion proporcionada (papers, blogs, repos o demos).
