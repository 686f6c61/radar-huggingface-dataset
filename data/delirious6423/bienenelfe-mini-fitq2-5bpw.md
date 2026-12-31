# delirious6423/Bienenelfe-Mini-FITQ2-5bpw

## Resumen
Bienenelfe-Mini-FITQ2-5bpw es un checkpoint cuantizado en formato FITQ 2.0 del modelo Aleph-Alpha/Bienenelfe-Mini, publicado por el usuario delirious6423 el 30 de diciembre de 2026. Se trata de una cuantizacion de 5,08 bits por peso (bpw) que reduce el peso de los pesos en GPU a 7,254 GiB, acompanada de un drafter EAGLE3 empaquetado (0,348 GiB) para decodificacion especulativa. El modelo base tiene 2.290.356.212 parametros y un contexto nativo maximo de 128K tokens.

El objetivo de esta publicacion es hacer viable Bienenelfe-Mini en GPUs de gama alta con 9,5-10 GB de VRAM efectiva, manteniendo una calidad cercana al modelo original: la divergencia KL hacia delante agregada es de 0,02055 y la perplejidad pasa de 3,514 a 3,518 (+0,098%). La verificacion (`fitq verify`) confirma 58.554 tensores y 6 ficheros de origen.

Es relevante ahora porque combina tres tecnicas poco habituales en un solo paquete: cuantizacion de precision mixta por tensor (desde 0,75 bpw hasta 8 bpw), un drafter EAGLE3 para acelerar la generacion y politicas de cache KV ajustadas para encajar 83K-128K de contexto en cubos de 9,5-10 GB. Aun asi, el modelo tiene 0 descargas y 0 likes, y no incluye informacion sobre datos de entrenamiento ni benchmarks estandar.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida: 10 capas de atencion completa global y 40 capas con ventana deslizante (sliding-window), segun la politica KV recomendada |
| Parametros totales | 2.290.356.212 (2,29 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128K nativo; 83K con KV Q8 en cubo de 9,5 GB |
| Tipos de cuantizacion | FITQ 2.0 con codigos `fq0p75` a `fq6` y `plain8`; bitrate efectivo 5,08 bpw; cuantizacion de activaciones Block-128 A8 dinamica; KV cache Q8, Q4 asimetrico (K=q8_0, V=q4_0) o Q4 global |
| Idiomas soportados | no disponible |
| Licencia | other (no se especifica el termino concreto en la informacion disponible) |
| Formato de pesos | safetensors, FITQ 2.0 (`v2`, 1 shard, `rot_in_max = 128`) |

## Arquitectura y entrenamiento
El modelo base Aleph-Alpha/Bienenelfe-Mini es un transformer de 2,29 mil millones de parametros con atencion hibrida: 10 capas usan atencion completa global y 40 capas usan ventana deslizante. Esta mezcla es la que permite estrategias de cache KV heterogeneas, como cuantizar en Q4 solo las capas globales y mantener Q8 o f16 en las capas deslizantes.

El proceso de cuantizacion es el elemento diferenciador. FITQ 2.0 usa un esquema de precision mixta por tensor: el 43,2% del peso esta en `fq5` (5,00 bpw), el 29,6% en `fq5p5` (5,50 bpw), el 13,1% en `fq4p5` (4,50 bpw) y el 4,4% en `fq6` (6,00 bpw), con un 2,7% en `plain8` (8,00 bpw). Las capas de mayor sensibilidad reciben mas bits y las de menor relevancia se comprimen hasta 0,75-2 bpw. Se aplico un paso de "healing" (`fitq heal`, step 20, alpha 1.0) que redujo la KLD de validacion un 4,55% (de 0,01946 a 0,01857). El checkpoint incluye un drafter EAGLE3 cuantizado a `fq6` (0,348 GiB) para decodificacion especulativa. No hay informacion en la model card sobre el corpus de entrenamiento del modelo base, tokens vistos ni si se aplico RLHF o DPO.

## Capacidades
- Generacion de texto conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Decodificacion especulativa mediante el drafter EAGLE3 empaquetado, que permite generar varios tokens por paso del modelo principal.
- Contexto largo: el modelo nativo soporta 128K tokens y la configuracion recomendada permite 83K en KV Q8 dentro de 9,5 GB.
- Capacidad de razonamiento y agente: la evaluacion desglosa dominios `agentic`, `code` y `stem` con KLD de 0,01162, la mas baja por dominio junto con `code` (0,01170).
- Seleccion de codigo: top-1 token match del 97,40% en el dominio `code`.
- Multilingue: dominio `multilingual` evaluado con top-1 match del 94,51%, aunque no se listan los idiomas concretos.
- Compatibilidad nativa con tensor parallelism TP=1 (no requiere reparto entre GPUs por la cuantizacion).
- Capacidades de tool calling, function calling y vision no documentadas en la informacion disponible.

## Casos de uso
- Despliegue en una sola GPU de 10 GB: el checkpoint completo con drafter y KV Q8 a 83K ocupa 8,84 GiB, dejando margen dentro de una tarjeta de 10 GB como la RTX 3080. Es util para prototipos de generacion de texto conversacional en una maquina local.
- Razonamiento agente con contexto largo: con 83K tokens de contexto en KV Q8 y KLD baja en el dominio `agentic` (0,01482), el modelo puede encadenar pasos con historial extenso sin salir de 9,5 GB.
- Generacion de codigo asistida: el dominio `code` tiene top-1 match del 97,40% y KLD de 0,01170, por lo que es adecuado para autocompletado y refactorizacion en entornos con presupuesto de memoria ajustado.
- Chat multilingue: el dominio `multilingual` (18.785 tokens evaluados) mantiene un top-1 match del 94,51%, suficiente para asistentes conversacionales en varios idiomas, aunque no se declaren idiomas especificos.
- Aceleracion con decodificacion especulativa: el drafter EAGLE3 incluido (0,348 GiB) permite generar varios tokens por paso del modelo principal, util cuando interesa reducir latencia en una sola GPU de 9,5-10 GB.
- Evaluacion comparativa de cuantizacion: el paquete incluye un recibo de verificacion completo (SHA-256 del manifiesto y de los pesos, 58.554 tensores verificados), lo que lo hace util como referencia reproducible para estudiar el equilibrio entre bitrate y KLD.
- Inferencia offline con cache KV asimetrica: la configuracion K=q8_0, V=q4_0 permite 110K de contexto en 8,85 GiB, adecuada para analisis de documentos extensos sin instalar mas memoria.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). La model card solo ofrece metricas de fidelidad de cuantizacion frente al modelo sin cuantizar `Aleph-Alpha/Bienenelfe-Mini` (84 documentos, 92.828 tokens puntuados, corpus de 8 dominios disjuntos):

| Metrica | Valor |
|---|---:|
| Forward KLD (media agrupada) | 0,02055 |
| Forward KLD (media macro) | 0,01825 |
| Forward KLD (p95 / p99) | 0,0701 / 0,1817 |
| Reverse KLD (media agrupada) | 0,02042 |
| Top-1 / Top-5 token match | 95,21% / 99,88% |
| Flips de alta confianza (`p >= 0,90`) | 0,0310% (15 / 48.429) |
| Perplejidad (orig -> cuant.) | 3,514 -> 3,518 (+0,098%) |

Desglose por dominio (forward KLD medio y top-1 match):

| Dominio | Documentos | Tokens | Fwd KLD medio | Top-1 match |
|---|---:|---:|---:|---:|
| `agentic` | 11 | 10.658 | 0,01482 | 95,53% |
| `chat` | 11 | 7.582 | 0,02086 | 93,70% |
| `code` | 10 | 7.156 | 0,01170 | 97,40% |
| `long_context` | 12 | 11.199 | 0,01538 | 95,54% |
| `multilingual` | 10 | 18.785 | 0,01992 | 94,51% |
| `raw_anchor` | 10 | 14.948 | 0,04939 | no disponible en el extracto |

## Requisitos de hardware
- Peso del modelo principal en GPU: 7,254 GiB (7,789 GB); en disco, 7,821 GB.
- Drafter EAGLE3 empaquetado: 0,348 GiB en GPU, 0,374 GB en disco.
- Overhead de runtime asumido por el autor: 0,80 GiB.
- Modo 9,5 GB (8,85 GiB): 83K de contexto con KV Q8 (0,44 GiB), total 8,84 GiB.
- Modo 9,5 GB con KV asimetrico K=q8_0, V=q4_0: 110K de contexto, total 8,85 GiB.
- Modo 9,5 GB con KV Q4 global: 128K de contexto, total 8,76 GiB.
- Modo 10 GB con KV Q8: 128K nativo, total 9,08 GiB.
- GPUs compatibles: no aparece una lista explicita de GPU recomendadas en la informacion disponible; los cubos de 9,5-10 GB descritos son compatibles con tarjetas consumer de 10 GB o mas (por ejemplo, RTX 3080 10 GB) y con GPUs de gama alta tipo RTX 4090, A100 o H100, aunque estas ultimas no se mencionan en la ficha.
- Opciones de despliegue: la model card usa el formato FITQ, con comandos de descarga via `hf download` y parametros de cache KV compatibles con interfaz estilo llama.cpp (`-ctk q8_0 -ctv q4_0 -fa 1`). Compatibilidad con vLLM, TGI u Ollama no documentada.
- Latencia y throughput: no disponibles; la decodificacion especulativa con EAGLE3 esta pensada para reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de otros modelos cuantizados del mismo tamano en la informacion proporcionada, por lo que no se puede construir una comparativa numerica fiable. La unica referencia directa es el modelo sin cuantizar `Aleph-Alpha/Bienenelfe-Mini`, frente al cual este checkpoint pierde 0,098% de perplejidad con un peso de 7,254 GiB en GPU.

| Modelo | Parametros | Contexto | Bitrate / formato | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Aleph-Alpha/Bienenelfe-Mini | 2,29 mil millones | 128K | sin cuantizar (presumiblemente bf16/fp16) | no disponible | Hugging Face |
| delirious6423/Bienenelfe-Mini-FITQ2-5bpw | 2,29 mil millones | 83K-128K segun cubo de memoria | FITQ 2.0, 5,08 bpw | other | Hugging Face (0 descargas) |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Licencia `other`: no se detallan los terminos en la informacion disponible, por lo que hay que revisar la licencia del modelo base antes de cualquier uso comercial.
- No se listan idiomas soportados ni composicion del corpus de entrenamiento, lo que dificulta evaluar sesgos linguisticos o de dominio.
- No hay benchmarks independientes (MMLU, HumanEval, GSM8K); las metricas publicadas son de fidelidad de cuantizacion frente al modelo original, no de calidad absoluta.
- La cuantizacion usa bits muy bajos (0,75-2 bpw) en una fraccion pequena de tensores (2,4% del peso en codigos por debajo de 3 bpw); aunque el impacto agregado es bajo, puede afectar a casos extremos.
- El dominio `raw_anchor` muestra un KLD medio de 0,04939, mas del doble que el resto de dominios evaluados, indicando mayor deriva en datos fuera de distribucion.
- Repositorio con 0 descargas y 0 likes y creado el 30 de diciembre de 2026: no hay validacion de la comunidad ni historial de uso.
- El contexto maximo de 128K solo cabe en el cubo de 10 GB con KV Q8 o en el cubo de 9,5 GB con KV Q4 global; en configuracion por defecto (83K Q8) se recorta el contexto nativo.
- No hay informacion sobre sesgos, riesgo de alucinacion ni soporte de tool calling o agentes mas alla de lo implicito en los dominios evaluados.

## Enlaces
- Hugging Face: https://huggingface.co/delirious6423/Bienenelfe-Mini-FITQ2-5bpw
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
