# japan-opendata/ja-error-detect-v1

## Resumen

ja-error-detect-v1 es un modelo de clasificación de tokens (token classification) especializado en la detección de errores en texto japonés, desarrollado por Japan Open Data Lab dentro de su serie de componentes de IA para japonés. Se basa en el modelo BERT japonés de Tohoku NLP (tohoku-nlp/bert-base-japanese-v3) y su función es señalar los fragmentos (spans) sospechosos de contener un error, sin proponer correcciones. Está pensado como pieza de un pipeline de corrección: actúa como filtro previo que alimenta a una herramienta de proofreading o a un sistema de asistencia de escritura.

El modelo detecta seis tipos de error: sustitución de partículas, conversión errónea de homófonos, errores en okurigana, sustitución por kanji de forma similar, omisión de caracteres y caracteres sobrantes. No trata como error el dialecto, las diferencias de estilo ni las expresiones coloquiales. Con 110,6 millones de parámetros y una arquitectura BERT base, es un componente ligero que puede ejecutarse en CPU.

Su relevancia radica en la combinación de un modelo pequeño con un rendimiento medido sobre un conjunto de test sellado de 5.000 ejemplos, con F1 de 0,8674 en coincidencia exacta de spans de error, y en la inclusión de una versión ONNX con paridad de predicción verificada frente a PyTorch. La licencia Apache 2.0 y el tamaño reducido lo hacen apto para integración en productos de corrección de texto en japonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder) para token classification |
| Parametros totales | 110.618.883 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (BERT base, típicamente 512 tokens) |
| Tipos de cuantizacion | no disponible (se distribuye FP32; ONNX en FP32) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (onnx/model.onnx, FP32) |

## Arquitectura y entrenamiento

El modelo es un BERT base japonés (tohoku-nlp/bert-base-japanese-v3) adaptado a clasificación de tokens con etiquetas de error. La salida es una distribución de probabilidad por token, donde la etiqueta 0 corresponde a "normal" (O) y el resto a tipos de error; la probabilidad de error por token se calcula como 1 menos la probabilidad de la etiqueta normal. La agregación de tokens en spans se realiza con un umbral de 0,5 por token y un filtro posterior de media de probabilidad mayor o igual a 0,80, fijado en el conjunto de desarrollo y empaquetado en inference_config.json.

Los datos de entrenamiento son sintéticos: se tomaron frases de FineWeb-2 en japonés (licencia ODC-By 1.0) y se les inyectaron programáticamente los seis tipos de error. El autor advierte que los números obtenidos sobre datos sintéticos probablemente bajen en corpus de errores reales. No se menciona en la información disponible el uso de RLHF, DPO ni un proceso de ajuste fino adicional más allá del entrenamiento supervisado de token classification. La versión ONNX (FP32) mantiene predicciones idénticas a PyTorch en 200 ejemplos de desarrollo y 200 del test sellado.

## Capacidades

- Detección de spans de error en texto japonés en seis categorías: sustitución de partículas, homófonos mal convertidos, okurigana, kanji de forma similar, caracteres omitidos y caracteres sobrantes.
- Clasificación de tokens a nivel de carácter con offsets, lo que permite mapear cada predicción a posiciones exactas del texto original.
- Salida de probabilidad por token, lo que permite ajustar el umbral de decisión según la aplicación (el autor fija 0,80 sobre la media del span).
- Ejecución en CPU con latencia aproximada de 20 ms por frase media en un Core i7-11700F.
- Inferencia en ONNX con paridad verificada frente a PyTorch.
- No genera correcciones ni texto nuevo: solo señala ubicaciones sospechosas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo discriminativo, no generativo.
- Capacidad multilingüe limitada al japonés.

## Casos de uso

- Filtro previo en herramientas de corrección: el modelo detecta spans sospechosos y los pasa a un corrector o a un revisor humano, reduciendo el volumen de texto que requiere revisión manual.
- Asistencia de escritura en editores: integrado como subrayado de advertencia en tiempo real, con la latencia de CPU de unos 20 ms por frase que permite respuesta interactiva.
- Control de calidad en pipelines de generación de contenido: comprobar textos generados o traducidos al japonés antes de publicarlos, señalando homófonos y okurigana mal formados.
- Procesamiento por lotes de documentación: ejecutar el modelo ONNX sobre grandes volúmenes de texto en servidores sin GPU para priorizar qué documentos revisar.
- Detección de erratas en datos de entrada: validar formularios o textos enviados por usuarios y marcar posibles omisiones o caracteres sobrantes.
- Componente en sistemas de corrección de OCR: señalar sustituciones por kanji de forma similar, un tipo de error frecuente en la transcripción de imágenes.
- Preprocesado para anotación: usar las detecciones como sugerencias iniciales en herramientas de anotación de corpus de errores, acelerando el etiquetado humano.
- Moderación de calidad editorial: aplicar la detección sobre artículos antes de su publicación para reducir errores de partículas y homófonos en textos de producción.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test sellado de 5.000 ejemplos, con umbral fijado previamente en el conjunto de desarrollo:

| Metrica | Valor |
|---|---|
| Coincidencia exacta de spans de error: Precision | 0,9094 |
| Coincidencia exacta de spans de error: Recall | 0,8291 |
| Coincidencia exacta de spans de error: F1 | 0,8674 |
| F1 por tipo: okurigana | 0,9573 |
| F1 por tipo: kanji de forma similar | 0,9285 |
| F1 por tipo: partículas | 0,8880 |
| F1 por tipo: omisión de caracteres | 0,8596 |
| F1 por tipo: homófonos | 0,8436 |
| F1 por tipo: caracteres sobrantes | 0,7686 |
| Falsos positivos reales (por 1.000 caracteres) | 0,2538 |
| Falsos positivos reales (por frase) | 1,20 % |

El autor indica que de los 65 spans detectados en frases consideradas normales, 29 resultaron ser errores reales presentes en el texto original y solo 36 fueron falsos positivos genuinos. No se han publicado comparaciones con otros modelos de detección de errores en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 para los 110,6 millones de parámetros; no requiere GPU.
- GPU recomendadas: cualquier GPU consumer es suficiente; el modelo está diseñado para ejecutarse en CPU.
- Cabe en cualquier GPU consumer (GTX 1060 o superior) y en CPU sin problemas.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime para la versión onnx/model.onnx, y cualquier servidor compatible con modelos de token classification de Hugging Face.
- Latencia: aproximadamente 20 ms por frase media en CPU (Core i7-11700F) con la versión ONNX en FP32.
- Throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| japan-opendata/ja-error-detect-v1 | 110,6 M | no disponible | Detección de errores en japonés | Apache 2.0 | Hugging Face |
| tohoku-nlp/bert-base-japanese-v3 | no disponible | no disponible | Modelo base japonés (encoder) | no disponible | Hugging Face |
| Correctores generativos japoneses (p. ej. basados en LLM) | variable (miles de millones) | variable | Corrección y reescritura | variable | variable |

No se dispone en la información proporcionada de resultados de benchmarks comparables con otros modelos de detección de errores en japonés, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- El entrenamiento es sintético (errores inyectados sobre FineWeb-2 en japonés); el autor advierte que el rendimiento en corpus de errores reales será inferior al reportado.
- El tipo de error peor detectado son los caracteres sobrantes (F1 0,7686); los homófonos también presentan dificultad por depender del contexto.
- Los falsos positivos se concentran en partículas correctas mal juzgadas, palabras extranjeras en katakana y nombres propios; en textos con muchos nombres propios la sobredetección aumenta.
- El modelo solo señala candidatos a error; la decisión final debe tomarla una persona o una lógica de corrección posterior.
- Solo soporta japonés; no está entrenado para otros idiomas.
- No genera correcciones ni texto, por lo que no sustituye a un corrector generativo.
- La longitud de contexto no está documentada; al derivar de BERT base, es probable que esté limitada a 512 tokens, aunque no se confirma.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de licencia y atribución correspondientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/japan-opendata/ja-error-detect-v1
- Página del modelo en el sitio del autor: https://jpopendata.jp/models/ja-error-detect-v1/
- Demo en navegador: https://huggingface.co/spaces/japan-opendata/ja-error-detect-demo
- Perfil del autor en Hugging Face: https://huggingface.co/japan-opendata
- Sitio de Japan Open Data Lab: https://jpopendata.jp/
- Página de modelos de la serie: https://jpopendata.jp/models/
- Modelo base: https://huggingface.co/tohoku-nlp/bert-base-japanese-v3
