# abdullah-7/camelbert-sentiment-onnx

## Resumen

`abdullah-7/camelbert-sentiment-onnx` es una exportación a ONNX en cuantización int8 del modelo `CAMeL-Lab/bert-base-arabic-camelbert-mix-sentiment`, un clasificador de sentimientos en árabe basado en BERT desarrollado originalmente por el laboratorio CAMeL de la Universidad de Nueva York en Abu Dabi. El modelo original se construye sobre la arquitectura CAMeLBERT-Mix, un BERT base preentrenado con una mezcla de variedades del árabe (árabe moderno estándar, dialectos y árabe clásico), lo que le permite manejar texto árabe de registros muy diversos.

Esta versión concreta está pensada para su uso con `transformers.js`, la librería de inferencia en JavaScript/Browser de Hugging Face. Al convertir los pesos a ONNX int8 y empaquetarlos en un repositorio de 0,1 GB, se reduce drásticamente la huella de memoria respecto al modelo original, habilitando inferencia de análisis de sentimiento en navegador, Node.js o entornos edge sin GPU. Es relevante para desarrolladores que necesitan clasificación de sentimiento en árabe en aplicaciones web del lado del cliente o en entornos con restricciones de recursos.

El repositorio no tiene descargas ni likes y fue creado el 27 de diciembre de 2026, por lo que no hay evidencia de adopción en la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (familia CAMeLBERT-Mix), transformer encoder |
| Parametros totales | No disponible en la ficha (modelo base BERT-base; el original CAMeLBERT-Mix es de tamaño base, ~110M parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (BERT base suele admitir 512 tokens, pero no se especifica) |
| Tipos de cuantizacion | ONNX int8 |
| Idiomas soportados | Árabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es una exportación directamente derivada de `CAMeL-Lab/bert-base-arabic-camelbert-mix-sentiment`, que a su vez se basa en CAMeLBERT-Mix, un modelo BERT-base entrenado con un corpus mixto de árabe moderno estándar, dialectos árabes y árabe clásico. La tarea es clasificación de sentimiento (text-classification). Esta versión concreta no aporta entrenamiento adicional documentado en la model card; simplemente aplica conversión a ONNX y cuantización int8. No se dispone de información sobre el dataset de fine-tuning de sentimiento, número de tokens, técnicas de RLHF ni innovaciones técnicas en la model card proporcionada.

El proceso de conversión a ONNX int8 es la principal modificación respecto al modelo base: reduce el peso del repositorio a 0,1 GB y permite inferencia con `transformers.js` en entornos JavaScript sin necesidad de Python, ideal para navegador o servidores Node.js.

## Capacidades

- Clasificación de sentimiento en texto árabe (polaridad positiva, negativa o neutra, según el conjunto de etiquetas del modelo base).
- Manejo de texto árabe en múltiples variedades (MSA, dialectos, clásico) gracias al preentrenamiento CAMeLBERT-Mix.
- Ejecución en navegador o Node.js mediante `transformers.js` con pesos ONNX.
- Inferencia en CPU o entornos sin GPU thanks a la cuantización int8.
- No se documentan capacidades de generación, tool calling, agentes, razonamiento multi-paso ni multimodalidad.

## Casos de uso

- Análisis de sentimiento en reseñas de productos en árabe: el modelo puede clasificar opiniones de clientes en plataformas de comercio electrónico en tiempo real desde el navegador, sin enviar datos a un servidor, gracias a la inferencia ONNX local.
- Moderación de comentarios en redes sociales árabes: clasificar automáticamente la polaridad de comentarios y priorizar los negativos para revisión humana, usando la velocidad de inferencia int8 en CPU.
- Monitorización de reputación de marca: procesar menciones en árabe de medios y foros y agregar el sentimiento por tema, con despliegue en servidor Node.js usando `transformers.js`.
- Aplicaciones web del lado del cliente: integrar el clasificador en una SPA o extensión de navegador para análisis de sentimiento en tiempo real sin backend, aprovechando el formato ONNX cuantizado.
- Procesamiento de encuestas y feedback ciudadano en árabe: clasificar respuestas abiertas en formularios para detectar quejas o satisfacción, en pipelines batch ligeros.
- Investigación sociolingüística: analizar corpus árabes de diferentes dialectos y comparar la polaridad detectada por región o registro, usando el modelo como componente de clasificación reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; con pesos ONNX int8 el modelo cabe en RAM de un navegador o dispositivo móvil (repositorio de 0,1 GB).
- GPU recomendadas: no aplica; el modelo está pensado para ejecución en CPU.
- Cabe en consumer GPU: sí, aunque no es necesario; en CPU moderna la inferencia es rápida para textos cortos.
- Opciones de despliegue: `transformers.js` (navegador, Node.js), posiblemente ONNX Runtime en Python u otros entornos si se dispone del grafo ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `abdullah-7/camelbert-sentiment-onnx` | No disponible (base ~110M) | No disponible | Apache 2.0 | Hugging Face, ONNX int8 |
| `CAMeL-Lab/bert-base-arabic-camelbert-mix-sentiment` | ~110M | No disponible | Apache 2.0 (según model card original) | Hugging Face (PyTorch) |
| `aubmindlab/bert-base-arabertv02` | ~110M | No disponible | No disponible | Hugging Face (modelo base general, no específico de sentimiento) |

## Limitaciones y advertencias

- El modelo está entrenado solo para árabe; no es fiable en otros idiomas.
- La cuantización int8 a ONNX puede degradar ligeramente la precisión respecto al modelo original en PyTorch.
- No hay información sobre el conjunto de etiquetas exacto ni sobre sesgos del modelo en la model card proporcionada.
- Riesgo de alucinación: no aplica a un clasificador, pero puede asignar etiquetas erróneas en textos sarcásticos, ambiguos o de dominio muy específico.
- Repositorio sin descargas ni validación comunitaria; no hay garantías de calidad de la conversión ONNX.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base original debe respetar su propia licencia y términos (verificar en CAMeL-Lab).
- No hay documentación sobre el contexto máximo soportado en la versión ONNX; textos largos podrían requerir truncado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdullah-7/camelbert-sentiment-onnx
- Modelo base: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix-sentiment
- Repositorio CAMeL Lab: no disponible en la información proporcionada
