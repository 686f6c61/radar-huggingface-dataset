# bamnlp/emotionhub-deberta-v3-base-full-contarga-reader

## Resumen

El modelo `bamnlp/emotionhub-deberta-v3-base-full-contarga-reader` es un clasificador de emociones multietiqueta en ingles desarrollado por BamNLP (Universidad de Bamberg) dentro de la plataforma emotionanalysis.de. Se trata de un fine-tuning del modelo base `microsoft/deberta-v3-base` sobre el corpus ContArgA (Contextualized Argument Appraisal), un conjunto de datos anotado con emociones en el dominio de la argumentacion, publicado por Greschner, Weber y Klinger en LREC 2026.

El modelo resuelve una tarea de clasificacion de texto con 10 etiquetas emocionales (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, pride, relief), aplicando una sigmoide sobre los logits para obtener una probabilidad independiente por emocion y umbrales ajustados por clase. La variante "reader" se refiere al rol del hablante que lee o interpreta un argumento, frente a otras variantes del corpus.

Es relevante para investigadores en analisis emocional y procesamiento de argumentacion porque ofrece un punto de referencia especializado en un dominio poco cubierto por los clasificadores emocionales genericos, con pesos en float16, licencia permisiva CC BY 4.0 y compatibilidad con el ecosistema transformers. Su tamano compacto (184 millones de parametros) permite desplegarlo en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v2/v3) con atencion disentangled |
| Parametros totales | 184.429.834 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (limite de DeBERTa-v3-base); en el ejemplo de uso se trunca a 256 |
| Tipos de cuantizacion | Pesos publicados en float16; cuantizacion adicional (int8, GGUF) no documentada por el autor |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (repo de 0.4 GB) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-base`, un encoder transformer con atencion disentangled y embeddings relativos de posicion, adaptado con una cabeza de clasificacion de secuencias (`AutoModelForSequenceClassification`) configurada para 10 etiquetas. La salida es un vector de logits por texto, sobre el que se aplica una sigmoide para obtener probabilidades independientes por emocion, lo que configura un esquema multietiqueta real (varias emociones pueden activarse simultaneamente).

El fine-tuning se realizo sobre el corpus ContArgA (variante reader) con semilla 13, segun indica la model card. El corpus combina las etiquetas compartidas de emotionanalysis.de con etiquetas propias del corpus sin contrapartida en el conjunto compartido. No se detalla en la informacion disponible el numero de ejemplos de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en clasificadores encoder). El autor reporta un macro-F1 de validacion de 0,416 y umbrales ajustados por clase (por ejemplo, pride 0.10, sadness 0.30, joy 0.25), lo que sugiere un ajuste fino de umbrales para compensar el desbalance entre emociones.

## Capacidades

- Clasificacion de emociones multietiqueta en ingles con 10 categorias: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, pride, relief.
- Salida de probabilidades calibradas por emocion mediante sigmoide, con umbrales especificos por clase almacenados en `card.json`.
- Prediccion de al menos una emocion por texto (si ninguna supera su umbral, se devuelve la mas probable).
- Especializacion en el dominio de argumentacion y appraisal contextualizado (corpus ContArgA).
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles; no se documentan otros idiomas.
- Inferencia por lotes con truncamiento y padding estandar de transformers.

## Casos de uso

- Analisis de emociones en debates y argumentarios: el modelo permite etiquetar intervenciones de un debate con las emociones expresadas por el lector, aprovechando su entrenamiento especifico en el corpus ContArgA para detectar orgullo, confianza o culpa en argumentos.
- Moderacion de contenido en foros de discusion: al ser multietiqueta, puede marcar simultaneamente anger y disgust en un mensaje, lo que ayuda a priorizar revision humana en funcion de la intensidad emocional.
- Investigacion en linguistica computacional: sirve como baseline reproducible (semilla 13, macro-F1 0,416) para comparar nuevos modelos de analisis emocional en dominios argumentativos.
- Analisis de opinion de productos o resenas: con 184 millones de parametros y pesos en float16, se puede desplegar en una GPU consumer para procesar grandes volumenes de resenas y extraer perfiles emocionales agregados.
- Enriquecimiento de datasets de argumentacion: el modelo puede preetiquetar corpus nuevos con las 10 emociones antes de una anotacion humana, reduciendo el coste del proceso.
- Deteccion de emociones en comunicacion corporativa o politica: permite analizar discursos y comunicados para identificar trust, pride o shame_guilt como senales de tono institucional.
- Pipeline de analisis de redes sociales: integrable via `transformers` o `text-embeddings-inference` (el repo declara `endpoints_compatible`) para clasificar flujos de texto en tiempo casi real.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation macro-F1 (ContArgA reader) | 0,416 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de rendimiento reportado por el autor es el macro-F1 de validacion sobre el corpus de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 0,4-0,6 GB para los pesos, mas overhead de activaciones (depende del batch y de la longitud de secuencia; con batch 8 y 256 tokens, del orden de 1-2 GB).
- En float32: alrededor de 0,75 GB solo para pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona bien en RTX 3060, RTX 4060, RTX 4090, A100 y H100 (estas ultimas sobredimensionadas para este tamano).
- Cabe holgadamente en GPU consumer, incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: `transformers` (referencia), `text-embeddings-inference` (el repo declara compatibilidad con endpoints), y en general cualquier runtime que cargue safetensors. No se documenta soporte GGUF ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera un throughput alto (miles de textos por segundo en GPU moderna con batch grande), pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-full-contarga-reader | 184 M | 512 | Clasificacion emocional multietiqueta (10 clases, dominio argumentativo) | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184 M | 512 | Modelo base general (encoder) | MIT | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 | Clasificacion emocional (7 clases, unietiqueta) | MIT | Hugging Face |
| SamLowe/roberta-base-go_emotions | ~125 M | 512 | Clasificacion emocional multietiqueta (28 clases, dominio general) | MIT | Hugging Face |

La comparativa se basa en caracteristicas publicas de los modelos alternativos; no se dispone de resultados de benchmarks comparables en la informacion proporcionada para establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Macro-F1 de validacion moderado (0,416): el rendimiento es limitado y variable entre emociones; las clases minoritarias pueden tener una fiabilidad baja.
- Sesgos no documentados: la model card no detalla analisis de sesgos por genero, etnia o dominio; el corpus ContArgA es de dominio argumentativo y puede no generalizar a otros registros.
- Riesgo de alucinacion no aplicable en sentido estricto (es un clasificador), pero si de falsos positivos y negativos en la asignacion de emociones, especialmente con textos ambiguos o sarcasticos.
- Limitacion de contexto: 512 tokens maximos; textos mas largos deben truncarse, lo que puede perder informacion emocional relevante.
- Solo ingles: no se ha entrenado ni evaluado en otros idiomas.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero el autor pide citar los papers de los corpus de entrenamiento (Greschner, Weber y Klinger, LREC 2026).
- Los umbrales por clase estan ajustados al corpus de validacion; en produccion conviene recalibrarlos con datos propios.
- Repo con muy pocas descargas (3) y sin likes: no hay evidencia de uso comunitario ni de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-full-contarga-reader
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Plataforma emotionanalysis.de: https://www.emotionanalysis.de/
- Referencia del corpus: Greschner, Weber, Klinger (2026). Trust Me, I Can Convince You: The Contextualized Argument Appraisal Framework and the ContArgA Corpus. LREC. (enlace directo no disponible en la informacion proporcionada)
