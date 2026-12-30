# adpretko/celerity-271m-8k-103b-ld0p8-ild

## Resumen

Celerity 271M 8K es un modelo de lenguaje experimental publicado por el usuario adpretko en Hugging Face, con 271 millones de parametros y una ventana de contexto nominal de 8K tokens (segun se deduce del identificador del repositorio y del nombre del experimento de entrenamiento). El identificador del modelo indica que fue entrenado sobre un dataset de 103.000 millones de tokens, con una configuracion de dropout maxima de 0,8 (interpretacion del codigo "ld0p8") y una variante "ild" cuyo significado exacto no se detalla en la informacion disponible.

El modelo se distribuye en formato bfloat16 y requiere cargarse con `trust_remote_code=True`, lo que implica que su arquitectura depende de codigo personalizado del autor (el tag `custom_code` confirma esta dependencia de codigo no estandar). No ofrece informacion sobre pipeline, licencia, idiomas ni benchmarks, lo que lo convierte en un artefacto de investigacion en estado experimental, mas que en un modelo listo para produccion.

Es relevante ahora unicamente como referencia para investigacion abierta: un checkpoint de un modelo mediano (271M) con contexto largo (8K) entrenado sobre una cantidad elevada de tokens, aparentemente parte de una serie de experimentos del autor ("cp_271_msl8k_103b"). La ausencia de model card detallada y de licencia explicita hace necesario contactar con el autor antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo Celerity, dependiente de codigo personalizado (`custom_code`); detalles internos no disponibles |
| Parametros totales | 271M (segun el identificador del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8K tokens (segun el identificador `8k`) |
| Tipos de cuantizacion | no disponible; los pesos se publican en bfloat16 |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | bfloat16 (checkpoint convertido desde `checkpoint_13773.mdl`), uso de `trust_remote_code=True` |

## Arquitectura y entrenamiento

La informacion disponible identifica el modelo como parte del experimento `cp_271_msl8k_103b/ld_0.8_ild_cbcore2.6.0`. El prefijo `cp_271` sugiere 271 millones de parametros, `msl8k` indica una longitud maxima de secuencia de 8K y `103b` sugiere un presupuesto de entrenamiento de 103.000 millones de tokens. El sufijo `ld_0.8_ild` se describe en la model card como "LD 0.8_ild", donde "ILD values denote maximum dropout probabilities"; no se especifica mas alla sobre el mecanismo ILD ni sobre las hiperparametros de dropout reales.

No se detalla si la arquitectura es un transformer estandar o una variante hibrida, ni la composicion del dataset de entrenamiento, ni si se aplico RLHF, DPO o alguna etapa de instruccion. El checkpoint final es `checkpoint_13773.mdl` y fue convertido a bfloat16 para inferencia mediante una revision de conversor con hash `0e3d5d375695293479df9d2a3717f05f71a345b4`. La model card remite a `training_provenance.json` para detalles adicionales, archivo que no se incluye en la informacion proporcionada. El tag `celerity` y `cbcore2.6.0` indican que el modelo se sirve a traves de un framework propio del autor cuya documentacion no esta disponible.

## Capacidades

- Generacion de texto a partir de un prompt; no hay informacion sobre tareas especificas (razonamiento, codigo, matematicas o vision).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte para agentes ni razonamiento multi-paso.
- Soporte multilingue: no disponible; no se enumeran idiomas.
- Capacidades especiales: no disponibles. No se menciona modo de razonamiento ni etiquetas think.
- Se recomienda usar `model.eval()` para inferencia, lo que sugiere un entrenamiento con bloques de dropout activos durante el entrenamiento.

## Casos de uso

- Prototipado de investigacion en arquitecturas propias: el modelo sirve para reproducir el pipeline de entrenamiento del autor y comparar el efecto de una longitud de secuencia de 8K frente a checkpoints de menor contexto, siempre que se disponga del codigo `cbcore2.6.0` referenciado en el experimento.
- Estudio de modelos de 271M en regimen de sobrentrenamiento: con 103.000 millones de tokens, el modelo es un punto de comparacion interesante frente a modelos de tamano similar (Por ejemplo, GPT-2 large o Qwen2.5-0.5B) para analizar la relacion entre presupuesto de tokens y calidad.
- Evaluacion de tecnicas de dropout "ILD": la configuracion `ld_0.8_ild` y la propiedad de valores de dropout maximo permiten estudiar como afecta el dropout a la estabilidad del entrenamiento en ventanas de 8K.
- Analisis de conversores de checkpoints: el repositorio incluye una revision de conversor concreta (`0e3d5d37...`) y un `training_provenance.json` referenciado, util para probar herramientas de conversion de pesos `.mdl` a bfloat16.
- Investigacion de la degradacion por contexto largo: con 8K de ventana nominal y solo 271M de parametros, es un candidato para medir perdida de rendimiento en tareas de recuperacion de informacion dentro de contexto (needle in a haystack).
- Base para fine-tuning experimental: al ser pequeno (271M), puede ajustarse en una unica GPU consumer para estudiar tecnicas de adaptacion (LoRA, full fine-tuning) en un dominio concreto, aunque la falta de licencia debe resolverse antes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 271M de parametros en bfloat16, el peso ocupa aproximadamente 0,54 GB. Con cache KV y overhead de activaciones, se estima menos de 1 GB en contexto corto y del orden de 1,5-2 GB con 8K de contexto y batch pequeno; estas cifras son estimaciones, no datos oficiales.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM puede ejecutar el modelo en bfloat16; GPU de investigacion (A100, H100) no son necesarias salvo para entrenamiento. Una RTX 3060, RTX 4090 o incluso una GPU integrada con suficiente memoria puede servir.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer con soporte bfloat16 o float16 (GTX 16xx/RTX 20xx en adelante).
- Opciones de despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI. Dado que el modelo requiere `trust_remote_code=True` y un framework propio (`cbcore2.6.0`), el despliegue previsible es mediante el codigo Python del repositorio; no hay conversion a GGUF disponible en la informacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Celerity 271M 8K | 271M | 8K | no disponible | Hugging Face (adpretko) | Requiere `trust_remote_code=True`; experimental |
| GPT-2 large | 774M | 1024 | MIT (segun publicacion original) | Hugging Face (openai-community) | Modelo base ampliamente conocido |
| Qwen2.5-0.5B | 500M | 32K | Apache 2.0 | Hugging Face (Qwen) | Mas capacidad y contexto, licencia clara |
| SmolLM2-360M | 360M | 8K | Apache 2.0 | Hugging Face (HuggingFaceTB) | Alternativa reciente con evaluacion publicada |

La comparativa se basa unicamente en parametros y contexto conocidos; el modelo no proporciona benchmarks que permitan comparar calidad de forma objetiva.

## Limitaciones y advertencias

- Modelo experimental: el identificador indica un experimento de entrenamiento (`cp_271_msl8k_103b`) sin model card detallada, sin benchmarks publicados y con 0 descargas y 0 likes en el momento de la consulta. No hay evidencia de calidad ni de estabilidad.
- Dependencia de codigo personalizado: requiere `trust_remote_code=True`, lo que implica ejecutar codigo no auditado del autor; riesgo de seguridad y de incompatibilidad futura si se modifica o elimina el repositorio.
- Licencia no disponible: no se especifica licencia, por lo que no se puede asumir uso comercial permitido. Cualquier uso en produccion requiere autorizacion explicita del autor.
- Idiomas y sesgos: no hay informacion sobre idiomas soportados, composicion del dataset ni sesgos conocidos; el riesgo de alucinacion no puede caracterizarse sin evaluacion.
- Riesgo de alucinacion: no medido. Con 271M de parametros y 8K de contexto, es previsible una tasa alta en tareas de conocimiento factual, pero no hay datos para confirmarlo.
- Contexto: la ventana es de 8K, menor que la de modelos modernos (32K-128K); en tareas de contexto largo puede degradarse sin aviso.
- Referencias incompletas: la model card menciona `training_provenance.json` y un framework `cbcore2.6.0` que no se documentan en la informacion disponible; sin ellos no se puede reproducir el entrenamiento.
- No recomendado para produccion sin validacion previa: no hay evidencia de tool calling, multilingue ni estabilidad en inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-271m-8k-103b-ld0p8-ild
- Repositorio del autor (perfil): https://huggingface.co/adpretko
- No se han encontrado papers, blogs, repositorios de GitHub ni demos en la informacion proporcionada.
