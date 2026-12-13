# Gharby/mt5-small-finetuned-amazon-en-es

## Resumen

`Gharby/mt5-small-finetuned-amazon-en-es` es un modelo de resumen abstractivo obtenido mediante ajuste fino completo (full fine-tuning) de `google/mt5-small` sobre un corpus de resenas de Amazon en espanol e ingles. Lo desarrolla el usuario de Hugging Face Gharby y esta pensado como ejercicio de investigacion y experimentacion en sumarizacion multilingue con un transformer seq2seq ligero.

La arquitectura es mT5 (Multilingual T5), un transformer encoder-decoder de tipo text-to-text con 300.176.768 parametros, es decir, la variante *small* de la familia mT5. El modelo no incorpora innovaciones arquitectonicas propias: el valor anadido esta en el ajuste fino sobre 228.256 ejemplos de entrenamiento de resenas de Amazon, con 5.765 de validacion y 5.714 de test.

Su relevancia es limitada pero concreta: demuestra que un modelo de 300 millones de parametros puede pasar de ROUGE-1 de 0.0021 (linea base sin ajustar) a 0.2113 tras el ajuste fino, con una reduccion del 88,15 % en la perdida de test. Es util como referencia para quien quiera evaluar sumarizacion abstractiva de bajo coste o partir de un checkpoint ya adaptado al dominio de resenas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mT5 (Multilingual T5), transformer encoder-decoder text-to-text |
| Parametros totales | 300.176.768 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (mT5-small soporta hasta 512 tokens de entrada; el autor no lo declara explicitamente) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | multilingue; el autor declara espanol e ingles como idiomas de trabajo |
| Licencia | other (el autor no especifica terminos; hereda las condiciones de `google/mt5-small`, que es Apache 2.0, pero no se confirma en la model card) |
| Formato de pesos | safetensors |
| Modelo base | google/mt5-small |
| Tamano del repositorio | 2,4 GB |
| Tarea (pipeline) | summarization |
| Framework | Hugging Face Transformers (Seq2SeqTrainer) |

## Arquitectura y entrenamiento

El modelo parte de `google/mt5-small`, un transformer encoder-decoder denso con vocabulario compartido tipo SentencePiece y preentrenamiento multilingue. Sobre esa base se aplico un ajuste fino completo (no LoRA ni adaptadores) usando la API `Seq2SeqTrainer` de Hugging Face en un entorno con GPU de Kaggle.

Los datos de entrenamiento son un corpus de resenas de Amazon dividido en 228.256 ejemplos de entrenamiento, 5.765 de validacion y 5.714 de test (239.735 en total). La configuracion de entrenamiento declara una tasa de aprendizaje base de 5,6e-5, weight decay de 0,01, evaluacion y guardado por epoca, y seleccion del mejor checkpoint por menor perdida de validacion. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO (no las hubo, segun lo descrito). Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de resumenes abstractivos a partir de texto de resenas, en espanol e ingles.
- Traduccion implicita espanol-ingles en el contexto de resumen (el autor describe el foco como "Spanish-to-English summarization").
- Generacion de texto seq2seq generica, heredada del preentrenamiento mT5, aunque sin garantias de calidad fuera del dominio de resenas.
- Soporte multilingue heredado de mT5, si bien el ajuste fino se limita a es/en.
- No dispone de tool calling, function calling, modo agente ni razonamiento multi-paso.
- No dispone de capacidades de vision, audio ni modo thinking.
- No se documentan capacidades especiales adicionales.

## Casos de uso

- Resumen de resenas de producto en catalogo: dado un conjunto de resenas de Amazon en espanol, generar un resumen corto en ingles para fichas de producto internacionales, aprovechando el ajuste especifico sobre ese dominio.
- Analisis de opinion a escala en comercio electronico: condensar miles de resenas en resumenes de una o dos frases para paneles de sentimiento y calidad, con un coste de inferencia muy bajo por el tamano del modelo.
- Prototipado rapido de pipelines de sumarizacion: servir como baseline ajustado antes de invertir en modelos mayores, ya que entrena y despliega en GPU de consumo.
- Investigacion academica en sumarizacion multilingue: usar el checkpoint como punto de partida o comparacion en experimentos de resumen abstractivo con modelos pequenos.
- Generacion de resumenes para moderacion de contenido: sintetizar rapidamente el contenido de resenas largas para revision humana en flujos de moderacion.
- Docencia y formacion en NLP: ejemplo completo y reproducible de fine-tuning seq2seq con `Seq2SeqTrainer`, util en cursos de transformers.
- Preprocesado en sistemas de recomendacion: resumir opiniones de usuarios para alimentar features textuales compactas en modelos de ranking.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test (5.714 ejemplos), comparando la linea base sin ajustar con el modelo ajustado:

| Metrica | Baseline (google/mt5-small) | Modelo ajustado | Mejora |
|---|---:|---:|---:|
| Perdida de test | 21,5620 | 2,5551 | -88,15 % |
| ROUGE-1 | 0,0021 | 0,2113 | ~99,0x |
| ROUGE-2 | 0,0003 | 0,1187 | ~403,6x |
| ROUGE-L | 0,0021 | 0,2025 | ~98,2x |
| ROUGE-Lsum | 0,0021 | 0,2028 | ~97,7x |

No se han publicado comparaciones con otros modelos de sumarizacion en la informacion disponible. El propio autor advierte que ROUGE mide solapamiento textual y no captura correccion semantica ni consistencia factual.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,2-1,5 GB solo para pesos, mas memoria de activaciones; en la practica, 2-3 GB son suficientes para lotes pequenos.
- VRAM estimada en fp16/bf16: aproximadamente 0,6-1 GB para pesos, con 1,5-2 GB totales para inferencia comoda.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien A100 o H100 para despliegues de alto throughput, aunque estan sobredimensionadas para este tamano.
- Cabe holgadamente en GPU de consumo, incluidas GTX 1660 o RTX 3050 con 6-8 GB.
- Opciones de despliegue: Hugging Face Transformers (referencia), vLLM (soporte seq2seq limitado), TGI (seq2seq no soportado de forma nativa), llama.cpp y Ollama no aplican al no haber pesos GGUF publicados.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Gharby/mt5-small-finetuned-amazon-en-es | 300 M | no disponible (mT5-small: 512) | Sumarizacion es/en de resenas | other | Hugging Face |
| google/mt5-small | 300 M | 512 | Generacion multilingue (sin ajuste a resumen) | Apache 2.0 | Hugging Face |
| google/mt5-base | 580 M | 512 | Generacion multilingue | Apache 2.0 | Hugging Face |
| facebook/mbart-large-cc25 | 610 M | 1024 | Traduccion y generacion multilingue | MIT | Hugging Face |

No se dispone de benchmarks comparativos entre estos modelos en la informacion proporcionada; la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Modelo de 300 millones de parametros: la calidad del resumen es limitada en comparacion con LLMs modernos; los ROUGE publicados (0,21 en ROUGE-1) son modestos.
- Riesgo de alucinacion y de resumenes que omitan matices o introduzcan contenido no presente en la resena original.
- Entrenado exclusivamente sobre resenas de Amazon: el rendimiento fuera de ese dominio (noticias, documentos tecnicos, conversaciones) no esta garantizado.
- El ajuste se limita a espanol e ingles; aunque mT5 es multilingue, no hay evidencia de calidad en otros idiomas.
- La licencia figura como "other" y el autor no detalla condiciones; antes de uso comercial conviene verificar los terminos del modelo base y contactar con el autor.
- El autor advierte que ROUGE no captura consistencia factual ni calidad semantica; no debe usarse como unica metrica de validacion.
- Modelo con muy pocas descargas (32) y sin likes: no hay validacion comunitaria ni reportes independientes de calidad.
- No se publican pesos cuantizados ni variantes GGUF, lo que limita el despliegue en CPU o en entornos sin GPU.
- No dispone de tool calling, agentes ni razonamiento multi-paso; no es adecuado para tareas que requieran esas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gharby/mt5-small-finetuned-amazon-en-es
- Modelo base: https://huggingface.co/google/mt5-small
- Paper de mT5 (Google Research): https://arxiv.org/abs/2010.11934
- Documentacion de Transformers para seq2seq: https://huggingface.co/docs/transformers/model_doc/mt5
