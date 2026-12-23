# alphaedge-ai/mbart-large-50-mkd-16384

## Resumen

`alphaedge-ai/mbart-large-50-mkd-16384` es una version "trimmed" (podada en vocabulario) del modelo multilingue de traduccion `facebook/mbart-large-50`, publicada por el usuario alphaedge-ai y optimizada para macedonio (`mk`). La poda reduce el vocabulario original de 250.054 tokens a 16.384, lo que se traduce en una reduccion del 39,19 % en el numero de parametros (de 611.129.542 a 371.617.792) y en una huella de memoria notablemente menor, con un repo de 3,2 GB en formato safetensors.

El modelo conserva los 52 codigos de idioma de mBART-50 y el token `<mask>`, manteniendo el formato de tokenizer original `[lang_code] X [eos]`, por lo que sigue siendo utilizable como modelo seq2seq multilingue en tareas de traduccion y generacion texto-a-texto, aunque su rendimiento fuera del macedonio puede degradarse al haberse eliminado tokens poco frecuentes en ese idioma. Se distribuye con licencia MIT y es compatible con `transformers` y con endpoints del Hub.

Su relevancia practica radica en que permite desplegar un modelo de traduccion mBART en entornos con VRAM limitada (GPUs de consumo) manteniendo la interfaz y el esquema de idiomas del modelo original, a costa de una perdida de cobertura lexica en idiomas distintos del macedonio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq), base mBART-50 |
| Parametros totales | 371.617.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | macedonio (`mk`) como idioma objetivo; se conservan los 52 codigos de idioma de mBART-50 |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `facebook/mbart-large-50`, un transformer encoder-decoder preentrenado de forma multilingue (paper arXiv:2008.00401, "Multilingual Translation with Extensible Multilingual Pretraining and Finetuning"). Sobre esa base, alphaedge-ai aplica la tecnica de *trimming* descrita en el blog de Hugging Face "Introduction to Trimming": se reduce el vocabulario de 250.054 a 16.384 tokens (una reduccion del 93,45 %), lo que elimina las filas correspondientes de las matrices de embedding y de la capa de salida y reduce el total de parametros en un 39,19 %.

El proceso de seleccion de tokens se realizo mediante *mining* sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, orientado al idioma macedonio. No se documenta en la informacion disponible un reentrenamiento posterior, ajuste fino, RLHF ni DPO: se trata de una poda estructural del modelo original, por lo que la calidad esperada es similar a la del original en macedonio y potencialmente inferior en otros idiomas.

## Capacidades

- Generacion de texto texto-a-texto (seq2seq) mediante `transformers` (`AutoModel` / `AutoTokenizer`).
- Traduccion automatica multilingue, con foco en macedonio como idioma objetivo.
- Conserva los 52 codigos de idioma de mBART-50 y el token `<mask>`, manteniendo el formato `[lang_code] X [eos]`.
- Soporte de *masked language modeling* estilo mBART (token `<mask>` disponible).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta soporte de vision, audio ni modo "thinking".
- Capacidades multilingues limitadas en la practica: los tokens poco frecuentes en macedonio fueron eliminados, por lo que el rendimiento en otros idiomas puede degradarse.

## Casos de uso

- Traduccion macedonio-ingles y ingles-macedonio en pipelines de localizacion: el modelo conserva los codigos de idioma de mBART-50 y puede invocarse con el prefijo `mk_MK` para traducir lotes de cadenas de interfaz o documentacion.
- Traduccion de contenido web y noticias al macedonio en servicios de bajo coste: al reducirse a 371 M de parametros, puede desplegarse en una GPU de consumo con latencia aceptable para volumenes medios.
- Normalizacion y reescritura de texto en macedonio: tareas seq2seq como correccion, resumen o parafraseo usando el token `<mask>` y el formato `[lang_code] X [eos]`.
- Prototipado academico de sistemas de traduccion multilingue: sirve como punto de partida ligero para comparar el efecto del trimming frente al mBART-50 original en experimentos controlados.
- Servicio de traduccion en el borde (edge) o en contenedores con VRAM limitada: el repo de 3,2 GB permite cargar el modelo en GPUs de 8-12 GB con cuantizacion o en CPU con cuantizacion dinamica.
- Generacion de subtitulos o transcripciones traducidas al macedonio en herramientas internas, siempre que el texto de entrada este en un idioma con cobertura lexica suficiente tras la poda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas estructurales (tamano de vocabulario y numero de parametros) y no incluye BLEU, MMLU, HumanEval ni metricas equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,5 GB solo de pesos (371 M x 4 bytes), mas activaciones y cache; en fp16/bf16 alrededor de 0,75 GB de pesos.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100, H100 o L4 no son necesarias pero funcionan sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4-8 GB de VRAM; tambien es viable en CPU con cuantizacion.
- Opciones de despliegue: `transformers` (libreria nativa del modelo), servidores de inferencia basados en `transformers` como TGI o vLLM (soporte seq2seq variable segun version), y exportacion a ONNX para CPU. No se documenta compatibilidad con llama.cpp/Ollama (no es un modelo GGUF).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-mkd-16384 | 371.617.792 | 16.384 | no disponible | MIT | Hugging Face (28 descargas) |
| facebook/mbart-large-50 | 611.129.542 | 250.054 | no disponible | MIT | Hugging Face (oficial) |
| facebook/mbart-large-50-many-to-many-mmt | no disponible en la informacion | no disponible | no disponible | MIT | Hugging Face (oficial) |

Frente al mBART-50 original, el modelo podado reduce parametros un 39,19 % y vocabulario un 93,45 %, a cambio de perder cobertura lexica fuera del macedonio. No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- La poda de vocabulario elimina tokens poco frecuentes en macedonio; el rendimiento en otros idiomas puede ser claramente inferior al del mBART-50 original.
- Riesgo de alucinacion y de traducciones incorrectas en textos con vocabulario fuera de la distribucion de los 200.000 textos usados para el *mining*.
- No hay benchmarks publicados que validen la calidad de traduccion tras el trimming.
- El pipeline no esta declarado en el Hub (`pipeline: no disponible`), por lo que la integracion automatica en algunos flujos puede requerir configuracion manual.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo base y el dataset de *mining* deben verificarse por separado si se redistribuye.
- La longitud de contexto no esta documentada en la model card; conviene asumir los limites tipicos de mBART-50 (512 tokens) salvo verificacion.
- Modelo con muy poca adopcion (28 descargas, 0 likes) y creado recientemente; no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-mkd-16384
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART: https://arxiv.org/abs/2008.00401
