# bamnlp/emotionhub-deberta-v3-base-full-mmemo-writer

## Resumen

MMEmo (writer) es un clasificador de emociones multietiqueta en ingles desarrollado por BamNLP (Universidad de Bamberg) y publicado a traves del portal emotionanalysis.de. Se construye mediante fine-tuning de microsoft/deberta-v3-base, un transformer encoder de 184 millones de parametros, sobre el corpus MMEmo en su variante "writer", procedente del trabajo de Khlyzova, Silberer y Klinger (WASSA 2022) sobre la complementariedad de imagen y texto en la expresion de emociones en redes sociales. El modelo asigna una probabilidad independiente a cada una de nueve etiquetas (anger, disgust, fear, joy, sadness, surprise, trust, none, anticipation) mediante una sigmoide sobre los logits, con umbrales ajustados por etiqueta.

El problema que resuelve es la deteccion simultanea de multiples emociones en un mismo texto, algo que los clasificadores de clase unica no capturan bien en dominios como redes sociales, donde una frase puede expresar alegria y sorpresa a la vez. Frente a un softmax tradicional, el enfoque multietiqueta con umbrales calibrados permite controlar la precision y el recall por emocion sin reentrenar el modelo.

Es relevante para quien necesite un componente ligero y desplegable de analisis emocional en ingles: 184 millones de parametros, pesos en float16, repo de 0,4 GB y compatibilidad con text-embeddings-inference y endpoints de Hugging Face. Su macro-F1 de validacion es de 0,503, un dato que conviene interpretar con cautela dado el desequilibrio tipico de las etiquetas emocionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base, disentangled attention) |
| Parametros totales | 184.429.065 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de uso trunca a 256 tokens (DeBERTa-v3-base soporta hasta 512 posiciones) |
| Tipos de cuantizacion | Pesos publicados en float16; no se documentan otras variantes (INT8/INT4 posibles via herramientas externas) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de microsoft/deberta-v3-base, un encoder basado en attention disentangled con posiciones relativas y embeddings de contenido separados, preentrenado con ELECTRA-style replaced token detection. Sobre esa base se anade una cabeza de clasificacion con nueve salidas y se realiza fine-tuning supervisado sobre el corpus MMEmo (variante writer), que combina texto e imagenes de redes sociales; el modelo publicado consume solo texto. La activacion final es una sigmoide por etiqueta, no un softmax, lo que habilita la clasificacion multietiqueta.

No se documentan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en un clasificador de este tamano). La model card si especifica la semilla de entrenamiento (13) y los umbrales ajustados por etiqueta (anger 0,40; disgust 0,10; fear 0,65; joy 0,25; sadness 0,15; surprise 0,60; trust 0,40; none 0,85; anticipation 0,10), que se distribuyen en el fichero card.json del repositorio. Estos umbrales constituyen la innovacion practica principal: permiten modular el comportamiento del clasificador sin reentrenar, algo util cuando el coste de un falso positivo varia por emocion.

## Capacidades

- Clasificacion de texto multietiqueta: devuelve una probabilidad independiente para cada una de las nueve emociones.
- Deteccion de emociones simultaneas en un mismo texto (por ejemplo, joy y surprise).
- Etiqueta "none" para textos sin carga emocional clara, con umbral alto (0,85) para reducir falsos positivos.
- Fallback al argmax cuando ninguna etiqueta supera su umbral, garantizando siempre al menos una prediccion.
- Procesamiento por lotes con padding y truncation mediante el tokenizer de transformers.
- Integracion con text-embeddings-inference y endpoints compatibles de Hugging Face.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento; es un clasificador puro.

## Casos de uso

- Moderacion de comunidades en linea: clasificar comentarios en foros o redes sociales para detectar anger o disgust y priorizar revision humana, usando los umbrales ajustados para reducir falsos positivos en la etiqueta "none".
- Analisis de sentimiento a nivel de emocion en encuestas abiertas: procesar respuestas de texto libre en ingles y agregar la distribucion de emociones por segmento de usuarios.
- Monitorizacion de reputacion de marca: ingerir menciones en redes sociales y etiquetar emociones para detectar picos de fear o sadness asociados a incidentes.
- Enrutamiento de tickets de soporte: usar la emocion detectada (por ejemplo, anger alta) para escalar automaticamente conversaciones a agentes humanos.
- Investigacion en psicologia computacional: analisis de corpus en ingles con anotacion emocional multietiqueta, citando los papers del corpus segun exige la licencia.
- Preprocesado para pipelines de generacion: etiquetar emociones de entrada antes de pasar el texto a un LLM, permitiendo respuestas condicionadas al estado emocional del usuario.
- Filtrado de datasets: detectar y separar contenido emocionalmente cargado en grandes volumenes de texto para tareas de curacion de datos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 (validacion) | 0,503 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros clasificadores de emociones. El unico dato de rendimiento reportado es el macro-F1 de validacion de 0,503 sobre el corpus MMEmo (writer).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en float16 y cerca de 0,8 GB en float32; con cuantizacion INT8 se reduce a unos 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, T4). Para despliegues de alto throughput, A100 o H100 aportan margen pero no son necesarias.
- Cabe holgadamente en GPU consumer e incluso en CPU para volumenes moderados.
- Opciones de despliegue: transformers (referencia), text-embeddings-inference, endpoints de Hugging Face, ONNX Runtime para CPU, y conversion a llama.cpp no aplica por ser un encoder.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, se espera procesamiento por lotes en milisegundos por batch en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-full-mmemo-writer | 184 M | No disponible (truncado a 256 en el ejemplo) | Clasificacion multietiqueta de 9 emociones, en | CC BY 4.0 | Hugging Face |
| bamnlp/emotionhub-deberta-v3-base (otras variantes del hub) | 184 M | Similar | Clasificacion de emociones, en | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184 M | 512 | Modelo base generalista | MIT | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 | Clasificacion de clase unica (7 emociones), en | MIT | Hugging Face |

Las variantes del hub emotionanalysis.de y el modelo de j-hartmann son las alternativas mas directas; la diferencia clave es que este modelo es multietiqueta con umbrales calibrados, mientras que el de distilroberta es de clase unica. No se dispone de comparaciones de rendimiento entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: no se ha entrenado ni evaluado en otros idiomas.
- Macro-F1 de validacion de 0,503: rendimiento moderado; las etiquetas minoritarias (disgust, anticipation con umbral 0,10) pueden tener comportamiento inestable.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y negativos en la clasificacion, especialmente en textos ironicos o sarcasticos.
- Los umbrales estan ajustados al conjunto de validacion del corpus MMEmo; pueden requerir recalibracion en dominios distintos (por ejemplo, texto legal o clinico).
- Entrenado sobre datos de redes sociales; el dominio y el registro pueden no transferir bien a texto formal.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es obligatorio citar los papers del corpus de entrenamiento segun indica la model card.
- El modelo consume solo texto aunque el corpus original combine imagen y texto; no procesa imagenes.
- Pesos en float16: conviene convertir a float32 en inferencia para evitar inestabilidades numericas en la sigmoide, como hace el ejemplo de la model card.
- Modelo con muy pocas descargas (14) y sin likes: no hay evidencia de validacion independiente por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-full-mmemo-writer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Portal emotionanalysis.de: https://www.emotionanalysis.de/
- Dataset MMEmo (writer) en formato unificado: https://www.emotionanalysis.de/datasets/#mmemo@writer
- Paper del corpus: Khlyzova, Silberer, Klinger (2022), "On the Complementarity of Images and Text for the Expression of Emotions in Social Media", WASSA: https://aclanthology.org/2022.wassa-1.1/
