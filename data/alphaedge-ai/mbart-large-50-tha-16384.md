# alphaedge-ai/mbart-large-50-tha-16384

## Resumen

mbart-large-50-tha-16384 es una version podada (trimmed) del modelo multilingue facebook/mbart-large-50, publicada por alphaedge-ai y optimizada para tailandes (th). La poda se ha realizado mediante reduccion del vocabulario del tokenizador, pasando de 250.054 a 16.384 tokens, lo que reduce el numero de parametros del modelo de 611.129.542 a 371.617.792 (un 39,19% menos) y el tamano del repositorio a 1,5 GB.

El modelo mantiene la arquitectura transformer encoder-decoder original de mBART-50, los 52 codigos de idioma del tokenizador original y el token de mascara, con el formato `[lang_code] X [eos]`. Al conservar todos los codigos de idioma pero eliminar los tokens menos frecuentes fuera del tailandes, el modelo deberia comportarse de forma similar al original en tailandes con una huella de memoria mucho menor, aunque su rendimiento en otros idiomas puede degradarse.

Su relevancia radica en que permite desplegar una tarea de generacion texto-a-texto (traduccion, resumen, etc.) en tailandes con menos de dos tercios de los parametros del modelo base, bajo licencia MIT y compatible con la libreria transformers y endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50) |
| Parametros totales | 371.617.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo; el modelo base se distribuye en fp32) |
| Idiomas soportados | tailandes (th) como idioma objetivo; se conservan los 52 codigos de idioma del tokenizador original |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de facebook/mbart-large-50: un transformer encoder-decoder de tipo seq2seq preentrenado de forma multilingue con denoising (mBART), disenado para tareas de generacion texto-a-texto como traduccion automatica, resumen o parafraseo. El modelo base fue presentado en el paper "Multilingual Translation with Extensible Multilingual Pretraining and Finetuning" (Tang et al., 2020, arXiv:2008.00401).

La innovacion de esta version es la aplicacion de la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming" (Bourdois et al., 2026). El proceso consiste en reducir el vocabulario del tokenizador a 16.384 tokens (una reduccion del 93,45% respecto a los 250.054 originales) y recortar las matrices de embeddings y de la capa de salida en consecuencia. Para determinar que tokens conservar se utilizaron 200.000 textos del dataset lbourdois/fineweb-2-trimming. No se dispone de informacion sobre reentrenamiento posterior, fine-tuning adicional ni uso de RLHF o DPO en esta version.

## Capacidades

- Generacion de texto condicionada (text2text-generation) en tailandes.
- Traduccion automatica entre tailandes y los demas idiomas cubiertos por los codigos de idioma de mBART-50, siempre que el vocabulario podado no haya eliminado tokens criticos del idioma de origen.
- Resumen y parafraseo de texto en tailandes.
- Soporte de los 52 codigos de idioma del tokenizador original (`ar_AR` ... `sl_SI`) y del token `<mask>`, con el formato `[lang_code] X [eos]`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- No se documenta soporte de vision, audio ni otras modalidades.
- Capacidad multilingue limitada en la practica: el autor advierte que el rendimiento en idiomas distintos del tailandes puede verse afectado porque se eliminaron tokens poco frecuentes en esos idiomas.

## Casos de uso

- Traduccion tailandes-ingles en pipelines de contenido: el modelo puede recibir texto en tailandes con el codigo de idioma correspondiente y generar la traduccion, aprovechando que el vocabulario conserva los tokens mas frecuentes del tailandes y reduce el coste de inferencia frente al mBART-50 completo.
- Resumen de noticias y documentos en tailandes: con la arquitectura encoder-decoder de mBART, se puede alimentar un articulo en tailandes y obtener un resumen en el mismo idioma, con un modelo de 371 millones de parametros que cabe en GPU de gama media.
- Normalizacion y limpieza de texto en tailandes: uso como modelo generativo para reescribir o corregir texto en tailandes en tareas de preprocesado de corpus.
- Despliegue en entornos con memoria limitada: al ocupar 1,5 GB el repositorio y 371 millones de parametros, es adecuado para servir en una unica GPU consumer o incluso en CPU con cuantizacion, en escenarios donde el mBART-50 original (611 millones de parametros) no cabe.
- Generacion de respuestas en chatbots en tailandes: integrado via transformers o endpoints compatibles, puede gestionar turnos de conversacion en tailandes con un coste computacional reducido.
- Experimentacion academica con tecnicas de poda de vocabulario: sirve como referencia reproducible para estudiar el impacto del trimming en el rendimiento de modelos seq2seq multilingues, dado que el autor documenta el dataset de minado y las estadisticas de reduccion.
- Traduccion de documentacion tecnica tailandes-espanol o tailandes-ingles en herramientas internas: util si el equipo trabaja con contenido en tailandes y necesita un modelo ligero bajo licencia MIT para uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 1,5 GB de pesos mas memoria de activaciones (el repositorio ocupa 1,5 GB); en fp16/bf16, alrededor de 750 MB de pesos; en cuantizacion de 8 bits, en torno a 400 MB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para fp16; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1660, RTX 3050 en adelante) e incluso en CPU con cuantizacion.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer, segun el ejemplo de la model card), endpoints compatibles (tag endpoints_compatible), y en general herramientas que soporten modelos seq2seq de Hugging Face; no se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-tha-16384 | 371.617.792 | no disponible | th (52 codigos conservados) | MIT | Hugging Face, 25 descargas |
| facebook/mbart-large-50 | 611.129.542 | no disponible | 50 idiomas | MIT | Hugging Face |
| facebook/mbart-large-50-many-to-many-mmt | no disponible en la informacion | no disponible | 50 idiomas | MIT | Hugging Face |

La ventaja principal frente al mBART-50 original es el menor tamano (39,19% menos parametros) y la menor huella de memoria, a cambio de un vocabulario mucho mas reducido que puede penalizar el rendimiento fuera del tailandes. No se dispone de datos de benchmarks que permitan comparar el rendimiento real frente a estas alternativas.

## Limitaciones y advertencias

- El vocabulario se ha reducido un 93,45%: tokens poco frecuentes en tailandes han sido eliminados, por lo que el rendimiento en otros idiomas puede degradarse aunque se conserven los codigos de idioma.
- Riesgo de alucinacion inherente a los modelos generativos seq2seq; no se documentan evaluaciones de fidelidad.
- No hay informacion sobre la longitud de contexto soportada ni sobre el maximo de tokens de entrada/salida.
- La licencia MIT permite uso comercial, pero el modelo base y el dataset de minado tienen sus propias condiciones que conviene revisar.
- El modelo tiene solo 25 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de su calidad en produccion.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso, lo que limita su uso en aplicaciones agenticas.
- Al ser una poda del tokenizador, es posible que el tokenizador recortado no sea compatible con pipelines que asuman el vocabulario completo de mBART-50.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-tha-16384
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper de mBART: https://arxiv.org/abs/2008.00401
