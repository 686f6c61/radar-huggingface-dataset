# IFM/K2-Horizon-32B-NVFP4

## Resumen

K2-Horizon-32B-NVFP4 es la versión cuantizada en NVFP4 de K2-Horizon-32B, un modelo denso de tipo decoder-only de 32B parámetros desarrollado por IFM. Se trata de un checkpoint intermedio (Stage 1) de la familia K2-Horizon, con una ventana de contexto nativa de 512K tokens (524.288 tokens), entrenado principalmente para tareas agénticas, de código y razonamiento. La cuantización NVFP4 aplica formato de 4 bits a todos los pesos y activaciones de las capas lineales excepto `lm_head`, reduciendo la huella de memoria y habilitando inferencia más rápida en hardware compatible.

La relevancia de esta ficha radica en que el modelo se distribuye con pesos abiertos bajo licencia Apache 2.0, junto con el código de entrenamiento, el código de evaluación y los datasets de entrenamiento publicados. Además, el autor indica que se publicarán checkpoints intermedios para estudiar la evolución de capacidades a lo largo del entrenamiento. El repositorio ocupa 23,3 GB y requiere GPUs NVIDIA Blackwell (serie B) o posteriores con soporte nativo de NVFP4 para su despliegue.

Es importante señalar que el modelo base tiene 32,2B parámetros sin contar embeddings de entrada y `lm_head`, y 34,8B contándolos. El recuento de parámetros del repositorio en Hugging Face no debe usarse para inferir el tamaño real del modelo, ya que los tensores cuantizados están empaquetados y acompañados de tensores de escala adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (k2_horizon) |
| Parametros totales | 32,2B (sin embeddings ni LM head); 34,8B con ellos |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantizacion | NVFP4 (pesos y activaciones en 4 bits); el modelo base está en BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, NVFP4) |

## Arquitectura y entrenamiento

K2-Horizon-32B es un transformer decoder-only denso de 32B parámetros. Durante el midtraining se extendió la ventana de contexto hasta 512K tokens, y todos los checkpoints posteriores al final del midtraining soportan esa longitud. La versión NVFP4 cuantiza todos los pesos y activaciones de las capas lineales a NVFP4, excepto `lm_head`, mediante `compressed-tensors`.

Los datasets de entrenamiento publicados son IFM/TxT360-v2, IFM/Code-Reasoning, IFM/Math-Reasoning y IFM/Pretrain-Behaviors. El autor publica además el código de entrenamiento (xllm), el código de evaluación (Eval360) y el DATA_NAVIGATOR con la receta de datos. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo corresponde a la etapa 1 del entrenamiento final; se ha anunciado una etapa 2.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y resolución de problemas matemáticos (dataset Math-Reasoning).
- Generación y razonamiento sobre código (dataset Code-Reasoning).
- Evaluación en benchmarks agénticos, de código y de razonamiento, según la model card.
- Ventana de contexto de 512K tokens, adecuada para tareas de contexto largo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el autor menciona evaluación en benchmarks agénticos, pero no se detallan capacidades específicas.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Análisis de documentos extensos: con 512K tokens de contexto, el modelo puede procesar libros completos, informes técnicos o bases de código extensas en una sola pasada sin fragmentación.
- Asistente de programación en repositorios grandes: el contexto de 512K permite incluir múltiples archivos y dependencias, y el entrenamiento en Code-Reasoning lo hace adecuado para tareas de generación y revisión de código.
- Razonamiento matemático asistido: el entrenamiento específico en Math-Reasoning lo orienta a resolución de problemas paso a paso en entornos educativos o de análisis.
- Evaluación de capacidades agénticas: el modelo se evalúa en benchmarks agénticos, por lo que puede usarse como base para experimentos de agentes en investigación.
- Estudio de evolución de capacidades: al publicarse checkpoints intermedios, es útil para investigar cómo cambian las capacidades a lo largo del entrenamiento.
- Inferencia de bajo consumo de memoria: la cuantización NVFP4 reduce la huella de memoria frente al BF16, permitiendo desplegar un modelo de 32B en GPUs Blackwell con menos VRAM.
- Investigación reproducible: con código de entrenamiento, evaluación y datasets públicos, sirve como base para reproducir y extender experimentos.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa con modelos densos de pesos abiertos (Qwen3.8-27B, Muse Glimmer-30B, IBM Granite 4.2 30B) y con modelos MoE y cerrados, pero los datos numéricos de la tabla no están disponibles en la información proporcionada. El autor indica que el modelo NVFP4 muestra un rendimiento ligeramente inferior al modelo BF16 original en sus evaluaciones.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 23,3 GB en disco; la VRAM de inferencia depende de la longitud de contexto y del overhead de activaciones, no disponible con precisión.
- GPU recomendadas: NVIDIA Blackwell (serie B) o posteriores con soporte nativo de NVFP4, según la model card.
- Compatibilidad con GPU consumer: no disponible; la cuantización NVFP4 requiere hardware Blackwell.
- Opciones de despliegue: transformers (librería declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| K2-Horizon-32B-NVFP4 | 32B (34,8B con embeddings) | 512K | Apache 2.0 | Pesos abiertos |
| Qwen3.8-27B | 27B | No disponible | No disponible | Pesos abiertos (según la tabla de la model card) |
| Muse Glimmer-30B | 30B | No disponible | No disponible | Pesos abiertos (según la tabla de la model card) |
| IBM Granite 4.2 30B | 30B | No disponible | No disponible | Pesos abiertos (según la tabla de la model card) |

Los datos de rendimiento comparativo no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; como todo modelo generativo, existe riesgo, pero no se documenta.
- Limitaciones de idioma: solo inglés; no se garantiza rendimiento en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datasets.
- Requisito de hardware: la cuantización NVFP4 exige GPUs NVIDIA Blackwell (serie B) o posteriores; no funciona en hardware anterior.
- Checkpoint intermedio: el modelo corresponde a la etapa 1 del entrenamiento final; se ha anunciado una etapa 2 con resultados pendientes.
- Rendimiento ligeramente inferior al BF16: el autor advierte de una caída de rendimiento respecto al modelo original.
- Recuento de parámetros: el número del sidebar de Hugging Face no refleja el tamaño real del modelo por el empaquetado de tensores cuantizados.
- Tool calling y capacidades agénticas: no se detallan mecanismos específicos de function calling.

## Enlaces

- Hugging Face: https://huggingface.co/IFM/K2-Horizon-32B-NVFP4
- Modelo base: https://huggingface.co/IFM/K2-Horizon-32B
- Código de entrenamiento: https://github.com/ifm-ai/xllm
- Código de evaluación: https://github.com/ifm-ai/Eval360
- Data Navigator: https://github.com/ifm-ai/DATA_NAVIGATOR
- Colección de datos de entrenamiento: https://huggingface.co/collections/IFM/k2-horizon-training-data
- Paper: arxiv:2611.21003
