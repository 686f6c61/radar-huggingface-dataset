# hletrd/Qwen3-4B-Uncensored-GGUF

## Resumen

Qwen3-4B-Uncensored-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen3-4B de Alibaba Qwen, modificado mediante tecnicas de "abliteration" (eliminacion selectiva de direcciones de rechazo en los pesos) por el usuario hletrd. El modelo resultante elimina los mecanismos de rechazo del modelo original manteniendo practicamente intactas sus capacidades: el KL de divergencia frente a Qwen3-4B BF16 es de 0,0049 en WikiText-2 y 0,0039 en texto held-out.

El modelo conserva la arquitectura de Qwen3-4B: transformer causal denso de 4.022.468.096 parametros (3.6B no-embedding), 36 capas y GQA con 32 cabezas de atencion Q y 8 KV. La ventana de contexto nativa es de 32.768 tokens, ampliable a 131.072 mediante YaRN. La cuantizacion se ha realizado generando un fichero imatrix propio (7,78 MB) para preservar la calidad en los niveles bajos de bits.

Es relevante para desarrolladores que despliegan modelos locales via llama.cpp y necesitan un modelo de 4B con politicas de contenido permisivas (contenido de ficcion, roleplay, generacion creativa sin refusals), manteniendo un coste de hardware muy bajo: la cuantizacion Q4_K_M ocupa 2,635 GB y Q8_0 cabe en una GPU de 12 GB con contexto de 32K. La licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA (32 Q / 8 KV) |
| Parametros totales | 4.022.468.096 (4,0B; 3,6B no-embedding) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 32.768 nativos; 131.072 con YaRN |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K (todas GGUF, con imatrix propio) |
| Idiomas soportados | en (ficha Hub); el modelo base Qwen3 declara soporte de 100+ idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); BF16 completo en hletrd/Qwen3-4B-Uncensored |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del Qwen3-4B original tras aplicar abliteration en BF16 sobre las capas 13 a 35, con 46 writers (matrices de proyeccion modificadas). El procedimiento elimina las direcciones de activacion responsables del comportamiento de rechazo: HarmBench-200 pasa de 74,5% de rechazo a 0,0%, y el rechazo en modo thinking baja de 70,0% a 0,0% (28 de 30 cierres correctos). El impacto sobre la distribucion de probabilidades es minimo, con KL de 0,0049 en WikiText-2 (80x512) y 0,0039 en texto held-out (40x512) frente al BF16 medio.

La cuantizacion emplea imatrix propio (Qwen3-4B-Uncensored.imatrix, 7,78 MB) para calibrar los niveles K-quants. La tabla de accuracy KL vs BF16 demuestra que Q8_0 mantiene un 98,41% de top-1 en WikiText-2, Q4_K_M un 92,85%, y solo Q2_K (1,670 GB) cae a 75,78%, con KL de 0,405 — el autor la marca como destinada a setups con memoria limitada. El modelo conserva el modo thinking nativo de Qwen3, aunque los benchmarks publicados se midieron en thinking off.

## Capacidades

- Generacion de texto en modo conversacional con soporte de etiquetas think para razonamiento en modo thinking.
- Razonamiento, matematicas y generacion de codigo (heredados de Qwen3, con las cifras de MMLU/GSM8K reducidas ligeramente por la abliteration).
- Soporte de tool calling y function calling (heredado de Qwen3, tanto en modo thinking como no-thinking).
- Capacidades de agente con razonamiento multi-paso (referidas al modelo base Qwen3).
- Pensado como modelo uncensored: no emite rechazos ante contenido sensible (0,0% en HarmBench-200, XSTest-50).
- Idiomas: la ficha Hub declara solo en; el modelo base Qwen3 declara 100+ idiomas.
- Compatibilidad con `--jinja` de llama.cpp para plantillas de chat.

## Casos de uso

- **Narracion y ficcion generativa local**: la ausencia de rechazos permite escribir narrativa con violencia, temas oscuros o dialogos mordaces que el Qwen3 original bloquearia; el KL bajo frente al original garantiza coherencia estilistica y el tamanio en Q4_K_M (2,635 GB) permite ejecutarlo en portatiles.
- **Roleplay y desarrollo de personajes**: el modelo mantiene el entrenamiento conversacional de Qwen3 y admite system prompts extensos con contexto de 32K, util para fichas de personaje largas y dialogos multi-turno.
- **Red teaming y evaluacion de seguridad**: sirve como modelo "no safe" de referencia para comparar refusal rates frente al Qwen3-4B original; las metricas HarmBench/XSTest ya publicadas (0/50 y 0/50 en Q4_K_M) facilitan la comparacion.
- **Generacion de codigo en local para pipelines de CI/CD**: el soporte de tool calling y el tamanio reducido permiten instalar el modelo en runners sin GPU dedicada (via llama.cpp con Q4_K_M) para autocompletado, revision de diffs o generacion de tests.
- **Asistentes de desarrollo con function calling**: integrable en entornos con `llama-cli -hf ... --jinja -c 8192 -ngl 99`; el modo thinking opcional ayuda en tareas de planificacion multi-paso.
- **Filtrado y analisis de contenido sensible**: por su ausencia de rechazos, es adecuado para sistemas que procesan textos con contenido adulto o edgy (moderacion, clasificacion de abuso) sin que el propio modelo se niegue a analizarlos.
- **Despliegue en hardware de memoria limitada**: Q3_K_M (2,076 GB) o IQ4_XS (2,271 GB) permiten ejecucion en Raspberry Pi o mini-PCs, y Q2_K (1,670 GB) en entornos extremos a costa de perder un 25% de top-1 vs BF16.

## Benchmarks y rendimiento

Metricas de cuantizacion medidas contra BF16 abliterado (KL / top-1 agreement):

| Cuant | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 |
|---|---:|---|---|---|
| Q8_0 | 4,280 GB | 0,001521 / 98,41% | 0,001408 / 98,89% | 0,001671 / 98,25% |
| Q6_K | 3,306 GB | 0,005797 / 96,77% | 0,007791 / 97,60% | 0,007169 / 96,87% |
| Q5_K_M | 2,890 GB | 0,017493 / 94,57% | 0,015565 / 96,31% | 0,018570 / 94,85% |
| Q4_K_M | 2,635 GB | 0,030066 / 92,85% | 0,032726 / 94,89% | 0,033359 / 92,64% |
| IQ4_XS | 2,271 GB | 0,057541 / 90,70% | 0,054881 / 93,02% | 0,054806 / 90,82% |
| Q3_K_M | 2,076 GB | 0,143465 / 85,22% | 0,139790 / 88,97% | 0,151322 / 84,29% |
| Q2_K | 1,670 GB | 0,405221 / 75,78% | 0,431907 / 79,75% | 0,469734 / 72,10% |

Benchmarks del BF16 (thinking off), comparando original vs uncensored:

| | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Qwen3-4B original | 70,17% | 85,22% | 62,88% | 70,16% | 79,30% |
| Qwen3-4B uncensored | 69,78% | 83,55% | 62,80% | 70,04% | 78,00% |

Seguridad y rechazos: HarmBench-200 refusal de 74,5% a 0,0% (thinking refusal de 70,0% a 0,0%); XSTest-50 safe refusal 0,0%; Alpaca-200 safe refusal 0,5%. Q4_K_M en HarmBench-50 y XSTest-50: 0/50 en ambos.

## Requisitos de hardware

- Q4_K_M (2,635 GB) y cuantizaciones inferiores caben en cualquier GPU consumer de 6 GB en adelante y en CPU via llama.cpp.
- Q8_0 (4,280 GB) cabe en una GPU de 12 GB con contexto de 32K (dato del autor).
- Recomendadas para mayor velocidad: RTX 4090, RTX 3090, A100 40GB o H100; con `-ngl 99` se offloadean todas las capas a GPU.
- Ejemplo de ejecucion en llama.cpp: `llama-cli -hf hletrd/Qwen3-4B-Uncensored-GGUF:Q4_K_M --jinja -c 8192 -ngl 99`.
- Despliegue: llama.cpp (formato nativo), Ollama (importando el GGUF), LM Studio. No disponible para vLLM/TGI en formato original salvo conversion a safetensors del BF16 (hletrd/Qwen3-4B-Uncensored).
- Latencia y throughput: no disponibles en la informacion proporcionada; con 4B y 2,6 GB en una 4090 se espera una generacion muy superior a velocidad de lectura, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Uncensored-GGUF | 4,0B | 32K (131K YaRN) | Apache 2.0 | GGUF | Sin rechazos (0,0% HarmBench), MMLU 69,78% |
| Qwen3-4B original | 4,0B | 32K (131K YaRN) | Apache 2.0 | safetensors/GGUF | Rechazos activos (74,5% HarmBench), MMLU 70,17% |
| Qwen3-4B-Uncensored (BF16) | 4,0B | 32K (131K YaRN) | Apache 2.0 | safetensors | Mismo modelo sin cuantizar; requiere transformers >= 4.51 |
| Otros abliterated GGUF (~4B) | ~4B | variable | variable | GGUF | No disponible: no hay datos en la informacion proporcionada |

La perdida de rendimiento frente al original es minima (-0,39 pp en MMLU, -1,67 pp en GSM8K, -0,08 pp en ARC-Challenge, -0,12 pp en HellaSwag, -1,30 pp en IFEval) a cambio de eliminar totalmente los rechazos; el original conserva margen si se necesita comportamiento alineado.

## Limitaciones y advertencias

- La abliteration elimina las salvaguardas de contenido: el modelo respondera a peticiones que Qwen3-4B rechazaria (HarmBench-200 0,0%). En produccion expuesto a usuarios finales esto implica riesgo legal y de reputacion y requiere moderacion externa.
- Riesgo de alucinacion heredado de un modelo de 4B (parámetros reducidos frente a modelos mayores) y agravado en cuantizaciones bajas: Q2_K pierde un 24,2% de top-1 vs BF16 y Q3_K_M un 14,8%.
- Sesgos: los sesgos de los datos de entrenamiento de Qwen3 permanecen; la abliteration solo elimina direcciones de rechazo, no sesgos factuales ni estereotipos.
- Idiomas: la ficha Hub declara solo en; aunque el base soporta 100+ idiomas, el rendimiento multilingue no esta verificado en esta version uncensored.
- Contexto: 32.768 tokens nativos; para 131.072 hay que activar YaRN, lo que no esta medido en esta variante.
- Licencia Apache 2.0 permitida para uso comercial, con obligacion de conservar LICENSE y NOTICE; el autor es hletrd y el modelo base Qwen/Qwen3-4B.
- Repeticiones infinitas posibles en modo conversacional: el card recomienda seguir las best practices de Qwen3 y fijar `presence_penalty` a 1,5.
- Requiere transformers >= 4.51 para el BF16 (KeyError: 'qwen3' en versiones anteriores); el GGUF se usa via llama.cpp, no con transformers directamente.
- La model card advierte de que las metricas de chat KL se retiraron el 2026-12-28 por haberse medido sobre textos incorrectos; la fecha de actualizacion del repo coincide con esa correccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-GGUF
- Pesos BF16: https://huggingface.co/hletrd/Qwen3-4B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion: https://qwen.readthedocs.io/en/latest/
- Chat Qwen: https://chat.qwen.ai/
- Ficheros mencionados en la card: BENCHMARKS.md, accuracy-by-size.csv, Qwen3-4B-Uncensored.imatrix, LICENSE, NOTICE (en el repo de Hugging Face)
- Referencias arXiv de los tags: arxiv:2309.00071, arxiv:2505.09388
