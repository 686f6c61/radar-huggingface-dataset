# liodon-ai/kitsune-qwen3-0.6b-diverse-nothink-r16-ONNX

## Resumen
Exportación a ONNX del modelo `kitsune-qwen3-0.6b-diverse-nothink-r16`, un fine-tuning de la familia Qwen3 de 0,6 mil millones de parámetros publicado originalmente por denjiharumi2 y convertido a formato ONNX por Liodon AI. El paquete ofrece tres variantes del grafo (FP32, FP16 e INT8 dinámico) con soporte de caché KV (`text-generation-with-past`), pensadas para inferencia con ONNX Runtime en CPU o GPU sin depender del stack de PyTorch.

El interés práctico radica en su tamaño reducido (0,75 GB en la versión cuantizada) y en la disponibilidad de un grafo ONNX listo para desplegar en entornos ligeros, edge o servidores sin GPU dedicada. El nombre del checkpoint indica que es una variante "nothink" (sin modo de razonamiento extendido) afinada sobre datos diversos con rango LoRA 16, lo que sugiere un ajuste orientado a respuestas directas en lugar de cadenas de razonamiento largas.

La información publicada por el autor es mínima: no se documentan idiomas, datos de entrenamiento ni benchmarks, por lo que esta ficha refleja únicamente lo verificable en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3, según el nombre del checkpoint) |
| Parametros totales | 0,6 mil millones (según el identificador del modelo) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (`model.onnx`), FP16 (`model_fp16.onnx`), INT8 dinámico weight-only sin calibración (`model_quantized.onnx`) |
| Idiomas soportados | no disponible |
| Licencia | other (sin detalle de términos en la model card) |
| Formato de pesos | ONNX (con entradas/salidas de past key-value para decodificación con caché KV) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo base; por el identificador `qwen3-0.6b` se infiere que parte de un transformer decoder-only de la familia Qwen3 con 0,6 mil millones de parámetros. La exportación se realizó con `optimum.exporters.onnx.main_export` usando la tarea `text-generation-with-past`, de modo que el grafo expone entradas y salidas de past key-value que permiten decodificación autorregresiva con caché KV.

No hay información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni si se aplicaron técnicas de alineación como RLHF o DPO. El sufijo `diverse-nothink-r16` sugiere un fine-tuning con LoRA de rango 16 sobre datos diversos y sin modo de razonamiento extendido (etiquetas think desactivadas), pero se trata de una inferencia a partir del nombre y no de un dato confirmado en la documentación.

## Capacidades
- Generación de texto autorregresiva con caché KV en ONNX Runtime.
- Ejecución en CPU mediante `CPUExecutionProvider` y en GPU mediante proveedores de ejecución compatibles con ONNX Runtime (CUDA, TensorRT, DirectML, entre otros).
- Integración con `optimum.onnxruntime.ORTModelForCausalLM` para gestión automática de la caché KV.
- Variante "nothink" orientada a respuestas directas sin cadenas de razonamiento extendidas.
- Capacidades multilingües: no disponible.
- Tool calling, function calling, agentes, visión o audio: no disponible en la documentación.

## Casos de uso
- Despliegue en entornos sin PyTorch: el paquete ONNX permite servir el modelo con ONNX Runtime en servidores ligeros o contenedores mínimos, evitando la instalación del stack completo de PyTorch.
- Inferencia en CPU para prototipos: la versión INT8 dinámica de 0,75 GB cabe en memoria RAM convencional y permite generar texto en portátiles o máquinas sin GPU.
- Aplicaciones edge o embebidas: el tamaño reducido del grafo FP16 (1,62 GB) y de la versión INT8 lo hace apto para dispositivos con recursos limitados donde no cabe un modelo de 7B o superior.
- Generación de texto en pipelines de procesamiento por lotes: la exportación con `text-generation-with-past` facilita la decodificación con caché KV en servicios de inferencia basados en ONNX Runtime.
- Integración en aplicaciones .NET o C#: ONNX Runtime tiene bindings nativos para estos ecosistemas, lo que permite usar el modelo fuera del ecosistema Python.
- Base para fine-tuning o evaluación comparativa: al ser un checkpoint pequeño y con licencia "other", puede servir como punto de partida para experimentos de ajuste o para comparar el rendimiento de la cuantización INT8 frente a FP16 y FP32 en tareas concretas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,75 GB para la versión INT8, 1,62 GB para FP16 y 3,01 GB para FP32, sin contar la memoria adicional de la caché KV y del tokenizador.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para la versión INT8 o FP16; tarjetas consumer como GTX 1650, RTX 3050, RTX 4060 o superiores son suficientes. En GPU de datacenter (A100, H100) el modelo queda sobredimensionado en recursos.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna, e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider, CUDAExecutionProvider, TensorRTExecutionProvider, DirectMLExecutionProvider), `optimum.onnxruntime.ORTModelForCausalLM` y `onnxruntime-genai` si se adapta el grafo. No se documenta soporte directo para vLLM, llama.cpp, Ollama o TGI en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| kitsune-qwen3-0.6b-diverse-nothink-r16-ONNX | 0,6B | no disponible | other | ONNX (FP32/FP16/INT8) | Exportación ONNX de un fine-tuning de Qwen3 |
| Qwen3-0.6B (original) | 0,6B | no disponible en esta ficha | Apache 2.0 (según la familia Qwen3) | safetensors, GGUF | Modelo base de la familia; contexto y benchmarks públicos en su model card |
| denjiharumi2/kitsune-qwen3-0.6b-diverse-nothink-r16 | 0,6B | no disponible | other | safetensors (presumiblemente) | Checkpoint original del que deriva esta exportación |

La comparación con alternativas de la misma categoría (modelos de 0,5-1B parámetros como Qwen3-0.6B, Llama 3.2 1B o Gemma 3 1B) no puede completarse con datos verificables porque la model card no publica benchmarks ni contexto. La ventaja diferencial de esta ficha es el formato ONNX listo para ONNX Runtime, no el rendimiento del modelo en sí.

## Limitaciones y advertencias
- La model card no documenta sesgos, idiomas soportados ni datos de entrenamiento, lo que impide evaluar riesgos de sesgo o cobertura lingüística.
- Riesgo de alucinación: no evaluado; al ser un modelo de 0,6B parámetros, la probabilidad de generar contenido incorrecto es alta en tareas de conocimiento factual.
- Licencia "other": no se especifican los términos de uso comercial; es necesario consultar el repositorio original antes de desplegarlo en producción.
- La cuantización INT8 es dinámica y weight-only, sin calibración, por lo que puede degradar la calidad de generación respecto a FP16 o FP32; no se han publicado métricas de esa degradación.
- El grafo ONNX requiere gestionar manualmente las entradas de past key-value si no se usa `ORTModelForCausalLM`; un uso incorrecto de la caché KV produce errores o degradación.
- El sufijo "nothink" indica que el modelo no emplea modo de razonamiento extendido; no es adecuado para tareas que requieran cadenas de razonamiento largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia pública de uso o validación por la comunidad.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/liodon-ai/kitsune-qwen3-0.6b-diverse-nothink-r16-ONNX
- Modelo base: https://huggingface.co/denjiharumi2/kitsune-qwen3-0.6b-diverse-nothink-r16
- Perfil del exportador: https://huggingface.co/liodon-ai
- Repositorio de optimum (herramienta de exportación): https://github.com/huggingface/optimum
- ONNX Runtime: https://onnxruntime.ai/
