# delirious6423/MiniCPM5-15B-FITQ2-3.5bpw

## Resumen

MiniCPM5-15B-FITQ2-3.5bpw es un checkpoint cuantizado del modelo openbmb/MiniCPM5-15B-A2.5B, publicado por el usuario delirious6423 en Hugging Face. Se trata de una cuantizacion de tipo MoE (mixture of experts) con 15.000 millones de parametros totales y 2.500 millones activos por token, comprimida mediante el formato FITQ 2.0 hasta una tasa efectiva de 3,66 bits por peso (bpw), lo que reduce el peso en GPU a 6,669 GiB (7,161 GB) y el tamano total en disco a 7,168 GB.

El modelo resuelve el problema de desplegar un MoE de 15B en hardware con 9,5-10 GB de VRAM manteniendo una calidad muy cercana al modelo original: la evaluacion reportada muestra una perplejidad de 3,185 frente a 3,172 del modelo sin cuantizar (+0,406%) y un KLD forward agregado de 0,02489. Es relevante ahora porque permite ejecutar un modelo con ventana de contexto nativa de 128K en GPUs de consumo alto o en nodos con poca memoria, con soporte de tensor parallelism TP=1 y TP=2.

La cuantizacion es selectiva por tensor: el 54,4% del peso usa 3,50 bpw, el 17,4% usa 3,00 bpw y solo un 16,8% usa 4,00 bpw, con un 4,9% de tensores en 6,00 bpw y un 1,9% en 8,00 bpw. El modelo mantiene la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), tag `minicpm5_moe` |
| Parametros totales | 15B (metadatos del Hub: 2.198.842.672 parametros de pesos completos) |
| Parametros activos | 2,5B (segun nombre del modelo base `A2.5B`) |
| Longitud de contexto | 128K nativa; 94K con KV Q8 en bucket de 9,5 GB; 124K con KV asimetrico K=q8_0/V=q4_0 |
| Tipos de cuantizacion | FITQ 2.0 (v2, 1 shard, `rot_in_max = 128`), tasa efectiva 3,66 bpw; activaciones Block-128 dinamicas A8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FITQ 2.0) |

Codigos de cuantizacion usados en el modelo principal:

| Codigo | Bits/peso | Tensores | Peso |
|---|---:|---:|---:|
| fq1p75 | 1,75 | 7 | 0,1% |
| fq2 | 2,00 | 22 | 0,2% |
| fq2p5 | 2,50 | 204 | 2,3% |
| fq3 | 3,00 | 1.509 | 17,4% |
| fq3p5 | 3,50 | 5.035 | 54,4% |
| fq4 | 4,00 | 1.678 | 16,8% |
| fq4p5 | 4,50 | 180 | 1,4% |
| fq5 | 5,00 | 17 | 0,1% |
| fq5p5 | 5,50 | 34 | 0,6% |
| fq6 | 6,00 | 101 | 4,9% |
| plain8 | 8,00 | 50 | 1,9% |

## Arquitectura y entrenamiento

El modelo base es MiniCPM5-15B-A2.5B de openbmb, una arquitectura MoE con 15B de parametros totales y 2,5B activos. La model card del checkpoint cuantizado no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplico RLHF o DPO; esos datos corresponden al modelo base y no estan disponibles en la informacion proporcionada.

La innovacion tecnica de este checkpoint es la cuantizacion FITQ 2.0: asignacion selectiva de precision por tensor (de 1,75 a 8,00 bpw segun sensibilidad), activaciones dinamicas en bloques de 128 (A8), y un proceso de "healing" (`fitq heal`) que ejecuto con guarda y mantuvo B0 con 0,02967 y 0,00% de regresion. El checkpoint se convirtio con `FITQ_MULTISTREAM_PACK=0` y es compatible de forma nativa con tensor parallelism TP=1 y TP=2. La verificacion de integridad (`fitq verify`) paso sobre 13.382 tensores y 7 ficheros fuente, y el lector `reader2` tambien paso. El commit de FITQ usado es `96a9c26270c7af8ac18615ee94e4cc1f45f9fd1f`.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline `text-generation`, tag `conversational`).
- Razonamiento y resolucion de tareas agenticas: la evaluacion incluye dominios `agentic`, `code` y `stem` con KLD de razonamiento de 0,01349.
- Generacion de codigo: dominio `code` con 97,77% de Top-1 match frente al modelo sin cuantizar.
- Contexto largo: ventana nativa de 128K, evaluada en el dominio `long_context` (94,92% Top-1 match).
- Multilingue: dominio `multilingual` evaluado (94,04% Top-1 match); la lista concreta de idiomas no esta disponible.
- Datos estructurados: dominio `structured` con 97,61% Top-1 match.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles; el modelo es de texto.

## Casos de uso

- Despliegue en GPU de consumo con 10-12 GB de VRAM: el checkpoint ocupa 6,669 GiB en GPU y, con KV Q8 a 94K, el total all-inclusive es de 8,83 GiB, por lo que cabe en tarjetas como RTX 4080/4090 o RTX 3090 con margen para el runtime (0,80 GiB).
- Atencion al cliente multi-turno con contexto largo: la ventana de 94K con KV Q8 o 124K con KV asimetrico permite mantener historiales extensos y documentos de referencia sin truncar, con una perdida de calidad medida de solo +0,406% en perplejidad.
- Generacion de codigo en pipelines de CI/CD: el dominio `code` conserva el 97,77% de coincidencia Top-1 con el modelo original, lo que lo hace adecuado para autocompletado, revision de parches y generacion de tests en entornos con memoria limitada.
- Analisis de documentos largos y extraccion estructurada: el dominio `structured` alcanza 97,61% de Top-1 match, util para parseo de contratos, informes o registros con salida JSON.
- Razonamiento matematico y cientifico: el dominio `stem` muestra 97,37% de Top-1 match y KLD de 0,01186, adecuado para tutoria o resolucion de problemas paso a paso.
- Servicio multi-tenant con tensor parallelism: la compatibilidad nativa TP=2 permite repartir el modelo entre dos GPUs pequenas (por ejemplo, dos RTX 4060 Ti de 16 GB) manteniendo la ventana de contexto.
- Evaluacion comparativa de tecnicas de cuantizacion: al incluir un recibo de verificacion completo (SHA-256 de manifiesto y pesos, `eval_report.json` por documento), sirve como referencia reproducible para estudiar el impacto de FITQ 2.0 frente a otros esquemas.

## Benchmarks y rendimiento

Evaluacion `fitq eval` con activaciones Block-128 A8 sobre un corpus disjunto de 8 dominios (84 documentos, 90.698 tokens puntuados), comparando contra openbmb/MiniCPM5-15B-A2.5B sin cuantizar:

| Metrica | Valor |
|---|---:|
| Forward KLD (media agrupada) | 0,02489 |
| Forward KLD (media macro) | 0,02423 |
| KLD geometrico por dominio | 0,02056 |
| KLD de razonamiento (agentic/code/stem) | 0,01349 |
| Forward KLD p95 / p99 | 0,1100 / 0,3147 |
| Reverse KLD (media agrupada) | 0,02572 |
| Reverse KLD p95 / p99 | 0,1118 / 0,3253 |
| Top-1 / Top-5 token match | 94,90% / 99,92% |
| Flips de alta confianza (p >= 0,90) | 0,0517% (28 / 54.195) |
| Perplejidad (original -> cuantizado) | 3,172 -> 3,185 (+0,406%) |

Desglose por dominio:

| Dominio | Docs | Tokens | Fwd KLD (media) | Fwd KLD p95 | Rev KLD (media) | Top-1 match | HC flips |
|---|---:|---:|---:|---:|---:|---:|---:|
| agentic | 11 | 10.535 | 0,01690 | 0,0766 | 0,01693 | 95,65% | 0,031% |
| chat | 11 | 7.584 | 0,04128 | 0,1595 | 0,04141 | 90,88% | 0,000% |
| code | 10 | 7.360 | 0,01246 | 0,0590 | 0,01325 | 97,77% | 0,050% |
| long_context | 12 | 10.886 | 0,02261 | 0,0981 | 0,02282 | 94,92% | 0,017% |
| multilingual | 10 | 17.398 | 0,03699 | 0,1729 | 0,03781 | 94,04% | 0,073% |
| raw_anchor | 10 | 14.689 | 0,03599 | 0,1277 | 0,03914 | 92,21% | 0,218% |
| stem | 10 | 17.268 | 0,01186 | 0,0600 | 0,01209 | 97,37% | 0,015% |
| structured | 10 | 4.978 | 0,01028 | 0,0502 | 0,01058 | 97,61% | 0,025% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores miden divergencia respecto al modelo base, no capacidad absoluta.

## Requisitos de hardware

- VRAM para pesos: 6,669 GiB (7,161 GB) en GPU.
- Presupuesto total all-inclusive segun bucket de RAM:
  - 9,5 GB (8,85 GiB) con contexto 94K y KV Q8: 8,83 GiB totales (pesos 6,67 + KV 1,37 + runtime 0,80).
  - 9,5 GB (8,85 GiB) con contexto 124K y KV asimetrico K=q8_0, V=q4_0: 8,85 GiB totales.
  - 10 GB con contexto 128K y KV Q8: 9,33 GiB totales (KV 1,86 + runtime 0,80).
- GPU recomendadas: no disponibles en la informacion proporcionada; por presupuesto de memoria encaja en tarjetas de 10-12 GB o superiores y en nodos con TP=2.
- Cabe en GPU de consumo: si, siempre que la VRAM libre supere aproximadamente 9 GB con el runtime incluido.
- Opciones de despliegue: el formato es FITQ 2.0 (safetensors), con soporte nativo TP=1 y TP=2 y politicas de KV sugeridas (`-ctk q8_0 -ctv q4_0 -fa 1` para KV asimetrico). No se detallan en la informacion disponible otros backends como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-FITQ2-3.5bpw (este) | 15B totales / 2,5B activos | 128K nativa (94K con KV Q8 en 9,5 GB) | Apache 2.0 | safetensors FITQ 2.0 | 3,66 bpw, 6,669 GiB en GPU, KLD 0,02489 frente al base |
| openbmb/MiniCPM5-15B-A2.5B | 15B totales / 2,5B activos | 128K | Apache 2.0 | safetensors | Modelo base sin cuantizar; referencia de calidad |
| Otros MoE de ~15B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion a 3,66 bpw introduce divergencia medible: KLD forward de 0,02489, con p95 de 0,1100 y p99 de 0,3147; el dominio `chat` es el mas afectado (Top-1 match 90,88%, KLD 0,04128).
- Los flips de alta confianza (p >= 0,90) son del 0,0517% (28 de 54.195 tokens), concentrados en `raw_anchor` (0,218%) y `multilingual` (0,073%).
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas concretos soportados: no disponibles; solo se confirma que existe dominio `multilingual` evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y conservacion de avisos; el checkpoint hereda la licencia del modelo base.
- Caveat de produccion: el checkpoint declara 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 30 de diciembre de 2026; conviene validar la integridad con `fitq verify .` antes de desplegar.
- El contexto maximo de 128K solo cabe en el bucket de 10 GB con KV Q8; en 9,5 GB hay que elegir entre 94K con KV Q8 o 124K con KV asimetrico K=q8_0/V=q4_0, con la perdida de precision que implica la V en 4 bits.
- No se documentan capacidades de tool calling, modo thinking ni vision; no deben asumirse.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/delirious6423/MiniCPM5-15B-FITQ2-3.5bpw
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Descarga rapida: `hf download delirious6423/MiniCPM5-15B-FITQ2-3.5bpw --local-dir ./MiniCPM5-15B-FITQ2-3.5bpw`
- Verificacion de integridad: `fitq verify .`
