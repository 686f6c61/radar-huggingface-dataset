# elena1346/resumidor-t5-cnn

## Resumen

resumidor-t5-cnn es un modelo de generacion de texto a texto especializado en resumen extractivo y abstractivo, obtenido mediante fine-tuning de google-t5/t5-small. Lo desarrolla el usuario elena1346 y se publica bajo licencia Apache 2.0. El modelo resuelve la tarea de condensar documentos largos en resumenes breves, y su relevancia radica en que ofrece un punto de partida ligero (60,5 millones de parametros) para pipelines de resumen en entornos con recursos limitados.

La arquitectura subyacente es un transformer encoder-decoder de tipo T5, con 60.506.624 parametros totales y un tamano de repositorio de 0,2 GB en formato safetensors. El entrenamiento se realizo sobre un dataset no especificado en la model card, con 2 epocas, batch de 8 y una tasa de aprendizaje de 3e-05, empleando el optimizador AdamW con scheduler lineal.

El modelo declara resultados de evaluacion con ROUGE-1 de 37,34, ROUGE-2 de 16,23, ROUGE-L de 27,81 y ROUGE-Lsum de 34,30, junto con una perdida de validacion de 2,3055. No se especifican los idiomas soportados ni la composicion del corpus de entrenamiento, lo que limita la evaluacion de su robustez fuera del dominio original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5) |
| Parametros totales | 60.506.624 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en google-t5/t5-small, un transformer encoder-decoder con mecanismo de atencion completo y normalizacion por capas. T5 emplea un esquema de preentrenamiento span-corruption y un formato text-to-text uniforme, lo que permite reutilizar la misma arquitectura para tareas de resumen sin cabezales adicionales. El fine-tuning se realizo con 2 epocas, batch de entrenamiento y evaluacion de 8, semilla 42, optimizador AdamW fused con betas (0,9, 0,999) y epsilon 1e-08, y scheduler lineal con tasa de aprendizaje 3e-05.

No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que el dataset es desconocido y que la informacion sobre el procedimiento de entrenamiento y los datos de evaluacion esta pendiente de completar. Las versiones de framework empleadas fueron Transformers 5.27.0, PyTorch 2.14.1+cpu, Datasets 5.2.0 y Tokenizers 0.23.3.

## Capacidades

- Generacion de resumenes de texto a texto mediante la tarea `summarization`.
- Condensacion de documentos en resumenes breves con control de longitud mediante el parametro `max_length` del pipeline.
- Fine-tuning adicional sobre dominios especificos partiendo de los pesos publicados.
- Integracion con la libreria Transformers y con text-generation-inference segun los tags del repositorio.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- No se declaran capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Resumen de articulos de noticias: el modelo puede condensar textos periodisticos en parrafos breves, aprovechando su entrenamiento orientado a resumen y su bajo coste computacional para procesar lotes grandes en CPU.
- Generacion de abstracts para documentacion tecnica: util para producir resumenes de README, informes o entradas de wiki antes de su publicacion, con revision humana posterior.
- Preprocesado de correos y tickets de soporte: el modelo puede reducir hilos de correo a un resumen de una o dos frases para enrutamiento o clasificacion previa en un sistema de atencion al cliente.
- Resumen de actas y transcripciones: al ser un modelo T5 pequeno, puede desplegarse en servidores modestos para condensar transcripciones antes de su almacenamiento o indexacion.
- Generacion de meta-descripciones para SEO: integrado en un CMS, puede producir descripciones cortas de articulos a partir del cuerpo del texto, con control de longitud mediante el pipeline de resumen.
- Filtrado y triaje de documentos largos: en un pipeline de ingestion, el modelo puede generar resumenes intermedios que alimenten un segundo modelo de clasificacion o busqueda semantica.
- Prototipado rapido de funciones de resumen: por su tamano reducido y licencia permisiva, es adecuado para validar productos de resumen antes de invertir en modelos mayores.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card son los siguientes:

| Metrica | Valor |
|---|---|
| Loss (validacion) | 2,3055 |
| ROUGE-1 | 37,3358 |
| ROUGE-2 | 16,2271 |
| ROUGE-L | 27,8138 |
| ROUGE-Lsum | 34,2991 |

La model card incluye una tabla de evolucion por epoca:

| Epoca | Paso | Loss validacion | ROUGE-1 | ROUGE-2 | ROUGE-L | ROUGE-Lsum |
|---|---|---|---|---|---|---|
| 1,0 | 25 | 2,3501 | 37,0317 | 16,1687 | 27,9308 | 34,1615 |
| 2,0 | 50 | 2,3055 | 37,3358 | 16,2271 | 27,8138 | 34,2991 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,25 GB para los pesos (60,5 M de parametros), mas overhead de activaciones y tokenizador; en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- VRAM estimada en fp16: alrededor de 0,13 GB para pesos, con margen adicional para el decoder autoregresivo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) o incluso CPU para lotes pequenos; tambien A100 o H100 si se procesan lotes grandes en paralelo.
- Cabe en GPU consumer: si, en practicamente cualquier modelo con 4 GB o mas de VRAM.
- Opciones de despliegue: pipeline de Transformers, text-generation-inference (segun tag), endpoints de Hugging Face, ONNX Runtime y llama.cpp no aplica por ser un modelo T5 (no esta en formato GGUF).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera un throughput alto en CPU y muy alto en GPU, aunque no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ROUGE-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resumidor-t5-cnn | 60,5 M | no disponible | 37,34 | Apache 2.0 | Hugging Face |
| google-t5/t5-small | 60,5 M | 512 tokens (arquitectura T5) | no disponible como resumen especifico | Apache 2.0 | Hugging Face |
| google/mt5-small | 300 M | 512 tokens (aproximado) | no disponible | Apache 2.0 | Hugging Face |
| facebook/bart-base | 139 M | 1024 tokens | no disponible | MIT | Hugging Face |

La comparativa se limita a parametros, licencia y disponibilidad, ya que no se han publicado resultados de ROUGE para los modelos alternativos en la informacion proporcionada. El contexto de 512 tokens de T5-small es una referencia arquitectonica, no un dato declarado en la model card de este fine-tuning.

## Limitaciones y advertencias

- La model card no especifica el dataset de entrenamiento, por lo que se desconoce el dominio y la distribucion de los datos; el rendimiento fuera de ese dominio puede degradarse.
- No se declaran los idiomas soportados; el modelo base T5-small esta entrenado principalmente en ingles, por lo que el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: como todo modelo generativo, puede producir resumenes con informacion no presente en el texto fuente, especialmente en documentos largos o con jerga tecnica.
- La longitud de contexto no esta documentada; T5-small tiene un limite arquitectonico de 512 tokens, lo que restringe el resumen de documentos largos sin truncado o chunking previo.
- Los resultados ROUGE declarados proceden de un unico conjunto de evaluacion no descrito, por lo que no son directamente comparables con otros modelos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantias y el autor no ofrece soporte ni documentacion adicional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.
- No se han publicado resultados de benchmarks independientes; los datos de ROUGE son autodeclarados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elena1346/resumidor-t5-cnn
- Modelo base google-t5/t5-small: https://huggingface.co/google-t5/t5-small
- Documentacion de Transformers sobre T5: https://huggingface.co/docs/transformers/model_doc/t5
- Pipeline de summarization: https://huggingface.co/docs/transformers/main_classes/pipelines#transformers.SummarizationPipeline
- Paper original de T5 (Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer): https://arxiv.org/abs/1910.10683
