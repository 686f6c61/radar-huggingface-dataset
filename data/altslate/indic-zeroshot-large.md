# altslate/indic-zeroshot-large

## Resumen

indic-zeroshot-large es un clasificador de texto zero-shot para lenguas de la India, hinglish e ingles, desarrollado por altslate. Se trata de un fine-tuning del modelo bge-m3-zeroshot-v2.0 (568M parametros) sobre datos en lenguas indicas, y resuelve el problema de clasificar textos en idiomas como hindi, bengali, tamil, telugu, kannada, malayalam, marathi, gujarati, punyabi, oriya, assames y urdu sin necesidad de reentrenar el modelo para cada nuevo conjunto de etiquetas. El usuario proporciona el texto y las etiquetas candidatas en ingles, y el modelo devuelve una puntuacion para cada etiqueta mediante el pipeline estandar `zero-shot-classification` de Hugging Face.

El modelo es relevante para casos de atencion al cliente y analisis de conversaciones en el contexto indio, donde la mezcla de idiomas (hinglish) y la diversidad linguistica complican el uso de clasificadores entrenados solo en ingles. Con 567.756.802 parametros y un repositorio de 5,9 GB, esta construido sobre una arquitectura transformer XLM-RoBERTa con una tabla de embeddings de 250.000 tokens. La licencia es MIT, lo que facilita su uso comercial.

La propia model card advierte de que un modelo competidor, Horizon-Labs/multilingual-zeroshot-large, obtiene mejores resultados en sus propias pruebas (0,894 frente a 0,863 en la metrica principal), por lo que el autor recomienda preferir ese modelo salvo en casos concretos de temas en assames y gujarati. Esta ficha recoge tanto las capacidades del modelo como sus limitaciones comparativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (XLM-RoBERTa, base bge-m3-zeroshot-v2.0) |
| Parametros totales | 567.756.802 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, int8 dinamico (ONNX) |
| Idiomas soportados | hi, bn, ta, te, kn, ml, mr, gu, pa, or, as, ur, en (mas hinglish) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura de bge-m3-zeroshot-v2.0, un transformer XLM-RoBERTa de 568M parametros con una tabla de embeddings de 250.000 tokens. Se ha fine-tuneado sobre datos en lenguas indicas para la tarea de inferencia de lenguaje natural (NLI), que es la base del enfoque zero-shot: el modelo evalua si una hipotesis generada a partir de una etiqueta candidata se sigue del texto de entrada (entailment frente a not_entailment). Los indices de salida son 0 para `entailment` y 1 para `not_entailment`, igual que en el modelo base.

Los datos de entrenamiento anadidos son texto abierto de la web (licencia ODC-By) y mensajes sinteticos, etiquetados por un modelo con licencia MIT. No se utilizaron datos de test ni para el entrenamiento ni para la seleccion del checkpoint; la seleccion se hizo sobre splits de desarrollo separados. No se especifica el numero de tokens de entrenamiento ni si hubo RLHF o DPO. La innovacion principal es el fine-tuning multilingue orientado a lenguas indicas y hinglish, manteniendo la compatibilidad con el pipeline estandar de Hugging Face y ofreciendo versiones ONNX optimizadas para CPU.

## Capacidades

- Clasificacion de texto zero-shot: asigna puntuaciones a etiquetas candidatas en ingles para textos en lenguas indicas, hinglish e ingles sin reentrenamiento.
- Clasificacion de intencion en llamadas de atencion al cliente (intent), con resultados de 0,953 en el conjunto de llamadas indicas.
- Deteccion de emocion del interlocutor (emotion), con 0,901 en llamadas indicas.
- Clasificacion del tipo de llamada (call type), con 0,936 en llamadas indicas.
- Clasificacion de temas (topics) sobre el conjunto SIB-200 en 12 lenguas indicas, con 0,796 de precision media.
- Analisis de sentimiento, con 0,905 en 12 lenguas (aunque inferior al modelo base en esta tarea).
- Soporte de hinglish: 0,908 en llamadas hinglish y 0,956 en el modelo competidor comparable.
- Compatibilidad con el pipeline `zero-shot-classification` de transformers y con ONNX Runtime y transformers.js.
- No dispone de tool calling, function calling, capacidades de agente, vision ni audio; es un modelo exclusivamente de clasificacion de texto.

## Casos de uso

- Clasificacion de tickets de atencion al cliente en lenguas indicas: el modelo permite etiquetar automaticamente consultas en hindi, tamil, telugu, etc. con categorias como "refund delay", "new connection" o "password reset" sin entrenar un clasificador especifico, usando la plantilla "The caller is calling about {}.".
- Enrutamiento de llamadas por intencion: en un centro de contacto, el modelo puntua la intencion del cliente (0,953 de precision en llamadas indicas) para dirigir la llamada al departamento adecuado en tiempo real, con la plantilla "The caller is calling about {}.".
- Deteccion de emocion para priorizacion: clasificar si el cliente esta "angry", "happy", "confused" o "calm" (0,901 en llamadas indicas) permite priorizar casos de clientes enfadados y activar protocolos de escalado.
- Analisis de sentimiento en resenas y redes sociales: aunque el modelo es inferior al base en sentimiento (0,905 frente a 0,943), sigue siendo util para monitorizar opiniones en 12 lenguas indicas con etiquetas como "positive", "negative" o "neutral".
- Clasificacion de temas en contenido multilingue: usar SIB-200 topics para etiquetar articulos, posts o mensajes en assames, gujarati, hindi, malayalam, etc., con la plantilla "This text is about {}.".
- Procesamiento de hinglish en soporte tecnico: el modelo maneja mezclas de hindi e ingles (0,908 en llamadas hinglish), adecuado para chats de soporte donde los usuarios escriben en hinglish.
- Despliegue en CPU con ONNX: la version int8 dinamica (1,36 GB) procesa un texto en 81 ms con 8 hilos en CPU ARM, lo que permite integrar la clasificacion en servicios sin GPU.
- Clasificacion de tipo de llamada para analitica: etiquetar llamadas como "complaint", "inquiry" o "technical support" (0,936 en llamadas indicas) para generar informes de volumen por categoria.

## Benchmarks y rendimiento

Los resultados son precision de etiqueta unica en los splits de TEST, promediados sobre SIB-200 topics (12 lenguas indicas) y llamadas de atencion al cliente (9 lenguas indicas). La metrica MAIN es la media de SIB-200 Indic y calls Indic.

| Modelo | Tamano | SIB-200 Indic (12) | SIB-200 en | calls Indic (9) | calls Hinglish | calls en | sentiment (12) | MAIN |
|---|---|---|---|---|---|---|---|---|
| Horizon-Labs/multilingual-zeroshot-large | 568M | 0,821 | 0,853 | 0,967 | 0,956 | 1,000 | 0,942 | 0,894 |
| indic-zeroshot-large | 568M | 0,796 | 0,838 | 0,930 | 0,908 | 0,954 | 0,905 | 0,863 |
| bge-m3-zeroshot-v2.0 | 568M | 0,770 | 0,819 | 0,844 | 0,793 | 0,939 | 0,943 | 0,807 |
| xlm-roberta-large-xnli | 560M | 0,513 | 0,593 | 0,702 | 0,701 | 0,723 | 0,849 | 0,607 |
| Horizon-Labs/multilingual-zeroshot-base | 308M | 0,680 | 0,863 | 0,870 | 0,959 | 1,000 | 0,901 | 0,775 |
| indic-zeroshot-base (version 2) | 308M | 0,650 | 0,843 | 0,854 | 0,904 | 0,954 | 0,836 | 0,752 |

Resultados por tarea en llamadas indicas: intencion 0,953 frente a 0,926 de bge-m3-zeroshot-v2.0; emocion 0,901 frente a 0,729; tipo de llamada 0,936 frente a 0,870. En hinglish, 0,908 frente a 0,793. En ingles, topics 0,838 frente a 0,819 y calls 0,954 frente a 0,939. El modelo es peor en sentimiento en las 12 lenguas (0,905 frente a 0,943) y ligeramente inferior en topics SIB-200 en bengali, oriya y urdu, empatado en telugu.

Rendimiento ONNX (CPU ARM, 8 hilos, NVIDIA GB10):

| Archivo | Tamano | Misma etiqueta que PyTorch | Precision dev | Tiempo CPU por texto |
|---|---|---|---|---|
| PyTorch fp32 | no disponible | no disponible | 0,842 | no disponible |
| onnx/model.onnx (fp32) | 2,27 GB | 100% | 0,842 | 232 ms |
| onnx/model_fp16.onnx | 1,14 GB | 99,5% | 0,845 | 334 ms |
| onnx/model_quantized.onnx (int8) | 1,36 GB | 96,3% | 0,842 | 81 ms |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,3 GB para los pesos mas activaciones; en fp16, aproximadamente 1,2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; A100, H100 o RTX 4090 para mayor throughput en lotes grandes.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 (8 GB) o superiores, e incluso en GPUs con 4 GB en fp16.
- Opciones de despliegue: transformers con pipeline `zero-shot-classification`, ONNX Runtime (fp32, fp16, int8), transformers.js para navegador (no recomendado por el tamano de la tabla de embeddings, superior a 400 MB incluso cuantizado).
- Latencia y throughput: en CPU ARM con 8 hilos, 81 ms por texto con int8, 232 ms con fp32 y 334 ms con fp16; no se dispone de datos de latencia en GPU.
- Para navegador, el autor recomienda usar indic-zeroshot-base en lugar de este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MAIN | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Horizon-Labs/multilingual-zeroshot-large | 568M | no disponible | 0,894 | Apache-2.0 | Hugging Face |
| indic-zeroshot-large | 568M | no disponible | 0,863 | MIT | Hugging Face |
| bge-m3-zeroshot-v2.0 | 568M | no disponible | 0,807 | MIT | Hugging Face |
| xlm-roberta-large-xnli | 560M | no disponible | 0,607 | MIT | Hugging Face |
| Horizon-Labs/multilingual-zeroshot-base | 308M | no disponible | 0,775 | Apache-2.0 | Hugging Face |
| indic-zeroshot-base (version 2) | 308M | no disponible | 0,752 | MIT | Hugging Face |

El modelo competidor directo es Horizon-Labs/multilingual-zeroshot-large, que supera a indic-zeroshot-large en la metrica principal (0,894 frente a 0,863), en intencion (0,970 frente a 0,953), emocion (0,949 frente a 0,901), tipo de llamada (0,979 frente a 0,936), sentimiento (0,942 frente a 0,905), hinglish e ingles. indic-zeroshot-large solo esta por delante en temas SIB-200 en assames (0,779 frente a 0,735) y gujarati (0,824 frente a 0,814), y empatado en temas hindi y llamadas malayalam. Frente a bge-m3-zeroshot-v2.0, indic-zeroshot-large mejora en todas las tareas de llamadas indicas y en hinglish, pero empeora en sentimiento. Frente a xlm-roberta-large-xnli, la mejora es sustancial en todas las metricas.

## Limitaciones y advertencias

- El autor recomienda preferir Horizon-Labs/multilingual-zeroshot-large, que obtiene mejores resultados en sus propias pruebas (0,894 frente a 0,863 en MAIN).
- Peor rendimiento en sentimiento que el modelo base en las 12 lenguas (0,905 frente a 0,943), por lo que no es adecuado para tareas de analisis de sentimiento donde se requiera maxima precision.
- Ligeramente inferior a bge-m3-zeroshot-v2.0 en topics SIB-200 en bengali, oriya y urdu, y empatado en telugu.
- Las etiquetas y plantillas deben escribirse en ingles, incluso para texto en lenguas indicas; usar etiquetas en otros idiomas puede degradar el rendimiento.
- La eleccion de la plantilla de hipotesis afecta a los resultados; se debe escoger una plantilla adecuada a la tarea ("This text is about {}.", "The caller sounds {}.", etc.).
- No se dispone de informacion sobre sesgos especificos, riesgo de alucinacion (es un clasificador, no un generador) ni limitaciones de contexto mas alla de las arquitectonicas del modelo base.
- El modelo no soporta tool calling, agentes, vision ni audio; su unico uso es la clasificacion de texto.
- La tabla de embeddings de 250.000 tokens impide obtener versiones cuantizadas por debajo de aproximadamente 400 MB, lo que limita su uso en navegador; para ese caso se recomienda indic-zeroshot-base.
- Licencia MIT: permite uso comercial, pero se debe conservar el aviso de copyright y la atribucion correspondiente.
- El modelo fue creado y actualizado en diciembre de 2026 segun los metadatos del Hub; verificar la vigencia de los resultados y la disponibilidad de los modelos comparados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-zeroshot-large
- Modelo base: https://huggingface.co/MoritzLaurer/bge-m3-zeroshot-v2.0
- Modelo competidor recomendado por el autor: https://huggingface.co/Horizon-Labs/multilingual-zeroshot-large
- Modelo base pequeno competidor: https://huggingface.co/Horizon-Labs/multilingual-zeroshot-base
- Version base del propio autor: https://huggingface.co/altslate/indic-zeroshot-base
- No se han proporcionado enlaces a papers, blogs, repositorios o demos adicionales en la informacion disponible.
