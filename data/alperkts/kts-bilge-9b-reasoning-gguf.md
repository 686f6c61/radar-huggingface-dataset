# AlperKTS/KTS-Bilge-9B-Reasoning-GGUF

## Resumen

KTS-Bilge-9B-Reasoning-GGUF es la distribucion cuantizada en formato GGUF del modelo KTS-Bilge-9B-Reasoning, una variante afinada para razonamiento y llamada a herramientas sobre la base BILGEM-AI/Bilge-9B-base. Lo publica el autor independiente AlperKTS y se distribuye con licencia bilge-community-1.0. El modelo base procede de TUBITAK BILGEM, aunque la model card aclara que esta version es una adaptacion comunitaria y no una publicacion oficial del organismo.

Se trata de un transformer denso de unos 9.031 millones de parametros (aproximadamente 9B) con una ventana de contexto de 40.960 tokens, orientado al turco y al ingles. Su interes practico esta en que ofrece modelos de 9B con 40K de contexto en cuantizaciones que caben en GPUs de consumo (desde unos 4,66 GiB en IQ4_XS hasta unos 8,94 GiB en Q8_0) y con soporte de modo de pensamiento mediante etiquetas think.

El repositorio ofrece seis cuantizaciones preparadas con imatrix calibrada en turco e ingles (BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M e IQ4_XS), un Modelfile para Ollama y configuraciones recomendadas para llama.cpp y LM Studio. Es relevante ahora por la escasa oferta de modelos de razonamiento bien afinados para turco, con conjuntos de datos de instruccion, matematicas, seguridad y tool calling especificamente turcos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (informacion detallada de capas y atencion no disponible) |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (calibracion imatrix en turco/ingles) |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (cuantizaciones en el repo; tambien existen FP8, NVFP4 y MLX 4/8 bits en repos hermanos) |

## Arquitectura y entrenamiento

La model card no detalla el numero de capas, el tipo de atencion ni la composicion exacta del dataset de preentrenamiento del modelo base. Se sabe que KTS-Bilge-9B-Reasoning es un ajuste sobre BILGEM-AI/Bilge-9B-base, del que hereda la arquitectura y el contexto de 40.960 tokens.

El ajuste se realizo sobre un conjunto de datos predominantemente turco que combina SFT, razonamiento destilado, chain-of-thought, matematicas, tool calling, seguridad y preferencias: Marul-SFT-TR, turkish-chat-sft-v4, turkish-reasoning-distilled-sft, Bilge-Turkish-CoT-50K, Turkce-Atlas-Instruct, gsm8k_tr, ituperceptron/turkish-tool-calling, bilalabic/turkish-tool-calling, Trendyol-Cybersecurity-Instruction-Tuning, Cybersecurity-Dataset-Fenrir-v2.1, turkish-instruct-reasoning-dpo-3.4m, helpsteer3-tr, DAPO-Math-14k-Turkish y turkish-mcq-rlvr. La presencia de datasets de DPO, DAPO y RLVR indica etapas de optimizacion de preferencias y aprendizaje por refuerzo con recompensas verificables orientadas a matematicas y preguntas de opcion multiple.

Las cuantizaciones GGUF se generaron con llama.cpp (build b12977) usando un fichero imatrix_tr.gguf de 10,77 MiB calibrado con 89 fragmentos de texto turco e ingles (comprension lectora, matematicas, codigo, seguimiento de instrucciones y tool calling), con c=512 y 45.509 tokens de calibracion. La model card no especifica si las cuantizaciones han sido verificadas contra el original mediante prueba de perplejidad; solo reporta la PPL de la calibracion (5,7826 +/- 0,09920).

## Capacidades

- Generacion de texto y razonamiento en turco e ingles con modo de pensamiento opcional mediante etiquetas think.
- Razonamiento paso a paso activable o desactivable (razonamiento "on/off" y control de esfuerzo en llama-server).
- Tool calling y function calling, con datasets de entrenamiento especificos de tool calling en turco.
- Seguimiento de instrucciones y conversacion multiturno.
- Razonamiento matematico (entrenado con gsm8k_tr, DAPO-Math-14k-Turkish y MCQ con RLVR).
- Conocimiento y clasificacion en seguridad y ciberseguridad (datasets Trendyol y Fenrir-v2.1).
- Soporte de plantillas Jinja (flag --jinja en llama-server) y ejecucion directa en llama.cpp, Ollama y LM Studio.

## Casos de uso

- Asistente de atencion al cliente en turco: permite gestionar conversaciones multiturno con hasta 40.960 tokens de contexto, suficiente para arrastrar historiales largos o documentacion de producto, y con tool calling para consultar pedidos o sistemas internos.
- Pipelines de codigo con herramientas: puede actuar como orquestador que decide que funcion invocar en un flujo de CI/CD o de automatizacion interna gracias a su entrenamiento especifico en tool calling turco, y su despliegue en llama-server con modo razonamiento ajustable.
- Tutoria de matematicas en turco: entrenado con gsm8k_tr, DAPO-Math-14k-Turkish y MCQ con recompensa verificable, es adecuado para resolver y explicar problemas paso a paso en un entorno educativo local o autoalojado.
- Clasificacion y asistencia en ciberseguridad: los datasets de instruccion en seguridad (Trendyol y Fenrir-v2.1) lo orientan a tareas de analisis de incidentes, triaje de alertas o explicacion de conceptos de seguridad, integrable en herramientas de SOC autogestionadas.
- Despliegue local en portatiles o workstations de consumo: las cuantizaciones IQ4_XS (4,66 GiB) y Q4_K_M (5,15 GiB) permiten ejecutar el modelo en GPUs de 6-8 GB de VRAM con Ollama o LM Studio, util para prototipos y desarrollo sin conexion.
- Analisis de documentos largos en turco: con 40K de contexto se pueden procesar informes, contratos o articulos extensos para resumen, extraccion de datos o preguntas sobre el contenido con cuantizaciones de calidad media (Q5_K_M o Q6_K).

## Benchmarks y rendimiento

La model card indica que se midieron resultados sobre el modelo BF16 de origen con el protocolo ipekbayrak/bilge-benchmark-audit (lm-eval + vLLM) con el modo de pensamiento desactivado, pero los valores concretos no aparecen en la informacion disponible.

| Benchmark | Resultado |
|---|---|
| Protocolo bilge-benchmark-audit (BF16, modo sin pensar) | Valores no disponibles en la informacion proporcionada |

Rendimiento de inferencia reportado en la model card (RTX 3090, metricas del propio autor para las cuantizaciones GGUF):

| Cuantizacion | Tamano | VRAM recomendada | Velocidad (sin pensar) | Velocidad (con etiquetas think) |
|---|---:|---|---|---|
| BF16 | 16,83 GiB | 20 GB+ | no disponible | no disponible |
| Q8_0 | 8,94 GiB | 12 GB+ | 71,9 t/s | 75,9 t/s |
| Q6_K | 6,91 GiB | 10 GB+ | 96,3 t/s | no disponible |
| Q5_K_M | 6,00 GiB | 8-12 GB | 98,5 t/s | no disponible |
| Q4_K_M | 5,15 GiB | 8 GB | 124,8 t/s | 116,8 t/s |
| IQ4_XS | 4,66 GiB | 6-8 GB | 138,5 t/s | 124,3 t/s |

## Requisitos de hardware

- VRAM estimada: 20 GB o mas para BF16; 12 GB o mas para Q8_0; 10 GB o mas para Q6_K; 8-12 GB para Q5_K_M; 8 GB para Q4_K_M; 6-8 GB para IQ4_XS.
- GPU recomendadas: RTX 3090 (referencia de las metricas publicadas), H100 o A100 para despliegues en servidor; el modelo cabe en GPUs de consumo como RTX 3080/4070 (10-12 GB) con Q6_K/Q8_0 o en GPUs de 6-8 GB con IQ4_XS/Q4_K_M.
- Opciones de despliegue: llama.cpp (probado con build b12977, con flags --jinja, --reasoning y --reasoning-effort), Ollama (comando ollama run hf.co/AlperKTS/KTS-Bilge-9B-Reasoning-GGUF:Q5_K_M), LM Studio (configuracion indicada por el autor) y endpoint compatible en el Hub.
- Ajustes recomendados por el autor: repeat_penalty=1.0 (valores superiores como 1.0 producen degradacion del turco y de los bloques think), presence_penalty=0.5, temperature=0.6, top-p=0.95, top-k=20, min-p=0.05.
- Throughput: medido en RTX 3090 para las cuantizaciones GGUF (ver tabla de la seccion anterior). Latencia y throughput en otras GPU no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---:|---|---|---|---|---|
| KTS-Bilge-9B-Reasoning-GGUF | ~9B | 40.960 | tr, en | bilge-community-1.0 | GGUF (6 cuantizaciones) | Razonamiento y tool calling en turco; cuantizaciones imatrix tr/en |
| BILGEM-AI/Bilge-9B-base | ~9B | no disponible | tr, en (segun autor) | no disponible | no disponible | Modelo base oficial TUBITAK BILGEM del que deriva |
| KTS-Bilge-9B-Reasoning (BF16) | ~9B | 40.960 | tr, en | bilge-community-1.0 | safetensors/BF16 | Version no cuantizada del mismo autor |

No se han identificado en la informacion proporcionada otros modelos comparables de razonamiento en turco con cuantizaciones GGUF; los datos de rendimiento relativo frente a terceros no estan disponibles.

## Limitaciones y advertencias

- Sesgos y calidad del turco: el modelo se entrena con colecciones de datos turcos de terceros cuyo sesgo o calidad no se documenta; no hay analisis de sesgo publicado.
- Alucinacion y modo razonamiento: el autor recomienda repeat_penalty=1.0; valores superiores provocan degradacion en los bloques think y en las terminaciones morfologicas del turco. No se aportan pruebas de PPL del GGUF frente al BF16.
- Contexto: 40.960 tokens anunciados, pero los parametros de ejemplo usan -c 8192 en llama-server; la calidad en ventanas largas no esta documentada.
- Idiomas: solo turco e ingles; el rendimiento en idiomas adicionales, incluido el espanol, no esta medido.
- Licencia: bilge-community-1.0 (marcada como "other"). Es necesario revisar el enlace de licencia (https://bilge.gov.tr/license) antes de usarlo en produccion o comercialmente; las condiciones exactas no se detallan en la informacion disponible.
- Advertencia institucional: el autor aclara que no es una publicacion oficial de TUBITAK/BILGEM.
- Metricas: los benchmarks de calidad (bilge-benchmark-audit) se anuncian sin valores publicados, por lo que la comparativa con otros modelos queda pendiente.
- Tool calling: aunque esta entrenado en datasets de llamada a herramientas turcos, no se documentan tasas de exito ni pruebas enllamadores concretos.

## Enlaces

- Repo GGUF: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-GGUF
- Modelo BF16: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning
- Version FP8: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-FP8
- Version NVFP4: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-NVFP4
- Version MLX 8-bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-8bit
- Version MLX 4-bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-4bit
- Archivo v1: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-GGUF/tree/v1
- Modelo base oficial: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia: https://bilge.gov.tr/license
- Notebook Colab: https://colab.research.google.com/gist/alperktt/73b535507abbc667cf8b9df4f0523bbf/KTS_Bilge_9B_Reasoning_Colab.ipynb
- Repositorio de auditoria de benchmarks citado: https://github.com/ipekbayrak/bilge-benchmark-audit
