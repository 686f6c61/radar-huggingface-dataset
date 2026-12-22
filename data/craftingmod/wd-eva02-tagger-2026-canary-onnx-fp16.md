# craftingmod/wd-eva02-tagger-2026-canary-onnx-fp16

## Resumen

`wd-eva02-tagger-2026-canary-onnx-fp16` es una conversión a ONNX en precisión FP16 del modelo `wd-eva02-tagger-2026-canary`, publicado por el usuario `craftingmod`. Se trata de un tagger basado en la arquitectura EVA-02 (ViT) orientado a la anotación automática de imágenes, presumiblemente con el vocabulario de etiquetas tipo WD (Danbooru), aunque la model card no lo detalla. El autor lo describe como una conversión sencilla pensada para GPUs de gama baja.

El repositorio ocupa 0,7 GB y se distribuye bajo licencia Apache 2.0. El modelo base pertenece a `ashen-sensored`, pero no se proporciona información sobre su entrenamiento, tamaño exacto de parámetros ni métricas. La relevancia práctica es limitada: se trata de un artefacto de conversión sin documentación técnica, sin descargas ni validación pública, y los resultados de búsqueda web no aportan información relacionada con el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EVA-02 (Vision Transformer), según el nombre del modelo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto de texto) |
| Tipos de cuantizacion | FP16 (ONNX) |
| Idiomas soportados | no disponible (modelo de visión, sin salida de texto libre) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP16) |

## Arquitectura y entrenamiento

El nombre indica una base EVA-02, un Vision Transformer preentrenado con enmascaramiento y destilación desde CLIP, adaptado aquí como tagger de imágenes. Sin embargo, no hay información en la model card sobre el número de parámetros, la resolución de entrada, el vocabulario de etiquetas, el dataset de entrenamiento ni si hubo ajuste fino supervisado o destilación.

La única innovación documentada es la conversión a ONNX FP16, que reduce el peso del repositorio a 0,7 GB y permite ejecución en GPUs con poca VRAM o en CPU con runtime ONNX. No se mencionan detalles de entrenamiento, RLHF, DPO ni técnicas de decodificación.

## Capacidades

- Anotación automática de imágenes mediante etiquetas (tagger), presumiblemente con vocabulario tipo WD/Danbooru.
- Inferencia en formato ONNX FP16, compatible con ONNX Runtime y otros runtimes ONNX.
- Ejecución en hardware de gama baja, según la propia model card.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo.
- No se documentan modos especiales (thinking, visión general, audio).

## Casos de uso

- Etiquetado masivo de datasets de imágenes: el modelo puede procesar lotes de imágenes y producir etiquetas automáticas para curar o filtrar colecciones, aprovechando el formato ONNX para integrarse en pipelines de datos.
- Moderación y clasificación de contenido visual: las etiquetas permiten filtrar imágenes por categorías (por ejemplo, contenido sensible) en sistemas de subida de usuarios.
- Búsqueda y recuperación de imágenes: las etiquetas generadas pueden indexarse en un motor de búsqueda para permitir consultas por atributos visuales.
- Preprocesado para entrenamiento de modelos generativos: el tagger puede generar captions o etiquetas de condicionamiento para datasets de difusión.
- Despliegue en entornos con recursos limitados: al ser ONNX FP16 de 0,7 GB, puede ejecutarse en GPUs consumer modestas o en CPU con ONNX Runtime, útil para servicios edge o prototipos.
- Automatización de flujos de trabajo en estudios de arte digital: clasificación de bibliotecas de imágenes por personajes, estilos o atributos para organización interna.
- Validación de pipelines de conversión: como artefacto de conversión, sirve para comparar la salida del modelo ONNX FP16 frente al modelo base y verificar fidelidad numérica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 0,7 GB en FP16, por lo que la inferencia requiere aproximadamente 1-2 GB de VRAM, dependiendo de la resolución de entrada y el tamaño de lote.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor sugiere GPUs de gama baja. No se especifican modelos concretos.
- Cabe en GPU consumer: sí, en tarjetas como GTX 1650, RTX 3050 o superiores; también es viable en CPU con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), posiblemente con proveedores CUDA o TensorRT; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wd-eva02-tagger-2026-canary-onnx-fp16 | no disponible | no aplica | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| ashen-sensored/wd-eva02-tagger-2026-canary (modelo base) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Otros taggers WD basados en EVA-02 | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Documentación mínima: la model card no describe el vocabulario de etiquetas, la resolución de entrada, el preprocesado necesario ni el formato de salida, lo que dificulta su uso en producción sin inspeccionar el grafo ONNX.
- Sin validación pública: 0 descargas y 0 likes; no hay evidencia de que la conversión FP16 preserve la precisión del modelo base.
- Riesgo de alucinación de etiquetas: como cualquier tagger, puede asignar etiquetas incorrectas o poco probables; no se documentan umbrales ni calibración.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no es posible evaluar sesgos de género, etnia o contenido.
- Licencia: Apache 2.0 permite uso comercial, pero se desconoce la licencia del modelo base y del dataset subyacente, lo que puede introducir restricciones adicionales.
- Sin soporte de texto ni multilingüismo: es un modelo de visión; no debe usarse para tareas de lenguaje.
- Los resultados de búsqueda web proporcionados no guardan relación con el modelo y no aportan información verificable.

## Enlaces

- Hugging Face: https://huggingface.co/craftingmod/wd-eva02-tagger-2026-canary-onnx-fp16
- Modelo base: https://huggingface.co/ashen-sensored/wd-eva02-tagger-2026-canary
- No se han encontrado otros enlaces relevantes (papers, blogs, repos, demos) en la información disponible.
