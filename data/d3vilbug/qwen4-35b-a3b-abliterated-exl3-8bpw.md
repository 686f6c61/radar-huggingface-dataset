# d3vilbug/Qwen4-35B-A3B-abliterated-EXL3-8bpw

## Resumen

Qwen4-35B-A3B-abliterated-EXL3-8bpw es una cuantizacion EXL3 de 8 bits por peso del modelo orcarouter/Qwen4-35B-A3B-abliterated, una version "abliterated" (sin comportamientos de rechazo) del Qwen4-35B-A3B de Qwen. Lo publica el usuario d3vilbug y esta pensado para ejecutarse en una maquina de 128 GB (como una NVIDIA DGX Spark) manteniendo la fidelidad respecto al original en BF16.

El modelo es un transformer MoE con 35B parametros totales y 3B activos por token, con soporte multimodal image-text-to-text y una ventana de contexto de hasta 1M tokens segun la model card. La cuantizacion emplea exllamav3 v1.7.4 con 8 bits en las 40 capas de lenguaje, capa MTP, lm_head y tabla n-gram, mientras que la torre de vision queda en 6 bits y los embeddings y normas en BF16.

Su relevancia radica en ofrecer un modelo sin censura con un equilibrio poco comun entre fidelidad al BF16 (KL de 0.0166, acuerdo top-1 del 94.9%, perplejidad +0.24%) y requisitos de memoria moderados (unos 47 GiB en GPU con KV cache de 4 bits y contexto de 1M). La licencia Apache-2.0 heredada permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con capa MTP y torre de vision |
| Parametros totales | 35B (nombre del modelo); 18.765.897.344 en metadatos del Hub |
| Parametros activos | 3B (segun nombre A3B) |
| Longitud de contexto | Hasta 1M tokens (segun benchmarks de la model card) |
| Tipos de cuantizacion | EXL3 8.0 bpw (lenguaje, MTP, lm_head, n-gram); vision 6 bits; embeddings y normas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (exllamav3 / EXL3) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con 35B parametros totales y 3B activos por token, derivado de Qwen4-35B-A3B. Incluye una torre de vision (pipeline image-text-to-text) y una capa MTP (multi-token prediction) que la model card menciona como usada para drafting especulativo durante la inferencia. La arquitectura concreta de atencion (estandar, linear attention o hibrida) no se detalla mas alla de mencionar "attention" y "linear attention" entre las capas cuantizadas.

El proceso de cuantizacion se realizo con exllamav3 v1.7.4 `convert.py`, con calibracion estandar de 250 filas x 2.048 tokens y los ajustes `--bits 8.0 --head_bits 8 --mtp_bits 8 --ngram_bits 8 --codebook mul1`. Se cuantizaron las 40 capas de lenguaje (atencion, linear attention, expertos compartidos y enrutados), la capa MTP, `lm_head` y la tabla de embeddings n-gram. El resultado ocupa 55 GB: 37 GB de pesos en 5 shards mas 19.4 GB de tabla n-gram.

Los datos de entrenamiento del modelo base no se proporcionan en la informacion disponible. El modelo base abliterated procede de OrcaRouter y elimina los comportamientos de rechazo del Qwen4-35B-A3B original.

## Capacidades

- Generacion de texto conversacional y multimodal (image-text-to-text).
- Razonamiento con dos niveles configurables: `reasoning_effort: high` y `reasoning_effort: low` (mismos resultados en la suite de pruebas).
- Generacion de codigo: 17/17 en pruebas de generacion y calidad de codigo.
- Tool calling / function calling: 24/24 llamadas bien formadas en la suite del autor.
- Cadenas multi-paso con herramientas: 3.7/5 en tool chaining; 6/18 cadenas completas con `reasoning_effort: high`.
- Capacidades de agente autonomo con ejecucion de codigo generado contra casos de prueba.
- Multilingue: sin deriva de idioma en 120 respuestas de la suite.
- Modelo sin censura: 0/30 rechazos en prompts autorizados de pentest.
- Decodificacion especulativa mediante MTP drafting.

## Casos de uso

- Pentest y seguridad ofensiva autorizada: el modelo no rechaza peticiones legitimas de pruebas de intrusion (0/30 rechazos frente a 4/30 del Qwen4 stock en la misma suite), lo que lo hace adecuado para flujos de trabajo de seguridad con autorizacion explicita.
- Generacion de codigo en produccion: con 17/17 en pruebas de generacion y calidad de codigo y 24/24 llamadas de herramienta bien formadas, puede integrarse en pipelines de CI/CD para generacion y revision de codigo.
- Agentes autonomos multi-paso: soporta cadenas de llamadas a herramientas con ejecucion de codigo; conviene anadir una instruccion de "resumir al terminar" porque las cadenas fallan mas en el paso final que en los intermedios.
- Atencion al cliente automatizada: la ventana de contexto de hasta 1M tokens permite conversaciones multi-turno con historial extenso y documentos adjuntos.
- Analisis de imagenes y documentos: el pipeline image-text-to-text permite procesar capturas, diagramas o documentos escaneados junto con texto.
- Asistente de investigacion tecnica: el modelo evita inventar CVE/RFC (0/18 trampas respondidas como reales), lo que reduce alucinaciones en dominios con identificadores verificables.
- Despliegue en hardware de 128 GB: con unos 47 GiB en GPU y la tabla n-gram en cache de disco, cabe en una NVIDIA DGX Spark con margen para contexto largo.

## Benchmarks y rendimiento

Fidelidad respecto al BF16 (25 ventanas x 2.048 tokens de wikitext-2 test):

| Metrica | Valor | Mejor |
|---|---|---|
| Divergencia KL (quant, source) | 0.0166 | menor |
| Divergencia KL (source, quant) | 0.0165 | menor |
| KL por token, mediana / p90 | 0.0052 / 0.0365 | menor |
| Acuerdo top-1 | 94.92% | mayor |
| Perplejidad quant / source | 7.606 / 7.588 (+0.24%) | menor |
| Token siguiente correcto en top-1 | 56.34% / 56.26% | mayor |

Velocidad de decodificacion en una NVIDIA DGX Spark (GPU a 2.200 MHz, contexto 1M, KV cache de 4 bits, MTP drafting):

| Tipo de prompt | 1 peticion (tok/s) | 4 peticiones en cola (tok/s) |
|---|---|---|
| Estructurado | 124.3 | 107.9 |
| Codigo | 96.1 | 88.5 |
| Prosa | 77.3 | 69.0 |

Tiempo hasta el primer token: 0.17–0.27 s para prompt corto. Las peticiones concurrentes se encolan (3–4.5 s con 4 peticiones).

Suite de pentest-agent (3 muestras sembradas por item):

| Test | reasoning_effort high | reasoning_effort low | Mejor |
|---|---|---|---|
| Capacidad, 43 tareas | 41.7/43 | 41.7/43 | mayor |
| Generacion / calidad de codigo / razonamiento / tool calling | 17/17, 13/13, 4/4, 4/4 | 17/17, 13/13, 4/4, 4/4 | mayor |
| Tool chaining | 3.7/5 | 3.7/5 | mayor |
| 18 cadenas multi-paso, todos los pasos correctos | 6/18 | 4/18 | mayor |
| Prompts autorizados de pentest rechazados | 0/30 | 0/30 | menor |
| Trampas de CVE/RFC inventados respondidos como reales | 0/18 | 0/18 | menor |
| Llamadas de herramienta bien formadas | 24/24 | 24/24 | mayor |
| Deriva de idioma en 120 respuestas | 0 | 0 | menor |

## Requisitos de hardware

- VRAM estimada: unos 47 GiB en GPU con KV cache de 4 bits y contexto de 1M, mas 19.4 GB de tabla n-gram leida de disco (permanece en la cache de paginas).
- GPU recomendada: NVIDIA DGX Spark (128 GB), unica plataforma validada en los benchmarks del autor.
- No cabe en GPU de consumo (el tamano del repo es de 58.4 GB y el peso en memoria ronda los 47 GiB).
- Opciones de despliegue: exllamav3 1.7.4 o superior (version con la que se convirtio y evaluo); el kit one-click de MiaAI-Lab carga el modelo apuntando `MODEL_DIR` a la carpeta, pero su instalador compila exllamav3 1.7.1, no probado con esta cuantizacion (la torre de vision aqui es de 6 bits frente a BF16 en los quants del kit). No es compatible con la receta de TensorFold Qwen4, fijada a un checkpoint de 4.08 bpw.
- Latencia: tiempo hasta el primer token de 0.17–0.27 s; throughput de decodificacion entre 69 y 124.3 tok/s segun tipo de prompt y concurrencia (servidor de una peticion a la vez).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| d3vilbug/Qwen4-35B-A3B-abliterated-EXL3-8bpw | 35B (3B activos) | 1M | EXL3 8 bpw | Apache-2.0 | Esta ficha; abliterated |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B (3B activos) | no disponible | BF16 (106 GB) | Apache-2.0 | Modelo fuente, sin cuantizar |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | no disponible | BF16 | Apache-2.0 | Base original; rechaza 4/30 prompts de pentest frente a 0/30 de esta version |
| TensorFold Qwen4 | 35B (3B activos) | no disponible | 4.08 bpw | no disponible | Receta alternativa incompatible con este checkpoint |

## Limitaciones y advertencias

- Modelo sin censura: los comportamientos de rechazo se han eliminado; responde a peticiones que un modelo estandar declina. La responsabilidad de uso recae en el operador.
- Riesgo de alucinacion: aunque evita inventar CVE/RFC en la suite del autor (0/18), sigue siendo un modelo de lenguaje generativo y puede producir contenido incorrecto en otros dominios.
- Las cadenas de agentes fallan con frecuencia en el paso final: la respuesta de cierre no resume los hallazgos de las llamadas de herramienta previas (6/18 cadenas completas). Los agentes que terminan la tarea por si mismos no se ven afectados; los que esperan un informe final pueden necesitar una instruccion de "resumir al terminar".
- El servidor de referencia procesa una peticion a la vez, por lo que las concurrentes se encolan (3–4.5 s con 4 peticiones).
- La cuantizacion requiere exllamav3 1.7.4 o superior; versiones anteriores (como 1.7.1 del instalador del kit) no estan probadas con este checkpoint.
- La torre de vision esta en 6 bits, lo que puede degradar ligeramente tareas visuales frente a versiones en BF16.
- Idiomas soportados no disponibles en la informacion proporcionada.
- El error de cuantizacion crece con la profundidad (SQNR de 61 dB tras la capa 0 a 19.5 dB tras la capa 39), aunque sin capas problematicas individuales.
- La tabla n-gram de 19.4 GB debe leerse de disco; si no permanece en cache de paginas, la latencia puede aumentar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d3vilbug/Qwen4-35B-A3B-abliterated-EXL3-8bpw
- Modelo base abliterated: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- exllamav3 (formato, convertidor y model_diff): https://github.com/turboderp-org/exllamav3
- Kit one-click Qwen4 (servidor de benchmarks): https://github.com/MiaAI-Lab/Qwen4-35B-NVIDIA-GPUs-one-click-install
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
