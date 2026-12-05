# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2-tied

## Resumen

El modelo `semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2-tied`, abreviado SR2-NP-T, es un modelo de lenguaje de investigación desarrollado por el autor independiente dimitarpg13 dentro de la familia SemSimula. No es un transformer ni usa atención: es un modelo de lenguaje conservativo basado en un potencial escalar y en mecánica lagrangiana, entrenado desde cero sobre OpenWebText. Esta variante concreta pertenece a la "generación 3" del programa y su particularidad es que comparte (tie) la matriz de embeddings de entrada con la cabeza de salida, reduciendo el número de parámetros un 25 % respecto a su modelo hermano SR2-NP.

El modelo resuelve, en el contexto de un estudio de ablación de mecanismos pre-registrado, la pregunta de si la cabeza de salida separada es necesaria. La respuesta medida es que sí: la versión con embeddings atados obtiene una perplejidad de validación de 59,35 frente a 58,51 del modelo con cabeza separada, un empeoramiento del 1,4 % a cambio de 19,3 millones de parámetros menos. Tiene 57.135.619 parámetros totales, una dimensión oculta de 384 y se entrenó con un presupuesto de 532.480.000 tokens.

Es relevante ahora porque documenta de forma rigurosa y reproducible una arquitectura no-transformer, sin atención, con integrador exacto (BAOAB) y dinámica conservativa, y porque sus predicciones se fijaron antes del entrenamiento con resultados verificables. Su utilidad principal es de investigación sobre mecanismos alternativos a la atención, no de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo (scalar potential, lagrangian mechanics), no transformer, sin atención |
| Parámetros totales | 57.135.619 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenado con bloques de 512 tokens) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (librería pytorch); safetensors no confirmado |
| Dimensión oculta | 384 |
| Vocabulario | 50.257 tokens (tokenizer de GPT-2) |
| Embeddings | Atados (entrada y salida comparten matriz), bias de salida separado |
| Dataset de entrenamiento | Skylion007/openwebtext |
| Tokens de entrenamiento | 532.480.000 (32.500 pasos × 32 × 512) |
| Tamaño del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje conservativo que abandona el mecanismo de atención. Cada token se sitúa en un paisaje de potencial escalar y la dinámica del modelo se rige por mecánica lagrangiana, integrada de forma exacta con el esquema BAOAB (variante de dinámica molecular). Incorpora geometría riemanniana con geodésicas y métrica de Jacobi, un potencial gaussiano anisótropo y un espacio de Fock con canales múltiples (multi-channel xi). Esta variante concreta es la versión "SR2-NP" (sin la fuerza de pares enrutada, "no-pair-force") con embeddings atados: una única matriz de 50.257 × 384 sirve tanto para colocar cada token en el potencial como para leer el siguiente token, manteniendo el bias de salida.

El entrenamiento se hizo desde cero sobre OpenWebText con el mismo corpus, tokenizer, semilla y planificación que los demás modelos de la escalera de ablación, con un presupuesto idéntico de 532.480.000 tokens. El autor registró predicciones (llamadas TE1, TE2, TE3) antes de la ejecución, con tolerancias y probabilidades fijadas, y las evaluó después. El entrenamiento consumió 0,72 s por paso en una A100 de 40 GB, con un pico de memoria de 14,7 GB (19,0 GB con evaluación), sin pasos omitidos ni disparos de watchdog. La innovación destacable es la integración exacta y la ausencia total de atención, junto con el protocolo de ablación pre-registrado que mide el coste real del atado de embeddings.

## Capacidades

- Generación de texto en inglés: modelo de lenguaje autorregresivo entrenado sobre OpenWebText.
- Modelado de lenguaje y estimación de perplejidad: es su métrica principal y la razón de ser del modelo.
- Razonamiento de siguiente token sin atención: la dinámica conservativa sustituye al mecanismo de atención.
- Diagnóstico por frecuencia de token: el autor publica análisis de pérdida por quintiles de frecuencia del vocabulario.
- No dispone de tool calling ni function calling documentado.
- No dispone de soporte de agentes ni de razonamiento multi-paso documentado.
- Capacidades multilingües: solo inglés.
- No dispone de modo de razonamiento (thinking), visión ni audio.
- No se documenta decodificación especulativa ni optimizaciones de inferencia.

## Casos de uso

- Investigación en arquitecturas alternativas a la atención: sirve como punto de comparación reproducible frente a transformers de tamaño similar, con presupuesto de tokens y datos idénticos.
- Estudios de ablación de mecanismos: el modelo forma parte de una escalera que aísla variables (fuerza de pares, embeddings atados, canales), útil para investigadores que quieran replicar el protocolo.
- Análisis del coste del atado de embeddings: permite medir empíricamente la pérdida de perplejidad (1,4 %) frente al ahorro de parámetros (25 %) en una arquitectura no estándar.
- Evaluación de dinámica conservativa en NLP: útil para grupos que estudien modelos basados en energía y mecánica lagrangiana aplicados a texto.
- Reproducción de resultados pre-registrados: el modelo y sus llamadas TE1–TE3 permiten verificar el protocolo de ciencia pre-registrada aplicado a modelos de lenguaje.
- Docencia y divulgación técnica: como ejemplo didáctico de modelo sin atención, con integrador exacto y geometría riemanniana, para cursos de arquitecturas no convencionales.
- Generación de texto exploratoria en inglés: puede generar texto, aunque su perplejidad (59,35) está lejos de la de transformers pequeños como GPT-2, por lo que no es adecuado para producción.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados de forma independiente):

| Modelo | Cabeza de salida | Parámetros | Perplejidad (settled) | Frente a este modelo | Frente a GPT-2 |
|---|---|---:|---:|---:|---:|
| SR2-NP-T (este modelo) | atada | 57.135.619 | 59,35 | — | 1,192× |
| SR2-NP (Gen 3) | separada | 76.434.307 | 58,51 | +1,4 % | 1,175× |
| SR2 (Gen 3, con fuerza de pares) | separada | 76.572.110 | 58,32 | +1,8 % | 1,171× |
| gpt2-matched | atada | No disponible | 49,81 | +19,2 % | 1,000× |

Detalle adicional: la perplejidad "settled" es la media de las tres últimas evaluaciones (59,42, 59,44, 59,20), con un mejor valor de 57,22 en el paso 31.000. La perplejidad se mide en bloques de 512 tokens sobre la partición de validación de OpenWebText. El autor reporta que la brecha frente a SR2-NP no aparece en la fase estable (media de −0,003 nats) y se abre en la fase de decaimiento (+0,015 nats de media), con una media emparejada de +1,49 % en perplejidad y un error estándar de 0,09 %. En el diagnóstico por frecuencia de tokens, todos los quintiles superan el prior unigrama entre 2,84 y 5,03 nats, y el quintil más raro queda en 11,115 nats frente a 11,473 de SR2-NP.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 57,1 M de parámetros, en fp32 ocuparía unos 0,23 GB, y en fp16 unos 0,11 GB, más overhead de activaciones.
- GPU recomendadas: el autor entrenó en una A100 de 40 GB (pico de 14,7 GB en entrenamiento y 19,0 GB con evaluación), pero la inferencia cabe holgadamente en cualquier GPU consumer moderna.
- Cabe en GPU consumer: sí, con amplio margen, en cualquier GPU con 2 GB o más de VRAM (GTX 1650, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo PyTorch no-transformer, requiere código propio del autor.
- Latencia y throughput: no disponibles; el autor solo reporta 0,72 s por paso de entrenamiento en A100 40 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad OpenWebText | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SR2-NP-T (este modelo) | 57,1 M | No disponible (bloques de 512) | 59,35 | CC BY 4.0 | Hugging Face |
| SR2-NP (Gen 3) | 76,4 M | No disponible (bloques de 512) | 58,51 | CC BY 4.0 (presumible) | Hugging Face |
| SR2 (Gen 3) | 76,6 M | No disponible (bloques de 512) | 58,32 | CC BY 4.0 (presumible) | Hugging Face |
| gpt2-matched | No disponible | No disponible | 49,81 | No disponible | Hugging Face |

La comparación más justa es interna a la familia SemSimula, porque comparte datos, tokenizer, semilla y presupuesto de tokens. Frente a transformers pequeños de propósito general (por ejemplo, GPT-2 de 124 M), la perplejidad es notablemente peor (1,192× la de gpt2-matched), lo que refleja que es un modelo de investigación y no un modelo de producción.

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas.
- Perplejidad alta: 59,35 en OpenWebText, un 19,2 % peor que la variante gpt2-matched, lo que limita su calidad de generación.
- Riesgo de alucinación: no evaluado; al ser un modelo de investigación sin ajuste por RLHF ni DPO, la generación puede ser incoherente.
- Sesgos: no documentados; OpenWebText hereda los sesgos de los textos web de Reddit.
- Contexto limitado: entrenado con bloques de 512 tokens; no se documenta una ventana mayor.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero al ser un modelo de investigación no se garantiza su idoneidad para producción.
- Sin soporte de tooling estándar: no funciona con vLLM, llama.cpp, Ollama ni TGI sin adaptación, al ser una arquitectura no-transformer.
- Resultados no verificados: la perplejidad del model-index tiene `verified: false`; los datos provienen del propio autor.
- Sin mantenimiento garantizado: es un artefacto de un estudio de ablación concreto, no un modelo con ciclo de vida de producto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2-tied
- Modelo SR2-NP (hermano, cabeza separada): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- Modelo SR2 (con fuerza de pares): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Modelo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota de la etapa 3b (setup y scoring): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/productization/Stage3b_SR2_NP_Tied_Embeddings.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
