# ggufvault/Nanbeige4.3-3B-i1-GGUF

## Resumen
Nanbeige4.3-3B-i1-GGUF es la version cuantizada a GGUF del modelo Nanbeige/Nanbeige4.3-3B mantenida por ggufvault, una de las colecciones de cuantizacion activa en Hugging Face. Es un modelo de lenguaje de tipo causal (arquitectura NanbeigeForCausalLM) con 4.169.800.704 parametros totales segun los metadatos del Hub, disenado para generacion de texto en ingles y chino y orientado a uso conversacional y de agente. La cuantizacion en formato GGUF permite ejecutarlo localmente con llama.cpp, Ollama, LM Studio, Jan o Open WebUI sin necesidad de GPU de datacenter.

La relevancia de esta ficha reside en dos factores: por un lado, el contexto declarado de 524.288 tokens, que lo situa en una categoria poco comun entre modelos de ~4B; por otro, la combinacion de licencia Apache 2.0 y cuantizaciones no lineales IQ (IQ4_NL, IQ4_XS, IQ3_M) con proteccion de tensores de salida y embeddings en Q8_0, que permite reducir huella de memoria manteniendo precision en las capas mas sensibles. El modelo base pertenece a la familia Nanbeige y es el sucesor directo de Nanbeige4.2-3B.

Al tratarse de una cuantizacion derivada y no del modelo original, los datos de arquitectura interna, datos de entrenamiento y benchmarks no estan disponibles en esta ficha mas alla de lo publicado en la model card. Las descripciones de entrenamiento y rendimiento se marcan como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NanbeigeForCausalLM (transformer causal de decodificacion, segun metadatos del Hub) |
| Parametros totales | 4.169.800.704 (aproximadamente 4.17B) |
| Parametros activos | no disponible |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repositorio hermano ggufvault/Nanbeige4.3-3B-GGUF |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo principal de 8.2 GB); tambien accesible como transformers/custom_code |

## Arquitectura y entrenamiento
La arquitectura declarada en los metadatos es NanbeigeForCausalLM, un transformer causal de decodificacion con 4.17B parametros. La model card del autor (ggufvault) describe las cuantizaciones como "i1-GGUF" con proteccion de tensores (perfil sota_protect y corpus de referencia bartowski_v6), incluyendo tensores de salida y de embedding en Q8_0 para preservar calidad numerica. La cuantizacion se realizo con llama.cpp, y el chat template se copia del modelo base Nanbeige/Nanbeige4.3-3B.

No se dispone en la informacion proporcionada de detalles sobre corpora de preentrenamiento del modelo base (numero de tokens, composicion, uso de RLHF o DPO), ni sobre innovaciones tecnicas internas como atencion lineal, decodificacion especulativa o variantes de atencion. Lo unico documentado es el proceso de cuantizacion: corpus de calibracion de 20.480 tokens aproximados (`--chunks 40 --chunk 512`), con mezcla estratificada de chat multi-turno, function/tool calling, razonamiento (CoT) y codigo, compuesta por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca.

## Capacidades
- Generacion de texto conversacional multi-turno con plantilla ChatML estilo Qwen (etiquetas `im_start` / `im_end`, segun la model card).
- Modo de razonamiento: la model card indica "ChatML (Qwen / Thinking-Ready)", es decir, plantilla preparada para etiquetas think cuando el modelo base las emite.
- Tool calling / function calling con esquema XML `<tools>...</tools>` y `<tool_call>` con argumentos en JSON; la plantilla Jinja admite modo `json` o `xml`.
- Uso como agente multi-paso: la plantilla declara como objetivo llamadas a funcion encadenadas y sintesis final de resultados.
- Soporte multilingue limitado a ingles y chino.
- Capacidad de codigo y matematicas segun el tipo de prompts presentes en el corpus de calibracion (CoT y Python code instructions).
- Capacidad multimodal: no (la plantilla Jinja incluye un aviso explicito indicando que el modelo no puede procesar imagen, video o audio).
- Integracion con motores llama.cpp, Ollama, LM Studio, Jan y Open WebUI; compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso
- Asistente conversacional local en escritorio: con cuantizaciones IQ3_M o IQ4_XS el modelo cabe en GPUs de 8-12 GB, lo que permite desplegar un chatbot privado via Ollama o LM Studio sin depender de APIs en la nube.
- Agente de herramientas en un flujo tipo ReAct: la plantilla ChatML con seccion `<tools>` y salida `<tool_call>` en JSON permite conectar el modelo a APIs internas para consultar bases de datos, hacer calculos o ejecutar tareas administrativas.
- Procesamiento de documentos largos de hasta 512K tokens declarados: adecuado para resumir expedientes extensos o recuperar informacion en contextos muy largos siempre que la calidad real en ese rango se valide empíricamente.
- Generacion asistida de codigo en pipelines ligeros: con el corpus de calibracion incluyendo Python code instructions, puede usarse como autocompletado o generador de tests en entornos sin conectividad externa.
- Educacion y tutoria en chino e ingles: con contexto largo y soporte de tool calling, puede construir ejercicios, seguir conversaciones y usar calculadora externa como herramienta.
- Prototipado de asistentes en entornos con recursos limitados: disponibilidad de cuantizaciones IQ3_M y IQ4_XS permite desplegar en portatiles o mini-PCs, sirviendo como baseline para evaluar antes de invertir en modelos mayores.
- Integracion en Open WebUI o Jan como backend local para usuarios que necesitan un modelo Apache 2.0 sin dependencias de proveedor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El modelo card incluye la etiqueta `eval-results`, pero no aporta tablas con MMLU, HumanEval, GSM8K u otras metricas comparables.

## Requisitos de hardware
- VRAM estimada (inferencia, solo pesos): aproximadamente 2,7 GB para IQ3_M; alrededor de 3,0-3,5 GB para IQ4_XS; aproximadamente 3,5-4,0 GB para IQ4_NL. Los pesos Q8_0 / Q6_K / Q5_K_M del repositorio hermano requieren mas memoria (del orden de 4,5-6,0 GB).
- Overhead de contexto: la ventana maxima declarada es de 524.288 tokens; la KV cache crecera proporcionalmente. En practica conviene limitar el contexto a decenas de miles de tokens en consumer GPU para evitar OOM.
- GPU recomendadas: RTX 3060 12 GB o superior para cuantizaciones IQ4/IQ3 con contexto moderado; RTX 4070 / 4090 o GPUs de datacenter (A10, L4, A100, H100) si se necesita contexto muy largo y throughput alto.
- Cabe en GPU consumer: si, dentro de GPUs de 8-12 GB para cuantizaciones IQ*; con cuantizaciones Q5/Q6/Q8 de mayor precision la recomendacion es 12-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, endpoints compatibles. Los formatos Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en ggufvault/Nanbeige4.3-3B-GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No disponible. No se han proporcionado datos de benchmarks ni referencias a modelos comparables equivalentes en ventana de 512K dentro de ~4B parametros. A efectos practicos de despliegue, la comparacion mas directa dentro del propio proyecto es con ggufvault/Nanbeige4.3-3B-GGUF (mismas parametros y contexto, cuantizaciones K-quants clasicas en lugar de iMatrix), y con el modelo base sin cuantizar Nanbeige/Nanbeige4.3-3B.

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ggufvault/Nanbeige4.3-3B-i1-GGUF (esta ficha) | 4.17B | 512K | GGUF (iMatrix IQ4_NL, IQ4_XS, IQ3_M) | Apache 2.0 | Proteccion de tensores en Q8_0 |
| ggufvault/Nanbeige4.3-3B-GGUF | 4.17B | 512K | GGUF (K-quants clasicas) | Apache 2.0 | Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Nanbeige/Nanbeige4.3-3B | 4.17B | 512K | safetensors (transformers) | Apache 2.0 | Modelo base original |

## Limitaciones y advertencias
- Sesgos: no documentados en la informacion proporcionada; al estar entrenado principalmente en ingles y chino, es previsible un desempeno menor en castellano y en otras lenguas no listadas.
- Alucinacion: al ser un modelo de ~4B, el riesgo de alucinacion es mayor que en modelos mas grandes; en particular el modo "thinking" y el razonamiento multi-paso deben validarse con evals propios.
- Contexto: aunque el rango declarado es 524.288 tokens, no hay benchmarks que verifiquen la calidad efectiva ("needle in a haystack", QA en contexto largo) en ese rango; en modelos de este tamano la atencion suele degradarse antes de alcanzar el limite nominal.
- Tool calling: la plantilla es ChatML XML/JSON; dependiendo del runtime (Ollama, llama.cpp) el parsing de `<tool_call>` puede requerir configuracion adicional o `--jinja`.
- Licencia: Apache 2.0 permite uso comercial sin restricciones de atribucion mas alla del aviso de copyright; no obstante, al ser una cuantizacion derivada, conviene mantener la atribucion a Nanbeige y ggufvault.
- Cuantizacion: IQ3_M e IQ4_XS reducen calidad respecto al modelo original; en tareas de codigo y matematicas el impacto suele ser mas visible. Recomendado validar en cada cuantizacion antes de usar en produccion.
- No multimodal: no procesa imagen, audio ni video; intentara refusar segun el propio template.
- Integracion con transformers: el tag `custom_code` implica `trust_remote_code=True` con el correspondiente riesgo de ejecucion de codigo.
- Disponibilidad de la cuantizacion: se actualizo el 2026-12-29 y se han contabilizado 2.508 descargas; el mantenimiento comunitario puede variar.

## Enlaces
- Ficha de la cuantizacion: https://huggingface.co/ggufvault/Nanbeige4.3-3B-i1-GGUF
- Repositorio GGUF con K-quants clasicas: https://huggingface.co/ggufvault/Nanbeige4.3-3B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo anterior de la familia: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Perfil del autor de cuantizaciones: https://huggingface.co/ggufvault
- llama.cpp (runtime de referencia): https://github.com/ggml-org/llama.cpp
