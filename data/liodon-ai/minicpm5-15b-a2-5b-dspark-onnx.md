# liodon-ai/MiniCPM5-15B-A2.5B-DSpark-ONNX

## Resumen

MiniCPM5-15B-A2.5B-DSpark-ONNX es la exportación a formato ONNX del modelo openbmb/MiniCPM5-15B-A2.5B-DSpark, publicada por liodon-ai. Se trata de una conversión de pesos orientada a inferencia con ONNX Runtime, no de un modelo entrenado desde cero: el autor original del modelo base es openbmb, mientras que esta variante se limita a empaquetar los pesos en grafos ONNX con soporte de caché KV (past-key-value) para decodificación autorregresiva. El repositorio ocupa 6,2 GB e incluye tres variantes de precisión.

El nombre del modelo sugiere una arquitectura de mezcla de expertos (MoE) con 15B parámetros totales y 2,5B parámetros activos por token, aunque esta información no está confirmada en la model card del export. El tag `qwen3` presente en los metadatos apunta a que el modelo base emplea una arquitectura derivada de la familia Qwen3, y el tag `custom_code` indica que la carga requiere código personalizado más allá de la implementación estándar de Transformers.

La relevancia de esta ficha es práctica: ofrece una vía de despliegue del modelo base en entornos donde ONNX Runtime es preferible a PyTorch, como aplicaciones de borde, integraciones en C#/C++ o pipelines con aceleración por CPU o GPU mediante execution providers. Al no haber descargas ni likes, se trata de una publicación reciente y sin validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3 (tag `qwen3`), presumiblemente MoE segun nomenclatura del nombre; no confirmado en la model card |
| Parametros totales | 15B (segun nombre del modelo base) |
| Parametros activos | 2,5B (segun nombre del modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32, FP16 y INT8 dinamico (weight-only, sin calibracion) |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base) |
| Formato de pesos | ONNX (model.onnx, model_fp16.onnx, model_quantized.onnx) |

## Arquitectura y entrenamiento

La model card del export no documenta la arquitectura interna ni el proceso de entrenamiento del modelo base. Los metadatos indican que se trata de una exportacion realizada con `optimum.exporters.onnx` mediante `main_export` con la tarea `text-generation-with-past`, de modo que el grafo ONNX expone entradas y salidas de past-key-value para decodificacion autorregresiva con cache KV. El tag `qwen3` sugiere que el modelo base sigue la arquitectura de la familia Qwen3, y el nombre del modelo base (15B-A2.5B) sugiere una configuracion de mezcla de expertos con 2,5B parametros activos, aunque ninguno de estos extremos se detalla en la model card.

En cuanto al entrenamiento, no hay informacion sobre numero de tokens, composicion del dataset, fases de RLHF o DPO, ni innovaciones tecnicas especificas del modelo base. La unica informacion tecnica concreta del export es la cuantizacion: la variante `model_quantized.onnx` emplea INT8 dinamico con cuantizacion solo de pesos y sin calibracion, lo que reduce el tamano a 0,88 GB frente a los 3,50 GB del FP32 y los 1,84 GB del FP16.

## Capacidades

- Generacion de texto autoregresiva con cache KV, segun la tarea `text-generation-with-past` del export.
- Ejecucion en ONNX Runtime con distintos execution providers (CPU y GPU).
- Tres niveles de precision para adaptar el equilibrio entre calidad y recursos: FP32, FP16 e INT8 dinamico.
- Capacidades especificas del modelo base (razonamiento, codigo, matematicas, tool calling, agentes, multilingue) no documentadas en la model card del export.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Despliegue en aplicaciones .NET o C++: ONNX Runtime tiene bindings nativos para estos entornos, lo que permite integrar el modelo sin depender de Python ni de PyTorch en produccion.
- Inferencia en CPU sin GPU: la variante INT8 dinamico de 0,88 GB permite ejecutar el modelo en servidores sin acelerador, adecuado para tareas de generacion de texto con baja concurrencia.
- Aplicaciones de borde o embebidas: el tamano reducido de la variante cuantizada facilita el despliegue en dispositivos con memoria limitada, siempre que se valide la calidad de la cuantizacion.
- Servicios con aceleracion GPU via execution providers: la variante FP16 de 1,84 GB esta pensada para ejecucion en GPU mediante ONNX Runtime con CUDA o DirectML.
- Pipelines de procesamiento por lotes en Windows: el execution provider DirectML de ONNX Runtime permite usar GPUs de consumo en entornos Windows sin CUDA.
- Integracion en sistemas existentes con ONNX Runtime ya desplegado: equipos que ya usan ONNX Runtime para otros modelos pueden anadir este sin introducir una nueva pila de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB en FP32, 1,84 GB en FP16 y 0,88 GB en INT8 para los pesos; a esto hay que sumar la memoria de la cache KV, que depende de la longitud de contexto (no documentada).
- GPU recomendadas: no especificadas por el autor; por tamano, cualquier GPU con al menos 4-6 GB de VRAM libre deberia poder cargar las variantes FP16 o INT8.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 6 GB o mas de VRAM para FP16 e INT8, aunque no hay confirmacion oficial.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider, CUDAExecutionProvider, DirectML, etc.) y el wrapper `ORTModelForCausalLM` de optimum para gestion automatica de la cache KV.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-DSpark-ONNX (este) | 15B totales / 2,5B activos (segun nombre) | no disponible | ONNX (FP32, FP16, INT8) | other | Export de liodon-ai, sin descargas ni validacion |
| openbmb/MiniCPM5-15B-A2.5B-DSpark | 15B totales / 2,5B activos (segun nombre) | no disponible | PyTorch (presumiblemente safetensors) | other | Modelo base original de openbmb |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La model card del export no documenta sesgos, riesgos de alucinacion ni limitaciones del modelo base.
- La licencia es "other", heredada del modelo base; es imprescindible revisar los terminos del modelo original de openbmb antes de cualquier uso comercial.
- El tag `custom_code` indica que la carga puede requerir codigo personalizado; no se garantiza compatibilidad con la implementacion estandar de Transformers sin el wrapper adecuado.
- La cuantizacion INT8 dinamica es weight-only y sin calibracion, por lo que puede degradar la calidad de forma no medida; no se han publicado evaluaciones de la perdida de precision.
- El repositorio no tiene descargas ni likes, y no hay evidencia de validacion por parte de la comunidad.
- No se documenta la longitud de contexto soportada, lo que impide planificar el consumo de memoria de la cache KV.
- No se especifican los idiomas soportados.
- Al ser un export ONNX, el rendimiento puede diferir del modelo original en PyTorch; no hay mediciones de latencia ni throughput.

## Enlaces

- Repositorio Hugging Face del export: https://huggingface.co/liodon-ai/MiniCPM5-15B-A2.5B-DSpark-ONNX
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark
- Herramienta de exportacion optimum: https://github.com/huggingface/optimum
- Perfil del autor del export: https://huggingface.co/liodon-ai
