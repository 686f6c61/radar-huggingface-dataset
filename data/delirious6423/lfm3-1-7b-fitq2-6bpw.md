# delirious6423/LFM3-1.7B-FITQ2-6bpw

## Resumen
LFM3-1.7B-FITQ2-6bpw es una cuantizacion de segunda generacion (formato FITQ 2.0) del modelo base LiquidAI/LFM3-1.7B, publicada por el usuario delirious6423. El checkpoint reduce el modelo original a una tasa efectiva de 5,97 bits por peso (bpw), ocupando 1,450 GiB de pesos en GPU y 1,557 GB en disco, e incluye ademas un drafter DFlash2 cuantizado a fq6 (0,313 GiB) destinado a decodificacion especulativa.

El problema que resuelve es el de servir un modelo de 1,7B en hardware de consumo con una perdida de calidad muy acotada frente al modelo sin cuantizar: segun la evaluacion del autor sobre 84 documentos y 90.437 tokens puntuados, la KLD forward agregada es de 0,00385, la perplexity pasa de 5,468 a 5,472 (+0,069 %) y el Top-1 token match se mantiene en 97,29 %, sin ningun "flip" en predicciones de alta confianza.

Es relevante ahora porque combina dos piezas: cuantizacion mixta por tensores (bloques fq5p5, fq6 y plain8) y un drafter empaquetado en el mismo repositorio, lo que permite montar un pipeline de decodificacion especulativa con pesos de baja precision sin salir del propio checkpoint. El repositorio usa codigo personalizado (custom_code) y peso de manifiesto verificable, no un formato GGUF estandar.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; modelo base LFM3 de LiquidAI (familia LFM), pesos con custom_code |
| Parametros totales | 674.358.304 parametros en los pesos completos del Hub (el nombre comercial indica 1,7B en el modelo base) |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ 2.0 a 5,97 bpw efectivos (fq5p5 = 5,50 bpw, fq6 = 6,00 bpw, plain8 = 8,00 bpw); activaciones en A8 dinamico por bloques de 128; drafter DFlash2 en fq6 |
| Idiomas soportados | No disponibles |
| Licencia | other |
| Formato de pesos | safetensors con custom_code (FITQ 2.0, v2, 1 shard, rot_in_max = 128); no GGUF |

## Arquitectura y entrenamiento
El checkpoint es una cuantizacion del modelo LiquidAI/LFM3-1.7B. La cuantizacion FITQ 2.0 reparte la precision por tensores: 36 tensores en fq5p5 (32,8 % del peso), 70 tensores en fq6 (60,4 %) y 37 tensores en plain8 (6,8 %), con una tasa efectiva resultante de 5,97 bpw. El proceso incluye un paso de "healing" (fitq heal) en el que la guarda conservo el bloque B0 con 0,00399 y un 0,00 % de regresion. Las activaciones se cuantizan a A8 dinamico en bloques de 128.

El repositorio añade un drafter DFlash2 (`drafter-dflash2-fq6/`) para decodificacion especulativa, con 0,313 GiB de pesos y un tamano en disco de 0,337 GB. Se declara compatibilidad con TP=1, TP=2 y TP=4, y la verificacion se hizo con `fitq verify` (PASS, 384 tensores, 11 archivos fuente), `reader2/fitq_read.py` (PASS) y `tensorfold verify --audit-weights` (PASS). No se dispone de datos sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni sobre si hubo RLHF o DPO.

## Capacidades
- Generacion de texto conversacional, segun el pipeline declarado (text-generation, conversacional).
- Razonamiento, codigo y STEM: la evaluacion del autor mide KLD especificamente en los dominios agentic, code y stem (KLD de razonamiento agregada de 0,00274).
- Uso de contexto largo: hay un dominio de evaluacion `long_context` con 12 documentos y 11.095 tokens; la longitud de contexto nominal no esta disponible.
- Salida estructurada: dominio `structured` evaluado, con KLD de 0,00213 y Top-1 match de 98,89 %.
- Multilingue: dominio `multilingual` evaluado (16.107 tokens, KLD 0,00416); no se enumeran los idiomas concretos.
- Decodificacion especulativa mediante el drafter DFlash2 incluido.
- Soporte de tool calling y de agentes: no se documenta explicitamente en la model card; el dominio `agentic` aparece solo como conjunto de evaluacion.

## Casos de uso
- Despliegue en GPU de consumo: con 1,450 GiB de pesos en GPU, el modelo y el drafter (0,313 GiB) caben en tarjetas de 8 GB o superiores, lo que permite montar un asistente conversacional local sin dependencias de nube.
- Decodificacion especulativa en produccion: usar el drafter DFlash2 empaquetado junto al modelo principal para acelerar la generacion cuando la latencia por token es el cuello de botella.
- Generacion de codigo asistida: el dominio code obtiene KLD 0,00318 y 98,32 % de Top-1 match frente al modelo sin cuantizar, lo que hace viable autocompletado y generacion de fragmentos con degradacion minima.
- Procesamiento de documentos estructurados: la salida de JSON, tablas y formularios se apoya en el dominio structured (KLD 0,00213), util para extraccion de campos y transformacion de datos.
- Atencion al cliente multi-turno: el dominio chat obtiene KLD 0,00406 y 96,86 % de Top-1 match, adecuado para dialogos donde se prioriza el ahorro de VRAM.
- Servicio multilingue: el dominio multilingual presenta KLD 0,00416 con 97,27 % de Top-1 match, razonable para tareas de traduccion o consulta en varios idiomas sin salir de una unica GPU.
- Analisis tecnico y cientifico: con KLD 0,00216 y 98,29 % de Top-1 match en stem, sirve para asistencia en calculos y explicaciones tecnicas.
- Despliegue con paralelismo de tensores: la compatibilidad declarada con TP=1, TP=2 y TP=4 permite repartir el modelo en configuraciones de 2 y 4 GPU para servir varias replicas o mayor concurrencia.

## Benchmarks y rendimiento
Los datos publicados son de fidelidad frente al modelo sin cuantizar (`LiquidAI/LFM3-1.7B`), no de benchmarks academicos tipo MMLU o HumanEval. La evaluacion `fitq eval` se realizo con A8 por bloques de 128 sobre 84 documentos y 90.437 tokens, con `in_sample_warning: false`.

| Metrica | Valor |
|---|---:|
| KLD forward (media agrupada) | 0,00385 |
| KLD forward (media macro) | 0,00371 |
| Media geometrica de KLD por dominio | 0,00348 |
| KLD de razonamiento (agentic/code/stem) | 0,00274 |
| KLD forward p95 / p99 | 0,0145 / 0,0353 |
| KLD reverse (media agrupada) | 0,00386 |
| KLD reverse p95 / p99 | 0,0145 / 0,0356 |
| Top-1 / Top-5 token match | 97,29 % / 99,99 % |
| Flips de alta confianza (p >= 0,90) | 0,0000 % (0 / 42.174) |
| Perplexity (original -> cuantizado) | 5,468 -> 5,472 (+0,069 %) |

Desglose por dominio:

| Dominio | Docs | Tokens | KLD fwd (media) | KLD fwd (p95) | KLD rev (media) | Top-1 match |
|---|---:|---:|---:|---:|---:|---:|
| agentic | 11 | 10.551 | 0,00333 | 0,0129 | 0,00329 | 97,92 % |
| chat | 11 | 7.782 | 0,00406 | 0,0126 | 0,00408 | 96,86 % |
| code | 10 | 7.875 | 0,00318 | 0,0145 | 0,00323 | 98,32 % |
| long_context | 12 | 11.095 | 0,00412 | 0,0139 | 0,00416 | 96,59 % |
| multilingual | 10 | 16.107 | 0,00416 | 0,0164 | 0,00412 | 97,27 % |
| raw_anchor | 10 | 15.366 | 0,00634 | 0,0208 | 0,00639 | 95,48 % |
| stem | 10 | 16.531 | 0,00216 | 0,0096 | 0,00215 | 98,29 % |
| structured | 10 | 5.130 | 0,00213 | 0,0094 | 0,00216 | 98,89 % |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM de inferencia: 1,450 GiB de pesos en GPU para el modelo principal; anadir 0,313 GiB si se carga el drafter DFlash2, mas memoria para la cache KV y activaciones A8 en bloques de 128.
- Tamano en disco: 1,557 GB el modelo principal y 0,337 GB el drafter (repo total de 1,9 GB).
- GPU recomendadas: no disponible en la model card; por huella de memoria, el modelo cabe en cualquier GPU con al menos 8 GB de VRAM libre.
- Cabe en GPU de consumo: si. Cualquier tarjeta de 8 GB o superior (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090) puede alojar los pesos; en 6 GB habria que valorar margen para cache y grafo de ejecucion.
- Opciones de despliegue: el repositorio requiere codigo personalizado (custom_code) y el tooling de FITQ (`fitq verify`, `fitq eval`) junto con `reader2/fitq_read.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI. La compatibilidad declarada es TP=1, TP=2 y TP=4.
- Latencia y throughput: no disponibles. Existe un drafter especulativo empaquetado, pero la model card no publica cifras de tokens por segundo ni de factor de aceleracion.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| delirious6423/LFM3-1.7B-FITQ2-6bpw | 674.358.304 (pesos Hub); base 1,7B | No disponible | other | safetensors FITQ 2.0, custom_code | KLD fwd 0,00385 frente a base; Top-1 match 97,29 % |
| LiquidAI/LFM3-1.7B (modelo base sin cuantizar) | 1,7B (segundo el nombre) | No disponible | No disponible | No disponible | Referencia de la evaluacion de KLD; perplexity 5,468 |
| Otras cuantizaciones del mismo modelo base | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre cuantizaciones alternativas del modelo base ni sobre modelos comparables de la misma categoria en el material aportado.

## Limitaciones y advertencias
- Requiere `custom_code`: no es un checkpoint estandar de transformers y necesita el runtime FITQ y los archivos de manifiesto para cargarse correctamente; no hay formato GGUF declarado.
- Licencia "other": la model card no detalla los terminos; antes de uso comercial hay que revisar la licencia del modelo base LiquidAI/LFM3-1.7B.
- Idiomas no especificados: aunque se evalua un dominio multilingue con 16.107 tokens, no se enumeran los idiomas soportados.
- Longitud de contexto no disponible: el dominio `long_context` se evaluo con documentos limitados (12 documentos, 11.095 tokens), lo que no acredita el comportamiento en ventanas muy extensas.
- Riesgo de alucinacion: es un modelo de 1,7B (674 millones de parametros en los pesos del Hub); la cuantizacion no se evalua en tareas de veracidad, solo en fidelidad distribucional, por lo que la degradacion puede ser mayor en tareas de razonamiento largo no representadas.
- Sin adopcion ni validacion externa: 0 descargas y 0 likes en el Hub en el momento de la consulta; todas las metricas provienen del autor.
- La degradacion se concentra en el dominio `raw_anchor` (KLD 0,00634, Top-1 match 95,48 %), el peor del desglose; el texto generico sin estructura es el caso mas afectado.
- El nombre del modelo indica 1,7B pero los metadatos del Hub registran 674.358.304 parametros en los pesos; hay que verificar el recuento real antes de planificar memoria.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/delirious6423/LFM3-1.7B-FITQ2-6bpw
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Herramienta FITQ: https://github.com/Morrowmake/fitq
