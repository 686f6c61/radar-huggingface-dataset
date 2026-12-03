# jiminaa/Nemotron-3.5-Lightning-30B-A3B-PII-GGUF

## Resumen

Nemotron 3.5 Lightning 30B-A3B PII es una adaptacion del modelo base NVIDIA Nemotron 3.5 Lightning 30B-A3B (arquitectura Mixture of Experts, 32.913.266.240 parametros totales) especializada en desidentificacion de datos personales. El desarrollador jiminaa ha fusionado un LoRA de redaccion de PII sobre los pesos BF16 del modelo original, ha convertido el resultado a GGUF y lo ha cuantizado a Q4_K_M para su uso en llama.cpp y LM Studio. El modelo sustituye cada palabra de informacion personal identificable en transcripciones de conversacion por el token `[REDACTED]`, dejando intacto el resto del texto.

La relevancia de esta ficha radica en que combina un modelo base de gran tamano con una tarea muy concreta y medible (redaccion a nivel de palabra), y publica una evaluacion comparativa frente al modelo base sin ajustar. Segun la model card, el ajuste fino eleva la precision de 0,532 (base con razonamiento desactivado) a 0,963 y el kappa de Cohen de 0,654 a 0,956 sobre un conjunto de 8 transcripciones sinteticas (2.792 palabras). La cuantizacion Q4_K_M apenas degrada estas metricas respecto al modelo sin cuantizar (0,964 / 0,964 / 0,963).

El repositorio ocupa 25,4 GB, contiene un unico archivo GGUF y acumula 168 descargas en el momento de la consulta. La licencia es OpenMDW-1.1, heredada del modelo base de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, segun el modelo base Nemotron 3.5 Lightning 30B-A3B |
| Parametros totales | 32.913.266.240 (32,9 mil millones) |
| Parametros activos | no disponible (la nomenclatura A3B del modelo base sugiere aproximadamente 3 mil millones activos, dato no confirmado en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (license: other, license_name: openmdw-1.1) |
| Formato de pesos | GGUF (`nemotron-3.5-lightning-pii-merged-Q4_K_M.gguf`, 25,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, un transformer con arquitectura Mixture of Experts de 32,9 mil millones de parametros totales. Sobre esa base se aplico un LoRA de redaccion de PII (jiminaa/Nemotron-3.5-Lightning-30B-A3B-PII-LoRA) que fue fusionado en los pesos BF16 originales mediante la formula `W + (32 / 8) · (B @ A)` para cada peso objetivo, con calculo en float32. La revision del modelo base utilizada fue `a9904d24bcc1d289a1950fa9d2b978c47cf903b9`.

El proceso de publicacion consistio en tres pasos documentados: fusion del LoRA en BF16, conversion a GGUF BF16 con `convert_hf_to_gguf.py` de llama.cpp (commit `94be107ac2f2069d8751950487fa7c117242111f`) y cuantizacion con `llama-quantize` al formato Q4_K_M. El entrenamiento del LoRA se realizo con el razonamiento desactivado (el turno del asistente comienza con etiquetas think vacias), lo que condiciona el modo de uso recomendado. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Redaccion de PII a nivel de palabra: sustituye cada palabra de informacion personal identificable por `[REDACTED]` y mantiene inalterado el resto del texto.
- Procesamiento de transcripciones de conversacion por fragmentos (chunks), con instruccion de sistema que define la tarea de redaccion.
- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible) y con el formato de chat completions de LM Studio.
- Modo de razonamiento desactivable mediante el parametro `reasoning_effort: "none"`; el uso recomendado es con razonamiento desactivado, tal como se entreno.
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Anonimizacion de transcripciones de soporte al cliente: el modelo recibe cada fragmento de la conversacion y devuelve el texto con nombres, direcciones y otros identificadores sustituidos por `[REDACTED]`, lo que permite almacenar o compartir los registros sin exponer datos personales.
- Preparacion de datasets para entrenamiento: se puede pasar un corpus de dialogos por el modelo antes de publicarlo o reutilizarlo, reduciendo el riesgo de filtrar PII en conjuntos de datos abiertos.
- Cumplimiento de RGPD en pipelines de registro: integrado como paso previo al almacenamiento de logs conversacionales, permite redactar la informacion personal antes de que los datos lleguen a sistemas de analitica o archivo.
- Revision de historiales de chat en produccion: el modelo procesa cada chunk con la misma instruccion de sistema, de modo que se puede desplegar como servicio de redaccion por lotes sobre exportaciones de conversaciones.
- Desidentificacion de notas o transcripciones internas: cualquier texto conversacional con datos de terceros puede pasar por el modelo para producir una version compartible con equipos de investigacion o auditoria.
- Evaluacion y prototipado local: al estar en GGUF Q4_K_M y caber en una sola GPU de consumo con offload completo, sirve para probar flujos de redaccion en LM Studio o llama.cpp antes de invertir en infraestructura mayor.

## Benchmarks y rendimiento

Evaluacion a nivel de palabra frente a la redaccion humana, sobre 8 transcripciones sinteticas reservadas (2.792 palabras), con el mismo prompt y pipeline en todas las ejecuciones:

| Modelo | Precision | Recall | Kappa de Cohen |
|---|---|---|---|
| Base, razonamiento desactivado (BF16) | 0,532 | 0,892 | 0,654 |
| Base, razonamiento por defecto (BF16) | 0,938 | 0,916 | 0,925 |
| Ajustado, razonamiento desactivado (BF16, sin cuantizar) | 0,964 | 0,964 | 0,963 |
| Este GGUF (Q4_K_M, LM Studio), razonamiento desactivado | 0,963 | 0,952 | 0,956 |

El autor advierte que el conjunto de evaluacion es pequeno y que los numeros deben interpretarse como comparacion entre estas ejecuciones, no como garantia de precision general. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria estimada en inferencia: aproximadamente 23,7 GiB con offload completo en GPU, segun la prueba del autor en LM Studio 0.4.26.
- GPU recomendadas: tarjetas con 24 GB de VRAM o mas para offload completo (por ejemplo, RTX 4090, RTX 3090, A100 40 GB, H100). En GPUs con menos VRAM es necesario repartir capas entre GPU y CPU.
- Cabe en GPU de consumo: si, en modelos con 24 GB de VRAM (RTX 4090/3090) con offload completo; en tarjetas de 16 GB o menos requerira offload parcial a RAM del sistema.
- Opciones de despliegue: llama.cpp y LM Studio (probado por el autor); tambien es compatible con endpoints segun los tags del repositorio. No se documenta soporte explicito de vLLM o TGI para este archivo GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en redaccion de PII | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Nemotron 3.5 Lightning 30B-A3B PII, Q4_K_M) | 32,9 mil millones totales (MoE) | no disponible | Precision 0,963 / recall 0,952 / kappa 0,956 | OpenMDW-1.1 | GGUF en Hugging Face |
| Modelo base Nemotron 3.5 Lightning 30B-A3B BF16, razonamiento por defecto | 32,9 mil millones totales (MoE) | no disponible | Precision 0,938 / recall 0,916 / kappa 0,925 | OpenMDW-1.1 | BF16 en Hugging Face (nvidia) |
| Modelo base Nemotron 3.5 Lightning 30B-A3B BF16, razonamiento desactivado | 32,9 mil millones totales (MoE) | no disponible | Precision 0,532 / recall 0,892 / kappa 0,654 | OpenMDW-1.1 | BF16 en Hugging Face (nvidia) |

No se dispone de informacion sobre otros modelos especializados en redaccion de PII comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- El conjunto de evaluacion es muy reducido (8 transcripciones sinteticas, 2.792 palabras); las metricas no constituyen una garantia de precision general y el autor recomienda revisar siempre la salida redactada antes de compartirla.
- El modelo debe usarse con el razonamiento desactivado, tal como se entreno; con razonamiento por defecto el comportamiento no esta documentado para esta version ajustada.
- La cuantizacion Q4_K_M introduce una ligera perdida de recall (0,952 frente a 0,964 del BF16 sin cuantizar), aunque la precision se mantiene practicamente igual.
- No se documentan los idiomas soportados; la evaluacion se realizo sobre transcripciones sinteticas sin especificar el idioma, por lo que el rendimiento multilingue es desconocido.
- Riesgo de alucinacion y de falsos negativos en la redaccion: cualquier palabra de PII no detectada permanece en el texto de salida, lo que puede tener implicaciones de cumplimiento normativo.
- La licencia OpenMDW-1.1 se hereda del modelo base de NVIDIA; es responsabilidad del usuario revisar sus terminos antes de un uso comercial.
- Solo se publica un unico archivo GGUF Q4_K_M; no hay variantes de menor o mayor cuantizacion en el repositorio.
- El modelo esta disenado para una tarea concreta (redaccion de PII en transcripciones); no debe emplearse como modelo generico de proposito general sin validacion adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jiminaa/Nemotron-3.5-Lightning-30B-A3B-PII-GGUF
- LoRA de redaccion de PII (modelo base del ajuste): https://huggingface.co/jiminaa/Nemotron-3.5-Lightning-30B-A3B-PII-LoRA
- Modelo base NVIDIA Nemotron 3.5 Lightning 30B-A3B BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
