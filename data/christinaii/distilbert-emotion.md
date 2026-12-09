# christinaii/distilbert-emotion

## Resumen

`distilbert-emotion` es un modelo de clasificación de texto en inglés desarrollado por el usuario de Hugging Face `christinaii` como parte de una asignatura de fundamentos de inteligencia artificial (el autor lo identifica como un trabajo académico). Se trata de un ajuste fino de `distilbert-base-uncased` sobre la tarea de detección de emociones en textos cortos de Twitter, con seis clases de salida: `sadness`, `joy`, `love`, `anger`, `fear` y `surprise`.

El modelo resuelve un problema acotado de clasificación multiclase: asignar una emoción dominante a una frase en inglés. Con 66,9 millones de parámetros, es un modelo ligero pensado para inferencia rápida y despliegue en CPU o GPU de consumo, no para generación de texto ni razonamiento. Su relevancia es fundamentalmente práctica: sirve como componente de análisis de sentimiento a nivel de emoción en pipelines de monitorización de opiniones, moderación o investigación académica.

La información publicada es escasa: la model card está redactada en chino e inglés, no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, y el repositorio no tiene descargas ni interacciones en el momento de la consulta. Los pesos están en formato safetensors y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilación de BERT-base) |
| Parametros totales | 66.958.086 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; DistilBERT-base admite hasta 512 tokens de entrada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin versiones GGUF/ONNX oficiales) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un transformer encoder de 6 capas y 66 millones de parámetros obtenido por destilación de BERT-base. Sobre esa base se añade una cabeza de clasificación de secuencia con seis etiquetas de emoción. La model card indica que el ajuste fino empleó AdamW con `weight_decay=0.01` y remite a un archivo `training_config.json` del repositorio para el resto de hiperparámetros, que no se detallan en el texto publicado.

El dataset de ajuste es `emotion` (identificado en la model card como CARER emotion), un conjunto de tuits etiquetados con seis emociones. No se especifica el número de ejemplos de entrenamiento, la composición por clase, la longitud de las secuencias ni si hubo etapas de validación cruzada o búsqueda de hiperparámetros más allá de la mención al archivo de configuración. Tampoco se documenta ningún proceso de RLHF, DPO ni técnicas de decodificación especulativa, algo coherente con un modelo de clasificación y no de generación.

## Capacidades

- Clasificación de texto en inglés en seis emociones: `sadness`, `joy`, `love`, `anger`, `fear` y `surprise`.
- Salida de una única etiqueta por secuencia de entrada (clasificación multiclase de una sola etiqueta, no multietiqueta).
- Integración directa con la librería `transformers` mediante `pipeline("text-classification", ...)`.
- Procesamiento de frases cortas y textos de longitud media dentro del límite de 512 tokens de DistilBERT.
- No soporta tool calling, function calling, razonamiento multi-paso, generación de texto, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada: solo se declara inglés; el tokenizador `uncased` no está entrenado para otros idiomas.

## Casos de uso

- Monitorización de opiniones en redes sociales: clasificar tuits o comentarios en tiempo real por emoción dominante para detectar picos de ira, miedo o alegría asociados a un evento o producto.
- Moderación de comunidades: priorizar la revisión humana de mensajes clasificados como `anger` o `fear` en foros y chats, usando el modelo como filtro de primera pasada de bajo coste.
- Análisis de encuestas abiertas: procesar respuestas de texto libre en inglés y agregar la distribución emocional por segmento de usuarios o por pregunta.
- Investigación en psicología computacional: etiquetar corpus de textos cortos para estudios de afecto y emoción, aprovechando el tamaño reducido del modelo para ejecutarlo en CPU.
- Enrutamiento en atención al cliente: derivar conversaciones hacia agentes especializados según la emoción detectada en el primer mensaje del usuario.
- Clasificación por lotes en pipelines de datos: procesar grandes volúmenes de textos en inglés con throughput alto gracias a los 66,9 millones de parámetros y la posibilidad de ejecución en CPU.
- Componente de features en sistemas mayores: usar las representaciones o la etiqueta emocional como señal adicional en un sistema de recomendación o de análisis de reputación de marca.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son las métricas del propio ajuste fino sobre el dataset `emotion`:

| Conjunto | Accuracy | Weighted F1 |
|---|---|---|
| Validación (2000 ejemplos) | 0,9430 | 0,9428 |
| Test (2000 ejemplos) | 0,9265 | 0,9264 |

No se han publicado comparaciones con otros modelos (BERT-base, RoBERTa, DeBERTa, etc.) ni resultados en benchmarks estándar como MMLU o GLUE en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,27 GB solo para pesos (66,9 M de parámetros × 4 bytes), más activaciones y overhead del runtime; en la práctica cabe holgadamente en cualquier GPU con 1-2 GB libres.
- En fp16 la huella de pesos baja a unos 0,13 GB; el modelo es viable en CPU para lotes pequeños.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4090, etc.) e incluso iGPU o CPU para volúmenes moderados; no requiere A100 ni H100.
- Despliegue: `transformers` con `pipeline`, `optimum` para exportación a ONNX, o `torch.compile` para acelerar inferencia; no hay versiones GGUF ni Ollama publicadas oficialmente.
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, se espera un throughput alto en lotes, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `christinaii/distilbert-emotion` | 66,9 M | 512 tokens (límite de DistilBERT) | Clasificación de emociones (6 clases) | Apache 2.0 | Hugging Face, sin descargas registradas |
| `bhadresh-savani/distilbert-base-uncased-emotion` | ~67 M | 512 tokens | Clasificación de emociones (6 clases) | Apache 2.0 | Hugging Face, ampliamente usado |
| `j-hartmann/emotion-english-distilroberta-base` | ~82 M | 512 tokens | Clasificación de emociones (7 clases) | MIT | Hugging Face, muy popular |
| `finiteautomata/bertweet-base-emotion-analysis` | ~110 M | 128 tokens | Clasificación de emociones | MIT | Hugging Face |

Las cifras de rendimiento de los modelos alternativos no se han incluido porque no están disponibles en la información proporcionada; la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Entrenado exclusivamente con tuits en inglés: el dominio de aplicación está sesgado hacia lenguaje informal, abreviaturas y jerga de redes sociales; el rendimiento en texto formal o de otros dominios no está documentado.
- No soporta otros idiomas: aplicar el modelo a textos en castellano u otras lenguas producirá clasificaciones poco fiables.
- Clasificación de una sola etiqueta: no modela emociones mixtas ni intensidad; una frase con alegría y miedo simultáneos se reducirá a una única clase.
- Riesgo de sesgo: el dataset de tuits puede reflejar desequilibrios demográficos, culturales y de género presentes en la plataforma; no se documenta ningún análisis de sesgo.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos en la clasificación, especialmente en textos ambiguos o irónicos.
- Sin métricas de calibración ni análisis de errores publicados: las cifras de accuracy y F1 corresponden a un único split de 2000 ejemplos y no se acompañan de intervalos de confianza.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo procede de un trabajo académico sin mantenimiento declarado.
- El repositorio no registra descargas ni validación externa, por lo que no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/christinaii/distilbert-emotion
- Dataset `emotion` referenciado: https://huggingface.co/datasets/emotion
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Documentación de DistilBERT: https://huggingface.co/docs/transformers/model_doc/distilbert
