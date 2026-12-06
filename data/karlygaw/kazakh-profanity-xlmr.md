# karlygaw/kazakh-profanity-xlmr

## Resumen

Kazakh-profanity-xlmr es un clasificador binario de texto especializado en la deteccion de lenguaje obsceno en kazajo, desarrollado por el autor independiente karlygaw. Se trata de un fine-tuning de XLM-RoBERTa-base sobre resenas reales del dataset KazSAnDRA (ISSAI), y resuelve un problema concreto: las herramientas de moderacion existentes estan mayoritariamente entrenadas para ingles o ruso, y no cubren bien el kazajo ni el cambio de codigo ruso-kazajo habitual en comentarios informales.

El modelo devuelve una etiqueta (0 = sin obscenidad, 1 = obscenidad presente) junto con la probabilidad asociada, aplicando un umbral de decision de 0,70 calibrado sobre el conjunto de validacion. Con 278 millones de parametros y una longitud maxima de 128 tokens, esta disenado para comentarios y resenas cortas, no para documentos largos.

Su relevancia practica es acotada pero clara: cubre un hueco linguistico poco atendido en moderacion de contenido, con licencia MIT y un coste de inferencia muy bajo. No obstante, el propio autor advierte que el conjunto de datos esta enriquecido artificialmente con obscenidades (33 % de positivos), por lo que el rendimiento en un flujo real de resenas sera sustancialmente peor en terminos de falsos positivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-base) con cabeza de clasificacion de secuencias |
| Parametros totales | 278.045.186 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128 tokens (max_len configurado en `inference_config.json`) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; compatible con cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | kazajo (kk), con manejo de obscenidades en ruso dentro de texto kazajo (code-switching) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Umbral de decision | 0,70 (calibrado en validacion) |
| Etiquetas | 0 = sin obscenidad, 1 = obscenidad presente |
| Tamano del repositorio | 1,1 GB |
| Libreria | transformers |
| Compatibilidad de despliegue | text-embeddings-inference, endpoints compatibles |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/xlm-roberta-base, un encoder transformer multilingue con 278 millones de parametros, al que se anade una cabeza de clasificacion binaria (`AutoModelForSequenceClassification`). El fine-tuning se realizo con AdamW, learning rate 2e-5, weight decay 0,01, 10 % de warm-up, batch size 32, 3 epocas, longitud maxima 128 y semilla 42, sobre una unica GPU T4.

Los datos proceden del dataset KazSAnDRA (resenas de aplicaciones, CC BY 4.0), que no incluye etiquetas de obscenidad. El autor genero las etiquetas mediante un lexico de raices obscenas, verificadas con una auditoria manual (60/60 de precision sobre una muestra aleatoria), y muestreo negativos del mismo dominio, incluyendo negativos dificiles. El conjunto final tiene 6.728 ejemplos (2.239 positivos, 4.489 negativos), divididos en 4.714 de entrenamiento, 1.015 de validacion y 999 de prueba. Todos los ejemplos son reales, ninguno sintetico. Como preprocesamiento, telefonos, enlaces, correos y menciones se sustituyen por `<PHONE>`, `<URL>`, `<EMAIL>` y `<USER>`.

La innovacion tecnica es limitada por diseno: no hay RLHF, DPO ni decodificacion especulativa, al tratarse de un clasificador. El aspecto mas cuidado es la construccion del conjunto de etiquetas y la calibracion del umbral sobre validacion, ademas del tratamiento explicito del code-switching ruso-kazajo.

## Capacidades

- Clasificacion binaria de obscenidad en texto kazajo corto (comentarios y resenas).
- Deteccion de obscenidades en ruso embebidas en texto kazajo (code-switching).
- Salida de probabilidad calibrada, lo que permite ajustar el umbral segun la politica de moderacion.
- Manejo de texto con telefonos, URLs, correos y menciones mediante tokens especiales de preprocesamiento.
- Inferencia rapida en CPU o GPU de gama baja gracias a su tamano (278 M de parametros) y a la longitud maxima de 128 tokens.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio: es exclusivamente un clasificador de texto.

## Casos de uso

- Moderacion de comentarios en plataformas kazajas: el modelo filtra comentarios y resenas antes de su publicacion, derivando los casos positivos a revision humana. Es adecuado por su bajo coste y su cobertura del cambio de codigo ruso-kazajo.
- Prefiltrado en colas de moderacion: con un umbral ajustable, se puede subir el umbral (por ejemplo, 0,85) para reducir falsos positivos y usar el modelo como primera etapa de un pipeline con revision manual posterior.
- Analisis de resenas de aplicaciones moviles: dado que el 99 % de los positivos del entrenamiento son resenas de apps, el modelo encaja bien en la monitorizacion de tiendas de aplicaciones en kazajo.
- Investigacion sociolinguistica: permite cuantificar la presencia de obscenidad y de code-switching ruso en corpus de resenas kazajas, siempre con validacion humana de los resultados.
- Enrutado de tickets de soporte: clasificar mensajes de usuarios para separar los que contienen lenguaje obsceno y priorizar su gestion por equipos especializados.
- Filtrado previo en datasets de entrenamiento: detectar y excluir ejemplos con obscenidad al construir corpus kazajos para otros modelos, con la cautela de que las etiquetas del propio modelo son ruidosas.
- Prototipado y demos: el Space publico y el bajo requisito de hardware permiten integrarlo rapidamente en pruebas de concepto de moderacion.

## Benchmarks y rendimiento

Resultados en el conjunto de prueba (n = 999, umbral 0,70, clase obscenidad):

| Metrica | Valor |
|---|---|
| Precision | 0,945 |
| Recall | 0,928 |
| F1 | 0,936 |

Matriz de confusion (filas reales, columnas predichas): TN 648, FP 18, FN 24, TP 309.

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en fp32 (coincide con el tamano del repositorio); menos de 1 GB en fp16 o int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entreno en una T4. Funciona tambien en CPU con latencia aceptable para lotes pequenos.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: transformers (`AutoModelForSequenceClassification`), text-embeddings-inference y endpoints compatibles; no se documenta soporte especifico para vLLM, llama.cpp u Ollama, que no son adecuados para este tipo de clasificador.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo y la longitud maxima de 128 tokens, se espera un throughput alto en GPU y moderado en CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones directas con otros clasificadores de obscenidad en kazajo en la informacion proporcionada. Como referencia estructural, el modelo se basa en XLM-RoBERTa-base (278 M de parametros, contexto de 512 tokens en su version original, licencia MIT), pero el fine-tuning limita la longitud efectiva a 128 tokens. No se conocen alternativas publicas equivalentes para kazajo con las que comparar parametros, contexto, rendimiento y licencia; por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias

- Las etiquetas se generaron con un lexico, por lo que son ruidosas y parcialmente circulares: parte de los "errores" del modelo son errores de etiqueta, y el modelo puede depender de las palabras del lexico.
- El conjunto de datos esta enriquecido con obscenidades (33 % de positivos); en un flujo real de resenas la obscenidad es mucho mas rara, por lo que cabe esperar muchos mas falsos positivos que los que sugiere la precision de prueba.
- Aproximadamente el 99 % de los positivos son resenas de aplicaciones; las resenas de productos fisicos estan apenas cubiertas.
- Rendimiento mas debil en escritura latina, letras estiradas y palabras poco frecuentes; el estilo de chat informal se aprende en parte como senal.
- Los insultos leves sin obscenidad se excluyeron del conjunto de datos, por lo que su comportamiento ante ellos es indefinido.
- Esta pensado para asistir a moderadores humanos, no para sustituirlos; se recomienda revision humana de los positivos.
- La licencia MIT permite uso comercial, pero el dataset de origen (KazSAnDRA) es CC BY 4.0 y debe atribuirse adecuadamente.
- Riesgo de alucinacion no aplica como tal al ser un clasificador, pero si existe riesgo de clasificaciones erroneas con alta confianza en dominios no cubiertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karlygaw/kazakh-profanity-xlmr
- Repositorio GitHub (codigo, notebooks, preparacion de datos y documentacion): https://github.com/karlygaw/kazakh-profanity
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/karlygaw/KazProSpace
- Dataset KazSAnDRA: https://huggingface.co/datasets/issai/kazsandra
- Modelo base XLM-RoBERTa: https://huggingface.co/FacebookAI/xlm-roberta-base
