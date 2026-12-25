# hletrd/kanana-2-o-1.3b-Uncensored-GGUF

## Resumen

kanana-2-o-1.3b-Uncensored-GGUF es la distribucion en formato GGUF de un modelo de lenguaje de 1.455 millones de parametros derivado de kakaocorp/kanana-2-o-1.3b, una variante "uncensored" (sin las capas de rechazo tipicas de los modelos alineados) y cuantizada a multiples precisones para su uso con llama.cpp. Lo publica el usuario hletrd en Hugging Face el 11 de diciembre de 2026 y acumula 6.933 descargas y 1 like en el momento de la consulta.

El modelo resuelve dos necesidades concretas: por un lado, ofrecer una alternativa ligera (0,64 GB a 1,55 GB segun cuantizacion) que quepa en equipos de consumo o entornos con memoria muy limitada; por otro, permitir la ejecucion local sin restricciones de contenido procedentes de alineacion conversacional. El repo incluye pesos GGUF y un BF16 de 2,92 GB, y el modelo base tiene contexto configurado hasta 32.768 tokens segun el ejemplo de uso de llama.cpp.

Su relevancia actual radica en que la familia Kanana de Kakao es una de las pocas lineas abiertas de peso con foco en coreano e ingles, y esta variante cuantizada conserva un acuerdo top-1 del 92,2% en chat con Q4_K_M respecto al BF16, lo que permite desplegar en portatiles o Raspberry Pi sin perder demasiada fidelidad. Se distribuye bajo Kanana Open License, no bajo una licencia permisiva tipo MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (unica arquitectura confirmada por la model card del modelo base; sin mas detalle en la informacion) |
| Parametros totales | 1.455.663.936 |
| Parametros activos | no disponible (se asume unico bloque de parametros) |
| Longitud de contexto | 32.768 tokens (segun el ejemplo de llama.cpp con `-c 32768`) |
| Tipos de cuantizacion | BF16 (2,92 GB), Q8_0 (1,55 GB), Q6_K (1,26 GB), Q5_K_M (1,08 GB), Q4_K_M (0,95 GB), IQ4_XS (0,84 GB), Q3_K_M (0,79 GB), IQ3_XS (0,71 GB), IQ2_M (0,64 GB) |
| Idiomas soportados | ko, en |
| Licencia | kanana-open-license (Other; acuerdo Kanana Open License Agreement) |
| Formato de pesos | GGUF (compatible con llama.cpp b13072+), mas BF16 |

## Arquitectura y entrenamiento

La model card del repositorio no detalla la arquitectura interna ni los datos de entrenamiento. Se sabe que el modelo base es kakaocorp/kanana-2-o-1.3b y que la variante "o-1.3b" corresponde a un modelo de 1.455 millones de parametros. La limite de contexto aplicada en el ejemplo de llama.cpp es de 32.768 tokens. No hay informacion sobre composicion del dataset, numero de tokens de entrenamiento si hubo RLHF, DPO o tecnicas de decantigacion.

El proceso de cuantizacion si esta documentado: se midio el acuerdo top-1 y la divergencia KL frente al modelo en BF16 sobre tres vocabularios de prueba (WikiText-2 80x512, Chat 33x512, Held-out 39x512). La variante Q4_K_M fue la que mejor puntuo en puntuacion de respuestas correctas (7/7) y mantiene KL media 0,028385. El repo tambien incluye un aviso de que las cuantizaciones por debajo de 4,5 bpw (IQ4_XS, Q3_K_M, IQ3_XS, IQ2_M) estan destinadas a entornos con memoria limitada.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento basico y respuesta a preguntas, con MMLU de 54,03% en BF16.
- Aritmetica de nivel escolar via GSM8K (14,40% estricto, 55,34% flexible).
- Seguimiento de instrucciones medido con IFEval (73,75% prompt strict, 81,29% inst strict).
- Capacidad de ejecucion con etiquetas think: la model card indica que los benchmarks se midieron con plantilla "default `no_think`", lo que implica que el modelo base contempla razonamiento interno controlado por etiquetas think.
- Uso en formato gguf con llama.cpp (incluyendo `--jinja` para el template de chat).
- No soporta vision, audio, tool calling avanzado ni agentes multi-paso (no aparece en la documentacion disponible).

## Casos de uso

- Asistente de chat local en coreano para portatil: con Q4_K_M (0,95 GB) se puede ejecutar en CPU o GPU de consumo sin necesidad de red, manteniendo el 92,2% de acuerdo top-1 con BF16 en conversacion.
- Prototipado rapido de chatbots sin alineacion para investigacion academica de mecanismos de rechazo o toxicidad: al eliminar capas de rechazo y disponer de 6.933 descargas y benchmarks de acuerdo frente a BF16, es adecuado para estudios comparativos controlados.
- Generacion offline en entornos aislados (aulas, laboratorios, trabajo de campo): el formato GGUF con llama-cli permite ejecutar en cualquier maquina sin dependencias de CUDA o de un runtime de Python pesado.
- Evaluacion de cuantizacion y reproduccion de resultados: el repo publica `accuracy-by-size.csv` y `BENCHMARKS.md`, lo que permite reproducir el trade-off tamano/precision para una tarea o dataset propio.
- Integracion en pipelines embebidos (Raspberry Pi, Jetson Nano, mini-PC): con IQ4_XS (0,84 GB) o Q3_K_M (0,79 GB) cabe en placas con 4-8 GB de RAM y funciona por CPU.
- Generacion de respuestas para dataset de evaluacion lingüistica coreano-ingles: al cubrir ambos idiomas con plantilla chat Jinja, se puede usar como generador sintetico para entrenar modelos mas pequenos o hacer data augmentation.
- Inferencia por lotes en un H100 o A100 con unico modelo en memoria: el BF16 (2,92 GB) permite procesar muchas secuencias en paralelo con baja latencia.

## Benchmarks y rendimiento

Resultados frente al modelo base kakaocorp/kanana-2-o-1.3b, medidos en BF16 con transformers, plantilla `no_think` por defecto, decodificacion greedy y max_len=8192:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 54,09% | 54,03% | -0,06 pp |
| GSM8K (5-shot) | Strict / Flex | 9,02% / 51,48% | 14,40% / 55,34% | +5,38 / +3,87 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 48,29% | 47,27% | -1,02 pp |
| HellaSwag (10-shot) | Acc (norm) | 54,36% | 54,38% | +0,02 pp |
| IFEval (0-shot) | Prompt / Inst strict | 77,08% / 83,09% | 73,75% / 81,29% | -3,33 / -1,80 pp |

Acuerdo respecto al BF16 por cuantizacion (KL / top-1):

| Cuant | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Respuestas |
|---|---:|---|---|---|---:|
| Q8_0 | 1,55 GB | 0,001444 / 97,78% | 0,001188 / 98,42% | 0,001532 / 97,99% | 6/7 |
| Q6_K | 1,26 GB | 0,005503 / 95,53% | 0,004764 / 96,45% | 0,005171 / 95,55% | 6/7 |
| Q5_K_M | 1,08 GB | 0,010450 / 93,94% | 0,009837 / 94,88% | 0,012198 / 93,67% | 6/7 |
| Q4_K_M | 0,95 GB | 0,025239 / 91,25% | 0,027149 / 92,20% | 0,032768 / 90,60% | 7/7 |
| IQ4_XS | 0,84 GB | 0,031050 / 90,55% | 0,032945 / 91,78% | 0,041358 / 89,63% | 6/7 |
| Q3_K_M | 0,79 GB | 0,087191 / 84,75% | 0,102299 / 85,86% | 0,111081 / 83,06% | 6/7 |
| IQ3_XS | 0,71 GB | 0,184795 / 77,00% | 0,195592 / 79,63% | 0,218282 / 76,83% | 6/7 |
| IQ2_M | 0,64 GB | 0,471352 / 62,95% | 0,485511 / 67,81% | 0,545713 / 65,47% | 6/7 |

No se han publicado resultados de benchmarks adicionales (HumanEval, MBPP, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~0,7 GB (IQ3_XS, IQ2_M incluyendo overhead de llama.cpp) hasta ~2,9 GB en BF16; el contexto de 32.768 tokens anade KV cache proporcionalmente (no se especifica el tamano del KV cache en la ficha del modelo).
- GPU recomendadas: cualquier GPU con >= 4 GB de VRAM es suficiente para Q4_K_M; A100, H100 y RTX 4090 permiten procesar varios streams en paralelo con BF16 sin problema.
- GPU de consumo: si, cabe en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares con Q4_K_M o superiores; incluso en integradas (iGPU) con Q3_K_M o IQ4_XS.
- CPU/embebido: si, con llama-cli en CPU moderna (AVX2/AVX-512) es viable para Q4_K_M a velocidad de lectura humana en coreano e ingles.
- Opciones de despliegue: llama.cpp (b13072+), llama-cli -hf hletrd/kanana-2-o-1.3b-Uncensored-GGUF:Q4_K_M, y cualquier runtime compatible con GGUF (Ollama, LM Studio, koboldcpp, text-generation-webui). El tag `endpoints_compatible` sugiere compatibilidad con Inference Endpoints de Hugging Face.
- Latencia y throughput: no disponible en la documentacion (no se reportan tokens/s).

## Comparativa con modelos similares

No se dispone de comparativas oficiales publicadas en la informacion proporcionada. La model card solo compara la variante uncensored con su modelo base kakaocorp/kanana-2-o-1.3b (ver tabla de benchmarks). Como referencia de categoria (1,3B-1,5B en GGUF con foco coreano-ingles), el resto de alternativas no se han medido en esta ficha y no se dispone de datos verificados para comparar.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kanana-2-o-1.3b-Uncensored-GGUF | 1,46 B | 32.768 (segun ejemplo de uso) | kanana-open-license | GGUF publico en HF |
| kakaocorp/kanana-2-o-1.3b | 1,46 B | no disponible | kanana-open-license | HF (modelo base) |
| Alternativas de 1-2B en GGUF | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la ficha. Al ser una variante "uncensored", es esperable que reproduzca contenido toxico, discriminatorio o sensible si se le solicita, aunque no hay mediciones de toxicidad publicadas.
- Riesgo de alucinacion: significativo por ser un modelo de 1,46 B; los benchmarks MMLU (54%) y GSM8K (14,4% estricto) son indicativos de un razonamiento limitado.
- Contexto e idioma: solo coreano e ingles documentados; el modelo no cubre espanol de forma fiable. Aunque el contexto configurable es de 32.768 tokens, la calidad a longitudes muy largas no se ha validado.
- Licencia: Kanana Open License Agreement, no es una licencia permisiva tipo MIT/Apache; hay que revisar LICENSE y NOTICE antes de uso comercial. No se especifican restricciones explicitas en la ficha, pero el hecho de que sea "other" obliga a consultar el acuerdo.
- Cuantizaciones pequenas: IQ3_XS e IQ2_M degradan seriamente el acuerdo top-1 (76-67%) respecto al BF16, por lo que no se recomiendan si la precision importa.
- Formato de respuesta: la model card menciona el uso de plantilla chat Jinja con `--jinja`; omitir esto degrada gravemente la calidad conversacional.
- Repositorio con 1 like y publicado hace menos de un mes: no hay garantia de mantenimiento ni de futuras actualizaciones de cuantizaciones.
- Al ser una derivacion no oficial (publicada por hletrd, no por Kakao), no encaja en el soporte oficial de la familia Kanana.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-GGUF
- Modelo base uncensored: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored
- Modelo original Kakao: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/5112669c1f031c13c2e648c23fdaaa6e33ad88e3
- Benchmarks y trade-off de cuantizacion: BENCHMARKS.md y accuracy-by-size.csv en el repo
- Acuerdo de licencia: LICENSE en el repo
- Datasets AIHUB: AIHUB_DATASETS.md en el repo
- Aviso legal: NOTICE en el repo
- Grafico de KL medio: accuracy-mean-kl-dark.png
- Grafico de acuerdo top-1: accuracy-top1-dark.png
