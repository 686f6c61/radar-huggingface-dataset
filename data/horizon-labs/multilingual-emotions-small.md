# Horizon-Labs/multilingual-emotions-small

## Resumen
Multilingual Emotions Small es un clasificador multietiqueta de emociones desarrollado por Horizon-Labs que reproduce las 28 etiquetas del corpus GoEmotions de Google (admiration, amusement, anger, ... , surprise, neutral) en ingles y otros 35 idiomas, entre ellos el castellano. Se construye sobre mmBERT-small de jhu-clsp (arquitectura ModernBERT) y cuenta con 140.652.316 parametros, lo que lo situa en la gama ligera de los encoder de clasificacion.

Su principal valor es actuar como alternativa multilingue directa a modelos solo en ingles como SamLowe/roberta-base-go_emotions: mantiene exactamente las mismas etiquetas y la misma salida sigmoide multietiqueta, por lo que se puede sustituir sin rehacer el pipeline de etiquetado. Ademas incluye ficheros ONNX (incluido un modelo cuantizado en int8 de 268 MB) para ejecucion en CPU y en navegador con transformers.js, y umbrales por etiqueta calibrados sobre el conjunto de validacion de GoEmotions.

La relevancia actual reside en el analisis de sentimiento y emociones a escala en productos y redes sociales multilingues: permite una sola pila de inferencia para 36 idiomas con licencia Apache-2.0 y un coste de computo propio de un modelo de 141M de parametros, con una version base mas precisa disponible para escenarios donde el rendimiento prima sobre la latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (mmBERT-small, encoder transformer con attention no causal) |
| Parametros totales | 140.652.316 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (etiqueta `modernbert`; longitud exacta no publicada en la informacion disponible) |
| Tipos de cuantizacion | ONNX cuantizado int8 (embeddings int8, 268 MB); fp32 en safetensors; sufijo `q8` en transformers.js |
| Idiomas soportados | 36: ingles, aleman, frances, castellano, portugues, italiano, neerlandes, polaco, ruso, ucraniano, checo, rumano, sueco, danes, noruego, finlandes, hungaro, griego, turco, arabe, hebreo, persa, hindi, marathi, bengali, urdu, chino, japones, coreano, vietnamita, tailandes, indonesio, suajili, afrikaans, tatar y hausa |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX, transformers.js |
| Tarea | text-classification multietiqueta (28 etiquetas GoEmotions, salida sigmoide) |
| Datasets de entrenamiento | google-research-datasets/go_emotions y Horizon-Labs/go-emotions-multilingual |
| Modelo base | jhu-clsp/mmBERT-small |
| Tamano del repositorio | 1,4 GB |
| Descargas | 1.824 |
| Fecha de creacion / actualizacion | 2026-10-01 / 2026-12-31 |

## Arquitectura y entrenamiento
El modelo parte de jhu-clsp/mmBERT-small, un encoder de tipo ModernBERT multilingue de la Universidad Johns Hopkins, y le anade una cabeza de clasificacion multietiqueta con 28 salidas independientes activadas por sigmoide. Cada etiqueta recibe una probabilidad independiente, de modo que un texto puede acumular varias emociones o quedar marcado unicamente como `neutral`. No se trata de un modelo generativo ni de un MoE: es un encoder denso de 140 millones de parametros pensado para inferencia de baja latencia en tareas de clasificacion.

El entrenamiento combina el corpus original GoEmotions de comentarios de Reddit en ingles con Horizon-Labs/go-emotions-multilingual, un conjunto multilingue derivado. La model card indica que los benchmarks se usaron solo para evaluacion y que se eliminaron del entrenamiento los textos que aparecian en ellos, lo que reduce el riesgo de contaminacion en las metricas reportadas. Tambien se publican umbrales por etiqueta ajustados sobre el conjunto de validacion de GoEmotions (el archivo `thresholds.json`), recomendados en lugar del 0,5 generico, sobre todo para etiquetas raras como grief, pride, relief o nervousness. Un mapeo adicional (`ekman_mapping.json`) permite agrupar las 28 etiquetas en las 6 emociones de Ekman tomando el maximo por grupo.

## Capacidades
- Clasificacion multietiqueta de emociones con las 28 etiquetas de GoEmotions (admiration, amusement, anger, ... , surprise, neutral).
- Salida sigmoide independiente por etiqueta, con umbrales por etiqueta calibrados para uso en produccion.
- Agrupacion de resultados en las 6 emociones basicas de Ekman (anger, disgust, fear, joy, sadness, surprise) mediante el mapeo proporcionado por el autor.
- Cobertura de 36 idiomas, incluidos castellano, portugues, catalan-adyacentes del entorno peninsular como el portugues e italiano, y un amplio bloque eslavico, nordico, asiatico y de Orientes medios.
- Deteccion de textos con emocion unica o con multiples emociones simultaneas.
- Ejecucion en navegador con transformers.js y en CPU mediante ONNX cuantizado int8.
- Integracion con text-embeddings-inference y endpoints compatibles, segun las etiquetas del repositorio.
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni agentes: el modelo es estrictamente discriminativo.

## Casos de uso
- Monitorizacion de redes sociales multilingues: pasar comentarios y publicaciones de los 36 idiomas soportados por el mismo pipeline de clasificacion y agregar emociones en metricas diarias; el encoder de 141M permite procesar lotes grandes en CPU o GPU modestas.
- Moderacion de comunidades online: detectar anger o disgusto en comentarios de usuarios de distintas lenguas y escalar automaticamente casos con puntuacion alta para revision humana, usando `thresholds.json` para reducir falsos positivos en etiquetas raras.
- Analisis de encuestas abiertas y NPS: clasificar respuestas libres en castellano, portugues, turco o hindi para separar quejas por anger o annoyance de feedback neutro, sin necesidad de traducir previamente.
- Atencion al cliente: enrutar tickets o chats hacia equipos especializados segun la emocion predominante (por ejemplo, escalar a un gestor cuando aparezca anger o disappointment) y dar contexto emocional al agente.
- Investigacion en linguistica computacional y sesgos: evaluar diferencias culturales en la expresion emocional con un unico modelo multilingue y etiquetas homogeneas, usando el conjunto BRIGHTER como referencia externa.
- Generacion aumentada de cara a analitica de producto: enriquecer reseñas y formularios de feedback con etiquetas de emocion que se empaquetan como features para modelos de churn o recomendacion; el modelo funciona como etapa previa barata (fp32 o int8) en el pipeline.
- Ejecucion en navegador para privacidad: usar la variante ONNX int8 con transformers.js para clasificar texto de formularios en el cliente sin enviar datos al servidor, por ejemplo en widgets de feedback integrados en paginas web.

## Benchmarks y rendimiento
Los benchmarks se usaron unicamente para evaluacion; los textos de entrenamiento coincidentes con ellos fueron eliminados del corpus de entrenamiento, segun la model card.

| Modelo | Licencia | GoEmotions test, macro-F1 @0,5 | GoEmotions test, macro-F1 (umbrales ajustados) | BRIGHTER, 6 emociones | BRIGHTER, 4 emociones | Etiquetas |
|---|---|---|---|---|---|---|
| **este modelo** (141M) | Apache-2.0 | 0,447 | **0,494** | 0,406 | 0,432 | 28 GoEmotions multilingue |
| multilingual-emotions-base (308M) | Apache-2.0 | 0,473 | 0,516 | 0,420 | 0,449 | 28 GoEmotions multilingue |
| SamLowe/roberta-base-go_emotions (125M) | MIT | 0,450 | 0,519 | 0,282 | 0,291 | 28 GoEmotions, ingles |
| AnasAlokla/multilingual_go_emotions | MIT | 0,455 | 0,538 | 0,337 | 0,355 | 28 GoEmotions multilingue |
| j-hartmann/emotion-english-distilroberta-base (82M) | no indicada | — | — | 0,297 | 0,315 | 7 etiquetas, ingles |
| MilaNLProc/xlm-emo-t (278M) | no indicada | — | — | no disponible | no disponible | no disponible en la informacion proporcionada |

El conjunto GoEmotions test contiene 5.427 comentarios de Reddit en ingles con 28 etiquetas. BRIGHTER (brighter-dataset/BRIGHTER-emotion-categories, CC-BY-4.0) incluye textos etiquetados manualmente en 28 idiomas (no traducciones), con 6 emociones y hasta 1.500 textos de test por idioma; cada modelo recibe un umbral por idioma y emocion ajustado sobre el dev set correspondiente. "4 emociones" se refiere a anger, fear, joy y sadness, el subconjunto que todos los modelos comparados cubren.

En etiquetado ingles GoEmotions, el modelo queda ligeramente por debajo de los encoders especializados en ingles (0,494 frente a 0,519-0,538 con umbrales ajustados), mientras que en la evaluacion multilingue BRIGHTER supera claramente a los modelos solo en ingles (0,432 frente a 0,291-0,315 en 4 emociones) y gana a AnasAlokla/multilingual_go_emotions en BRIGHTER pese a ser mas pequeno. La version base de 308M del mismo autor rinde por encima en todas las metricas (0,516 en GoEmotions con umbrales ajustados y 0,449 en BRIGHTER de 4 emociones).

La fidelidad de la cuantizacion int8 esta medida en la model card: `onnx/model_quantized.onnx` (268 MB, embeddings int8) coincide con fp32 en el 98,7 % de 448 textos de prueba, con las 28 etiquetas umbralizadas a 0,5.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: en torno a 0,6 GB de pesos (141M x 4 bytes) mas activaciones; con lotes pequenos cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en int8 ONNX: 268 MB de pesos, por lo que puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no requiere GPU dedicada; para lotes grandes en produccion son adecuadas una NVIDIA L4, A10G, A100 o H100, y en consumo una RTX 3060, RTX 4060, RTX 4090 o incluso iGPU con ONNX Runtime. En entornos sin GPU, el modelo corre en CPU con ONNX int8.
- Cabe en cualquier GPU consumer con 4 GB de VRAM o mas, y en Raspberry Pi o entornos serverless mediante ONNX.
- Opciones de despliegue: transformers (pipeline `text-classification` con `top_k=None`), ONNX Runtime, transformers.js con `dtype: "q8"` en navegador, text-embeddings-inference (etiqueta del repositorio) y endpoints compatibles; tambien es desplegable con vLLM solo de forma indirecta como encoder de clasificacion, aunque el soporte no esta documentado en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card solo aporta datos indirectos, como que la cuantizacion int8 evalua 448 textos de prueba con coincidencia del 98,7 % frente a fp32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GoEmotions (macro-F1, umbrales ajustados) | BRIGHTER (4 emociones) | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Horizon-Labs/multilingual-emotions-small | 141M | no disponible | 0,494 | 0,432 | 36 | Apache-2.0 | Hugging Face + ONNX + transformers.js |
| Horizon-Labs/multilingual-emotions-base | 308M | no disponible | 0,516 | 0,449 | 36 (segun model card del autor) | Apache-2.0 | Hugging Face |
| SamLowe/roberta-base-go_emotions | 125M | no disponible | 0,519 | 0,291 | Ingles | MIT | Hugging Face |
| AnasAlokla/multilingual_go_emotions | no disponible | no disponible | 0,538 | 0,355 | multilingue (numero no disponible) | MIT | Hugging Face |

El modelo de Horizon-Labs es la opcion mas ligera de las que ofrecen etiquetas GoEmotions multilingues con licencia permisiva y artefactos ONNX listos para navegador. Frente a SamLowe/roberta-base-go_emotions gana de forma clara en textos no ingleses (0,432 frente a 0,291 en BRIGHTER de 4 emociones) a cambio de una ligera perdida en ingles; frente a AnasAlokla/multilingual_go_emotions pierde en GoEmotions (0,494 frente a 0,538) pero gana en BRIGHTER (0,432 frente a 0,355). Extremo a extremo, la version base del mismo autor (308M) es la alternativa mas precisa si el presupuesto de computo lo permite.

## Limitaciones y advertencias
- El uso del umbral 0,5 por defecto penaliza las etiquetas raras (grief, pride, relief, nervousness); es necesario aplicar `thresholds.json` o recalibrar los umbrales sobre un conjunto propio para uso en produccion.
- El rendimiento en ingles GoEmotions con umbrales ajustados (0,494) es inferior al de los modelos especializados en ingles (0,519-0,538), por lo que en entornos solo ingleses puede no ser la opcion mas adecuada.
- El modelo hereda los sesgos de su base mmBERT-small y de los datos de entrenamiento, especialmente de comentarios de Reddit en ingles, lo que puede introducir sesgos culturales, de genero o de registro en el etiquetado de otros idiomas.
- Los datos de BRIGHTER proceden de textos escritos en cada idioma (no traducidos), pero el entrenamiento multilingue se apoya en un derivado de GoEmotions; la cobertura y calidad de las etiquetas en los 36 idiomas puede no ser homogenea, y la model card no detalla el desglose por idioma.
- Es un clasificador discriminativo: no genera texto, no admite tool calling ni razonamiento multi-paso, y no debe usarse como generador.
- Los textos con sarcasmo, ironia o emociones mixtas pueden producir etiquetas ambiguas o "neutral" incorrectas; la salida multietiqueta mitiga pero no elimina el problema.
- La licencia Apache-2.0 permite uso comercial, pero es necesario conservar los avisos de licencia y de los modelos base involucrados (mmBERT-small tambien Apache-2.0, segun la model card).
- El hecho de que la cuantizacion int8 rebaje la fidelidad al 98,7 % en 448 textos significa que un 1,3 % de las entradas puede cambiar de etiqueta frente a fp32; en escenarios sensibles conviene validar con fp32.
- No se han publicado datos de latencia, throughput ni longitud maxima de contexto en la informacion disponible; probablemente limitaciones de longitud de entrada heredadas de ModernBERT no esten documentadas en este README.

## Enlaces
- Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-emotions-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Version base (308M): https://huggingface.co/Horizon-Labs/multilingual-emotions-base
- Version de emociones basicas: https://huggingface.co/Horizon-Labs/multilingual-basic-emotions-base
- Demo en el navegador: https://huggingface.co/spaces/Horizon-Labs/multilingual-emotions
- Dataset GoEmotions: https://huggingface.co/datasets/google-research-datasets/go_emotions
- Dataset multilingue del autor: https://huggingface.co/datasets/Horizon-Labs/go-emotions-multilingual
- Conjunto de evaluacion BRIGHTER: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
- Modelo GoEmotions de referencia (ingles): https://huggingface.co/SamLowe/roberta-base-go_emotions
- Alternativa multilingue: https://huggingface.co/AnasAlokla/multilingual_go_emotions
- Modelo de 7 emociones en ingles: https://huggingface.co/j-hartmann/emotion-english-distilroberta-base
- Modelo XLM: https://huggingface.co/MilaNLProc/xlm-emo-t
