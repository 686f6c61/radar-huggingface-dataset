# liodon-ai/kitsune-qwen3-0.6b-think-r32-ONNX

## Resumen

`liodon-ai/kitsune-qwen3-0.6b-think-r32-ONNX` es la exportación a formato ONNX del modelo `denjiharumi2/kitsune-qwen3-0.6b-think-r32`, un modelo de generación de texto de 0,6 mil millones de parámetros derivado de la familia Qwen3 y con capacidad de razonamiento en modo "think" (etiquetas think). La conversión la publica Liodon AI usando `optimum.exporters.onnx` con la tarea `text-generation-with-past`, de modo que el grafo expone entradas y salidas de clave-valor pasadas para decodificación autorregresiva con caché KV.

El interés de esta publicación no reside en un modelo nuevo, sino en el empaquetado: ofrece tres variantes del mismo grafo (FP32 de 3,01 GB, FP16 de 1,62 GB e INT8 dinámico de 0,75 GB) listas para ejecutarse con ONNX Runtime, lo que facilita el despliegue en CPU, en entornos embebidos y en stacks que no usan PyTorch. Es relevante ahora porque permite probar un modelo de razonamiento pequeño con cuantización de solo pesos sin necesidad de calibración.

Al tratarse de un derivado, la información sobre arquitectura interna, datos de entrenamiento y evaluación procede del modelo base Qwen3, no de documentación propia de esta exportación; los detalles específicos del ajuste `kitsune` no están publicados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, inferida del nombre del modelo base); grafo ONNX exportado con tarea `text-generation-with-past` y caché KV |
| Parametros totales | 0,6 mil millones (según el identificador del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (`model.onnx`, 3,01 GB), FP16 (`model_fp16.onnx`, 1,62 GB), INT8 dinámico solo de pesos sin calibración (`model_quantized.onnx`, 0,75 GB) |
| Idiomas soportados | no disponible |
| Licencia | other (licencia no especificada; se remite a la del modelo base) |
| Formato de pesos | ONNX (`.onnx`), tres ficheros según precisión; tokenizador de Transformers |
| Tamano del repositorio | 5,4 GB |
| Libreria | onnx / onnxruntime (wrapper recomendado: `optimum.onnxruntime.ORTModelForCausalLM`) |

## Arquitectura y entrenamiento

La model card de esta exportación no describe la arquitectura más allá de indicar que se trata de un modelo de generación de texto de la familia Qwen3 con 0,6 B de parámetros y que el grafo se generó con `optimum.exporters.onnx.main_export` en la tarea `text-generation-with-past`. Esto implica un transformer causal estándar en el que cada paso de decodificación recibe `past_key_values.*.key` y `past_key_values.*.value` (tensores de longitud cero en el primer forward) y devuelve los valores actualizados, lo que habilita decodificación autorregresiva con caché KV sin recomputar el prefijo.

No hay información publicada en esta ficha sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre el procedimiento de ajuste que dio lugar al sufijo `think-r32` del modelo base `denjiharumi2/kitsune-qwen3-0.6b-think-r32`. El único detalle técnico diferencial documentado es la cuantización INT8 dinámica de solo pesos, aplicada sin calibración, lo que reduce el tamaño a 0,75 GB a costa de una posible pérdida de precisión no cuantificada por el autor.

## Capacidades

- Generación de texto autoregresiva con caché KV mediante ONNX Runtime.
- Modo de razonamiento "think" heredado del modelo base, según el sufijo `think` del identificador (etiquetas think en la salida).
- Ejecución en CPU con `CPUExecutionProvider` y en GPU con proveedores de ejecución FP16 (por ejemplo, CUDA o DirectML) usando `model_fp16.onnx`.
- Integración con el ecosistema Hugging Face mediante `AutoTokenizer` y `ORTModelForCausalLM` de `optimum.onnxruntime`.
- Capacidades multilingües: no disponible (no se declaran idiomas en la ficha).
- Soporte de tool calling, agentes, visión o audio: no disponible; no se documenta ninguna de estas capacidades en la información proporcionada.

## Casos de uso

- Inferencia en CPU sin GPU: el fichero INT8 de 0,75 GB permite ejecutar el modelo en servidores sin acelerador o en portátiles, usando `CPUExecutionProvider` de ONNX Runtime y el wrapper `ORTModelForCausalLM` para gestionar la caché KV.
- Despliegue en entornos sin PyTorch: aplicaciones escritas en C++, C#, Java o Rust que ya integran ONNX Runtime pueden cargar el grafo directamente sin arrastrar una instalación completa de PyTorch.
- Prototipado de asistentes conversacionales ligeros: un modelo de 0,6 B con modo de razonamiento es adecuado para pruebas de concepto de chat multi-turno donde el coste por consulta debe ser mínimo y la latencia en CPU es aceptable.
- Clasificación y extracción de etiquetas en pipelines de datos: se puede usar para tareas de transformación de texto por lotes (resúmenes cortos, reescritura, generación de campos estructurados) donde no se requiere un modelo grande.
- Aplicaciones de borde o embebidas: la variante FP16 de 1,62 GB y la INT8 de 0,75 GB encajan en dispositivos con memoria limitada, como mini-PC o placas con NPU que soporten ONNX Runtime.
- Evaluación comparativa de cuantización: el repositorio publica FP32, FP16 e INT8 del mismo grafo, lo que permite medir empíricamente la degradación de calidad y la ganancia de velocidad de la cuantización dinámica en un caso concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,0 GB en FP32, 1,6 GB en FP16 y 0,75 GB en INT8 solo para los pesos; hay que sumar la memoria de la caché KV, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: no hay recomendaciones del autor; por tamaño, cualquier GPU con al menos 4 GB de VRAM puede cargar la variante FP16, y una GPU consumer como una RTX 3060 o superior es suficiente. La variante INT8 de 0,75 GB cabe en GPU integradas y en CPU.
- Cabe en GPU consumer: sí, en todas las variantes; la INT8 y la FP16 caben incluso en equipos con 2-4 GB de memoria disponible.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), `optimum.onnxruntime.ORTModelForCausalLM`, y cualquier runtime compatible con ONNX (por ejemplo, servidores de inferencia basados en ONNX). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `liodon-ai/kitsune-qwen3-0.6b-think-r32-ONNX` | 0,6 B | no disponible | ONNX (FP32/FP16/INT8) | other | Exportación ONNX del modelo base; sin benchmarks publicados |
| `denjiharumi2/kitsune-qwen3-0.6b-think-r32` | 0,6 B | no disponible | pesos Transformers (no confirmado) | other | Modelo base del que deriva esta exportación |
| Qwen3 0.6B (modelo original de la familia) | 0,6 B | no disponible en esta ficha | safetensors / GGUF según distribución | no disponible en esta ficha | Arquitectura de referencia; no se ha verificado en la información proporcionada |

No se dispone de datos de rendimiento comparado entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- La licencia se declara como `other` sin texto de licencia en la ficha; antes de un uso comercial hay que consultar la licencia del modelo base `denjiharumi2/kitsune-qwen3-0.6b-think-r32` y la de Qwen3.
- No se declaran idiomas soportados, por lo que el rendimiento en castellano no está garantizado ni medido.
- La cuantización INT8 es dinámica y sin calibración: puede introducir degradación de calidad no cuantificada por el autor; conviene validar la variante INT8 frente a FP16 en la tarea concreta.
- Un modelo de 0,6 B tiene una capacidad limitada de razonamiento y una propensión mayor a la alucinación que modelos de mayor tamaño; no se han publicado evaluaciones que lo cuantifiquen.
- La longitud de contexto no está documentada en esta ficha; no se debe asumir la del modelo Qwen3 original sin verificarla en el repositorio base.
- El grafo ONNX requiere gestionar manualmente las entradas y salidas de caché KV si no se usa `ORTModelForCausalLM`; un uso incorrecto produce errores en el primer forward.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay evidencia comunitaria de funcionamiento en producción.
- No se documenta soporte de tool calling ni de modo agente; no asumir estas capacidades sin probarlas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/liodon-ai/kitsune-qwen3-0.6b-think-r32-ONNX
- Modelo base: https://huggingface.co/denjiharumi2/kitsune-qwen3-0.6b-think-r32
- Perfil del exportador (Liodon AI): https://huggingface.co/liodon-ai
- Herramienta de exportación (optimum): https://github.com/huggingface/optimum
