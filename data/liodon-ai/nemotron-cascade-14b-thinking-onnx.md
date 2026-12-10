# liodon-ai/Nemotron-Cascade-14B-Thinking-ONNX

## Resumen

Nemotron-Cascade-14B-Thinking-ONNX es la exportación a formato ONNX del modelo nvidia/Nemotron-Cascade-14B-Thinking, publicada por Liodon AI. Se trata de un artefacto de conversión, no de un modelo entrenado desde cero: el trabajo de Liodon AI consiste en transformar los pesos originales de NVIDIA a grafos ONNX compatibles con onnxruntime, preservando la tarea text-generation-with-past para habilitar decodificación autorregresiva con caché de clave-valor.

El modelo base pertenece a la familia Nemotron Cascade de NVIDIA, una línea de modelos densos de 14.000 millones de parámetros orientados a razonamiento con modo thinking. La exportación se realizó con la herramienta optimum de Hugging Face y el repositorio resultante ocupa 90,7 GB, lo que incluye los pesos FP32, la variante FP16 de 31,64 GB y presumiblemente otras variantes cuantizadas referenciadas en la model card.

La relevancia de esta ficha es acotada: el repositorio no documenta resultados de benchmarks, idiomas soportados ni detalles de entrenamiento del modelo original. Para evaluar capacidades reales hay que remitirse a la model card de NVIDIA, que no forma parte de la información proporcionada. El interés práctico está en el despliegue en infraestructura ONNX Runtime, especialmente en entornos Windows, CPU o aceleradores no cubiertos por los ecosistemas CUDA habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiquetas del repo: qwen3); detalles no disponibles |
| Parametros totales | 14B (según el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 y FP16 documentados; la model card referencia un `model_quantized.onnx` sin especificar el esquema de cuantización |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base NVIDIA; condiciones concretas no disponibles) |
| Formato de pesos | ONNX (`model.onnx` FP32, `model_fp16.onnx` FP16, `model_quantized.onnx`) |

## Arquitectura y entrenamiento

El repositorio es una exportación ONNX, por lo que no aporta información sobre el entrenamiento del modelo base. La model card indica que la conversión se realizó con optimum.exporters.onnx.main_export con la tarea text-generation-with-past, de modo que el grafo expone entradas y salidas de past-key-value que permiten la decodificación autorregresiva con caché de clave-valor. Las etiquetas del repositorio incluyen qwen3, lo que sugiere que el modelo base comparte arquitectura con la familia Qwen 3, aunque esta inferencia no se confirma en la documentación disponible.

No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas del modelo original. Tampoco se documenta si el modo thinking emplea etiquetas think en la generación, aunque el nombre del modelo lo sugiere. Toda esta información debería consultarse en la model card de nvidia/Nemotron-Cascade-14B-Thinking, que no forma parte de la información proporcionada.

## Capacidades

- Generación de texto conversacional, según la etiqueta pipeline_tag text-generation y la etiqueta conversational del repositorio.
- Razonamiento en modo thinking, inferido del nombre del modelo base; el formato exacto de las etiquetas de razonamiento no está documentado en este repositorio.
- Decodificación autorregresiva con caché de clave-valor, gracias a la exportación con la tarea text-generation-with-past.
- Inferencia en ONNX Runtime con distintos execution providers (CPU, GPU), lo que permite desplegar en entornos fuera del ecosistema PyTorch nativo.
- Soporte de tool calling, agentes, visión, audio o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en Windows con ONNX Runtime: el formato ONNX y el execution provider de CPU o DirectML permiten ejecutar el modelo en estaciones de trabajo Windows sin depender de CUDA, algo relevante para entornos corporativos con hardware heterogéneo.
- Integración en aplicaciones .NET o C#: ONNX Runtime tiene bindings maduros para estos lenguajes, de modo que el modelo puede incorporarse a servicios backend escritos en ellos sin un puente Python.
- Inferencia en CPU a gran escala: la variante cuantizada permite servir el modelo en servidores sin GPU, con menor throughput pero sin coste de acelerador.
- Prototipado de asistentes conversacionales: la etiqueta conversational y el modo thinking lo hacen adecuado para construir chatbots de razonamiento paso a paso en fase de prueba.
- Evaluación comparativa de runtimes: al existir pesos FP32, FP16 y cuantizados del mismo modelo, el repositorio sirve para medir latencia y precisión entre configuraciones de ONNX Runtime.
- Pipelines de generación de texto por lotes: la caché KV expuesta en el grafo permite procesar secuencias largas de forma eficiente en modo offline.
- Distribución de modelos en entornos air-gapped: el formato ONNX autocontenido simplifica el empaquetado y la verificación de integridad en despliegues sin acceso a repositorios de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: la variante FP16 ocupa 31,64 GB en disco, por lo que requiere al menos 32 GB de VRAM para cargarse completa en GPU; la variante FP32 necesita aproximadamente el doble, unos 56-60 GB.
- GPU recomendadas: A100 40 GB o 80 GB, H100, L40S o RTX 6000 Ada para FP16. En GPUs de consumo de 24 GB (RTX 4090, RTX 3090) no cabe la variante FP16 completa; sería necesaria la cuantizada.
- GPU de consumo: la variante cuantizada, cuyo tamaño no se especifica, podría caber en 24 GB o menos según el esquema aplicado; no confirmado.
- CPU: la variante cuantizada está pensada para CPUExecutionProvider, con rendimiento dependiente del número de núcleos y del ancho de banda de memoria.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider, CUDAExecutionProvider, DirectML, TensorRT), optimum.onnxruntime con ORTModelForCausalLM, y servidores compatibles con ONNX como Triton Inference Server.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nemotron-Cascade-14B-Thinking-ONNX (este) | 14B | no disponible | ONNX | other | Exportación comunitaria; sin benchmarks publicados |
| nvidia/Nemotron-Cascade-14B-Thinking | 14B | no disponible | safetensors (presumible) | other | Modelo original de NVIDIA; referencia para pesos y licencia |
| Qwen3-14B | 14B | no disponible | safetensors, GGUF | Apache 2.0 (según familia) | Alternativa de tamaño similar; datos no verificados en esta ficha |

La comparación con alternativas concretas no puede completarse con rigor porque la información proporcionada no incluye especificaciones del modelo base ni de competidores. Se recomienda consultar las model cards oficiales antes de decidir.

## Limitaciones y advertencias

- Este repositorio es una conversión, no un modelo entrenado; cualquier defecto de cuantización o exportación es responsabilidad del publicador, no de NVIDIA.
- La licencia "other" heredada del modelo base puede imponer restricciones al uso comercial; es imprescindible revisar los términos de nvidia/Nemotron-Cascade-14B-Thinking antes de desplegar en producción.
- No se documentan sesgos, tasas de alucinación ni evaluación de seguridad del modelo base en esta información.
- El tamaño del repositorio (90,7 GB) y la ausencia de variantes GGUF limitan su uso en entornos con poco almacenamiento o en herramientas como llama.cpp u Ollama.
- La model card menciona `model_quantized.onnx` en el ejemplo de inicio rápido pero no lo lista en la tabla de ficheros; conviene verificar su existencia y esquema de cuantización antes de confiar en él.
- No se especifican idiomas soportados, por lo que el rendimiento en castellano es desconocido.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, sin señales de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/liodon-ai/Nemotron-Cascade-14B-Thinking-ONNX
- Modelo base: https://huggingface.co/nvidia/Nemotron-Cascade-14B-Thinking
- Perfil del publicador: https://huggingface.co/liodon-ai
- Herramienta de exportación optimum: https://github.com/huggingface/optimum
