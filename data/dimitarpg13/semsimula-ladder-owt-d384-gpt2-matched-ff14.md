# dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14

## Resumen

semsimula-ladder-owt-d384-gpt2-matched-ff14 es un transformer de tipo GPT-2 desarrollado por dimitarpg13 como parte del programa de investigación "Semantic Simulation ladder", un estudio pre-registrado de ablación de mecanismos que compara modelos de lenguaje conservativos (basados en potencial escalar y mecánica lagrangiana) con transformers convencionales bajo presupuestos de cómputo idénticos. Este checkpoint concreto no es un modelo de producción, sino un control de parámetros: reproduce la anchura (384), profundidad (8 bloques) y recuento total de parámetros (76.614.144) del mejor modelo Semantic Simulation de su categoría, SR2-NP-L8, pero con una arquitectura transformer estándar.

La relevancia del modelo es metodológica. Al mantener constantes el presupuesto de tokens (532.480.000 tokens de OpenWebText), el schedule de entrenamiento y el número de parámetros, el autor aísla el efecto de la forma de la red: las capas feed-forward se ensanchan a 14 veces la anchura (5.376 neuronas) y se desatan los embeddings para igualar el recuento paramétrico. El resultado es una perplexity de validación asentada de 44,07 en el bloque 512, frente a 49,27 de SR2-NP-L8, lo que invierte la conclusión de que el núcleo conservativo sea superior a igualdad de parámetros.

El modelo se publica como referencia de investigación, con licencia CC-BY-4.0, y está pensado para reproducir el análisis de dinámica de entrenamiento (decaimiento de learning rate, ruido de gradiente almacenado por AdamW y trayectoria de profundidad) más que para uso generativo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 (atención multi-cabeza, capas feed-forward) |
| Parametros totales | 76.614.144 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (entrenamiento y evaluacion a bloque 512) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (checkpoint nativo); no se indica safetensors ni GGUF |
| Anchura del modelo (d) | 384 |
| Profundidad | 8 bloques |
| Dimension feed-forward | 5.376 (14x la anchura) |
| Embeddings | Desatados (untied) |
| Dataset de entrenamiento | Skylion007/openwebtext |
| Tokens de entrenamiento | 532.480.000 (32.500 pasos x 32 x 512) |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la topologia de GPT-2 pero con una desviacion deliberada de las proporciones habituales: en lugar del ratio feed-forward/anchura de 4 típico de GPT-2, emplea un ratio de 14 (5.376 frente a 384), y desata las matrices de embedding de entrada y de salida. Esta elección responde exclusivamente al objetivo de igualar el recuento total de parámetros de SR2-NP-L8 (76.594.057 parámetros, ratio de 1,0003 respecto a este modelo) y los parámetros entre embedding y cabeza (37,8M frente a 38,0M). El autor lo describe explícitamente como un control de parámetros, no como un baseline ajustado.

El entrenamiento se realizó sobre exactamente 532.480.000 tokens de OpenWebText, en 32.500 pasos con batches de 32 secuencias de 512 tokens, siguiendo el schedule pre-registrado de la ladder. El decaimiento del learning rate comienza en el paso 21.125. Toda la ejecución se llevó a cabo en una única sesión de Colab sobre una A100 de 80 GB, con una duración de 3,9 horas a 0,43 segundos por paso y 65 evaluaciones intermedias; la norma global del gradiente no superó 0,74 en los pasos registrados. El análisis técnico asociado mide el ruido de segundo momento almacenado por AdamW (suma de raíces cuadradas de los momentos: 1.797,6, frente a 831,7 de SR2-NP-L8) y su relación con la ganancia del decaimiento (0,381 nats medidos frente a 0,539 predichos), así como la trayectoria de profundidad tratada como un flujo de campos vectoriales por bloque.

## Capacidades

- Generación de texto autoregresiva en inglés, con el nivel propio de un modelo de 76M de parámetros entrenado con 0,53B tokens.
- Modelado de lenguaje y evaluación de perplexity sobre OpenWebText y corpus similares en inglés.
- Reproducción de experimentos de dinámica de entrenamiento: el checkpoint del paso 25.000 permite replicar el análisis de ruido de gradiente y ganancia del decaimiento.
- Ablación de mecanismos: sirve como referencia transformer para comparar contra modelos conservativos (Semantic Simulation) a igualdad de parámetros y tokens.
- No dispone de tool calling, function calling, capacidades de agente, modo de razonamiento explícito, visión ni audio.
- Multilingüismo limitado al inglés; no se declaran capacidades en otras lenguas.

## Casos de uso

- Investigación en arquitecturas alternativas: usar este checkpoint como control transformer en experimentos que comparen modelos basados en energía o mecánica lagrangiana con arquitecturas convencionales bajo presupuestos idénticos de parámetros y tokens.
- Reproducción de estudios de decaimiento del learning rate: el modelo permite recalcular la curva de perplexity por paso y verificar la inversión de orden entre SR2-NP-L8 y este modelo a partir del paso 21.125.
- Análisis del ruido de AdamW: a partir del checkpoint del paso 25.000 se puede medir la suma de raíces cuadradas de los segundos momentos y contrastar la ganancia de decaimiento predicha con la observada.
- Estudio de la trayectoria de profundidad: el modelo se presta a medir si los bloques entrenados siguen los flujos de sus campos vectoriales y si estos varían suavemente entre bloques.
- Docencia y divulgación: ejemplo compacto (0,3 GB) de cómo se construye un control de parámetros riguroso en un estudio de ablación pre-registrado.
- Evaluación de perplexity en inglés: referencia rápida para tareas de modelado de lenguaje sobre OpenWebText a bloque 512, con un valor asentado publicado de 44,07.
- Prototipado de pipelines de evaluación: al ser un modelo pequeño, se puede integrar en scripts de evaluación comparativa sin requerir infraestructura de GPU de gama alta.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y la model card (perplexity de validación sobre OpenWebText, split validation, bloque 512, valor asentado como media de las tres evaluaciones de 500 pasos en los pasos 31.500, 32.000 y 32.500):

| Modelo | Parametros | Perplexity asentada | Diferencia frente a este modelo |
|---|---:|---:|---:|
| semsimula-ladder-owt-d384-gpt2-matched-ff14 (este modelo) | 76.614.144 | 44,07 | - |
| GPT-2 W2 (feed-forward 1.536, embeddings atados, mismo schedule) | 33.691.776 | 48,37 | +9,8% |
| GPT-2 con schedule coseno (modelo de W2 a pico 6e-4) | 33.691.776 | 49,81 | +13,0% |
| SR2-NP-L8 (Semantic Simulation, núcleo conservativo a 8 capas, embeddings desatados) | 76.594.057 | 49,27 | +11,8% |

Evolución de la perplexity de validación por paso (extracto):

| Paso | SR2-NP-L8 | W2 | Este modelo |
|---:|---:|---:|---:|
| 5.000 | 94,44 | 88,16 | 88,83 |
| 15.000 | 63,50 | 70,94 | 67,50 |
| 24.000 | 57,21 | 64,33 | 60,73 |
| 28.000 | 51,05 | 54,93 | 50,39 |
| 30.000 | 49,34 | 50,67 | 46,29 |
| 32.500 | 49,19 | 48,14 | 43,83 |

Ganancia del decaimiento del learning rate (en nats, media log-perplexity entre pasos 19.000 y 21.000 menos la perplexity asentada):

| Modelo | Perplexity antes del decaimiento | Asentada | Ganancia (nats) |
|---|---:|---:|---:|
| SR2-NP-L8 | 59,21 | 49,27 | 0,184 |
| W2 | 68,01 | 48,37 | 0,341 |
| Este modelo (FF14) | 64,52 | 44,07 | 0,381 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,3 GB; en precisión completa (fp32) los 76,6M de parámetros requieren aproximadamente 0,31 GB de pesos, más activaciones y caché KV. En fp16/bf16, alrededor de 0,15 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente para inferencia; el entrenamiento se realizó en una A100 de 80 GB con 3,9 horas a 0,43 s por paso y batches de 32 x 512 tokens.
- Cabe holgadamente en GPU de consumo: RTX 4090, RTX 3090, RTX 4080, RTX 3060 e incluso GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: al publicarse como checkpoint PyTorch nativo, requiere cargarlo con la clase de modelo correspondiente del autor; no se declaran pesos GGUF ni integración con vLLM, llama.cpp, Ollama o TGI. La conversión a estos formatos sería trabajo del usuario.
- Latencia y throughput: no disponibles en la información proporcionada; el dato de 0,43 s por paso corresponde a entrenamiento, no a inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplexity OpenWebText (bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| semsimula-ladder-owt-d384-gpt2-matched-ff14 | 76.614.144 | No disponible | 44,07 | CC-BY-4.0 | Hugging Face |
| SR2-NP-L8 (Semantic Simulation) | 76.594.057 | No disponible | 49,27 | No disponible en la informacion proporcionada | Hugging Face |
| GPT-2 W2 (matched) | 33.691.776 | No disponible | 48,37 | No disponible en la informacion proporcionada | Hugging Face |
| GPT-2 con schedule coseno | 33.691.776 | No disponible | 49,81 | No disponible en la informacion proporcionada | Hugging Face |

## Limitaciones y advertencias

- Modelo de investigación, no de producción: el autor lo define como control de parámetros, no como baseline ajustado; su forma feed-forward 14x es atípica y no está optimizada para calidad generativa.
- Entrenado con solo 532,48M tokens, muy por debajo de los estándares actuales; la calidad de generación libre será limitada y propensa a incoherencias.
- Solo inglés; no se declaran capacidades multilingües.
- Riesgo elevado de alucinación y de reproducir sesgos presentes en OpenWebText, un corpus de web filtrada sin curación adicional declarada.
- Sin soporte declarado de tool calling, agentes, vision, audio ni modo de razonamiento; no debe evaluarse con expectativas de un modelo instruct.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero al ser un artefacto de investigación su idoneidad para producción es cuestionable por calidad, no por licencia.
- Los resultados de benchmarks son declarados por el autor y no están verificados (verified: false en el model-index).
- No se proporcionan datos sobre cuantización, formato GGUF ni herramientas de despliegue estándar, lo que añade fricción para integrarlo en stacks convencionales.
- La longitud de contexto no se declara explícitamente; el bloque 512 se usa para entrenamiento y evaluación, pero no debe asumirse como límite máximo del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- SR2-NP-L8 (modelo de referencia): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- GPT-2 W2 matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-w2
- GPT-2 con schedule coseno: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota sobre decaimiento y ruido: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/SR2_L1_and_Decay_Noise.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
