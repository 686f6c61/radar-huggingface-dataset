# ggufvault/Qwen3.5-0.8B-i1-GGUF

## Resumen

Qwen3.5-0.8B-i1-GGUF es una coleccion de cuantizaciones GGUF de tipo iMatrix (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) generadas por el usuario ggufvault a partir del modelo base Qwen/Qwen3.5-0.8B, un modelo de ~773-873 millones de parametros con arquitectura `Qwen3_5ForConditionalGeneration` (multimodal, texto e imagen) y licencia Apache 2.0. El objetivo de esta publicacion es ofrecer versiones comprimidas con proteccion de tensores de salida y embeddings en `Q8_0`, pensadas para ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La relevancia de esta ficha radica en que permite desplegar un modelo Qwen 3.5 de menos de mil millones de parametros en hardware muy modesto, incluyendo CPU y GPUs de consumo, manteniendo el chat template ChatML con soporte de modo thinking y de tool calling. Es una opcion practica para prototipado rapido, aplicaciones embebidas y entornos con restricciones de memoria.

No se dispone de informacion publica sobre la longitud de contexto, los idiomas soportados ni resultados de benchmarks del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, texto e imagen) |
| Parametros totales | 772.845.888 (metadatos del Hub); la model card indica 873M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix, con tensores de salida y embeddings en Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B emplea la clase `Qwen3_5ForConditionalGeneration`, lo que indica una arquitectura transformer multimodal capaz de procesar texto e imagen (el chat template incluye tokens especiales `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>`, ademas de `<|video_pad|>`). El repositorio aqui descrito no entrena un modelo nuevo: aplica cuantizacion no lineal de tipo iMatrix sobre los pesos del modelo base, con proteccion adicional de tensores criticos (`sota_protect`) y salida/embeddings en `Q8_0` para preservar calidad.

La calibracion de las cuantizaciones utiliza el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratificada cubre chat multi-turno, tool calling, razonamiento matematico con cadena de pensamiento y codigo Python. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion completa de su dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con chat template ChatML y etiquetas think para modo de razonamiento.
- Procesamiento de imagen y video a traves de tokens especiales de vision definidos en el chat template (la model card etiqueta el modelo como `image-text-to-text`).
- Tool calling y function calling: el template soporta el bloque `<tools>` y la respuesta estructurada en `<tool_call>` con parametros nombrados.
- Razonamiento multi-paso y cadena de pensamiento mediante modo thinking.
- Generacion de codigo y resolucion de problemas matematicos (el corpus de calibracion incluye GSM8K y codigo Python).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Compatibilidad con endpoints y runtimes: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y el pipeline de transformers.

## Casos de uso

- Asistente conversacional local en escritorio: con menos de 1.000 millones de parametros y cuantizacion IQ3_M o IQ4_XS, cabe en cualquier portatil moderno y puede ejecutarse en Ollama o LM Studio para atencion al usuario sin dependencia de la nube.
- Prototipado de agentes con tool calling: el chat template incluye el bloque `<tools>` y el formato `<tool_call>`, lo que permite conectar el modelo a APIs externas (busqueda, calculo, bases de datos) en flujos de varios pasos.
- Analisis de imagenes en aplicaciones de bajo coste: al ser un modelo `image-text-to-text` con tokens de vision, puede describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas en un dispositivo con recursos limitados.
- Generacion y revision de codigo en entornos de desarrollo: el corpus de calibracion incluye `python_code_instructions_18k_alpaca`, por lo que el modelo es util para autocompletado, explicacion de fragmentos y generacion de tests en pipelines de integracion continua.
- Educacion y tutoria matematica: el modo thinking y el entrenamiento con GSM8K permiten resolver problemas paso a paso y explicar el razonamiento al estudiante.
- Despliegue en entornos con memoria restringida: las variantes IQ3_M e IQ4_XS reducen el peso del modelo hasta ~0,6-0,8 GB, lo que facilita su inclusion en contenedores, Raspberry Pi o GPUs integradas.
- Evaluacion comparativa de cuantizaciones: al ofrecer tres niveles IQ distintos sobre el mismo modelo base, permite medir la perdida de calidad frente al modelo original en tareas de chat, codigo y matematicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la etiqueta `eval-results` pero no incluye tablas con metricas concretas (MMLU, HumanEval, GSM8K u otras) para esta cuantizacion ni para el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~0,6 GB (IQ3_M) y ~0,9 GB (IQ4_NL) para los pesos, mas el espacio del contexto KV cache, que depende de la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre es suficiente; modelos como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo sin problema, aunque el modelo esta claramente orientado a hardware de gama baja.
- Cabe en GPU de consumo: si, en practicamente todas las GPU consumer modernas, y tambien en CPU con instrucciones AVX2.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y transformers con soporte GGUF. La model card indica que el chat template esta listo para `--jinja`.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-i1-GGUF (este) | ~773M-873M | no disponible | Apache 2.0 | GGUF (IQ3_M, IQ4_XS, IQ4_NL) | Multimodal texto-imagen, tool calling, modo thinking |
| Qwen/Qwen3.5-0.8B (base) | ~773M-873M | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| ggufvault/Qwen3.5-0.8B-GGUF | ~773M-873M | no disponible | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantizaciones K-quant estandar del mismo autor |

Las alternativas de otros fabricantes en el rango sub-1B (por ejemplo, modelos de la familia Llama o Gemma de tamano equivalente) no se han incluido porque no se dispone de datos verificados en la informacion proporcionada.

## Limitaciones y advertencias

- Al tratarse de una cuantizacion, existe perdida de calidad frente al modelo base en tareas sensibles a la precision numerica, especialmente en IQ3_M.
- El modelo base tiene menos de mil millones de parametros, por lo que su capacidad de razonamiento complejo, conocimiento factual y seguimiento de instrucciones largas es limitada en comparacion con modelos de mayor tamano.
- Riesgo de alucinacion: como todo modelo de lenguaje de este tamano, puede inventar hechos, citas o APIs; se recomienda validacion en produccion.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide garantizar el rendimiento en conversaciones largas.
- Los idiomas soportados no estan documentados; no se puede confirmar el rendimiento en castellano sin evaluacion propia.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-0.8B por si el autor original anade terminos adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria del resultado de las cuantizaciones.
- Las etiquetas de vision (`image-text-to-text`) provienen del modelo base; no se detalla en la model card si las cuantizaciones IQ conservan plenamente el proyector multimodal.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-0.8B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Cuantizaciones K-quant estandar del mismo autor: https://huggingface.co/ggufvault/Qwen3.5-0.8B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
