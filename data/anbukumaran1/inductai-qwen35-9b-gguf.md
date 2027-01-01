# Anbukumaran1/inductai-qwen35-9b-gguf

## Resumen

InductAI-Qwen3.5-9B-GGUF es un ajuste fino mediante QLoRA del modelo base unsloth/Qwen3.5-9B, publicado por Anbukumaran1 y cuantizado a Q4_K_M en formato GGUF (5,43 GB). Su proposito es actuar como motor de normalizacion de logs de ciberseguridad en entornos aislados (air-gapped): convierte registros crudos heterogeneos (Syslog, OpenSSH, Apache CLF, JSON, CSV, texto no estructurado) en un objeto JSON canonico de 12 claves validable contra un esquema estricto.

El modelo se integra como capa de respaldo dentro del framework InductAI, orquestado con LangGraph: los parsers deterministas en Python procesan los formatos conocidos y este modelo se invoca cuando el formato es desconocido o inconsistente. El autor reporta una tasa de JSON valido del 100 % y una validez estricta de esquema del 99,5 % sobre 1.000 logs retenidos sin solapamiento con el entrenamiento, lo que lo hace relevante para pipelines de SIEM sin llamadas a APIs externas.

El modelo tiene 9.438.911.728 parametros totales (segun la model card) y solo se entrenaron 29.097.984 parametros (0,31 %) durante el ajuste. La licencia es Apache 2.0 y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (Qwen3.5) con ajuste QLoRA; pesos cuantizados a GGUF |
| Parametros totales | 9.438.911.728 (segun model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (5,43 GB el artefacto cuantizado; 5,8 GB el repo) |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Qwen3.5-9B, un transformer autoregresivo de 9B, y se ajusta con QLoRA: se entrenan 29.097.984 parametros (0,31 % del total) y se distribuye una unica cuantizacion Q4_K_M en GGUF de 5,43 GB. La model card menciona una perdida de entrenamiento de 0,0099 y de validacion de 0,0108 en el checkpoint-150, con convergencia ajustada y sin sobreajuste aparente.

El entrenamiento usa el dataset anbukumarana/scix-datasets (enlazado en Kaggle) y esta orientado a una tarea muy acotada: emitir un objeto JSON de 12 claves con campos como timestamp (ISO-8601 UTC), src_ip, dst_ip, user, action (snake_case), status (enum), severity (enum), source_type (enum) y raw_log (preservacion literal). La evaluacion se realizo con decodificacion voraz (do_sample=False) y sin modo thinking (enable_thinking=False) sobre 1.000 logs retenidos, 200 por cada uno de los cinco tipos de fuente. No se detalla en la informacion disponible si hubo RLHF o DPO, ni el numero de tokens de entrenamiento.

## Capacidades

- Normalizacion de logs de ciberseguridad a un objeto JSON canonico de 12 claves.
- Generacion de JSON estricto conforme a esquema (regex, enums, tipos y limites validados con jsonschema).
- Parsing de multiples fuentes: json_event, apache_web, openssh, linux_syslog y otras (hasta cinco tipos evaluados).
- Etiquetado semantico: action en snake_case, severity y status como enums, source_type como enum.
- Preservacion verbatim del campo raw_log.
- Uso en modo aislado (air-gapped) sin llamadas a APIs externas.
- Integracion como nodo de respaldo en grafos LangGraph.
- Compatible con Ollama y llama-cpp-python gracias al formato GGUF.
- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- No se declaran capacidades de vision, audio, tool calling generico ni razonamiento multi-paso fuera de la tarea de normalizacion.

## Casos de uso

- Normalizacion de logs en un SOC: el modelo convierte registros crudos de cortafuegos, proxies o demonios de autenticacion en JSON de 12 claves listo para ingesta en SIEM, ejecutandose en local sin exfiltrar datos.
- Entornos air-gapped y redes clasificadas: al ser un GGUF de 5,43 GB con Ollama o llama-cpp-python, puede desplegarse en maquinas sin acceso a internet, requisito habitual en infraestructura critica.
- Capa de respaldo en frameworks de preprocesamiento: dentro de LangGraph, los parsers deterministas atienden formatos conocidos y el modelo se invoca solo cuando el detector de formato no reconoce la entrada, reduciendo coste computacional.
- Correlacion y deteccion de anomalias: la salida JSON uniforme con timestamp ISO-8601, IPs y action permite alimentar reglas de correlacion o modelos de deteccion sin parsers ad hoc por fuente.
- Revision humana asistida: el validador de esquema puede derivar a una cola de revision las entradas con error de esquema o baja confianza (la model card documenta un 0,5 % de fallos de esquema).
- Evaluacion de pipelines de seguridad en laboratorio: con 1.000 logs retenidos y metricas por campo, sirve como baseline reproducible para comparar estrategias de parsing.
- Extraccion estructurada de eventos JSON y Apache CLF: los dos tipos de fuente con 200/200 de acierto exacto segun el autor son candidatos directos a produccion.

## Benchmarks y rendimiento

Evaluacion sobre 1.000 logs retenidos (200 por tipo de fuente) con decodificacion voraz y sin modo thinking, segun la model card:

| Metrica | Resultado | Ratio |
|---|---|---|
| JSON valido | 100,0 % | 1000 / 1000 |
| Esquema JSON estricto valido | 99,5 % | 995 / 1000 |
| Exact match en timestamp | 100,0 % | 1000 / 1000 |
| Exact match en src_ip | 100,0 % | 1000 / 1000 |
| Exact match en dst_ip | 100,0 % | 1000 / 1000 |
| Exact match en user | 100,0 % | 1000 / 1000 |
| Exact match en action | 100,0 % | 1000 / 1000 |
| Exact match en status | 100,0 % | 1000 / 1000 |
| Exact match en raw_log | 100,0 % | 1000 / 1000 |
| Exact match en severity | 99,9 % | 999 / 1000 |
| Exact match en source_type | 99,5 % | 995 / 1000 |

Desglose por fuente (datos disponibles parcialmente en la model card):

| source_type | Muestras | Esquema valido | Exact core match |
|---|---|---|---|
| json_event | 200 | 200 / 200 (100,0 %) | 200 / 200 (100,0 %) |
| apache_web | 200 | 200 / 200 (100,0 %) | 200 / 200 (100,0 %) |
| openssh | 200 | No disponible en el extracto | No disponible en el extracto |
| linux_syslog | 200 | 200 / 200 (100,0 %) | No disponible en el extracto |
| Quinta fuente | 200 | No disponible en el extracto | No disponible en el extracto |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el artefacto Q4_K_M ocupa 5,43 GB; con overhead de contexto y runtime, el rango practico es de 6 a 8 GB de VRAM o memoria unificada. No se han publicado mediciones oficiales de VRAM.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090, A100, H100). Para el modo CPU-only, llama.cpp permite ejecucion con RAM suficiente (entorno air-gapped).
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con cuantizacion Q4_K_M; en 6 GB puede requerir reducir el contexto.
- Opciones de despliegue: Ollama, llama-cpp-python, llama.cpp; compatible con endpoints estilo OpenAI segun las etiquetas del repo. vLLM y TGI no estan confirmados para este GGUF en la informacion disponible.
- Latencia y throughput: no disponibles. La model card solo indica que la evaluacion uso decodificacion voraz sin modo thinking; no se publican tokens por segundo ni latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InductAI-Qwen3.5-9B-GGUF (este) | 9,44B (QLoRA, 0,31 % entrenado) | No disponible | Normalizacion de logs a JSON estricto | Apache 2.0 | GGUF local (5,43 GB) |
| unsloth/Qwen3.5-9B (base) | 9B | No disponible | Modelo generalista | No indicada en la informacion disponible | Hugging Face |
| Modelos generalistas de 7B-9B tipo Qwen/Llama | 7B-9B | No disponible | Generacion general y codigo | Muy variable | Hugging Face, GGUF |

La comparativa cuantitativa con alternativas no esta disponible: no hay benchmarks publicados de modelos similares de normalizacion de logs en la informacion proporcionada, y el modelo base no publica en el extracto sus metricas estandar para contrastar el ajuste.

## Limitaciones y advertencias

- Alcance restringido: esta hecho para normalizar logs a un esquema fijo de 12 claves; fuera de esa tarea su capacidad de generacion general no esta evaluada.
- Idioma: solo se declara ingles; su rendimiento con logs o prompts en castellano no esta verificado.
- Riesgo de alucinacion en campos libres: aunque raw_log se preserva verbatim en el 100 % de los casos evaluados, no se detalla el comportamiento ante entradas adversariales o malformadas.
- Los resultados (100 % de JSON valido, 99,5 % de esquema estricto) provienen del propio autor y de un conjunto de evaluacion construido para la tarea; no hay evaluacion independiente.
- No se especifica longitud de contexto: el encaje de logs muy largos no esta documentado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento deben verificarse por separado; la model card no detalla las condiciones del dataset anbukumarana/scix-datasets.
- En produccion conviene mantener el validador de esquema y la cola de revision humana: el autor documenta un 0,5 % de fallos de esquema y no debe asumirse ausencia de errores en el campo source_type (99,5 %) ni en severity (99,9 %).
- No se han publicado datos de latencia, throughput, uso de VRAM ni comportamiento bajo batching.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Anbukumaran1/inductai-qwen35-9b-gguf
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B
- Dataset (Kaggle): https://www.kaggle.com/datasets/anbukumarana/scix-datasets
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
