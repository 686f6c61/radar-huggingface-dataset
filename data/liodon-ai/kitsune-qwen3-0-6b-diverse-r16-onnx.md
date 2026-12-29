# liodon-ai/kitsune-qwen3-0.6b-diverse-r16-ONNX

## Resumen

kitsune-qwen3-0.6b-diverse-r16-ONNX es una exportación al formato ONNX del modelo denjiharumi2/kitsune-qwen3-0.6b-diverse-r16, publicada por Liodon AI. Se trata de un modelo de generación de texto de la familia Qwen3, con aproximadamente 0,6 mil millones de parámetros, convertido mediante la librería optimum de Hugging Face con la tarea `text-generation-with-past`, de modo que el grafo expone entradas y salidas de clave-valor (KV-cache) para decodificación autorregresiva con caché.

La relevancia de esta ficha radica en que permite ejecutar el modelo sin depender de PyTorch, utilizando ONNX Runtime en CPU o GPU con distintos niveles de precisión: FP32 (3,01 GB), FP16 (1,62 GB) e INT8 dinámico (0,75 GB). Esto lo hace adecuado para entornos con requisitos estrictos de despliegue, como aplicaciones de escritorio, dispositivos de borde o servicios con presupuesto de memoria reducido.

El modelo base parece ser un ajuste (r16 sugiere rango LoRA de 16) sobre Qwen3-0.6B, orientado a diversidad de respuestas, aunque la model card disponible no detalla el proceso de entrenamiento ni los datos utilizados. La licencia es "other", sin especificación de términos concretos en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3), exportado a ONNX con soporte de KV-cache |
| Parametros totales | ~0,6 mil millones (según el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32, FP16, INT8 dinámico (weight-only, sin calibración) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | ONNX (`model.onnx`, `model_fp16.onnx`, `model_quantized.onnx`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de la familia Qwen3, según indica el nombre del modelo base. La exportación se realizó con `optimum.exporters.onnx.main_export` usando la tarea `text-generation-with-past`, lo que genera un grafo ONNX que acepta y devuelve tensores de clave-valor (`past_key_values.*.key` y `.value`) para aprovechar la caché KV durante la generación autorregresiva. El primer paso forward requiere tensores de longitud cero para estas entradas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. El sufijo "r16" en el nombre sugiere un ajuste con LoRA de rango 16 sobre el modelo base, pero este extremo no está confirmado en la documentación disponible. Tampoco se detallan innovaciones técnicas adicionales más allá de la propia exportación a ONNX.

## Capacidades

- Generación de texto autorregresiva con soporte de caché KV en el grafo ONNX.
- Ejecución mediante ONNX Runtime con proveedores de ejecución CPU y GPU (FP16 para GPU).
- Cuantización INT8 dinámica para reducir el tamaño del modelo a 0,75 GB.
- Integración con `optimum.onnxruntime.ORTModelForCausalLM` para gestión automática del KV-cache.
- Capacidades de razonamiento, código, matemáticas o multilingüismo: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes o modos especiales (thinking, visión, audio): no disponible.

## Casos de uso

- Despliegue en dispositivos de borde o aplicaciones de escritorio: el archivo INT8 de 0,75 GB permite ejecutar generación de texto en equipos sin GPU dedicada usando ONNX Runtime con `CPUExecutionProvider`.
- Servicios con presupuesto de memoria reducido: la variante FP16 (1,62 GB) cabe en GPUs de gama media y reduce el consumo de VRAM frente a FP32.
- Integración en pipelines sin PyTorch: al ser un grafo ONNX, el modelo puede ejecutarse en entornos donde no se desea instalar el stack de PyTorch, usando únicamente ONNX Runtime y el tokenizador de Transformers.
- Prototipado rápido de asistentes conversacionales: con 0,6B parámetros, el modelo es adecuado para pruebas de concepto de chatbots o generación de texto en local antes de escalar a modelos mayores.
- Generación de texto en aplicaciones móviles o embebidas: el formato ONNX con cuantización INT8 facilita la portabilidad a runtimes ligeros.
- Evaluación comparativa de cuantizaciones: los tres archivos (FP32, FP16, INT8) permiten medir el impacto de la precisión en calidad y latencia dentro de un mismo pipeline ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,75 GB en INT8, 1,62 GB en FP16 y 3,01 GB en FP32, solo para los pesos; hay que añadir la memoria del KV-cache y de activaciones.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM podría ejecutar las variantes FP16 o INT8.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 4 GB o más de VRAM para FP16 e INT8; la variante FP32 requiere más margen.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider y proveedores GPU), `optimum.onnxruntime.ORTModelForCausalLM`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kitsune-qwen3-0.6b-diverse-r16-ONNX | ~0,6B | no disponible | ONNX (FP32/FP16/INT8) | other | Hugging Face, 0 descargas |
| denjiharumi2/kitsune-qwen3-0.6b-diverse-r16 (base) | ~0,6B | no disponible | no disponible | other | Hugging Face |
| Qwen3-0.6B (modelo original de la familia) | ~0,6B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado ni de especificaciones detalladas de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado; con 0,6B parámetros es esperable una fiabilidad limitada en tareas de razonamiento complejo, aunque no hay datos que lo confirmen.
- Limitaciones de contexto o idioma: no disponibles; la model card no especifica ventana de contexto ni idiomas soportados.
- Restricciones de licencia: la licencia es "other" sin términos detallados, por lo que el uso comercial requiere consultar la licencia del modelo base antes de producción.
- Caveat técnico: el grafo ONNX requiere gestionar manualmente las entradas `past_key_values` (tensores de longitud cero en el primer forward) si no se usa `ORTModelForCausalLM`; un uso incorrecto del KV-cache puede producir errores o degradar la generación.
- La cuantización INT8 es dinámica y weight-only, sin calibración, lo que puede afectar la calidad de salida frente a FP16 o FP32.
- El repositorio tiene 0 descargas y 0 likes, sin señales de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/liodon-ai/kitsune-qwen3-0.6b-diverse-r16-ONNX
- Modelo base: https://huggingface.co/denjiharumi2/kitsune-qwen3-0.6b-diverse-r16
- Perfil del autor: https://huggingface.co/liodon-ai
- Optimum (herramienta de exportación): https://github.com/huggingface/optimum
