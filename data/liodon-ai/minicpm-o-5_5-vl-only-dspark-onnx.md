# liodon-ai/MiniCPM-o-5_5-VL-only-DSpark-ONNX

## Resumen

MiniCPM-o-5_5-VL-only-DSpark-ONNX es la exportación a formato ONNX del modelo openbmb/MiniCPM-o-5_5-VL-only-DSpark, una variante "VL-only" (solo visión-lenguaje) de la familia MiniCPM-o desarrollada por OpenBMB. La exportación la publica Liodon AI en Hugging Face y está pensada para ejecución con ONNX Runtime, con el grafo exportado mediante `optimum.exporters.onnx.main_export` (tarea `text-generation-with-past`, con entradas y salidas de KV cache para decodificación autorregresiva).

El paquete ofrece tres variantes de precisión —FP32 (5,03 GB), FP16 (2,56 GB) e INT8 dinámico (1,26 GB, cuantización solo de pesos sin calibración)— lo que permite desplegar el modelo en CPU o en GPU con distintos execution providers de ONNX Runtime sin depender de PyTorch en inferencia. El repositorio ocupa 8,8 GB en total.

Su relevancia es de tipo práctico: los modelos MiniCPM-o son conocidos por su eficiencia en dispositivos de borde, y disponer de una versión ONNX cuantizada que cabe en 1,26 GB facilita su integración en entornos Windows (DirectML), CPU sin GPU, o aplicaciones móviles y de escritorio que usen ONNX Runtime en lugar de stacks de Python. No obstante, la información publicada sobre esta exportación concreta es mínima: no se detallan benchmarks, idiomas, contexto ni datos de arquitectura más allá de lo que se infiere del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only, exportado con KV cache; familia MiniCPM-o, detalles no disponibles) |
| Parametros totales | No disponible (los tamaños de fichero sugieren ~1,2–2,5 B en FP16/INT8, pero no se confirma) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32, FP16 e INT8 dinamico weight-only (sin calibracion) |
| Idiomas soportados | No disponible |
| Licencia | other (el autor no concreta la licencia; se remite a la del modelo base) |
| Formato de pesos | ONNX (`model.onnx` 5,03 GB, `model_fp16.onnx` 2,56 GB, `model_quantized.onnx` 1,26 GB) |

## Arquitectura y entrenamiento

El modelo base es `openbmb/MiniCPM-o-5_5-VL-only-DSpark`, una instancia de la familia MiniCPM-o de OpenBMB especializada en visión-lenguaje ("VL-only"), según la nomenclatura del identificador. La exportación se ha realizado con la herramienta `optimum` de Hugging Face, usando la tarea `text-generation-with-past`, lo que implica que el grafo ONNX expone las entradas y salidas de `past_key_values` (claves y valores de atención) necesarias para decodificación autorregresiva con KV cache. Para la primera pasada se deben pasar tensores de longitud cero en esos campos, o bien usar el wrapper `ORTModelForCausalLM` de `optimum.onnxruntime`, que gestiona el bookkeeping del cache.

No hay información publicada sobre el número de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni sobre innovaciones técnicas específicas del export. Tampoco se indica si el checkpoint original incorpora mecanismos de razonamiento con etiquetas think, decodificación especulativa o atención lineal; todo ello queda "no disponible" en la documentación de esta ficha.

## Capacidades

- Generación de texto autorregresiva con KV cache en ONNX Runtime.
- Inferencia en CPU mediante `CPUExecutionProvider` y en GPU mediante execution providers compatibles con FP16 e INT8.
- Integración en pipelines ONNX sin dependencia de PyTorch en tiempo de ejecución.
- El modelo base pertenece a la familia MiniCPM-o y el identificador incluye "VL-only", lo que sugiere capacidades de visión-lenguaje heredadas; sin embargo, la exportación no documenta qué modalidades se conservan ni si el grafo ONNX incluya el codificador de imagen.
- Soporte de tool calling, agentes, modo razonamiento o capacidades multilingües: no disponible en la información de esta exportación.

## Casos de uso

- Ejecución en CPU sin GPU: con `model_quantized.onnx` (1,26 GB) y `CPUExecutionProvider` se puede levantar un servicio de generación de texto en servidores sin acelerador dedicado, útil para prototipos o despliegues de baja concurrencia.
- Integración en aplicaciones de escritorio multiplataforma (Windows/macOS/Linux) a través de ONNX Runtime, evitando empaquetar PyTorch junto al ejecutable.
- Despliegue en Windows con DirectML: la variante FP16 (2,56 GB) permite aprovechar GPUs consumer vía `DmlExecutionProvider`.
- Edge deployment en dispositivos con memoria limitada: la variante INT8 dinámica pesa 1,26 GB y puede cargarse en equipos con 4–8 GB de RAM para tareas de chat textual de baja latencia.
- Servicios en contenedores ligeros: al ser un único fichero ONNX junto con el tokenizer, el contenedor Docker puede ser mínimo y no requerir CUDA para la ruta CPU.
- Evaluación de modelos base de MiniCPM-o sin infraestructura GPU, para estudios comparativos o benchmarks de cuantización on-device (comparando FP32 vs FP16 vs INT8 en el mismo grafo exportado).
- Sustitución de un checkpoint PyTorch por su equivalente ONNX en un pipeline ya existente de `optimum.onnxruntime.ORTModelForCausalLM`, manteniendo la API de Transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de calidad (MMLU, HumanEval, GSM8K, etc.) ni de velocidad, y tampoco datos de degradación por cuantización en la variante INT8 dinámica.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~5,5 GB con `model.onnx` (FP32), ~3 GB con `model_fp16.onnx` (FP16) y ~1,5–2 GB con `model_quantized.onnx` (INT8 dinámico), incluyendo overhead del runtime y de KV cache para contextos moderados.
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime CUDA/TensorRT; la variante FP16 es la más adecuada para GPU (A100, H100, RTX 4090, RTX 3090, RTX 4080). La INT8 dinámica en CPU funciona bien en procesadores modernos con AVX2/AVX-512.
- Cabe en GPU consumer: sí, la variante INT8 (1,26 GB) y la FP16 (2,56 GB) caben en GPUs de 6–8 GB de VRAM como RTX 3060, RTX 4060, RTX 2070 o superiores, asumiendo contextos cortos y overhead moderado.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, Java, JS), `optimum.onnxruntime.ORTModelForCausalLM`, `onnxruntime-genai`, y cualquier runtime que acepte grafos ONNX con KV cache. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que esperan otros formatos (GGUF, safetensors, etc.).
- Latencia y throughput: no disponibles. Al tratarse de cuantización dinámica sin calibración, es esperable una cierta degradación de calidad frente a FP16/FP32, pero no hay números publicados.

## Comparativa con modelos similares

No se dispone de información comparativa publicada para esta exportación ONNX. Se indica como referencia el modelo base y sus alternativas más cercanas en formato, aunque no hay datos de rendimiento para comparar.

| Modelo | Formato | Licencia | Tamaño | Contexto | Disponibilidad |
|---|---|---|---|---|---|
| liodon-ai/MiniCPM-o-5_5-VL-only-DSpark-ONNX | ONNX (FP32/FP16/INT8) | other | 8,8 GB repo | No disponible | Hugging Face |
| openbmb/MiniCPM-o-5_5-VL-only-DSpark | Pesos del modelo base (formato no detallado) | other | No disponible | No disponible | Hugging Face |
| Exportaciones ONNX de otros modelos MiniCPM-o de OpenBMB | ONNX | other | Variable | No disponible | Hugging Face (búsqueda) |

No hay benchmarks ni comparativas de calidad publicadas que permitan situar este modelo frente a alternativas equivalentes.

## Limitaciones y advertencias

- La cuantización INT8 dinámica es weight-only y sin calibración, por lo que puede introducir mayor degradación de calidad que métodos como GPTQ o AWQ. No hay evaluación publicada al respecto.
- El export es solo de la parte de texto (`pipeline_tag: text-generation`). El sufijo "VL-only" del modelo base indica visión-lenguaje, pero la exportación ONNX no documenta si incluye el codificador de imagen; probablemente las capacidades visuales no estén disponibles en este grafo.
- La licencia es "other" sin especificarse los términos. Hay que consultar la licencia del modelo base de OpenBMB antes de usar el modelo en producción comercial.
- No se han publicado idiomas soportados; el comportamiento multilingüe es desconocido.
- No se ha documentado la longitud de contexto máxima efectiva tras la exportación; es posible que el KV cache dinámico se comporte distinto al checkpoint original.
- No hay benchmarks ni evaluaciones de sesgo o alucinación publicadas para esta exportación.
- La model card incluye un snippet de quick start con uso directo de `onnxruntime.InferenceSession`; dicho snippet no gestiona automáticamente el KV cache (requiere tensores iniciales de longitud cero en `past_key_values`). Se recomienda usar `ORTModelForCausalLM` para evitar errores de bookkeeping.
- El repositorio pesa 8,8 GB en total por incluir las tres variantes; si solo se necesita inferencia en CPU, conviene descargar únicamente `model_quantized.onnx`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liodon-ai/MiniCPM-o-5_5-VL-only-DSpark-ONNX
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5-VL-only-DSpark
- Organización autora de la exportación (Liodon AI): https://huggingface.co/liodon-ai
- Repositorio de optimum (herramienta de exportación): https://github.com/huggingface/optimum
- ONNX Runtime: https://onnxruntime.ai/
