# kat813/t5-small-eng-fra

## Resumen

t5-small-eng-fra es un modelo de traduccion automatica ingles-frances obtenido mediante fine-tuning de google-t5/t5-small, el encoder-decoder de Google presentado en el paper "Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer" (2019). Lo publica el usuario kat813 en Hugging Face y se distribuye con licencia Apache 2.0. Resuelve una tarea concreta: la traduccion de texto de ingles a frances, formulada como generacion text2text.

El modelo cuenta con 60.506.624 parametros (unos 60,5 millones), lo que lo situa en la gama ultraligera: cabe holgadamente en cualquier GPU de consumo e incluso puede ejecutarse en CPU con latencias aceptables para volumenes moderados. La model card no documenta el dataset de entrenamiento ni la composicion de los datos, y el repositorio no incluye informacion sobre idiomas soportados mas alla del par implicito en el nombre.

Su relevancia practica es la de un modelo de referencia para traduccion EN-FR de bajo coste: el autor declara un BLEU de 46,65 sobre el conjunto de evaluacion, una cifra alta para un modelo de este tamano, aunque sin especificar el corpus de test. Es util como baseline, para prototipado rapido y para entornos con recursos limitados, no como sistema de traduccion de produccion de alta calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5) |
| Parametros totales | 60.506.624 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (T5-small admite hasta 512 tokens de entrada en su configuracion original) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; compatible con cuantizacion a 8 y 4 bits mediante herramientas externas) |
| Idiomas soportados | no disponible; por el nombre del modelo, ingles y frances |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de T5-small: un transformer encoder-decoder denso con 6 capas en encoder y 6 en decoder, atencion multi-cabeza y normalizacion RMSNorm, con embeddings relativos posicionales. El modelo base fue preentrenado por Google sobre el corpus C4 con el objetivo span corruption. El fine-tuning se realizo con la libreria Transformers (version 5.24.1) y PyTorch 2.14.1, usando el Trainer.

Los hiperparametros declarados son: learning rate 3e-4, batch de entrenamiento y evaluacion de 64, 3 epocas, optimizador AdamW con betas (0.9, 0.999) y epsilon 1e-8, scheduler lineal y mixed precision nativa (AMP). No se especifica el dataset de entrenamiento ni el de evaluacion, ni si hubo etapas de RLHF o DPO (poco habituales en un modelo de traduccion de este tamano). La model card indica explicitamente "More information needed" en las secciones de descripcion, usos previstos y datos de entrenamiento.

## Capacidades

- Traduccion de texto de ingles a frances (tarea text2text-generation).
- Generacion de texto condicionada a una secuencia de entrada, con salida de longitud variable (longitud generada media de 13,09 tokens en evaluacion).
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al par EN-FR segun el nombre del modelo; no hay documentacion adicional.
- No incluye modo thinking, vision ni audio.
- Compatible con text-generation-inference y endpoints de Hugging Face segun los tags del repositorio.

## Casos de uso

- Traduccion por lotes de documentacion tecnica: al ser un modelo de 60 millones de parametros, se pueden procesar miles de segmentos en CPU o en una unica GPU de consumo, con un coste por token muy bajo.
- Prototipado de pipelines de traduccion: sirve como baseline rapido para validar la infraestructura (tokenizacion, batching, postprocesado) antes de migrar a un modelo mayor.
- Traduccion en el navegador o en el dispositivo: su tamano permite exportarlo a ONNX o ejecutarlo con llama.cpp/transformers.js en entornos con recursos muy limitados.
- Generacion de subtitulos o textos cortos EN-FR: la longitud media de salida (13 tokens) encaja con frases y segmentos breves.
- Aumento de datos para entrenamiento: traduccion masiva de corpus ingleses a frances para generar pares paralelos sinteticos.
- Filtrado y normalizacion de contenido multilingue: traduccion a un idioma comun para clasificacion o moderacion aguas abajo.
- Educacion y demos: ejemplo didactico de fine-tuning de T5 para tareas de seq2seq.

## Benchmarks y rendimiento

Los unicos datos disponibles son los declarados por el autor en la model card, medidos sobre un conjunto de evaluacion no especificado. No se han publicado resultados en la informacion disponible para comparaciones con otros modelos.

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,5118 |
| BLEU | 46,6482 |
| Longitud media generada | 13,0888 tokens |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no son aplicables a un modelo de traduccion de este tamano.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 240 MB para los pesos (60,5 M de parametros x 4 bytes), mas overhead de activaciones y KV cache; en la practica, menos de 1 GB.
- VRAM estimada en fp16/bf16: aproximadamente 120 MB para los pesos.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 60 MB; en 4 bits, aproximadamente 30 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en GTX 1050, RTX 3050, RTX 4090, A100, H100 sin problemas. Tambien es viable en CPU.
- Cabe en cualquier GPU de consumo, incluidas las integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (Python), text-generation-inference (segun tags), ONNX Runtime, y exportacion a GGUF para llama.cpp u Ollama mediante conversion externa.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera un throughput alto en GPU y moderado en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kat813/t5-small-eng-fra | 60,5 M | no disponible (T5-small: 512) | Traduccion EN-FR | Apache 2.0 | Hugging Face |
| google-t5/t5-small | 60,5 M | 512 | Text2text general | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-en-fr | ~77 M | 512 | Traduccion EN-FR | CC-BY 4.0 | Hugging Face |
| facebook/mbart-large-50-many-to-many-mmt | ~610 M | 1024 | Traduccion multilingue | CC-BY-NC 4.0 | Hugging Face |

La comparativa con Helsinki-NLP/opus-mt-en-fr es la mas directa por tamano y tarea, pero no se dispone de resultados de benchmarks comparables en la informacion proporcionada. mbart-large-50 es un modelo multilingue mucho mayor y con licencia no comercial, por lo que no es equivalente en coste ni en restricciones de uso.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento ni el de evaluacion, por lo que el BLEU declarado no es reproducible ni verificable.
- No hay informacion sobre sesgos; al derivar de T5-small, hereda los sesgos del corpus C4 y del corpus de fine-tuning desconocido.
- Riesgo de alucinacion y de traducciones infieles en frases largas o con terminologia especializada, habitual en modelos de este tamano.
- El contexto maximo no esta documentado; se asume el de T5-small (512 tokens), insuficiente para documentos largos sin segmentacion.
- Solo se documenta el par EN-FR; no hay garantia de calidad en otras direcciones o idiomas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base google-t5/t5-small, tambien Apache 2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion independiente.
- La model card esta generada automaticamente y contiene secciones sin completar ("More information needed").

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kat813/t5-small-eng-fra
- Modelo base: https://huggingface.co/google-t5/t5-small
- Paper de T5 (Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer): https://arxiv.org/abs/1910.10683
- Repositorio de Transformers: https://github.com/huggingface/transformers
- Documentacion de text-generation-inference: https://github.com/huggingface/text-generation-inference
