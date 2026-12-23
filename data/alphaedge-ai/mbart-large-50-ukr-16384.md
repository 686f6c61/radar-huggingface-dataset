# alphaedge-ai/mbart-large-50-ukr-16384

## Resumen

`alphaedge-ai/mbart-large-50-ukr-16384` es una version podada (trimming) del modelo multilingue `facebook/mbart-large-50` de Meta AI, especializada en ucraniano y publicada por el usuario alphaedge-ai. La poda consiste en reducir el vocabulario del tokenizador original de 250.054 tokens a 16.384 tokens, conservando los 52 codigos de idioma de mBART-50 y el token `<mask>`, lo que reduce el numero de parametros un 39,19% (de 611.129.542 a 371.617.792) y el tamano del repositorio a 1,5 GB.

El modelo mantiene la arquitectura seq2seq transformer encoder-decoder de mBART-50 y esta pensado para tareas de generacion texto-a-texto en ucraniano, principalmente traduccion y reescritura, con una huella de memoria notablemente menor que el modelo original. Es relevante para despliegues en entornos con recursos limitados donde se necesite un modelo multilingue de traduccion con licencia permisiva (MIT) y sin dependencia de infraestructura de gran escala. No obstante, al haberse eliminado del vocabulario los tokens poco frecuentes en ucraniano, su rendimiento en otros idiomas puede degradarse de forma significativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq), derivada de mBART-50 |
| Parametros totales | 371.617.792 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (mBART-50 original soporta hasta 1024 tokens posicionales; el valor exacto para esta version no se indica en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se listan cuantizaciones precalculadas) |
| Idiomas soportados | ucraniano (`uk`) como idioma objetivo; se conservan los 52 codigos de idioma de mBART-50 en el tokenizador, pero el rendimiento en otros idiomas puede verse afectado |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `facebook/mbart-large-50`, un transformer encoder-decoder preentrenado de forma multilingue con 611 millones de parametros y un vocabulario de 250.054 tokens. Sobre esa base, alphaedge-ai aplica la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming": se minan 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens mas relevantes en ucraniano y se reconstruye el vocabulario con solo 16.384 tokens, eliminando el 93,45% de las entradas originales.

El proceso de poda reduce las matrices de embedding y de proyeccion de salida, que son las que concentran la mayor parte de los parametros en modelos con vocabularios grandes. No se indica en la informacion disponible si hubo un reentrenamiento posterior o ajuste fino tras la poda, ni datos sobre el numero de tokens de entrenamiento o el uso de RLHF/DPO. La innovacion tecnica principal es, por tanto, la reduccion de vocabulario manteniendo la estructura y los codigos de idioma de mBART-50, lo que permite conservar el formato de tokenizador `[lang_code] X [eos]` y la compatibilidad con el pipeline de transformers.

## Capacidades

- Generacion de texto secuencia a secuencia en ucraniano, orientada a traduccion y reescritura.
- Traduccion multilingue potencial gracias a la conservacion de los 52 codigos de idioma de mBART-50, aunque con rendimiento degradado fuera del ucraniano.
- Soporte del formato de tokenizador original de mBART-50 (`[lang_code] X [eos]`) y del token `<mask>`.
- Compatibilidad con la libreria `transformers` y con endpoints compatibles (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No se documentan capacidades de codigo ni de matematicas mas alla de las heredadas del modelo base.

## Casos de uso

- Traduccion de contenido ucraniano a otros idiomas y viceversa en entornos con recursos limitados: el modelo conserva los codigos de idioma de mBART-50 y reduce el tamano a 371 millones de parametros, lo que permite desplegarlo en una unica GPU consumer con cuantizacion.
- Localizacion de documentacion tecnica y sitios web al ucraniano: la licencia MIT y el formato safetensors facilitan su integracion en pipelines de traduccion automatizada sin restricciones comerciales.
- Procesamiento por lotes de resenas y textos de usuario en ucraniano para resumen o reformulacion: el modelo seq2seq permite generar salidas controladas con el tokenizador original.
- Sistemas de atencion al cliente en ucraniano con generacion de respuestas: puede usarse como componente de reescritura o reformulacion de respuestas antes de enviarlas, aunque no se documenta soporte conversacional multi-turno nativo.
- Investigacion academica sobre poda de vocabulario y eficiencia en modelos multilingues: el modelo sirve como referencia reproducible del metodo de trimming aplicado a mBART-50.
- Prototipado rapido de traduccion en portatiles o estaciones de trabajo sin GPU de gran memoria: el tamano reducido (1,5 GB en safetensors) permite cargar el modelo en CPU o en GPU con poca VRAM.
- Generacion de titulares o parafrasis en ucraniano para medios digitales: el modelo puede integrarse en un pipeline de transformers para producir variantes de texto con un coste computacional bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,5 GB de pesos mas overhead de activaciones; en fp16/bf16 alrededor de 0,75 GB de pesos.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 0,4 GB de pesos mas overhead; con 4 bits, alrededor de 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien cabe en GPUs de datacenter como A100 o H100, aunque estan sobredimensionadas para este modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM en fp16, y en CPU con memoria RAM suficiente.
- Opciones de despliegue: `transformers` (libreria principal), servidores compatibles con endpoints de Hugging Face; no se documenta soporte explicito para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-ukr-16384 | 371.617.792 | no disponible | ucraniano (52 codigos en tokenizador) | MIT | Hugging Face |
| facebook/mbart-large-50 | 611.129.542 | no disponible | 50 idiomas | MIT | Hugging Face |
| facebook/mbart-large-50-many-to-many-mmt | no disponible en la informacion | no disponible | 50 idiomas | MIT | Hugging Face |
| Helsinki-NLP/opus-mt-uk-ru (familia OPUS-MT) | no disponible en la informacion | no disponible | pares de idiomas | no disponible en la informacion | Hugging Face |

El modelo podado ofrece una reduccion del 39,19% en parametros frente a `facebook/mbart-large-50` a cambio de una perdida potencial de rendimiento fuera del ucraniano. Frente a modelos especializados por par de idiomas como la familia OPUS-MT, mantiene la flexibilidad de los 52 codigos de idioma de mBART-50, aunque con un vocabulario mucho mas reducido.

## Limitaciones y advertencias

- La poda del vocabulario elimina tokens poco frecuentes en ucraniano, por lo que el rendimiento en otros idiomas puede degradarse de forma notable; la propia model card advierte de este riesgo.
- Riesgo de alucinacion inherente a los modelos generativos seq2seq, no cuantificado en la informacion disponible.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- La longitud de contexto no se especifica en la informacion proporcionada; debe verificarse antes de usar el modelo en tareas que requieran ventanas largas.
- La licencia MIT permite uso comercial sin restricciones, pero se recomienda revisar la licencia del modelo base `facebook/mbart-large-50` (tambien MIT) por si hubiera condiciones adicionales.
- El modelo no documenta soporte de tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado para flujos agenticos complejos.
- El numero de descargas (26) y likes (0) es bajo, lo que sugiere poca validacion comunitaria; conviene evaluar su calidad en el caso de uso concreto antes de llevarlo a produccion.
- No se han publicado benchmarks que respalden la afirmacion de que el modelo podado "deberia rendir de forma similar" al original en ucraniano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-ukr-16384
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de introduccion a trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mBART: https://arxiv.org/abs/2008.00401
