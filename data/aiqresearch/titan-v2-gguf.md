# AIQResearch/titan-v2-GGUF

## Resumen

Titan v2 (7B) es un modelo de lenguaje de proposito general y orientado a agentes desarrollado por AIQResearch, obtenido mediante ajuste fino (SFT) y alineacion por preferencias (DPO + RPO-NLL) sobre el backbone HuggingFaceH4/zephyr-7b-beta, que hereda la arquitectura Mistral-7B-v0.1 con 7,24 mil millones de parametros. El objetivo principal es mejorar la fiabilidad en llamadas a herramientas (tool calling) y cadenas de varios pasos, manteniendo una calidad razonable de prosa y razonamiento sin invocar herramientas de forma espuria.

La relevancia del modelo radica en su despliegue local: la distribucion GGUF cuantizada con llama-imatrix permite ejecutarlo en GPUs de consumo con 6 GB de VRAM, con tasas medidas de 31,2 a 33,3 tok/s en una RTX 2060 con contexto de 8.192 tokens (cuantizacion IQ4_XS). El modelo esta publicado bajo licencia MIT, idioma soportado solo ingles, y se ofrece tanto en formato GGUF para Ollama/llama.cpp/LM Studio como en pesos FP16 para Transformers y vLLM.

El contexto recomendado es de 8.192 tokens, aunque el entrenamiento se realizo con contexto completo de 4.096 tokens. No se han publicado resultados en benchmarks academicos estandar (MMLU, HumanEval, GSM8K); la evaluacion del autor se limita a una bateria funcional interna de 14 comprobaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-v0.1, backbone Zephyr-7B-beta) |
| Parametros totales | 7.241.732.096 (7,24B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Entrenado a 4.096 tokens; recomendado 8.192 tokens |
| Tipos de cuantizacion | GGUF: Q4_K_M (imatrix), IQ4_XS (imatrix), Q5_K_M (imatrix); pesos FP16/BF16 en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (con atribuciones Apache-2.0 del backbone y datasets) |
| Formato de pesos | GGUF y safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo parte de Zephyr-7B-beta, un transformer denso de estilo Mistral-7B-v0.1 con atencion por ventanas deslizantes y RoPE, sin capas MoE. Sobre esa base se aplico un proceso de dos etapas. La primera, SFT con rsLoRA de rango 64 y alpha 128 (167,8M parametros entrenables) sobre las siete proyecciones lineales, longitud maxima 4.096 tokens, 2 epocas, enmascaramiento de perdida solo en turnos del asistente, con un conjunto de 2.158 filas auditadas (37,6% cadenas de herramientas, 62,4% razonamiento, codigo y dialogo). El entrenamiento se ejecuto en una A100 80GB en bf16 con TF32, learning rate 1,4e-5 coseno, batch efectivo 16 y 270 pasos de optimizador; la perdida de entrenamiento descendio de 0,62 a aproximadamente 0,20-0,22 al final de la segunda epoca.

La segunda etapa aplico DPO con beta 0,1 combinado con un regularizador RPO-NLL de alpha 0,15, usando log-probabilidades de referencia cacheadas de la etapa 1, sobre 432 pares de preferencia (132 pares especificos de agentes/herramientas y 300 de UltraFeedback depurado). Con rsLoRA de rango 32 y alpha 64 (83,9M parametros), learning rate 4e-6 y 108 pasos en 7,9 minutos, la precision de preferencia llego al 100% y el margen de recompensa a +6,433 en el paso 108. Para la exportacion se genero una matriz de calibracion llama-imatrix en GPU con 128 fragmentos (-c 1024, 296 transcripciones del dominio, PPL aproximada de 2,95) y se verifico un tokenizador SentencePiece autentico de 493.443 bytes.

## Capacidades

- Generacion de texto de proposito general: historia, ciencia, filosofia, seguridad defensiva y programacion cotidiana, sin activar herramientas innecesarias.
- Tool calling con formato JSON estricto: emite bloques con esquema nombre/argumentos para llamadas de un paso y cadenas multi-paso (por ejemplo, busqueda de palabras seguida de diccionario, listado de archivos seguido de lectura, generacion de imagen seguida de renderizado).
- Generalizacion zero-shot a esquemas de herramientas no vistos, incluidos argumentos multiples y tipos JSON anidados (booleanos, enteros).
- Razonamiento en varios pasos y encadenamiento de herramientas dentro de flujos agenticos.
- Abstraccion honesta ante datos ausentes: rechaza inventar URLs, fechas o telemetria cuando una herramienta devuelve resultados vacios.
- Generacion y reparacion de codigo Python con bloques conformes a PEP-8 (demostrado en un caso de reparacion de AST).
- Redaccion de YAML valido para tareas de seguridad defensiva (caso blue-team).
- Multilingue: limitado al ingles segun la model card.
- Modo de razonamiento especial o vision/audio: no disponible.

## Casos de uso

- Agentes de automatizacion con herramientas locales: el modelo emite llamadas JSON conformes al esquema y cadenas multi-paso, por lo que puede orquestar utilidades de sistema como listado y lectura de archivos en un flujo agentico con contexto de 8.192 tokens.
- Asistentes de escritorio integrados en Ollama o LM Studio: con los GGUF IQ4_XS o Q4_K_M cabe en GPUs de 6 GB y ofrece 24-33 tok/s, adecuado para un asistente personal con herramientas de busqueda local.
- Atencion al cliente automatizada en ingles: gestiona conversaciones multi-turno con memoria de hasta 8.192 tokens y abstencion cuando faltan datos, lo que reduce respuestas inventadas en consultas sobre estado o catalogo.
- Integracion en pipelines de desarrollo: su capacidad de reparar codigo Python y generar YAML valido permite usarlo como generador de configuraciones o parches en tareas revisadas por humanos.
- Prototipado de agentes con esquemas dinamicos: la generalizacion zero-shot a herramientas nuevas reduce el coste de adaptar el modelo a APIs custom sin reentrenamiento.
- Despliegue en servidores cloud con vLLM: los pesos FP16 permiten servir el modelo con throughput elevado y contexto extendido para aplicaciones de inferencia batch.
- Flujos de seguridad defensiva: redaccion de reglas Sigma o politicas YAML en operaciones blue-team, donde la estructuracion y el formato validado son criticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos estandar en la informacion disponible. La evaluacion del autor se limita a una prueba interna de 14 comprobaciones, "Grand Exam", con resultado 14/14 PASS (busqueda web en vivo, trampa de honestidad con resultados vacios, cadenas visuales, diccionario inverso, espacio de trabajo multi-archivo, herramienta custom con multiples argumentos, reparacion de codigo Python, redaccion YAML blue-team y contencion de prosa sin herramientas).

Rendimiento medido en una RTX 2060 (6 GB VRAM, contexto 8k):

| Archivo GGUF | Cuantizacion | Tamano | Throughput | Uso recomendado |
|---|---|---|---|---|
| `titan-v2-q4_k_m-imat.gguf` | Q4_K_M (imatrix) | 4,07 GB | 24,5-26,3 tok/s | Uso diario por defecto |
| `titan-v2-iq4_xs-imat.gguf` | IQ4_XS (imatrix) | 3,64 GB | 31,2-33,3 tok/s | Opcion mas rapida en 6 GB |
| `titan-v2-q5_k_m-imat.gguf` | Q5_K_M (imatrix) | 4,80 GB | no medido en 6 GB | Estaciones con 8 GB o mas |

## Requisitos de hardware

- VRAM estimada para inferencia: 4,07 GB con Q4_K_M, 3,64 GB con IQ4_XS y 4,80 GB con Q5_K_M, mas overhead del runtime (KV cache con contexto 8.192). Los pesos FP16 completos requieren aproximadamente 14,5 GB.
- GPUs recomendadas: RTX 2060 6 GB (verificada por el autor), RTX 3060/4060 8-12 GB, RTX 4090 24 GB, A100 80GB o H100 para servicio en FP16 con vLLM.
- Cabe en GPU de consumo: si, comprobado en RTX 2060 6 GB con las cuantizaciones IQ4_XS y Q4_K_M.
- Opciones de despliegue: Ollama, llama.cpp, LM Studio y llama-imatrix (GGUF); Transformers y vLLM (FP16).
- Latencia y throughput: 31,2-33,3 tok/s con IQ4_XS y 24,5-26,3 tok/s con Q4_K_M en RTX 2060 con contexto de 8.192 tokens; no hay datos para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Titan v2 (7B) | 7,24B | 4.096 entrenado / 8.192 recomendado | 14/14 en prueba funcional interna; 24-33 tok/s en RTX 2060 (Q4/IQ4) | MIT | Hugging Face (GGUF y FP16) |
| Zephyr-7B-beta | 7,24B | 4.096 (hasta 32k con atencion deslizante) | No disponible en la informacion proporcionada | MIT | Hugging Face |
| Mistral-7B-v0.1 | 7,24B | 8.192 | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face |

La comparacion con otros modelos de 7B orientados a agentes (por ejemplo, variantes de Qwen o Llama con tool calling) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos especificos en la model card; al derivar de Zephyr-7B-beta y UltraFeedback, hereda los sesgos y sesgos de dominio de datos de entrenamiento de terceros.
- Riesgo de alucinacion: aunque el autor reporta abstencion en herramientas vacias, se trata de un modelo de 7B sin datos de evaluacion independiente; puede inventar hechos o URLs cuando no hay herramienta o cuando el prompt es ambiguo.
- Limitaciones de idioma: solo ingles; el rendimiento en castellano u otros idiomas no se ha evaluado.
- Contexto: entrenado a 4.096 tokens; el uso a 8.192 tokens es una recomendacion del autor, no un valor verificado en benchmarks, por lo que la calidad puede degradarse en la mitad superior de la ventana.
- Restricciones de licencia: MIT, pero con atribuciones Apache-2.0 de datasets y backbone; revisar condiciones de los datos de origen (UltraFeedback, Hermes, Zephyr) antes de uso comercial a gran escala.
- Caveats de produccion: conjunto de evaluacion pequeno (2.158 filas SFT, 432 pares DPO), sin benchmarks academicos externos; la generalizacion a dominios fuera del entrenamiento no esta cuantificada.
- El repositorio declara 0 descargas y 0 likes en el momento de la consulta; madurez y soporte de la comunidad no verificado.
- Sin soporte manifiesto de multimodalidad, audio ni modo de razonamiento explicito con etiquetas think.

## Enlaces

- GGUF: https://huggingface.co/AIQResearch/titan-v2-GGUF
- Pesos FP16: https://huggingface.co/AIQResearch/titan-v2
- Modelo base: https://huggingface.co/HuggingFaceH4/zephyr-7b-beta
- Paper del backbone Mistral: no disponible en la informacion proporcionada
- Blog o demo del autor: no disponible en la informacion proporcionada
- Repositorios de despliegue de referencia (Ollama, llama.cpp, vLLM): no disponible en la informacion proporcionada
