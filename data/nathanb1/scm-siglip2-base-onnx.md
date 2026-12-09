# nathanb1/scm-siglip2-base-onnx

## Resumen

`nathanb1/scm-siglip2-base-onnx` es una exportación a formato ONNX del torreón de visión (vision tower) del modelo `google/siglip2-base-patch16-224`, desarrollado originalmente por Google. SigLIP 2 es la segunda generación de los encoders visión-lenguaje de Google, presentados en el paper arXiv:2502.14786 (Tschannen et al., 2025), y mejoran a los SigLIP originales en comprensión semántica, localización y características densas. Este repositorio concreto no contiene el modelo completo, sino únicamente la parte visual exportada a ONNX (opset 17) con salida `pooler_output`, pensada para ser consumida por la herramienta SCM mediante el comando `scm encoders pull`.

El interés de esta ficha es acotado: no se trata de un modelo generativo ni de un VLM completo, sino de un encoder visual empaquetado para inferencia portable. Resulta relevante para desarrolladores que necesiten extraer embeddings de imágenes en entornos sin PyTorch o con requisitos de despliegue ligeros (ONNX Runtime), o que integren SCM como gestor de encoders. El tamaño del repositorio es de aproximadamente 0,4 GB y la licencia es Apache-2.0, heredada del modelo fuente.

No se dispone de información sobre el pipeline declarado, los idiomas soportados ni métricas de uso (0 descargas, 0 likes en el momento de la consulta). La model card es mínima y se limita a documentar el origen, la revisión del modelo base y los ficheros incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de visión (ViT) exportado a ONNX; base del encoder SigLIP 2 con parches de 16x16 y resolución 224x224 |
| Parametros totales | No disponible en la información proporcionada (el modelo base SigLIP 2 base se sitúa en el rango de ~90M en el torreón de visión, dato no confirmado en esta ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (encoder de imágenes, no modelo de lenguaje); entrada de imagen 224x224 con parches de 16 |
| Tipos de cuantizacion | No disponible; el repositorio contiene `model.onnx` en precisión original de exportación (no se documenta cuantización) |
| Idiomas soportados | No disponible (el modelo base SigLIP 2 es multilingüe según el paper, pero esta exportación no declara idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17); fichero `model.onnx` y `manifest.json` con detalles de exportación y paridad |

## Arquitectura y entrenamiento

El repositorio es una exportación ONNX del torreón de visión de `google/siglip2-base-patch16-224`, un Vision Transformer con parches de 16x16 sobre imágenes de 224x224. La salida exportada es `pooler_output`, es decir, el embedding agregado de la imagen, no la secuencia completa de tokens visuales. El grafo se exporta en opset 17 de ONNX, lo que permite ejecutarlo con ONNX Runtime y otros runtimes compatibles sin dependencia de PyTorch.

No se documenta en esta ficha el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO u otras técnicas). Según el paper citado (arXiv:2502.14786), SigLIP 2 se entrena con objetivos de visión-lenguaje que mejoran la comprensión semántica y la localización respecto a SigLIP 1, pero los detalles concretos no se recogen en la información disponible. La innovación técnica de este repositorio es exclusivamente el empaquetado ONNX y la verificación de paridad declarada en `manifest.json`.

## Capacidades

- Extracción de embeddings de imágenes: genera un vector `pooler_output` por imagen de entrada, apto para búsqueda por similitud, clustering o clasificación con cabezas posteriores.
- Inferencia portable: al estar en ONNX (opset 17), puede ejecutarse con ONNX Runtime en CPU, GPU y entornos embebidos sin PyTorch.
- Integración con SCM: diseñado para el flujo `scm encoders pull`, lo que facilita su uso como encoder gestionado dentro de pipelines de SCM.
- No incluye el torreón de texto: al ser solo la parte visual, no realiza zero-shot classification por sí mismo; requiere un encoder de texto compatible (el del modelo base SigLIP 2) para tareas de alineación imagen-texto.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- Capacidades multilingües: no aplicables a esta exportación (el componente visual no procesa texto).

## Casos de uso

- Búsqueda visual por similitud: indexar un catálogo de imágenes extrayendo `pooler_output` con ONNX Runtime y comparar con embeddings de consultas mediante producto escalar o coseno; adecuado por el bajo coste de inferencia de un ViT base.
- Moderación de contenido visual: clasificar imágenes en categorías predefinidas entrenando una cabeza lineal sobre los embeddings extraídos, sin necesidad de reentrenar el encoder.
- Duplicados y near-duplicates: detectar imágenes repetidas o casi idénticas en grandes repositorios comparando embeddings, aprovechando la naturaleza densa del `pooler_output`.
- Preprocesado en pipelines de ML: usar el encoder como extractor de características congeladas para tareas downstream (detección, segmentación con cabezas adicionales) en entornos donde no se quiere desplegar PyTorch.
- Despliegue en edge o CPU: al ser ONNX, puede ejecutarse en servidores sin GPU o en dispositivos con ONNX Runtime, reduciendo dependencias y huella de memoria frente a la versión PyTorch.
- Integración en SCM: incorporar el encoder al gestor SCM para tareas internas de indexación o recuperación visual dentro de flujos ya basados en esa herramienta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa ~0,4 GB, por lo que la inferencia en FP32 requiere del orden de 1 GB o menos de memoria, incluyendo activaciones para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para lotes pequeños; RTX 3060/4060 en adelante son suficientes. Para alto throughput, A100 o H100 no son necesarias dado el tamaño del modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante, orientativo).
- Opciones de despliegue: ONNX Runtime (CPU y GPU), posible conversión a TensorRT o OpenVINO; no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros (vision tower) | Contexto / entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nathanb1/scm-siglip2-base-onnx | No disponible (base SigLIP 2) | Imagen 224x224, parches 16 | ONNX (opset 17) | Apache-2.0 | Hugging Face |
| google/siglip2-base-patch16-224 | No disponible en esta ficha | Imagen 224x224, parches 16 | PyTorch (safetensors) | Apache-2.0 | Hugging Face |
| openai/clip-vit-base-patch16 | ~86M (vision tower) | Imagen 224x224, parches 16 | PyTorch | MIT | Hugging Face |
| google/siglip-base-patch16-224 | ~93M (vision tower, orientativo) | Imagen 224x224, parches 16 | PyTorch | Apache-2.0 | Hugging Face |

La comparativa se limita a la categoría de encoders visión-lenguaje; los datos de parámetros de los modelos alternativos son orientativos y no se han verificado en la información proporcionada para esta ficha.

## Limitaciones y advertencias

- Es solo el torreón de visión: no realiza tareas imagen-texto por sí solo; requiere un encoder de texto compatible para zero-shot o retrieval multimodal.
- No es un modelo generativo: no admite prompts de texto, tool calling ni razonamiento.
- La model card no documenta sesgos del modelo base ni del proceso de exportación; se heredan los sesgos de SigLIP 2, no analizados aquí.
- Riesgo de alucinación: no aplica en sentido generativo, pero los embeddings pueden producir similitudes engañosas en dominios alejados de los datos de entrenamiento.
- No se declaran idiomas soportados ni limitaciones de contexto (no aplica al componente visual).
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del paper citado.
- El repositorio tiene 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación comunitaria de la paridad de la exportación más allá de lo declarado en `manifest.json`.
- La fecha de creación indicada (2026-12-03) es futura respecto a la fecha habitual de consulta; verificar la integridad del repositorio antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nathanb1/scm-siglip2-base-onnx
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-224
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Revisión del modelo base citada: `75de2d55ec2d0b4efc50b3e9ad70dba96a7b2fa2` (referencia interna del repositorio)
