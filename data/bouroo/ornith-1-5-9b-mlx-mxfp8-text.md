# bouroo/Ornith-1.5-9B-mlx-mxfp8-text

## Resumen

Ornith-1.5-9B-mlx-mxfp8-text es una compilacion cuantizada en formato MLX MXFP8 del modelo Ornith-1.5-9B, publicada por el usuario bouroo y derivada del checkpoint original ornith-ai/Ornith-1.5-9B. Se trata de una variante "text-only" en la que se ha eliminado por completo la torre de vision del pack multimodal original: 333 tensores y 0,849 GiB (456 millones de parametros) que la generacion de texto nunca utiliza. El resultado es un paquete de 8,72 GiB con 629 tensores y un BPW efectivo de 8,414, pensado para ejecutarse en Apple Silicon mediante la libreria MLX y la pila mlx-vlm.

El modelo base emplea la arquitectura qwen3_5 con atencion hibrida y una longitud de contexto heredada de 262.000 tokens, lo que lo situa en la gama de modelos de ~9.000 millones de parametros con ventana de contexto extendida. Esta compilacion concreta no altera el comportamiento del texto: las metricas de calidad medidas (NLL de 0,736, Top-1 de 0,803 y 1,4% de 4-gramas repetidos mas largo) son identicas a las del pack con vision.

Su relevancia practica es doble: por un lado, reduce el peso en disco y en memoria respecto al pack multimodal, y por otro demuestra que la eliminacion de la torre de vision no degrada la generacion de texto. Esta pensado para desarrolladores que trabajan en macOS con chips Apple Silicon y quieren un modelo de ~9B con contexto muy largo sin cargar modulos multimodales innecesarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 con atencion hibrida (hybrid-attention), transformer |
| Parametros totales | 8.953.803.264 (~8,95B) en el checkpoint safetensors; el pack text-only elimina 456,0M de parametros de vision |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | MXFP8 (cuerpo mxfp8, embedding y LM head en MXFP8); 8 bits; BPW efectivo 8,414 |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX (libreria mlx, requiere mlx-vlm 0.8.0+) |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B utiliza la arquitectura qwen3_5, una familia de transformers con atencion hibrida, segun las etiquetas del repositorio. Esta compilacion es una cuantizacion post-entrenamiento: no se ha reentrenado ni ajustado el modelo, sino que se han convertido los pesos a MXFP8 con MLX y se ha eliminado la torre de vision. El proceso de eliminacion se documenta con dos scripts (`strip_vision.py` y `verify.py`) que permiten reproducir el empaquetado y verificar claves y dtypes contra el cargador.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base paso por RLHF o DPO; la model card de esta compilacion no lo detalla. La innovacion tecnica destacable de este paquete es la eliminacion selectiva de la torre de vision (333 tensores, 13,6% del pack) manteniendo intacto el resto de pesos byte a byte, lo que reduce el tamano en disco de 9,46 GiB a 8,72 GiB sin cambiar el comportamiento del texto.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base qwen3_5).
- Ventana de contexto de 262.000 tokens, adecuada para documentos largos y conversaciones extensas.
- Ejecucion nativa en Apple Silicon mediante MLX y mlx-vlm 0.8.0+.
- Integracion con LM Studio: aparece listado con arquitectura `qwen3_5`, carga con `lms load` (8,63 GiB residentes) y sirve chat completions via `/v1`.
- Sin soporte de vision: la entrada de imagen y video se ha eliminado junto con los procesadores asociados.
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede gestionar dialogos multi-turno con contexto de 262K tokens y ejecutarse en Apple Silicon con MLX, sin depender de servicios en la nube.
- Procesamiento de documentos largos: analisis y resumen de contratos, informes o libros completos aprovechando la ventana de contexto extendida, en un equipo de sobremesa con GPU integrada de Apple.
- Generacion de codigo en flujos de desarrollo locales: integracion en editores o scripts de automatizacion mediante la API `/v1` que expone LM Studio, con pesos de 8 bits que reducen el consumo de memoria.
- Prototipado rapido de aplicaciones de texto: el paquete de 8,72 GiB se descarga y carga con un solo comando (`hf download` + `mlx_vlm.load`), lo que agiliza la experimentacion.
- Despliegue en entornos con memoria limitada: al eliminar la torre de vision, se ahorran 0,849 GiB y 456M de parametros en comparacion con el pack multimodal, util en Mac con 16-24 GB de memoria unificada.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de MXFP8 frente a otros formatos, ya que la model card documenta NLL, Top-1 y repeticion de 4-gramas.
- Chatbot de atencion al cliente en ingles: con contexto largo y servidor compatible con la API de OpenAI via LM Studio, se puede desplegar un asistente que mantenga historial extenso de conversacion.

## Benchmarks y rendimiento

La model card solo publica metricas de calidad comparativas entre este pack y el pack con vision, no benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Este pack (text-only) | Pack mxfp8 con vision |
|---|---|---|
| NLL | 0,736 | 0,736 |
| Top-1 | 0,803 | 0,803 |
| 4-grama repetido mas largo | 1,4% | 1,4% |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 8,72 GiB en disco; 8,63 GiB residentes al cargar en LM Studio. En Apple Silicon se usa memoria unificada, por lo que se recomienda al menos 16 GB para dejar margen al sistema y al contexto.
- GPU recomendadas: chips Apple Silicon (series M1, M2, M3, M4 y variantes Pro/Max/Ultra) con MLX. No se documenta soporte para GPUs NVIDIA o AMD en esta compilacion.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no esta pensado para GPUs de escritorio convencionales por el formato MLX.
- Opciones de despliegue: MLX con mlx-vlm 0.8.0+, LM Studio (`lms load`, API `/v1`), y descarga via `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-9B-mlx-mxfp8-text (este) | ~8,95B (sin 456M de vision) | 262K | MLX MXFP8, safetensors | MIT | Text-only, Apple Silicon |
| Ornith-1.5-9B-mlx-mxfp8 | ~9,4B (incluye vision) | 262K | MLX MXFP8, safetensors | MIT | Multimodal, mismo autor |
| Ornith-1.5-9B (base) | ~8,95B | 262K | safetensors | MIT | Modelo original de ornith-ai |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se documentan capacidades multilingues.
- No acepta entrada de imagen ni video: la torre de vision y los procesadores asociados se han eliminado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de fidelidad.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la model card.
- Dependencia de la pila MLX y de mlx-vlm 0.8.0+; no es portable a otros runtimes sin conversion adicional.
- El aviso `Checkpoint has no weights for module(s): vision_tower` al cargar es esperado, pero puede confundir en pipelines automatizados.
- Licencia MIT permite uso comercial, pero al ser una cuantizacion de un modelo base conviene verificar los terminos del modelo original ornith-ai/Ornith-1.5-9B.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria del paquete.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bouroo/Ornith-1.5-9B-mlx-mxfp8-text
- Pack con vision (mismo autor): https://huggingface.co/bouroo/Ornith-1.5-9B-mlx-mxfp8
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
