# alphaedge-ai/mbart-large-50-kor-16384

## Resumen

mbart-large-50-kor-16384 es una version recortada (trimmed) de facebook/mbart-large-50, publicada por alphaedge-ai, optimizada para el idioma coreano mediante reduccion del vocabulario. El modelo conserva la arquitectura seq2seq original de mBART-50 pero reduce el vocabulario de 250.054 a 16.384 tokens, lo que supone un 93,45% menos de entradas en el vocabulario y un 39,19% menos de parametros totales (371.617.792 frente a 611.129.542).

El recorte se realiza con la tecnica de trimming descrita en el blog de Hugging Face, usando 200.000 textos del dataset lbourdois/fineweb-2-trimming para seleccionar que tokens conservar. Se mantienen los 52 codigos de idioma de mBART-50 y el token `<mask>`, con el formato de tokenizador original `[lang_code] X [eos]`.

Es relevante porque demuestra una via practica de reducir la huella de memoria de un modelo multilingue grande cuando solo se necesita un idioma, manteniendo el rendimiento esperado en coreano a costa de degradar el resto de idiomas. La licencia MIT y el formato safetensors lo hacen directamente desplegable con transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq, mBART-50) |
| Parametros totales | 371.617.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | coreano (ko); se conservan los 52 codigos de idioma de mBART-50 pero el rendimiento fuera de coreano puede degradarse |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de facebook/mbart-large-50: un transformer encoder-decoder preentrenado de forma multilingue con denoising (mBART), segun el paper arXiv:2008.00401. No se ha realizado un reentrenamiento completo; la adaptacion consiste en reducir el vocabulario del tokenizador y, en consecuencia, las matrices de embeddings y de salida del modelo.

El proceso de trimming se apoya en 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens mas relevantes para el coreano, conservando 16.384 tokens frente a los 250.054 originales. Se preservan los 52 codigos de idioma y el token `<mask>`, manteniendo el formato `[lang_code] X [eos]`. No se dispone de informacion sobre datos de entrenamiento adicionales, RLHF, DPO ni innovaciones tecnicas mas alla del propio recorte de vocabulario.

## Capacidades

- Generacion de texto seq2seq (text2text-generation) en coreano.
- Traduccion entre coreano y otros idiomas, siempre que los tokens necesarios no hayan sido eliminados del vocabulario recortado.
- Resumen y reescritura de texto en coreano.
- Soporte de los 52 codigos de idioma de mBART-50 en el tokenizador, aunque el rendimiento fuera de coreano puede ser inferior al del modelo original.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento.
- Capacidades multilingues limitadas en la practica al coreano tras el recorte.

## Casos de uso

- Traduccion coreano-ingles en pipelines de localizacion: el modelo puede traducir textos coreanos a ingles (y viceversa) con una huella de memoria un 39,19% menor que mBART-50 completo, adecuado para entornos con VRAM limitada.
- Resumen automatico de noticias y documentos en coreano: la arquitectura seq2seq permite generar resumenes condensados de articulos o informes en coreano.
- Generacion de titulares y meta-descripciones SEO en coreano: util para sistemas de gestion de contenidos que necesitan variantes de titulo a partir de un cuerpo de texto.
- Preprocesamiento y reescritura de consultas en coreano para motores de busqueda: normalizacion de queries y generacion de variantes para indexacion.
- Clasificacion y etiquetado asistido en coreano: mediante generacion de etiquetas textuales a partir de descripciones, en flujos de moderacion o catalogacion.
- Prototipado de asistentes conversacionales en coreano en entornos de bajos recursos: el modelo cabe en GPU consumer y permite iterar rapidamente sin infraestructura de gran escala.
- Traduccion de documentacion tecnica coreana en entornos de CI/CD: integrable via transformers en scripts de procesamiento por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,5 GB solo de pesos (371,6 M parametros x 4 bytes), mas overhead de activaciones y tokenizador.
- VRAM estimada en fp16/bf16: aproximadamente 0,75 GB de pesos.
- VRAM estimada en int8: aproximadamente 0,4 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien A100/H100 para despliegues por lotes a gran escala.
- Cabe en GPU consumer: si, con amplio margen, incluso en GPUs de 4-6 GB.
- Opciones de despliegue: transformers (libreria oficial del modelo), vLLM, TGI y llama.cpp (si se convierte a GGUF); Ollama si se empaqueta como modelo GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| mbart-large-50-kor-16384 | 371,6 M | no disponible | coreano (52 codigos conservados) | MIT | Version recortada de mBART-50, 39,19% menor |
| facebook/mbart-large-50 | 611,1 M | no disponible | 50 idiomas | MIT | Modelo base original, vocabulario de 250.054 tokens |
| facebook/mbart-large-50-many-to-many-mmt | 611,1 M | no disponible | 50 idiomas | MIT | Version afinada para traduccion multilingue |
| Helsinki-NLP/opus-mt-ko-en | no disponible | no disponible | coreano-ingles | no disponible | Modelo de traduccion especifico coreano-ingles, mucho menor |

El modelo recortado ofrece una reduccion del 39,19% en parametros frente a mBART-50 a cambio de perder cobertura lexica fuera del coreano. Frente a modelos de traduccion especificos como opus-mt-ko-en, mantiene la flexibilidad seq2seq de mBART pero con mayor tamano.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en coreano; el rendimiento en otros idiomas puede degradarse notablemente respecto a mBART-50 original.
- Riesgo de alucinacion inherente a los modelos generativos seq2seq, especialmente en tareas de resumen o generacion libre.
- No se han publicado benchmarks que validen el rendimiento real tras el recorte; la afirmacion de que "deberia rendir de forma similar" es del autor y no esta verificada con metricas.
- La longitud de contexto no esta documentada en la model card; conviene consultar la configuracion del modelo base (mBART-50) antes de usarlo en produccion.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero conviene revisar los terminos del modelo base facebook/mbart-large-50.
- El modelo tiene muy pocas descargas (25) y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion por la comunidad.
- No se documenta soporte de tool calling ni de agentes; no es adecuado para flujos que requieran esas capacidades.
- El ejemplo de uso de la model card emplea `AutoModel` en lugar de `AutoModelForSeq2SeqLM`, lo que puede no ser la forma correcta de cargar el modelo para generacion; conviene verificar la clase adecuada.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-kor-16384
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de introduccion a trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART: https://arxiv.org/abs/2008.00401
