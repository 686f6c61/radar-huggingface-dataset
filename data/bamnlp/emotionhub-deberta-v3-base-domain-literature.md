# bamnlp/emotionhub-deberta-v3-base-domain-literature

## Resumen

El modelo `bamnlp/emotionhub-deberta-v3-base-domain-literature` es un clasificador de emociones multi-etiqueta especializado en el dominio literario, desarrollado por BamNLP (Universidad de Bamberg) dentro del proyecto emotionanalysis.de. Se construye mediante fine-tuning del modelo base `microsoft/deberta-v3-base` y predice, para un texto en ingles, una probabilidad independiente para cada una de ocho categorias: anger, disgust, fear, joy, sadness, surprise, trust y none.

El modelo resuelve el problema de la deteccion de emociones en textos narrativos y literarios, donde las emociones pueden ser multiples, solapadas y atribuidas a distintos experimentadores. Frente a clasificadores de emocion genericos entrenados en redes sociales, este modelo se ha ajustado especificamente sobre el corpus REMAN (Kim y Klinger, 2018), anotado con roles semanticos de emocion en literatura.

Con 184 millones de parametros y pesos en float16, es un modelo compacto y desplegable en hardware modesto. Su licencia CC BY 4.0 y su integracion con la libreria transformers lo hacen adecuado para pipelines de analisis textual, aunque su macro-F1 de validacion (0.487) y su unico idioma soportado (ingles) acotan su alcance.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3), clasificacion de secuencias multi-etiqueta |
| Parametros totales | 184.428.296 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (maximo de DeBERTa-v3; el ejemplo de uso trunca a 256) |
| Tipos de cuantizacion | no disponible (pesos publicados en float16) |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-base`, un encoder transformer con atencion desenredada (disentangled attention) y embeddings de posicion relativos, al que se anade una cabeza de clasificacion con una salida por etiqueta y activacion sigmoide. Al ser multi-etiqueta, cada emocion recibe una probabilidad independiente en lugar de una distribucion softmax unica.

El ajuste fino se realizo sobre el corpus REMAN en su variante de experimentador, anotado con roles semanticos de emocion en literatura (Kim y Klinger, COLING 2018), utilizando la semilla 13. La model card no detalla el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO, algo esperable en un clasificador supervisado. El autor publica umbrales de decision ajustados por etiqueta (anger 0.20, disgust 0.60, fear 0.60, joy 0.50, sadness 0.20, surprise 0.40, trust 0.20, none 0.10) almacenados en `card.json`.

## Capacidades

- Clasificacion de emociones multi-etiqueta en ingles: devuelve una probabilidad por cada una de las ocho etiquetas (anger, disgust, fear, joy, sadness, surprise, trust, none).
- Deteccion de emociones solapadas: varias emociones pueden activarse simultaneamente en un mismo texto.
- Umbrales de decision ajustados por etiqueta, configurables a traves de `card.json`.
- Fallback a la emocion mas probable cuando ninguna supera su umbral.
- Analisis de textos literarios y narrativos con atribucion de emocion a experimentadores.
- Integracion nativa con la libreria transformers y con text-embeddings-inference (endpoints compatibles).
- No soporta tool calling, funciones de agente, vision ni audio: es un clasificador, no un modelo generativo.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Analisis de sentimiento emocional en corpus literarios: clasificar pasajes de novelas o relatos para estudiar la evolucion emocional de personajes, aprovechando el ajuste especifico sobre REMAN y la atribucion a experimentadores.
- Investigacion en humanidades digitales: procesar grandes colecciones de textos narrativos para cuantificar la distribucion de emociones y comparar autores, generos o epocas.
- Moderacion de contenido en foros de escritura creativa: detectar emociones negativas intensas (anger, fear, sadness) en textos enviados por usuarios para activar revision humana.
- Enriquecimiento de metadatos editoriales: etiquetar automaticamente resenas, sinopsis o extractos con emociones dominantes para sistemas de recomendacion de libros.
- Analisis de resenas de productos culturales (libros, peliculas, series): extraer perfiles emocionales multi-etiqueta de opiniones textuales en ingles.
- Pipeline de analisis de experiencia de usuario en textos narrativos: procesar transcripciones o relatos de usuarios para identificar emociones mixtas en estudios cualitativos.
- Deteccion de emociones en textos educativos o creativos: apoyar plataformas de escritura con retroalimentacion sobre la carga emocional de un texto.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation macro-F1 | 0.487 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparaciones con otros clasificadores de emociones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.4 GB en float16 (184 M de parametros), y en torno a 0.8 GB en float32.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100.
- Cabe holgadamente en GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para lotes pequenos.
- Opciones de despliegue: transformers (referencia), text-embeddings-inference (endpoints compatibles), ONNX Runtime y servidores de inferencia compatibles con modelos de clasificacion.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera alta throughput en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-domain-literature | 184 M | 512 | Clasificacion multi-etiqueta de emociones (literatura) | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184 M | 512 | Modelo base encoder | MIT | Hugging Face |
| Clasificadores de emocion genericos (p. ej. basados en RoBERTa) | ~125-355 M | 512 | Clasificacion de emociones | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo con otros clasificadores de emociones en la informacion proporcionada.

## Limitaciones y advertencias

- Macro-F1 de validacion moderado (0.487): el rendimiento por emocion puede ser desigual y algunas etiquetas pueden tener baja precision o recall.
- Entrenado unicamente en ingles; no se garantiza su comportamiento en castellano ni en otros idiomas.
- Dominio acotado a literatura: su rendimiento puede degradarse en textos de redes sociales, conversaciones o dominios tecnicos.
- Riesgo de clasificaciones erroneas en textos ambiguos o ironicos; los umbrales ajustados mitigan pero no eliminan los falsos positivos.
- No es un modelo generativo: no produce texto ni razonamiento; solo probabilidades por etiqueta.
- Licencia CC BY 4.0: permite uso comercial con atribucion; ademas, la model card pide citar los papers de los corpus de entrenamiento (REMAN, Kim y Klinger 2018).
- Los umbrales de decision estan calibrados para este modelo y corpus; reutilizarlos con otros datos requiere validacion.
- No se documentan sesgos especificos, pero al derivarse de un corpus literario puede reflejar los sesgos de genero, cultura o epoca de dicho corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-domain-literature
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Datasets (incluye REMAN en formato unificado): https://www.emotionanalysis.de/datasets/#reman@experiencer
- Paper REMAN (Kim y Klinger, COLING 2018): https://aclanthology.org/C18-1114/
