# altslate/indic-zeroshot-base

## Resumen

indic-zeroshot-base es un clasificador de texto zero-shot para lenguas de la India, hinglish e ingles, desarrollado por altslate. Se trata de un modelo NLI (inferencia de lenguaje natural) de 308 millones de parametros construido sobre jhu-clsp/mmBERT-base, que se integra sin modificaciones en el pipeline `zero-shot-classification` de Hugging Face. El modelo permite clasificar texto en etiquetas arbitrarias escritas en ingles sin necesidad de fine-tuning: se le pasa un texto (en hindi, tamil, telugu, bengali, etc.) y una lista de etiquetas candidatas, y devuelve una puntuacion de entailment para cada una.

El modelo resuelve un problema concreto: la clasificacion de mensajes de atencion al cliente y lineas de llamada en lenguas indias, donde los modelos multilingues genericos rinden de forma irregular. Esta entrenado con destilacion a partir de indic-zeroshot-large (568M, licencia MIT) y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones.

Es relevante ahora porque la propia model card advierte de que Horizon-Labs/multilingual-zeroshot-base, del mismo tamano y modelo base, obtiene mejores resultados globales (0.775 frente a 0.752). Este modelo solo es superior en lineas de llamada en gujarati, kannada, malayo y telugu, y en deteccion de emocion del interlocutor (0.886). La version 2 (11 de diciembre) mejoro la puntuacion principal de 0.732 a 0.752 mediante destilacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base mmBERT-base) |
| Parametros totales | 307.531.778 (308M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16 (ONNX); int8 no publicado |
| Idiomas soportados | hi, bn, ta, te, kn, ml, mr, gu, pa, or, as, ur, en (12 lenguas indias + ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 y fp16) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT, construido sobre jhu-clsp/mmBERT-base, con 308M de parametros. Se formula como un modelo NLI: recibe un par (premisa, hipotesis) donde la hipotesis se genera a partir de la etiqueta candidata mediante una plantilla en ingles (por ejemplo, "The caller is calling about {}."), y produce dos logits: indice 0 = entailment, indice 1 = not_entailment. El pipeline `zero-shot-classification` de Hugging Face lo consume directamente sin adaptaciones.

El entrenamiento se realizo sobre texto abierto de la web (licencia ODC-By) y mensajes sinteticos, etiquetados por modelos con licencia MIT. La version 2 (11 de diciembre) se entreno con destilacion desde indic-zeroshot-large (568M, MIT), lo que elevo la puntuacion principal de test de 0.732 a 0.752 y la de intencion de 0.776 a 0.809. La model card afirma que no se uso dato de test ni para entrenar ni para seleccionar el checkpoint. La version 1 permanece accesible en la revision `6db9927`.

Una innovacion destacable es la correccion de un fallo de configuracion: antes del 11 de diciembre, el config carecia de `global_rope_theta` y `local_rope_theta`, por lo que transformers 4.x usaba un ajuste rotatorio incorrecto que alteraba aproximadamente el 17% de las predicciones. Tambien se corrigieron los ficheros de tokenizer para que carguen en 4.x, y se reexportaron los ONNX que estaban afectados por el mismo problema (cambiaban cerca del 9% de las etiquetas).

## Capacidades

- Clasificacion de texto zero-shot con etiquetas arbitrarias en ingles, sin fine-tuning.
- Deteccion de intencion en mensajes de atencion al cliente (reembolso, nueva conexion, restablecimiento de contrasena, etc.).
- Analisis de sentimiento y emocion del interlocutor (enfado, felicidad, confusion, calma).
- Clasificacion tematica (deportes, politica, salud, viajes) en lenguas indias.
- Procesamiento de hinglish (mezcla hindi-ingles) en lineas de llamada.
- Soporte de 12 lenguas indias mas ingles: hindi, bengali, tamil, telugu, kannada, malayo, marati, gujarati, punyabi, oriya, asames y urdu.
- Integracion directa con el pipeline `zero-shot-classification` de transformers 4.57 y 5.x con las mismas salidas.
- Exportacion ONNX para onnxruntime y transformers.js (ejecucion en navegador).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.

## Casos de uso

- Enrutamiento de tickets de atencion al cliente: clasificar mensajes entrantes en categorias como "refund delay", "new connection" o "password reset" usando etiquetas en ingles sobre texto en hindi o tamil. La ventana de contexto no esta documentada, pero el modelo esta disenado para lineas de llamada y mensajes cortos.
- Deteccion de emocion en centros de llamadas: puntuar cada transcripcion con etiquetas como "angry", "happy", "confused" o "calm" para priorizar casos con clientes enfadados. La model card reporta 0.886 en emocion del interlocutor, superior a bge-m3-zeroshot-v2.0 (0.729).
- Clasificacion tematica de noticias y contenido en lenguas indias: etiquetar articulos en tamil, telugu o bengali con temas como "sports", "politics", "health" o "travel" sin entrenar un clasificador por idioma.
- Moderacion de contenido en comunidades multilingues: identificar mensajes que encajan en categorias de riesgo definidas en ingles, aplicando el mismo modelo a 12 lenguas indias.
- Analisis de encuestas y feedback abierto: agrupar respuestas de usuarios en hindi, marati o gujarati en categorias predefinidas para informes de producto.
- Procesamiento en el navegador o en el borde: gracias a los ONNX fp16 (616 MB) y a transformers.js, se puede ejecutar clasificacion local sin enviar texto sensible a un servidor, util para datos de clientes en India.
- Clasificacion de intencion en asistentes de voz para lenguas indias: usar la plantilla "The caller is calling about {}." para distinguir consultas de facturacion, soporte tecnico o cancelacion.

## Benchmarks y rendimiento

Resultados de la model card sobre tests held-out, promediados sobre temas SIB-200 (12 lenguas indias) y lineas de llamada de clientes (9 lenguas indias):

| Modelo | Parametros | Puntuacion principal | Intencion | Sentimiento | Temas indicos | Hinglish | Ingles |
|---|---|---|---|---|---|---|---|
| indic-zeroshot-base (v2) | 308M | 0.752 | 0.809 | 0.836 | 0.650 | 0.904 | 0.954 |
| Horizon-Labs/multilingual-zeroshot-base | 308M | 0.775 | 0.852 | 0.901 | 0.680 | 0.959 | 1.000 |
| mDeBERTa-v3-base-xnli-multilingual-nli-2mil7 | 279M | 0.610 | no disponible | 0.881 | no disponible | no disponible | no disponible |
| xlm-roberta-large-xnli | 560M | 0.607 | no disponible | no disponible | no disponible | no disponible | no disponible |
| bge-m3-zeroshot-v2.0 | 568M | no disponible | 0.926 | no disponible | 0.770 | no disponible | no disponible |
| indic-zeroshot-large | 568M | 0.863 | no disponible | no disponible | no disponible | no disponible | no disponible |

En emocion del interlocutor, indic-zeroshot-base obtiene 0.886 (Horizon base 0.887, bge-m3-zeroshot-v2.0 0.729). En lineas de llamada en gujarati, kannada, malayo y telugu obtiene 0.824 de media frente a 0.802 de Horizon base. En temas indicos, bge-m3-zeroshot-v2.0 es superior (0.770).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB de pesos mas activaciones; en fp16, aproximadamente 616 MB.
- Cabe en cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.).
- GPU recomendadas para produccion: T4, L4, A10G, A100 o H100 para alto throughput; una RTX 4090 es sobredimensionada para este modelo.
- Despliegue: transformers (pipeline `zero-shot-classification`), onnxruntime (fp32 o fp16), transformers.js en navegador, y servidores de inferencia compatibles con modelos de clasificacion (TGI, vLLM para clasificacion si el backend lo soporta). No se documentan latencias ni throughput concretos.
- La version int8 no se publico porque cambiaba el 14% de las etiquetas y perdia 3 puntos de precision; el autor recomienda fp16, que coincide con PyTorch en el 99,6% de 565 textos de desarrollo (precision 0.802 frente a 0.801 en fp32).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| indic-zeroshot-base | 308M | no disponible | 0.752 | Apache-2.0 | Hugging Face, ONNX |
| Horizon-Labs/multilingual-zeroshot-base | 308M | no disponible | 0.775 | Apache-2.0 | Hugging Face |
| Horizon-Labs/multilingual-zeroshot-large | 568M | no disponible | 0.894 | no disponible | Hugging Face |
| indic-zeroshot-large | 568M | no disponible | 0.863 | MIT | Hugging Face |
| bge-m3-zeroshot-v2.0 | 568M | no disponible | no disponible (mejor en temas indicos e intencion) | no disponible | Hugging Face |
| mDeBERTa-v3-base-xnli-multilingual-nli-2mil7 | 279M | no disponible | 0.610 | no disponible | Hugging Face |

La model card recomienda Horizon-Labs/multilingual-zeroshot-base para la mayoria de usos por su mayor puntuacion global, y reserva este modelo para lineas de llamada en gujarati, kannada, malayo y telugu.

## Limitaciones y advertencias

- Rendimiento global inferior a Horizon-Labs/multilingual-zeroshot-base (0.752 frente a 0.775) y a indic-zeroshot-large (0.863); el propio autor recomienda el primero para la mayoria de casos.
- Las etiquetas y plantillas deben escribirse en ingles, incluso para texto en lenguas indias; usar etiquetas en hindi o tamil no esta soportado ni probado.
- La eleccion de plantilla afecta al resultado: el pipeline usa por defecto "This example is {}.", pero el modelo se entrena y evalua con plantillas especificas como "The caller is calling about {}." o "The caller sounds {}.".
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- La longitud de contexto no esta documentada; esta pensado para mensajes cortos y lineas de llamada, no para documentos largos.
- Riesgo de alucinacion de etiquetas: al ser un clasificador NLI, puede asignar puntuaciones altas a etiquetas semanticamente proximas aunque incorrectas; se recomienda calibrar umbrales con datos propios.
- La version int8 no esta disponible y degrada la precision (14% de etiquetas cambiadas, 3 puntos menos), lo que limita el despliegue en entornos con restricciones severas de memoria.
- Si se descargo el modelo antes del 11 de diciembre de 2026, hay que volver a descargarlo: el config y los ONNX tenian un ajuste rotatorio incorrecto que alteraba el 17% de las predicciones en transformers 4.x.
- Sesgos conocidos: no documentados en la model card; al entrenarse con texto web abierto y mensajes sinteticos, puede heredar sesgos de esos datos.
- Licencia Apache-2.0 permite uso comercial sin restricciones, pero el modelo base mmBERT-base y los datos ODC-By deben verificarse si se redistribuye.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-zeroshot-base
- Demo en el navegador: https://huggingface.co/spaces/altslate/indic-zeroshot
- Version large: https://huggingface.co/altslate/indic-zeroshot-large
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Alternativa recomendada por el autor: https://huggingface.co/Horizon-Labs/multilingual-zeroshot-base
- Alternativa large: https://huggingface.co/Horizon-Labs/multilingual-zeroshot-large
- Modelo NLI de referencia: https://huggingface.co/MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7
- Modelo NLI multilingue: https://huggingface.co/joeddav/xlm-roberta-large-xnli
- bge-m3-zeroshot-v2.0: https://huggingface.co/MoritzLaurer/bge-m3-zeroshot-v2.0
