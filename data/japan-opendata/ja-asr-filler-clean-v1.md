# japan-opendata/ja-asr-filler-clean-v1

## Resumen

ja-asr-filler-clean-v1 es un modelo de clasificación de tokens (token-classification) desarrollado por Japan Open Data Lab dentro de su serie de componentes para IA en japonés. Su función es detectar y marcar en transcripciones de ASR japonés las disfluencias del habla: muletillas (えー, あー, そのー), repeticiones y la primera mitad abandonada de las autocorrecciones (言い直し), devolviendo los intervalos de caracteres que el sistema de posprocesado puede eliminar. El modelo no borra texto por sí mismo: solo identifica los tramos candidatos y su tipo.

Se construye sobre tohoku-nlp/bert-base-japanese-v3, un BERT base adaptado al japonés con 110,6 millones de parámetros, y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. El repositorio incluye pesos en safetensors y una exportación ONNX en FP32.

Su relevancia práctica reside en la limpieza de transcripciones antes de tareas posteriores de formato, como la restauración de puntuación que el mismo autor ofrece en ja-punct-restore-v1. Con 54 descargas y creado en noviembre de 2026, es un componente especializado y de nicho, no un modelo generativo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base), clasificación de tokens |
| Parametros totales | 110.621.959 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (ONNX incluido); INT8 no incluido |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder BERT base japonés (tohoku-nlp/bert-base-japanese-v3) con una cabeza de clasificación de tokens que etiqueta cada carácter o token con su tipo de disfluencia (muletilla, repetición, inicio abandonado de autocorrección) o con la clase "limpio". Al trabajar a nivel de carácter, devuelve intervalos que el consumidor aplica sobre el texto original.

El entrenamiento parte de texto público limpio: intervenciones de ruedas de prensa de la Digital Agency y legislación de e-Gov (PDL1.0), obras de la biblioteca Aozora sin derechos de autor en ortografía moderna, y frases coloquiales sintéticas. Las disfluencias se inyectan mediante reglas. La separación entre entrenamiento, validación y conjunto de test sellado se hizo por grupos de procedencia, con cero duplicados en la comprobación por pares. No se documenta el número de tokens de entrenamiento ni el uso de RLHF o DPO, algo esperable en un modelo de clasificación.

## Capacidades

- Detección de muletillas en transcripciones ASR japonesas, con retorno de intervalos de caracteres y tipo de disfluencia.
- Detección de repeticiones de palabras o fragmentos.
- Detección de la parte abandonada de autocorrecciones (el hablante empieza una frase, se interrumpe y la reformula).
- Salida a nivel de carácter que permite al sistema consumidor decidir qué eliminar y qué conservar.
- Inferencia en CPU eficiente: aproximadamente 29 ms por frase en la versión ONNX FP32.
- Exportación ONNX verificada: la salida coincide con PyTorch en todas las frases evaluadas.
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso; es un componente de posprocesado puro.

## Casos de uso

- Limpieza de transcripciones de reuniones: tras pasar el audio por un ASR japonés, el modelo marca muletillas y repeticiones para que un script elimine los tramos y entregue un acta legible.
- Pretratamiento antes de la restauración de puntuación: al eliminar disfluencias antes de aplicar ja-punct-restore-v1, se evita que el modelo de puntuación se confunda con fragmentos truncados.
- Subtitulado automático: en la generación de subtítulos para vídeo, la eliminación de muletillas reduce la longitud del texto y mejora la legibilidad en pantalla.
- Transcripción de entrevistas y grupos focales: permite conservar el contenido semántico mientras se descartan los arranques fallidos, útil en investigación cualitativa que requiere citas limpias.
- Pipeline de atención al cliente con ASR: en la transcripción de llamadas, el modelo limpia la salida antes de pasarla a un sistema de análisis de sentimiento o de resumen.
- Generación de corpus de entrenamiento: al filtrar disfluencias de grandes volúmenes de transcripciones, se produce texto más limpio para ajustar otros modelos de lenguaje en japonés.
- Herramienta de accesibilidad: para personas con dificultades de lectura, la eliminación de repeticiones y arranques fallidos hace más digerible la transcripción de contenido hablado.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Recall de eliminación de muletillas (test sellado, 2.000 frases) | 0,993 |
| Caracteres eliminados por error en texto limpio (por 1.000 caracteres) | 0,20 |
| Caracteres con significado eliminados por error en frases con disfluencias (por 1.000 caracteres) | 0,33 |
| Precisión en el tratamiento de autocorrecciones | 0,962 |
| Recall de eliminación de repeticiones | 0,769 |
| Coincidencia exacta en conjunto manual estilo ASR (80 frases) | 0,9375 |
| Falsos borrados en texto limpio del conjunto manual | 0 |
| Latencia por frase en CPU (ONNX FP32) | ~29 ms |

No se han publicado comparaciones con otros modelos de eliminación de disfluencias en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32, dado el tamaño de 110,6 millones de parámetros; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU con latencia de unos 29 ms por frase. Cualquier GPU moderna (RTX 3060 en adelante) reduce aún más la latencia.
- Cabe en GPU consumer: sí, en todas, incluidas las de gama baja.
- Opciones de despliegue: ONNX Runtime (recomendado, versión FP32 incluida), PyTorch con transformers, y servidores de inferencia compatibles con modelos de token-classification.
- Latencia y throughput: aproximadamente 29 ms por frase en CPU para la versión ONNX FP32; no se documenta throughput agregado ni cifras para GPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de eliminación de disfluencias en japonés en la documentación proporcionada. Como referencia estructural, el modelo base tohoku-nlp/bert-base-japanese-v3 es un BERT base japonés de 110 millones de parámetros bajo Apache 2.0, pero no realiza esta tarea de forma nativa. No disponible para una comparativa de rendimiento directa.

## Limitaciones y advertencias

- El recall de eliminación de repeticiones es notablemente inferior al de muletillas (0,769 frente a 0,993), por lo que algunas repeticiones permanecerán en el texto.
- Los datos de entrenamiento generan disfluencias mediante inyección sintética sobre texto limpio; la distribución de errores del ASR real puede diferir, y el rendimiento sobre ASR real solo está respaldado por un conjunto manual de 80 frases.
- El modelo devuelve intervalos pero no aplica la eliminación: el consumidor debe implementar la lógica de borrado, con el riesgo de errores en esa capa.
- Solo soporta japonés; no hay capacidades multilingües.
- No se incluye versión INT8, lo que limita optimizaciones de despliegue en entornos muy restringidos.
- Riesgo de falso borrado bajo: 0,20 caracteres por 1.000 en texto limpio y 0,33 por 1.000 en texto con disfluencias, pero no nulo; en dominios muy alejados del corpus de entrenamiento podría aumentar.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales, incluida la redistribución con atribución.
- No se documenta la longitud máxima de contexto, por lo que conviene validar el comportamiento con transcripciones muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/japan-opendata/ja-asr-filler-clean-v1
- Página del modelo en el sitio del autor: https://jpopendata.jp/models/ja-asr-filler-clean-v1/
- Demo en navegador (Hugging Face Spaces): https://huggingface.co/spaces/japan-opendata/ja-asr-filler-clean-demo
- Modelo en Kaggle: https://www.kaggle.com/models/japanopendatalab/ja-asr-filler-clean-v1
- Perfil del autor: https://huggingface.co/japan-opendata
- Modelo base: https://huggingface.co/tohoku-nlp/bert-base-japanese-v3
