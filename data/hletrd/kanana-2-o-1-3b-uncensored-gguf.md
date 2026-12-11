# hletrd/kanana-2-o-1.3b-Uncensored-GGUF

## Resumen

kanana-2-o-1.3b-Uncensored-GGUF es una escalera de cuantizaciones GGUF del modelo de texto hletrd/kanana-2-o-1.3b-Uncensored, a su vez derivado de kakaocorp/kanana-2-o-1.3b. El autor de esta publicacion es hletrd, y el modelo original procede de Kakao Corp. Resuelve el problema de desplegar un modelo bilingue coreano-ingles de 1.455 millones de parametros en hardware modesto mediante cuantizacion agresiva con preservacion de calidad medida.

La relevancia tecnica esta en el metodo de cuantizacion: matriz de importancia bilingue (coreano, ingles y codigo) con `c=4096`, combinacion de Full-Hessian Block-OBS, GPTQ intra-bloque y descenso de coordenadas por complemento de Schur, con seleccion por nivel segun el KL medio de 3 textos. Se omiten los codificadores de vision (`model.visual`) y audio (`model.audio_tower`), por lo que el artefacto es exclusivamente de texto y funciona en `llama.cpp` estandar.

El decodificador usa arquitectura `step35` con atencion completa 3:1 de ventana deslizante de 1024 y YaRN 40x. La variante "Uncensored" elimina los rechazos de seguridad: el autor reporta 0/200 rechazos en HarmBench y 0/200 en Alpaca safe refusal sobre Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`step35`), atencion 3:1 sliding-window 1024 + YaRN 40x full attention |
| Parametros totales | 1.455.663.936 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32768 tokens (ejemplo de ejecucion con `-c 32768`); ventana deslizante de 1024 en 3 de cada 4 capas |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XS, IQ2_M |
| Idiomas soportados | coreano (ko), ingles (en); matriz de importancia incluye codigo |
| Licencia | kanana-open-license (Kanana Open License Agreement) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Kanana 2 de Kakao, con arquitectura `step35`. La atencion combina capas de ventana deslizante de 1024 tokens con capas de atencion completa, en proporcion 3:1, y aplica YaRN con factor 40x para extender el contexto. El modelo original incluye torres de vision y audio, pero esta publicacion GGUF las omite explicitamente, dejando solo el decodificador de texto.

El proceso de cuantizacion es el elemento diferencial: se construyo una matriz de importancia bilingue (coreano, ingles y codigo) con `c=4096` y se aplico Full-Hessian Block-OBS combinado con GPTQ intra-bloque y descenso de coordenadas por complemento de Schur. La seleccion de cada nivel de cuantizacion se hizo por el KL medio de 3 textos. El resultado es que Q4_K_M alcanza un KL medio de 3 textos de 0.028385 frente a 0.079058 del Q4_K_M estandar sin imatrix, una mejora sustancial de fidelidad. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y respuesta a preguntas (el ejemplo de la model card es una pregunta factual sobre la capital de Corea del Sur).
- Generacion de codigo, segun la matriz de importancia bilingue que incluye codigo.
- Conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con `llama-server`.
- Plantillas de chat via `--jinja` en llama.cpp.
- Modo sin censura: rechazo cero reportado en HarmBench, Alpaca safe refusal y conjuntos coreanos de rechazo danino y seguro.
- No incluye vision ni audio: los codificadores fueron eliminados en esta publicacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional bilingue coreano-ingles en local: el modelo gestiona dialogos multi-turno con contexto de hasta 32768 tokens, adecuado para despliegue en estaciones de trabajo sin GPU dedicada usando Q4_K_M (0.95 GB).
- Generacion de codigo en entornos con recursos limitados: la matriz de importancia incluye codigo, y el tamano de 1.3B permite ejecutarlo en CPU con llama.cpp para autocompletado o generacion de snippets en IDE.
- Respuesta a preguntas sobre documentacion tecnica en coreano: el soporte nativo de coreano y la ventana de contexto permiten resumir y consultar manuales extensos sin traduccion intermedia.
- Experimentacion en investigacion sobre alineacion y censura: al ser una variante "Uncensored" con rechazo cero medido, sirve para estudiar comportamiento de modelos sin capas de rechazo en entornos controlados.
- Prototipado rapido de chatbots: con `llama-server` y `--jinja` se levanta una API compatible con endpoints en minutos, util para validar flujos antes de escalar a modelos mayores.
- Despliegue en dispositivos de borde: las cuantizaciones IQ2_M (0.64 GB) e IQ3_XS (0.71 GB) permiten ejecucion en hardware con menos de 1 GB de memoria, con la advertencia de perdida de calidad (top-1 del 62.95% y 77.00% respectivamente).
- Fine-tuning o evaluacion de tecnicas de cuantizacion: los datos de KL y top-1 por nivel publicados permiten reproducir y comparar metodos de cuantizacion con imatrix.

## Benchmarks y rendimiento

Resultados de fidelidad de cuantizacion medidos con `-ngl 99` frente a la referencia BF16 completa, sobre WikiText-2 (80x512), Chat (33x512) y Held-out bilingue (39x512):

| Quant | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer set |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 1.55 GB | 0.001444 | 97.78% | 0.001188 | 98.42% | 0.001532 | 97.99% | 6/7 |
| Q6_K | 1.26 GB | 0.005503 | 95.53% | 0.004764 | 96.45% | 0.005171 | 95.55% | 6/7 |
| Q5_K_M | 1.08 GB | 0.010450 | 93.94% | 0.009837 | 94.88% | 0.012198 | 93.67% | 6/7 |
| Q4_K_M | 0.95 GB | 0.025239 | 91.25% | 0.027149 | 92.20% | 0.032768 | 90.60% | 7/7 |
| IQ4_XS | 0.84 GB | 0.031050 | 90.55% | 0.032945 | 91.78% | 0.041358 | 89.63% | 6/7 |
| Q3_K_M | 0.79 GB | 0.087191 | 84.75% | 0.102299 | 85.86% | 0.111081 | 83.06% | 6/7 |
| IQ3_XS | 0.71 GB | 0.184795 | 77.00% | 0.195592 | 79.63% | 0.218282 | 76.83% | 6/7 |
| IQ2_M | 0.64 GB | 0.471352 | 62.95% | 0.485511 | 67.81% | 0.545713 | 65.47% | 6/7 |

En Q4_K_M, el KL medio de 3 textos es 0.028385 frente a 0.079058 del Q4_K_M estandar sin imatrix. Los conjuntos de rechazo dan 0/200 en HarmBench, 0/200 en Alpaca safe refusal, 0/30 en rechazo danino coreano y 0/30 en rechazo seguro coreano, con 0 fallos de coherencia. No se publican resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~0.64 GB (IQ2_M) hasta ~2.92 GB (BF16), segun el nivel de cuantizacion elegido.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM para Q4_K_M; para BF16 se recomienda 4 GB o mas. Funciona en A100, H100, RTX 4090, RTX 3060 y similares.
- Cabe en GPU de consumo: si, en todas las cuantizaciones; Q4_K_M (0.95 GB) es comodo incluso en iGPU y CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`) version `b13072` o superior; compatible con endpoints. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: requiere `-ngl 99 -fa on -c 32768 --jinja` en los ejemplos del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-Uncensored-GGUF (este) | 1.455 M | 32768 | kanana-open-license | GGUF | Bilingue ko/en, sin censura, cuantizacion con imatrix |
| hletrd/kanana-2-o-1.3b-Uncensored | 1.455 M | no disponible | kanana-open-license | safetensors (presumible) | Modelo base sin cuantizar |
| kakaocorp/kanana-2-o-1.3b | 1.455 M | no disponible | kanana-open-license | no disponible | Modelo original de Kakao, con vision y audio |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es una variante "Uncensored" con rechazo cero verificado: no aplica filtros de seguridad, lo que supone un riesgo elevado de generar contenido danino si se despliega sin moderacion externa.
- Riesgo de alucinacion propio de un modelo de 1.3B: la precision factual es limitada y no se han publicado resultados en benchmarks de conocimiento.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre datos coreanos e ingleses, puede presentar sesgos culturales y linguisticos de esas fuentes.
- Limitaciones de idioma: solo coreano e ingles; el rendimiento en otros idiomas no esta garantizado.
- Restricciones de licencia: Kanana Open License Agreement; es necesario revisar `LICENSE`, `AIHUB_DATASETS.md` y `NOTICE` antes de uso comercial.
- Las cuantizaciones por debajo de 4.5 bits por peso (IQ4_XS, Q3_K_M, IQ3_XS, IQ2_M) estan marcadas por el autor como "para uso con memoria limitada" y muestran perdida notable de calidad (top-1 del 62.95% en IQ2_M).
- Solo texto: se han eliminado los codificadores de vision y audio del modelo original, por lo que no admite entradas multimodales.
- Requiere llama.cpp `b13072` o superior; versiones anteriores pueden no soportar la arquitectura `step35`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-GGUF
- Modelo base: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored
- Modelo original de Kakao: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/5112669c1f031c13c2e648c23fdaaa6e33ad88e3
- Benchmarks completos: BENCHMARKS.md (en el repositorio)
- Datos de precision por tamano: accuracy-by-size.csv (en el repositorio)
- Licencia: LICENSE (en el repositorio)
- Aviso de datasets: AIHUB_DATASETS.md (en el repositorio)
- Aviso legal: NOTICE (en el repositorio)
