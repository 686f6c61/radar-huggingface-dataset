# dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2

## Resumen

semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2 es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro de la familia "semsimula" (Semantic Simulation), una línea de trabajo que explora modelos de lenguaje conservativos basados en mecánica lagrangiana y potenciales escalares en lugar de la arquitectura transformer con atención. Este checkpoint concreto es la variante PM2-PMX16 de segunda generación de orden (second-order) entrenada sobre TinyStories, con 2 pozos de modo Poisson ("Poisson-mode wells") y 384 dimensiones ocultas en 2 capas, sin conexiones residuales ("norc").

El modelo aborda una pregunta de investigación concreta: si el núcleo conservativo de Semantic Simulation necesita dinámica de segundo orden (velocidad e inercia) o si un modelo de primer orden entrenado de la misma forma rinde igual. PM2-TS logra una perplejidad de validación asentada de 4.99 en TinyStories (bloque 512), frente a 5.16 de su gemelo sin pozos (SO-TS), una mejora del 3.4%; su gemelo de primer orden (FO-b-PM2-TS) queda en 4.96, prácticamente a la par (−0.5%). Frente a un GPT-2 emparejado en tokens y esquema de entrenamiento (4.47), el modelo queda por detrás en perplejidad.

Es relevante ahora porque forma parte de un estudio preregistrado ("ladder study") con presupuesto de tokens igualado (315.392.000 tokens exactos) y evaluación emparejada paso a paso, lo que permite comparaciones controladas entre variantes de arquitectura, orden dinámico y número de pozos. No es un modelo de producción: es un artefacto de investigación para estudiar alternativas no-transformer a los LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo conservativo no-transformer sin bloque de atencion; dinamica lagrangiana de segundo orden con potencial gaussiano anisotropo, metricas de Jacobi y geodesicas riemannianas, integracion BAOAB (parflm), 2 pozos de modo Poisson |
| Parametros totales | no disponible (d384, 2 capas; tamano del repo 0.3 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado a bloque 512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (libreria: pytorch) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia "semsimula" (conservative-language-model): en lugar de un transformer con bloques de atención, emplea un núcleo conservativo derivado de mecánica lagrangiana con un potencial escalar. Esta variante concreta (PM2-PMX16) incorpora 2 pozos de modo Poisson sobre un espacio de Fock, dinámica de segundo orden (con velocidad e inercia) y un potencial gaussiano anisotrópico, con integración mediante el esquema BAOAB. Las etiquetas indican "fully-conservative", "riemannian-geometry", "riemannian-geodesics" y "jacobi-metric". El sufijo "norc" indica ausencia de conexiones residuales y "sr2" corresponde a la generación de orden del estudio.

El entrenamiento se realizó sobre TinyStories (dataset roneneldan/TinyStories) con exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) en una sola sesión: esquema de learning rate WSD ("warmup-stable-decay") durante 16.250 pasos y después 3.000 pasos al learning rate mínimo, idéntico al de sus gemelos SO-TS y FO-TS. Tanto el modelo como su gemelo de primer orden parten del paso 0 con semilla 0, de modo que las evaluaciones están emparejadas en cada paso (correlación de cambios paso a paso de 1.000). No se menciona RLHF ni DPO. El tag "openwebtext" aparece en la taxonomía del autor, pero el entrenamiento de este checkpoint es sobre TinyStories.

## Capacidades

- Generación de texto en inglés (pipeline text-generation), orientada a historias cortas y sencillas al estilo TinyStories.
- Modelo de lenguaje causal entrenado con objetivo de predicción de siguiente token (perplejidad como métrica principal).
- No se documentan capacidades de razonamiento avanzado, matemáticas, código ni visión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe: solo inglés.
- Capacidad especial: núcleo conservativo con dinámica de segundo orden y pozos de modo Poisson; es un objeto de estudio para ablaciones de mecanismo ("mechanism-ablation", "ladder-study"), no un asistente generalista.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de comparación controlado (mismos tokens, mismo schedule, misma semilla) frente a su gemelo de primer orden FO-b-PM2-TS (4.96) y a SO-TS sin pozos (5.16) para medir el efecto de los pozos de modo Poisson y del orden dinámico.
- Ablaciones de mecanismo reproducibles: al estar emparejado paso a paso con su gemelo (correlación 1.000), permite aislar el efecto de la dinámica de segundo orden sin confundirlo con diferencias de datos o de learning rate.
- Estudio de modelos de lenguaje físicamente informados ("physics-informed"): útil para quienes investigan energy-based models y dinámicas conservativas aplicadas a generación de texto.
- Generación de texto sintético simple en inglés para experimentos de juguete o validación de pipelines de entrenamiento, dado que TinyStories produce historias cortas y gramaticalmente sencillas.
- Línea base en estudios de escalado de tokens: el autor publica variantes con 4× tokens (2.13B) en OpenWebText, por lo que este checkpoint (315M tokens) sirve como punto de la curva de escalado.
- Docencia e ilustración de conceptos: mecánica lagrangiana, espacio de Fock, pozos de Poisson y geodesicas riemannianas aplicados a modelado de lenguaje, con un checkpoint pequeño (repo de 0.3 GB) fácil de inspeccionar.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`) en la model card:

| Modelo | Corpus / tokens | Orden | Perplejidad validacion (bloque 512) |
|---|---|---:|---:|
| PM2-TS (este modelo) | TinyStories / 315M | segundo | 4.99 (asentada; evals 18.000/18.500/19.000: 5.06, 4.94, 4.96; mejor 4.82 en paso 16.500) |
| FO-b-PM2-TS | TinyStories / 315M | primero | 4.96 |
| SO-TS (sin pozos) | TinyStories / 315M | segundo | 5.16 |
| FO-TS (primer orden entre capas, sin pozos) | TinyStories / 315M | primero | 5.13 |
| FO-b-TS (primer orden verdadero, sin pozos) | TinyStories / 315M | primero | 5.28 |
| GPT-2 emparejado (mismos tokens y schedule) | TinyStories / 315M | transformer | 4.47 |

Notas del autor: las evaluaciones en TinyStories fluctúan unos ±0.06 entre evaluaciones consecutivas, por lo que debe leerse la media de tres evaluaciones. Frente a su gemelo de primer orden, PM2-TS queda un 0.5% por detrás (4.99 vs 4.96); frente a SO-TS sin pozos, un 3.4% por delante; frente al GPT-2 emparejado, un 11.6% por detrás. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. El repositorio ocupa 0.3 GB, lo que sugiere un modelo pequeño (d384, 2 capas) que probablemente quepa en GPU de consumo, pero el dato no está confirmado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (por tamaño de repo, plausible en RTX 3060/4090, sin confirmar).
- Opciones de despliegue: librería PyTorch; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI. El formato de pesos no está especificado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad TinyStories (val, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| PM2-TS (este modelo) | no disponible (d384, L2) | no disponible | 4.99 | CC-BY-4.0 | Hugging Face |
| FO-b-PM2-TS (gemelo primer orden) | no disponible (d384, L2) | no disponible | 4.96 | CC-BY-4.0 (repo del autor) | Hugging Face |
| SO-TS (sin pozos) | no disponible (d384, L2) | no disponible | 5.16 | CC-BY-4.0 (repo del autor) | Hugging Face |
| GPT-2 emparejado (mismos tokens) | no disponible | no disponible | 4.47 | no disponible | Hugging Face (repo del autor) |

Dentro de la misma familia y con idéntico presupuesto de tokens, los pozos de modo Poisson mejoran la perplejidad (4.99 frente a 5.16 sin pozos), mientras que el orden dinámico (primero vs segundo) resulta prácticamente indistinguible en TinyStories (4.96 vs 4.99). El transformer emparejado sigue siendo claramente superior en perplejidad en este régimen de 315M tokens.

## Limitaciones y advertencias

- Es un artefacto de investigación ("research", "mechanism-ablation", "ladder-study"), no un modelo destinado a producción.
- Solo inglés; entrenado exclusivamente en TinyStories, por lo que su dominio de generación está limitado a historias cortas y vocabulario sencillo.
- Riesgo de alucinación y de generación incoherente fuera del dominio de TinyStories: no se han publicado evaluaciones en otros corpus.
- Perplejidad inferior a la de un GPT-2 emparejado (4.99 vs 4.47), lo que indica que la arquitectura conservativa aún no iguala al transformer en este presupuesto.
- Las métricas de benchmark están marcadas como no verificadas (`verified: false`) y presentan fluctuación de ±0.06 entre evaluaciones; conviene usar la media de tres evaluaciones.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no está diseñado ni validado para aplicaciones reales.
- No se documentan cuantizaciones, formato de pesos, contexto máximo real ni requisitos de hardware, lo que dificulta su integración en pipelines estándar.
- Los pozos de modo Poisson mejoran la perplejidad en este régimen, pero el efecto depende del número de tokens y de pozos (con 16 pozos y 2.13B tokens en OpenWebText el orden de los resultados se invierte), por lo que conclusiones generales exigen cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2
- Gemelo de primer orden FO-b-PM2-TS: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2-fob
- SO-TS (sin pozos): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2
- FO-TS: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo
- FO-b-TS: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob
- Variante equivalente en OpenWebText (PM2-PMX16): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2
- GPT-2 emparejado en TinyStories: https://huggingface.co/dimitarpg13/semsimula-ladder-ts-d384-gpt2-matched
- Colección "first-vs-second-order": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Variantes de código (SO-CODE / PM2-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2 y https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- Variantes de 2.13B tokens (escalado): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-2b y https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-2b
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
