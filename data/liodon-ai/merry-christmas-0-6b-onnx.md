# liodon-ai/merry-christmas-0.6b-ONNX

## Resumen

merry-christmas-0.6b-ONNX es la exportación a formato ONNX del modelo de generación de texto offbeatport/merry-christmas-0.6b, publicada por Liodon AI. Se trata de una conversión de un modelo de aproximadamente 0,6 mil millones de parámetros (según indica su nombre) a grafos ONNX ejecutables con ONNX Runtime, orientada a despliegues ligeros y portables en CPU o GPU sin necesidad de una pila de PyTorch completa.

El repositorio incluye tres variantes del grafo: FP32 (3,01 GB), FP16 (1,62 GB) y cuantización dinámica INT8 de solo pesos (0,75 GB). La exportación se realizó con `optimum.exporters.onnx` para la tarea `text-generation-with-past`, de modo que el grafo expone entradas y salidas de caché KV (past key values) para decodificación autorregresiva con caché.

Su relevancia es práctica más que investigadora: permite ejecutar un modelo de 0,6B en entornos donde ONNX Runtime es el runtime estándar (aplicaciones de escritorio, edge, servicios con requisitos estrictos de dependencias) con un tamaño reducido gracias a la cuantización INT8, aunque la información disponible sobre el modelo base es muy limitada y no se documentan datos de entrenamiento ni benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base etiquetado como qwen3 en los tags; arquitectura detallada no documentada) |
| Parámetros totales | aproximadamente 0,6 mil millones (según el nombre del modelo base; no confirmado en la model card) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP32 (3,01 GB), FP16 (1,62 GB) y INT8 dinámica weight-only sin calibración (0,75 GB) |
| Idiomas soportados | no disponible |
| Licencia | other (sin detalle de términos en la información disponible) |
| Formato de pesos | ONNX (`model.onnx`, `model_fp16.onnx`, `model_quantized.onnx`) |

## Arquitectura y entrenamiento

La información disponible corresponde únicamente a la exportación: el modelo se ha convertido a ONNX con `optimum.exporters.onnx.main_export`, tarea `text-generation-with-past`, por lo que el grafo incluye entradas y salidas de caché KV para decodificación autorregresiva. Los tags del repositorio incluyen `qwen3` y `onnxruntime`, lo que sugiere que el modelo base deriva de la familia Qwen3, pero la model card no describe con detalle la arquitectura interna.

No se documentan datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) ni innovaciones técnicas del modelo base. La única conversión aplicada en este repositorio es la cuantización dinámica INT8 de solo pesos, que no requiere calibración.

## Capacidades

- Generación de texto autorregresiva mediante ONNX Runtime, con soporte de caché KV (past key values).
- Ejecución en entornos sin PyTorch completo, usando ONNX Runtime como único runtime de inferencia.
- Ejecución en CPU (`CPUExecutionProvider`) y en GPU mediante proveedores de ejecución de ONNX Runtime.
- Uso con tokenizador de `transformers` (`AutoTokenizer`) y envoltorio `ORTModelForCausalLM` de `optimum`.
- Capacidades específicas de razonamiento, código, matemáticas, herramientas/function calling, agentes, multilingüismo o visión: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue en aplicaciones de escritorio o edge: el grafo INT8 de 0,75 GB cabe en memoria de dispositivos modestos y se ejecuta con ONNX Runtime sin necesidad de instalar PyTorch.
- Servicios con requisitos estrictos de dependencias: entornos donde solo se permite ONNX Runtime o donde el tamaño de la imagen contenedor es crítico pueden integrar el grafo cuantizado directamente.
- Prototipado de generación de texto en CPU: la variante INT8 permite pruebas rápidas de prompting y evaluación de salida sin GPU.
- Inferencia con aceleración GPU mediante proveedores de ejecución de ONNX Runtime y la variante FP16 (1,62 GB), adecuada para GPUs con memoria moderada.
- Aplicaciones offline o con baja conectividad: el paquete completo de pesos se distribuye localmente y no requiere llamadas a servicios externos.
- Integración en pipelines con `transformers` existentes: mediante `ORTModelForCausalLM.from_pretrained` con `file_name` se puede sustituir un modelo PyTorch por su equivalente ONNX manteniendo la API de generación.
- Evaluación comparativa de la cuantización: disponer de FP32, FP16 e INT8 del mismo modelo permite medir el impacto de la cuantización en calidad y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria para pesos: 3,01 GB en FP32, 1,62 GB en FP16 y 0,75 GB en INT8 dinámica. La memoria total de inferencia será mayor por la caché KV y las activaciones, pero su tamaño no está documentado.
- Ejecución en CPU: viable con el grafo INT8 (0,75 GB) y ONNX Runtime con `CPUExecutionProvider`; el tamaño reducido lo hace apto para equipos de sobremesa y portátiles sin GPU dedicada.
- GPUs recomendadas: no disponibles en la información proporcionada. La variante FP16 (1,62 GB) cabe en GPUs de consumo con 4 GB o más de VRAM, y la INT8 en GPUs de 2 GB o más, siempre como estimación basada solo en el tamaño de los pesos.
- Cabe en GPU de consumo: sí, en principio, en cualquier GPU con al menos 4 GB de VRAM para FP16 o 2 GB para INT8, sin contar el espacio de la caché KV.
- Opciones de despliegue: ONNX Runtime (CPU y proveedores GPU), `optimum` con `ORTModelForCausalLM`, tokenizador de `transformers`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| merry-christmas-0.6b-ONNX | aproximadamente 0,6B (según nombre) | no disponible | no disponible | other | Hugging Face, ONNX Runtime |
| offbeatport/merry-christmas-0.6b | aproximadamente 0,6B (según nombre) | no disponible | no disponible | other | Hugging Face (modelo base) |
| Otros modelos de la familia Qwen3 de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- La información disponible sobre el modelo base es escasa: no se documentan arquitectura interna, datos de entrenamiento, idiomas soportados ni contexto máximo, lo que dificulta evaluar su idoneidad en producción.
- No hay benchmarks publicados, por lo que no se puede estimar su calidad frente a alternativas.
- La licencia figura como "other" sin detalle de términos: es necesario consultar el repositorio del modelo base antes de cualquier uso comercial.
- La cuantización INT8 es dinámica y de solo pesos, sin calibración; puede degradar la calidad de la generación respecto a FP32, especialmente en tareas sensibles a la precisión.
- Al ser un modelo de aproximadamente 0,6B de parámetros, es probable que presente limitaciones en razonamiento complejo, conocimiento factual y generación de código, aunque no se dispone de datos que lo confirmen.
- Riesgo de alucinación: no evaluado en la información disponible; debe asumirse el riesgo típico de los modelos generativos de este tamaño.
- El grafo ONNX requiere gestionar manualmente las entradas y salidas de caché KV si se usa directamente con `onnxruntime`; se recomienda usar el envoltorio de `optimum` para evitar errores.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el mismo día de su publicación: no hay evidencia de comunidad ni de validación externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/liodon-ai/merry-christmas-0.6b-ONNX
- Modelo base: https://huggingface.co/offbeatport/merry-christmas-0.6b
- Autor de la exportación: https://huggingface.co/liodon-ai
- Optimum (herramienta de exportación): https://github.com/huggingface/optimum
