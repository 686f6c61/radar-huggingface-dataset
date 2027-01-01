# IteraCompute/InternVL2-2B-MXFP4

## Resumen

InternVL2-2B-MXFP4 es una cuantización de solo pesos (weight-only) en formato OCP MXFP4 (W4A16) mediante la librería `compressed-tensors`, publicada por IteraCompute sobre el modelo base OpenGVLab/InternVL2-2B. Se trata de un modelo de visión y lenguaje (VLM) de 2B parámetros orientado a tareas image-text-to-text, con un backbone de lenguaje InternLM2 y un codificador visual InternViT, distribuido bajo licencia MIT.

La propuesta principal es la reducción de huella en memoria: el artefacto pasa de 4,11 GiB en BF16 a 1,78 GiB (-56,6%), lo que permite apuntar a una única GPU de consumo o edge con 4 GB de VRAM. La cuantización es "architecture-aware": se cuantizan 121 matrices lineales (0,84 GiB empaquetados) y se preservan en BF16/FP32 nativo 0,94 GiB correspondientes a módulos sensibles (codificador de visión `vision_model.*`, conector `mlp1.*`, cabeza de salida `language_model.output`, embeddings y normalizaciones).

Es relevante ahora porque demuestra que un VLM abierto de 2B con licencia permisiva puede desplegarse en hardware muy modesto usando formatos FP4 estandarizados (OCP MXFP4) y soporte de vLLM, sin recurrir a cuantizaciones propietarias. No obstante, el autor no publica métricas de precisión a nivel de tarea: la única validación declarada es de reconstrucción de pesos (SQNR).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: codificador visual InternViT + conector MLP + backbone de lenguaje InternLM2 (transformer) |
| Parametros totales | 2B (denominación del modelo base; recuento exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 (OCP MXFP4, W4A16) en 121 matrices lineales; módulos sensibles en BF16/FP32 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (1 shard, 1,9 GB de repositorio), `compressed-tensors`, compatible con vLLM |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de OpenGVLab/InternVL2-2B: un codificador visual InternViT para procesar imágenes, un conector MLP (`mlp1.*`) que proyecta las representaciones visuales al espacio del modelo de lenguaje y un backbone de lenguaje InternLM2 que genera la respuesta multimodal. El pipeline declarado es `image-text-to-text`, con soporte conversacional.

Esta variante no ha sido reentrenada ni afinada: es una cuantización de solo pesos sobre una revisión fijada del modelo base (`e4f6747bd20f139e637642c6a058c6bd00b36919`). No se proporciona información sobre tokens de entrenamiento, composición del dataset ni si el modelo original utilizó RLHF o DPO. La innovación técnica destacable es el esquema de protección por arquitectura: se cuantiza a FP4 únicamente una selección de matrices lineales y se conservan en precisión nativa los módulos identificados como sensibles, lo que se traduce en una SQNR media de reconstrucción de pesos de 19,032 dB (mínima de 18,85 dB, equivalente a un RMSE del 11,18%).

## Capacidades

- Generación de texto e inferencia multimodal de tipo imagen-texto-a-texto (descripciones, preguntas y respuestas sobre imágenes).
- Comprensión de imágenes en conversaciones multi-turno.
- Capacidades conversacionales heredadas del modelo base.
- Extensión de características (`feature-extraction` declarada en los tags).
- Idiomas: inglés y chino.
- Despliegue integrado con vLLM y `transformers` (código personalizado, `custom_code`).
- No se declara soporte explícito de tool calling, agentes, audio o modo de razonamiento en la información disponible.

## Casos de uso

- Asistente de accesibilidad en dispositivo: el modelo puede describir imágenes y responder preguntas sobre ellas en una GPU de consumo de 4 GB, gracias a su huella de 1,78 GiB en MXFP4, lo que permite ejecución local sin conexión.
- Clasificación y extracción de información de documentos escaneados: en pipelines de digitalización, el modelo puede recibir una imagen de factura o formulario y devolver campos estructurados como texto, reduciendo costes de anotación.
- Moderación de contenido visual en sistemas de atención al cliente: con una ventana de 4 GB de VRAM por instancia, se pueden levantar varias réplicas para revisar imágenes enviadas por usuarios.
- Prototipado de aplicaciones de preguntas y respuestas sobre imágenes: en investigación, el modelo sirve como baseline ligero para comparar arquitecturas VLM sin requerir GPUs de centro de datos.
- Sistemas embebidos y edge: en robótica o dispositivos IoT con GPU integrada, el modelo cabe en memoria y permite tareas de descripción visual del entorno.
- Generación de descripciones para catálogos y etiquetado semiautomático: el modelo puede procesar lotes de imágenes de producto y producir captions en inglés o chino para revisiones humanas posteriores.
- Uso como extractor de características visuales: integrado en un pipeline de búsqueda o recuperación, el modelo puede generar embeddings de imágenes para indexación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor declara únicamente métricas de reconstrucción de pesos: SQNR media de 19,032 dB (mínima 18,85 dB, RMSE equivalente de 11,18%) y verificación de integridad estructural con ausencia de valores NaN/Inf. No se afirma ninguna mejora ni degradación de precisión a nivel de tarea respecto al modelo base OpenGVLab/InternVL2-2B.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso cuantizado ocupa 1,78 GiB (1,92 GB); con activaciones y KV cache, un despliegue mínimo puede caber en una GPU de 4 GB.
- GPU recomendadas: objetivo declarado, 1x 4 GB GPU de consumo o edge; también apto para GPUs de mayor capacidad (RTX 4090, A100, H100) sin problema.
- Cabe en GPU de consumo: sí, en GPUs de 4 GB o superiores.
- Opciones de despliegue: vLLM (soporte declarado para `compressed-tensors`), biblioteca `transformers` con `trust_remote_code` habilitado por el uso de código personalizado.
- Latencia y throughput estimados: no disponible.
- Nota: las métricas de velocidad dependerán del soporte de MXFP4 en la GPU y en la versión de vLLM utilizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InternVL2-2B-MXFP4 | 2B | No disponible | MXFP4 (W4A16), 1,78 GiB | MIT | Hugging Face (IteraCompute) |
| OpenGVLab/InternVL2-2B | 2B | No disponible | BF16 nativo, 4,11 GiB | MIT | Hugging Face (OpenGVLab) |
| IteraCompute/InternVL2-2B-NVFP4 | 2B | No disponible | NVFP4 | MIT | Hugging Face (IteraCompute) |

La comparativa se limita a las variantes del propio modelo base identificadas en la información disponible; no se dispone de datos comparativos de rendimiento con modelos de otros autores.

## Limitaciones y advertencias

- No se han publicado evaluaciones de precisión a nivel de tarea tras la cuantización; el autor recomienda ejecutar una evaluación sobre el hardware objetivo antes de usar el modelo en producción.
- La cuantización a FP4 introduce pérdida de información: la SQNR media de 19,032 dB (RMSE del 11,18%) indica una reconstrucción imperfecta de los pesos, lo que puede degradar tareas sensibles de visión o generación.
- Riesgo de alucinación inherente a los modelos de lenguaje de 2B parámetros; se recomienda validación humana en producciones críticas.
- Idiomas limitados a inglés y chino; no se declara soporte para castellano.
- La longitud de contexto no está documentada en la información disponible.
- Requiere `trust_remote_code` en `transformers` y compatibilidad con `compressed-tensors` en vLLM para el despliegue.
- Licencia MIT heredada del modelo base; permite uso comercial, pero se debe conservar el aviso de copyright.
- El soporte de MXFP4 en el motor de inferencia y en la GPU determina el rendimiento real; sin él, el modelo se ejecutará mediante fallback y con menor velocidad.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/InternVL2-2B-MXFP4
- Modelo base: https://huggingface.co/OpenGVLab/InternVL2-2B
- Variante NVFP4: https://huggingface.co/IteraCompute/InternVL2-2B-NVFP4
- Hub de IteraCompute: https://huggingface.co/IteraCompute
- Formato compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Plataforma de la empresa: https://iteracompute.com/
- Catálogo de modelos: https://iteracompute.com/models/
- Documentación de API: https://iteracompute.com/docs.html
- IteraBot Desktop: https://iteracompute.com/harness/
