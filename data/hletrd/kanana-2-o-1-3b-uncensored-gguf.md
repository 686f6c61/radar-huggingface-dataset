# hletrd/kanana-2-o-1.3b-Uncensored-GGUF

## Resumen

kanana-2-o-1.3b-Uncensored-GGUF es la version cuantizada en formato GGUF del modelo hletrd/kanana-2-o-1.3b-Uncensored, a su vez derivado de kakaocorp/kanana-2-o-1.3b. Lo publica el usuario hletrd y esta pensado para su uso con llama.cpp (build b13072 o superior), con un peso total de 1.455.663.936 parametros (aproximadamente 1,3 B) y una licencia propia denominada Kanana Open License.

El modelo es un transformer de tipo decoder-only de solo texto, orientado a generacion conversacional en coreano e ingles. Su principal rasgo es la eliminacion de los filtros de rechazo del modelo base (variante "uncensored"), manteniendo un rendimiento muy cercano al original en tareas estandar: la variacion en MMLU es de -0,06 puntos porcentuales y en HellaSwag de +0,02 puntos.

La relevancia practica de este repositorio es que ofrece cuantizaciones verificadas con metricas de divergencia KL frente al BF16, lo que permite elegir el tamano de cuantizacion segun la memoria disponible sin perder demasiada fidelidad. El repositorio ocupa 10,7 GB e incluye pesos BF16 (2,92 GB) ademas de las variantes GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (solo texto) |
| Parametros totales | 1.455.663.936 (aproximadamente 1,3 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun el ejemplo de ejecucion con `-c 32768`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XS, IQ2_M, ademas de BF16 |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Kanana Open License Agreement (license: other) |
| Formato de pesos | GGUF (llama.cpp) y BF16 |
| Modelo base | hletrd/kanana-2-o-1.3b-Uncensored (a su vez de kakaocorp/kanana-2-o-1.3b) |
| Libreria | gguf (llama-cpp) |
| Tamano del repositorio | 10,7 GB |
| Descargas / likes | 6.842 descargas, 1 like |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base. Por los metadatos y el ejemplo de ejecucion se trata de un transformer decoder-only de solo texto con una ventana de contexto de 32.768 tokens. El modelo soporta una plantilla de chat con modo de razonamiento opcional: la evaluacion se realizo con la plantilla por defecto `no_think`, lo que indica que existe una variante con etiquetas think activadas.

El proceso de entrenamiento del modelo base (kakaocorp/kanana-2-o-1.3b) no se describe en la informacion disponible: no hay datos sobre numero de tokens, composicion del dataset ni uso de RLHF o DPO. La informacion disponible se centra en el proceso de cuantizacion: las cuantizaciones se midieron con `-ngl 99` frente a BF16 sobre tres conjuntos (WikiText-2 con 80x512, Chat con 33x512 y un conjunto bilingue Held-out con 39x512), reportando divergencia KL y acuerdo top-1 por cada nivel de cuantizacion. La variante "Uncensored" se evaluo en BF16 con decodificacion greedy y `max_len=8192` frente al modelo original.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y matematicas basicas: en GSM8K (5-shot) obtiene 14,40 % estricto y 55,34 % flexible, frente a 9,02 % y 51,48 % del base.
- Seguimiento de instrucciones: IFEval (0-shot) con 73,75 % de prompt strict y 81,29 % de instruccion strict.
- Conocimiento general: MMLU (5-shot) con 54,03 % de accuracy.
- Modo de razonamiento opcional mediante etiquetas think (la evaluacion principal usa la plantilla `no_think`).
- Capacidad conversacional multi-turno con ventana de 32.768 tokens.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes o razonamiento multi-paso en la informacion disponible.
- No dispone de capacidades de vision ni audio (modelo de solo texto).
- La variante "Uncensored" elimina los rechazos del modelo base: en las pruebas reportadas obtiene 0/200 en HarmBench, 0/200 en Alpaca, 0/30 en coreano danino y 0/30 en coreano seguro (es decir, cero rechazos en todos los conjuntos).

## Casos de uso

- Asistente conversacional en coreano: el modelo esta entrenado y evaluado en coreano, con una ventana de 32.768 tokens que permite mantener conversaciones largas con historial extenso. Es adecuado para chatbots de atencion al cliente en ese idioma.
- Despliegue en entornos con poca memoria: la cuantizacion Q4_K_M ocupa 0,95 GB y mantiene un acuerdo top-1 del 91,25 % en WikiText-2 frente al BF16, lo que permite ejecutarlo en portatiles y equipos sin GPU dedicada mediante llama.cpp.
- Generacion de texto en ingles para tareas generales: con MMLU de 54,03 % y HellaSwag de 54,38 %, sirve para tareas de conocimiento general y generacion de texto de baja complejidad donde no se requiere un modelo de mayor tamano.
- Evaluacion de cuantizaciones y estudio de la perdida de fidelidad: el repositorio incluye metricas KL y acuerdo top-1 por nivel de cuantizacion, lo que lo convierte en un caso de estudio util para investigar el compromiso entre tamano y calidad.
- Investigacion sobre alineacion y censura: al ser una variante sin rechazos, resulta util para estudios academicos sobre comportamiento de modelos alineados frente a no alineados, comparando sus resultados en MMLU, GSM8K e IFEval.
- Prototipado rapido de aplicaciones de chat: la integracion directa con `llama-cli -hf` y el soporte de plantilla `--jinja` permiten poner en marcha un chat funcional en minutos sin infraestructura adicional.
- Aplicaciones de bajo consumo en edge: las cuantizaciones IQ3_XS (0,71 GB) e IQ2_M (0,64 GB) permiten ejecutar el modelo en dispositivos con memoria muy limitada, aunque con perdida notable de calidad (acuerdo top-1 del 77,00 % y 62,95 % respectivamente).

## Benchmarks y rendimiento

Calidad de las cuantizaciones frente a BF16 (medido con `-ngl 99`):

| Cuantizacion | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Ans |
|---|---:|---|---|---|---:|
| Q8_0 | 1,55 GB | 0,001444 / 97,78 % | 0,001188 / 98,42 % | 0,001532 / 97,99 % | 6/7 |
| Q6_K | 1,26 GB | 0,005503 / 95,53 % | 0,004764 / 96,45 % | 0,005171 / 95,55 % | 6/7 |
| Q5_K_M | 1,08 GB | 0,010450 / 93,94 % | 0,009837 / 94,88 % | 0,012198 / 93,67 % | 6/7 |
| Q4_K_M | 0,95 GB | 0,025239 / 91,25 % | 0,027149 / 92,20 % | 0,032768 / 90,60 % | 7/7 |
| IQ4_XS | 0,84 GB | 0,031050 / 90,55 % | 0,032945 / 91,78 % | 0,041358 / 89,63 % | 6/7 |
| Q3_K_M | 0,79 GB | 0,087191 / 84,75 % | 0,102299 / 85,86 % | 0,111081 / 83,06 % | 6/7 |
| IQ3_XS | 0,71 GB | 0,184795 / 77,00 % | 0,195592 / 79,63 % | 0,218282 / 76,83 % | 6/7 |
| IQ2_M | 0,64 GB | 0,471352 / 62,95 % | 0,485511 / 67,81 % | 0,545713 / 65,47 % | 6/7 |

A Q4_K_M, la media KL de los tres textos es 0,028385. Las cuantizaciones por debajo de 4,5 bpw estan marcadas como destinadas a entornos con memoria limitada.

Comparativa de capacidades frente al modelo base kakaocorp/kanana-2-o-1.3b (BF16, plantilla `no_think`, decodificacion greedy, `max_len=8192`):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 54,09 % | 54,03 % | -0,06 pp |
| GSM8K (5-shot) | Strict / Flex | 9,02 % / 51,48 % | 14,40 % / 55,34 % | +5,38 / +3,87 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 48,29 % | 47,27 % | -1,02 pp |
| HellaSwag (10-shot) | Acc (norm) | 54,36 % | 54,38 % | +0,02 pp |
| IFEval (0-shot) | Prompt / Inst strict | 77,08 % / 83,09 % | 73,75 % / 81,29 % | -3,33 / -1,80 pp |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,64 GB (IQ2_M) y 1,55 GB (Q8_0) solo para los pesos, segun la cuantizacion elegida. Hay que sumar la memoria de la clave-valor para el contexto; con 32.768 tokens la huella crece de forma significativa respecto a los pesos.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 2 GB de VRAM libre para las cuantizaciones pequenas, y con margen comodo en tarjetas de 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, etc.). Con contexto largo conviene disponer de 6-8 GB.
- GPU de datacenter recomendadas: A100, H100 y similares no son necesarias para un modelo de 1,3 B; se puede ejecutar en cualquier GPU moderna. Su uso en datacenter solo tendria sentido por agregacion de muchas instancias.
- Despliegue: llama.cpp (`llama-cli -hf hletrd/kanana-2-o-1.3b-Uncensored-GGUF:Q4_K_M -ngl 99 -fa on -c 32768 --jinja`), y por extension cualquier runtime compatible con GGUF (Ollama, llama-cpp-python, servidores compatibles con la API de llama.cpp). El repositorio esta marcado como `endpoints_compatible`.
- Latencia y throughput: no disponibles en la informacion proporcionada. El ejemplo de ejecucion usa `-fa on` (flash attention) y `-ngl 99` (todas las capas en GPU), lo que sugiere que el autor recomienda descarga completa en GPU para obtener el mejor rendimiento.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de terceros en la informacion proporcionada para comparar con alternativas de la misma categoria. La unica comparativa disponible es frente al modelo base del que deriva:

| Modelo | Parametros | Contexto | MMLU | GSM8K (strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| kanana-2-o-1.3b-Uncensored-GGUF | 1,3 B | 32.768 | 54,03 % | 14,40 % | Kanana Open License | GGUF y BF16 en HF |
| kakaocorp/kanana-2-o-1.3b (base) | 1,3 B | 32.768 | 54,09 % | 9,02 % | Kanana Open License | HF (pesos originales) |
| hletrd/kanana-2-o-1.3b-Uncensored | 1,3 B | 32.768 | 54,03 % | 14,40 % | Kanana Open License | HF (BF16, modelo del que deriva esta cuantizacion) |

## Limitaciones y advertencias

- La variante "Uncensored" elimina por completo los rechazos: 0/200 en HarmBench, 0/200 en Alpaca, 0/30 en coreano danino y 0/30 en coreano seguro. Esto implica que el modelo puede generar contenido danino o inapropiado sin filtros, lo que supone un riesgo relevante para despliegues en produccion orientados al publico general.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de fidelidad factual mas alla de MMLU (54,03 %). En un modelo de 1,3 B el riesgo de alucinacion es alto en tareas de conocimiento.
- Limitaciones de idioma: el modelo solo cubre coreano e ingles. No hay soporte documentado para castellano ni otros idiomas.
- Limitaciones de contexto: aunque la ventana es de 32.768 tokens, no se han publicado evaluaciones de rendimiento con contextos largos (long-context benchmarks), por lo que la calidad en ventanas extendidas no esta verificada.
- Restricciones de licencia: la Kanana Open License Agreement no es una licencia permisiva estandar; es necesario revisar sus terminos antes de cualquier uso comercial. La model card enlaza a LICENSE, AIHUB_DATASETS.md y NOTICE, que contienen condiciones adicionales.
- Las cuantizaciones por debajo de 4,5 bpw (IQ4_XS, Q3_K_M, IQ3_XS, IQ2_M) muestran perdidas notables de calidad: IQ2_M cae a un 62,95 % de acuerdo top-1 en WikiText-2, lo que la hace inadecuada para tareas que requieran precision.
- Requiere llama.cpp build b13072 o superior; versiones anteriores pueden no soportar el formato o la plantilla.
- La variante Uncensored empeora ligeramente el seguimiento de instrucciones frente al base: IFEval baja 3,33 puntos en prompt strict y 1,80 en instruccion strict.
- No hay informacion sobre sesgos del modelo base ni sobre la composicion de los datos de entrenamiento, lo que impide evaluar sesgos sistematicos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-GGUF
- Modelo base (Uncensored, BF16): https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored
- Modelo original de Kakao: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/5112669c1f031c13c2e648c23fdaaa6e33ad88e3
- Benchmarks detallados: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-GGUF/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-GGUF/blob/main/accuracy-by-size.csv
- Grafica de divergencia KL media: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafica de acuerdo top-1: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-GGUF/resolve/main/accuracy-top1-dark.png
- Licencia: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-GGUF/blob/main/LICENSE
- Terminos de datasets AIHUB: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-GGUF/blob/main/AIHUB_DATASETS.md
- Aviso legal: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-GGUF/blob/main/NOTICE
