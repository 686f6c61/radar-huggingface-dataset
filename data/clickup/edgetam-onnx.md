# clickup/edgetam-onnx

## Resumen

EdgeTAM ONNX es la exportación a formato ONNX en precisión fp32 del modelo EdgeTAM de Meta, un sistema de segmentación de imágenes guiado por prompts (puntos) que genera máscaras de objetos. El modelo original fue presentado en el paper "EdgeTAM: On-Device Track Anything Model" (CVPR 2025) por C. Zhou et al., y esta versión concreta ha sido exportada por la comunidad onnx-community a partir del checkpoint yonigozlan/EdgeTAM-hf y redistribuida por ClickUp.

El repositorio clickup/edgetam-onnx no introduce cambios en los ficheros: se trata de una copia byte a byte de la revisión 9c77c7bff7fd0f3079585fa17af7f730ddc531ed de onnx-community/EdgeTAM-ONNX. ClickUp la mantiene para que la funcionalidad Erase de su Creative Studio (plugin `@time-loop/scene-studio-plugin-erase`) no dependa de un repositorio que no controla.

La relevancia de esta ficha es doble: por un lado documenta un modelo de segmentación ligero orientado a dispositivos (EdgeTAM está diseñado para ejecutarse en el borde); por otro, ilustra un patrón de gobernanza de dependencias en producción, donde una empresa replica artefactos de terceros para fijar versiones y hashes verificables. El tamaño total de los pesos ronda los 40 MB, lo que permite inferencia en entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (encoder de imagen) + prompt encoder y mask decoder de tipo SAM, exportados como dos grafos ONNX independientes |
| Parametros totales | no disponible (los pesos ocupan ~40,5 MB en fp32, lo que sugiere del orden de 10 M de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 1 x 3 x 1024 x 1024) |
| Tipos de cuantizacion | solo fp32 en este repositorio; el repositorio de origen contiene otras precisiones no copiadas |
| Idiomas soportados | no disponible (modelo de segmentacion de imagenes, sin componente linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos `.onnx` con pesos externos en ficheros `.onnx_data`) |

## Arquitectura y entrenamiento

El modelo sigue el esquema de Segment Anything (SAM) dividido en dos grafos ONNX. El primero es el vision encoder: recibe una imagen redimensionada a 1 x 3 x 1024 x 1024 con normalización ImageNet y produce tres embeddings. El segundo agrupa el prompt encoder y el mask decoder: recibe puntos dentro del cuadrado de 1024 con una etiqueta por punto y devuelve tres máscaras de 256 x 256 como logits junto con su IoU predicha.

EdgeTAM se presenta en el paper como un modelo "On-Device Track Anything", es decir, una variante de SAM optimizada para ejecución en dispositivos con recursos limitados y para seguimiento temporal de objetos en vídeo. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente a segmentación). Tampoco se documentan innovaciones adicionales más allá de la propia arquitectura EdgeTAM descrita en el paper.

## Capacidades

- Segmentación de imágenes guiada por puntos: dado un clic (o varios) sobre una imagen, genera la máscara del objeto correspondiente.
- Generación de múltiples máscaras candidatas (tres) con puntuación IoU predicha para seleccionar la mejor.
- Segmentación interactiva: permite refinar el resultado añadiendo puntos positivos o negativos.
- Base para seguimiento de objetos en vídeo (track anything) según el diseño original de EdgeTAM.
- Ejecución en el borde: el tamaño reducido de los pesos facilita despliegue en dispositivos con poca memoria.
- Integración con pipelines ONNX Runtime y transformers.js (formato de exportación compatible).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Borrado de objetos en editores creativos: es exactamente el uso que le da ClickUp en su Creative Studio; el usuario hace clic sobre un objeto y el modelo devuelve la máscara que se usa para eliminarlo o rellenarlo.
- Herramientas de recorte automático: en aplicaciones de retoque fotográfico, el modelo permite seleccionar sujetos con un solo clic en lugar de trazar contornos manualmente.
- Anotación de datasets de visión: acelera el etiquetado semiautomático de imágenes para entrenar otros modelos de detección o segmentación.
- Segmentación en navegador: gracias al formato ONNX y a su tamaño (~40 MB), puede ejecutarse con transformers.js en el cliente sin enviar imágenes a un servidor.
- Aplicaciones móviles o de borde: su diseño on-device permite integrarlo en apps que requieren privacidad (procesamiento local de imágenes) o funcionamiento sin conexión.
- Seguimiento de objetos en vídeo: combinado con lógica de tracking, sirve para mantener la máscara de un objeto a lo largo de fotogramas en herramientas de edición o análisis.
- Preprocesado en pipelines de visión por computador: generar máscaras como paso previo a tareas de inpainting, composición o análisis de escenas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los pesos fp32 suman aproximadamente 40,5 MB, por lo que el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, iGPU y cualquier GPU consumer (RTX 3060, RTX 4090, etc.). En servidor, A100 o H100 son innecesarias para este tamaño.
- Cabe en consumer GPU: sí, en todas las gamas, incluidas GPUs integradas.
- Opciones de despliegue: ONNX Runtime (Python, C++, JS/Web), transformers.js en navegador, y cualquier runtime compatible con ONNX. No se documenta soporte nativo en vLLM, llama.cpp ni Ollama (no aplican a un modelo de segmentación).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EdgeTAM (este repositorio) | ~10 M (estimado por tamano de pesos) | Imagen 1024 x 1024 | Segmentacion guiada por puntos | Apache-2.0 | ONNX en HF |
| Segment Anything (SAM) de Meta | 91 M (ViT-B) a 636 M (ViT-H) | Imagen 1024 x 1024 | Segmentacion guiada por prompts | Apache-2.0 | Multiples formatos |
| MobileSAM | ~10 M | Imagen 1024 x 1024 | Segmentacion guiada por puntos | Apache-2.0 | Multiples formatos |
| SAM 2 | no disponible | Imagen y video | Segmentacion y tracking | Apache-2.0 | Multiples formatos |

La comparación cuantitativa de rendimiento entre estos modelos no está disponible en la información proporcionada; los datos de parámetros de las alternativas se incluyen como referencia orientativa de categoría.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en segmentación de imágenes; no genera texto, código ni mantiene conversaciones.
- La calidad de la máscara depende de la precisión de los puntos de entrada; objetos ambiguos o muy solapados pueden requerir refinamiento iterativo.
- No se documentan sesgos específicos, pero al ser un modelo entrenado con datos de imagen puede heredar sesgos de representación del dataset original (no detallado).
- Riesgo de máscaras incorrectas en imágenes fuera de distribución o con resoluciones muy distintas a la de entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda conservar la atribución a Meta y a onnx-community indicada en la model card.
- Este repositorio es una copia estática: no recibirá actualizaciones; para nuevas versiones hay que consultar el repositorio de origen onnx-community/EdgeTAM-ONNX.
- Solo se incluye la precisión fp32; si se necesita cuantización int8 o fp16, debe obtenerse del repositorio original.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto interno recién publicado más que un modelo de referencia para la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/clickup/edgetam-onnx
- Repositorio de origen (ONNX): https://huggingface.co/onnx-community/EdgeTAM-ONNX/tree/9c77c7bff7fd0f3079585fa17af7f730ddc531ed
- Modelo base en Hugging Face: https://huggingface.co/yonigozlan/EdgeTAM-hf
- Repositorio oficial de Meta: https://github.com/facebookresearch/EdgeTAM
- Paper: C. Zhou et al., "EdgeTAM: On-Device Track Anything Model", CVPR 2025
- ClickUp (empresa que redistribuye el modelo): https://clickup.com/
