# liodon-ai/kitsune-qwen3-0.6b-general-ONNX

## Resumen

kitsune-qwen3-0.6b-general-ONNX es la exportación al formato ONNX del modelo denjiharumi2/kitsune-qwen3-0.6b-general, publicada por Liodon AI el 29 de diciembre de 2026. Se trata de un modelo de generación de texto de aproximadamente 0,6 mil millones de parámetros, derivado de la familia Qwen3, pensado para ejecución mediante ONNX Runtime con decodificación autorregresiva con caché KV.

El problema que resuelve es la portabilidad: al distribuirse como grafos ONNX (FP32, FP16 e INT8 dinámico) en lugar de pesos en safetensors, el modelo puede ejecutarse mediante ONNX Runtime en CPU, GPU o proveedores de ejecución alternativos, con un tamaño reducido de 0,75 GB en la versión cuantizada. Es relevante ahora porque los modelos pequeños de 0,6B permiten despliegues locales y en dispositivos con pocos recursos, donde la integración vía ONNX simplifica la puesta en producción sin depender del stack de PyTorch.

La ficha se ha elaborado a partir de la información pública del repositorio de Hugging Face y de la model card del exportador; los datos no publicados (idiomas, arquitectura exacta, benchmarks, licencia detallada) se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3 (detalles internos de la arquitectura original no disponibles) |
| Parametros totales | Aproximadamente 0,6 mil millones (0.6B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 (model.onnx), FP16 (model_fp16.onnx) e INT8 dinámico con cuantización solo de pesos y sin calibración (model_quantized.onnx) |
| Idiomas soportados | No disponible |
| Licencia | other (licencia "other"; no se detallan sus términos en la información disponible) |
| Formato de pesos | ONNX (grafos con soporte de caché KV, tarea text-generation-with-past) |

## Arquitectura y entrenamiento

El artefacto es una exportación a ONNX del modelo base denjiharumi2/kitsune-qwen3-0.6b-general, realizada con la librería optimum de Hugging Face mediante `optimum.exporters.onnx.main_export` y la tarea `text-generation-with-past`. El grafo expone entradas y salidas de past-key-value, lo que permite decodificación autorregresiva con caché KV y evita recalcular el contexto completo en cada token. Se distribuyen tres variantes del mismo grafo: precisión completa FP32 (3,01 GB), FP16 (1,62 GB) y cuantización dinámica INT8 de 0,75 GB.

No se ha publicado en la información disponible información sobre la arquitectura interna del modelo original (número de capas, cabezas de atención, dimensión oculta), el número de tokens de entrenamiento, la composición del conjunto de datos ni si se aplicaron técnicas de alineación como RLHF o DPO. El nombre del modelo sugiere que deriva de la familia Qwen3, pero su método de entrenamiento concreto no consta.

## Capacidades

- Generación de texto autorregresiva con caché KV a través de grafos ONNX.
- Ejecución en ONNX Runtime con proveedores de ejecución de CPU y GPU.
- Variantes de precisión ajustables (FP32, FP16, INT8 dinámico) para equilibrar consumo de memoria y calidad.
- Integración con la API de transformers y optimum mediante `AutoTokenizer` y `ORTModelForCausalLM`.
- Capacidades de razonamiento, código, matemáticas y tool calling: no disponible en la información proporcionada para este modelo concreto; dependen del modelo base, cuyas capacidades no se detallan.
- Capacidades multilingües: no disponible.
- Modos especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Despliegue local en CPU: la variante cuantizada de 0,75 GB permite ejecutar generación de texto en máquinas sin GPU mediante el proveedor de CPU de ONNX Runtime, útil para aplicaciones de escritorio o prototipos offline.
- Servicio de inferencia en GPU con ONNX Runtime: la variante FP16 de 1,62 GB puede cargarse con un proveedor de ejecución CUDA para reducir la huella de memoria frente a FP32 manteniendo precisión aceptable.
- Integración en aplicaciones .NET o C++: al usar ONNX, el modelo puede invocarse desde entornos ajenos al ecosistema Python, como aplicaciones de escritorio o servicios nativos, mediante las bindings de ONNX Runtime.
- Generación de texto de baja latencia en entornos edge: un modelo de 0,6B en INT8 ocupa menos de 1 GB, lo que facilita su ejecución en dispositivos con memoria limitada donde no cabe un modelo de 7B.
- Prototipado de pipelines de transformers sin PyTorch: `ORTModelForCausalLM` gestiona automáticamente la contabilidad de la caché KV, lo que permite sustituir el backend de inferencia manteniendo el código de generación estándar.
- Comparación de cuantizaciones: los tres ficheros permiten evaluar empíricamente en un mismo entorno el impacto de FP32, FP16 e INT8 dinámico en calidad y velocidad, lo que es útil en procesos de selección de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): aproximadamente 3,0 GB en FP32, 1,6 GB en FP16 y 0,75 GB en INT8 dinámico; a ello hay que sumar la memoria de las cachés KV, variable según longitud de contexto (no disponible).
- GPU recomendadas: no se indican en la información disponible; por tamaño, cualquier GPU con 2 GB o más de VRAM puede albergar la versión FP16 en pesos.
- Cabe en GPU de consumo: sí; la versión INT8 (0,75 GB) cabe en GPU integradas o de gama de entrada, y la FP16 en tarjetas de gama media y alta de consumo.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider, proveedores CUDA/DirectML/TensorRT en función de disponibilidad), con envoltorio `optimum.onnxruntime.ORTModelForCausalLM`; el repositorio está etiquetado con library_name onnx y etiquetas onnxruntime y quantized. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kitsune-qwen3-0.6b-general-ONNX | ≈0,6B | No disponible | No disponible | other | ONNX (FP32/FP16/INT8) en Hugging Face |
| denjiharumi2/kitsune-qwen3-0.6b-general | ≈0,6B | No disponible | No disponible | other | Repositorio base, formato distinto al ONNX |
| Otros modelos Qwen3 de 0,6B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de contexto del modelo base en la información proporcionada, por lo que la comparativa se limita a la relación de derivación con el modelo original. No hay datos suficientes para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia "other": no se detallan los términos concretos, por lo que el uso comercial requiere revisar la licencia del modelo base antes de adoptarlo en producción.
- La cuantización INT8 dinámica sin calibración puede degradar la calidad de la generación respecto a FP32; se requiere evaluación empírica antes de usarla en producción.
- Los grafos ONNX exponen entradas y salidas de caché KV que deben gestionarse manualmente salvo que se use `ORTModelForCausalLM`; una gestión incorrecta introduce errores en la generación.
- La longitud de contexto no está publicada, lo que dificulta planificar memoria de las cachés KV en despliegues con secuencias largas.
- Al derivar de un modelo de 0,6B con nombre genérico "general", son previsibles limitaciones en razonamiento complejo, matemáticas y código, así como riesgo de alucinación; no hay benchmarks publicados que permitan cuantificarlo.
- Idiomas soportados no documentados: no hay garantía de calidad multilingüe.
- El repositorio no registra descargas ni likes en el momento de la ficha, y el modelo es una exportación sin documentación de entrenamiento ni evaluación propia del exportador.

## Enlaces

- Hugging Face (exportación ONNX): https://huggingface.co/liodon-ai/kitsune-qwen3-0.6b-general-ONNX
- Modelo base: https://huggingface.co/denjiharumi2/kitsune-qwen3-0.6b-general
- Perfil del exportador: https://huggingface.co/liodon-ai
- Optimum (herramienta de exportación): https://github.com/huggingface/optimum
