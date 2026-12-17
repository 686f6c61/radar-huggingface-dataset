# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2-fob

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2-fob` es un modelo de lenguaje experimental de tipo "conservative language model" desarrollado por el usuario de Hugging Face `dimitarpg13` dentro de su línea de investigación SemSimula. No es un transformer: se trata de un modelo libre de atención (attention-free) formulado como un sistema dinámico conservativo basado en mecánica lagrangiana, con un potencial escalar `V_θ` y pozos de modo Poisson (Poisson-mode registers), integrado exactamente mediante un esquema de primer orden (gradient flow) sin término de velocidad.

El modelo pertenece a la "Generación 3" del ladder de ablaciones pre-registradas del autor y su interés radica en que es un estudio controlado de mecanismo: entrena sin la "pair force" `V_φ` (sin red de score, sin routing top-k y sin potencial de pares) y demuestra empíricamente que su eliminación mejora la perplejidad frente a su gemelo que sí la incluye (53.39 frente a 53.73, −0.63%). Con 76,440,514 parámetros entrenables y 532,480,000 tokens de OpenWebText, es un modelo pequeño de investigación, no un modelo de producción.

Su relevancia es metodológica: explora si las arquitecturas no-transformer guiadas por física (geometría riemanniana, métrica de Jacobi, integradores exactos) pueden competir con transformers de presupuesto equivalente, y documenta cada ablación con predicciones pre-registradas y resultados verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conservative language model no-transformer, attention-free, de primer orden (gradient flow); potencial escalar con 16 pozos de modo Poisson; métrica de Jacobi / geometría riemanniana; integrador exacto (BAOAB, cfc) |
| Parametros totales | 76,440,514 parámetros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Bloques de 512 tokens (evaluación a block 512); no se especifica ventana máxima distinta |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (librería `pytorch`); tamaño del repo 0.9 GB |

## Arquitectura y entrenamiento

El modelo es una alternativa no-transformer a la atención: en lugar de mecanismos de self-attention, define un potencial escalar `V_θ` sobre el espacio de estados y evoluciona los estados como un flujo de gradiente de primer orden (sin velocidad), con los modos rígidos de `V_θ` y los pozos de modo Poisson relajados de forma exacta. La interacción entre tokens se canaliza exclusivamente a través de cinco canales de contexto con routing por contenido (`ξ`), sin red de score, sin routing top-k y sin potencial de pares (`V_φ`). La formulación incluye métrica de Jacobi y geodesias riemannianas, integración exacta con esquemas tipo BAOAB/cfc y un espacio de Fock para los registros de modo.

El entrenamiento se realizó desde cero sobre OpenWebText (`Skylion007/openwebtext`) con un presupuesto de 532,480,000 tokens (32,500 pasos × 32 × 512), exactamente el mismo corpus, tokenizador, horario, batches y semilla que su gemelo FO-b-PMX-K16, lo que permite comparación pareada. No se menciona RLHF ni DPO: es un modelo de preentrenamiento puro de investigación. El run no registró pasos saltados ni disparos de watchdog/spike; la norma de gradiente global superó 1.0 en 15 de 650 pasos registrados (11 en warm-up, máximo 1.50 en el paso 1,000), con 0.974 s por paso y pico de memoria de entrenamiento de 17.5 GB (24.6 GB con evaluación).

## Capacidades

- Generación de texto autoregresiva en inglés (pipeline `text-generation`).
- Modelado de lenguaje y estimación de perplejidad sobre OpenWebText.
- Capacidad de investigación para estudiar ablaciones de mecanismo (pair force, pozos de modo, orden del integrador).
- No dispone de tool calling, function calling ni soporte de agentes documentado.
- No dispone de modo de razonamiento extendido, visión, audio ni capacidades multimodales.
- Multilingüe: no; el modelo está entrenado y etiquetado solo en inglés.
- No se documentan capacidades de código, matemáticas o instrucciones seguidas más allá del modelado de lenguaje base.

## Casos de uso

- Investigación en arquitecturas no-transformer: el modelo sirve como punto de comparación controlado frente a transformers de presupuesto equivalente (por ejemplo, el brazo `gpt2-matched` con PPL 49.81) para medir la brecha entre modelos guiados por física y atención estándar.
- Estudios de ablación reproducibles: al compartir semilla, datos y horario con FO-b-PMX-K16, permite comparar de forma pareada el efecto de eliminar la pair force sin confundir variables.
- Validación de integradores y formulaciones físicas: útil para probar esquemas BAOAB/cfc, métrica de Jacobi y relajación exacta de modos rígidos en un caso real de modelado de lenguaje.
- Benchmark de perplejidad en OpenWebText: referencia para medir el coste/beneficio de componentes concretos (pozos de modo, canales de contexto) a un presupuesto fijo de 532.48 M tokens.
- Docencia y divulgación técnica: ejemplo didáctico de cómo formular un modelo de lenguaje como sistema dinámico conservativo con potencial escalar.
- Reproducción de estudios pre-registrados: el modelo forma parte de un ladder con predicciones registradas antes del entrenamiento, útil como caso de estudio de metodología científica en ML.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`):

| Modelo | Orden | Pair force | Parámetros | PPL settled (OpenWebText val, block 512) | vs GPT-2 matched |
|---|---|---|---:|---:|---:|
| **este modelo (FO-b-PMX-K16-NP)** | 1.º | ninguna | 76,440,514 | **53.39** | 1.072× |
| FO-b-PMX-K16 | 1.º | entrenado con ella | 76,578,318 | 53.73 | 1.079× |
| PMX-K16 | 2.º | entrenado con ella | 76,578,318 | 54.24 | 1.089× |
| SR2-NP (sin pozos) | 2.º | ninguna | 76,434,307 | 58.51 | 1.175× |
| gpt2-matched (brazo de referencia) | — | — | — | 49.81 | 1.000× |

Notas del autor: "settled" es la media de las tres últimas evaluaciones (53.37, 53.55, 53.26); el mejor valor fue 51.53 en el paso 31,000 (FO-b-PMX-K16: 51.82, también en el paso 31,000). Eliminar la pair force de FO-b-PMX-K16 ya entrenado cuesta +3.60% en 16 ventanas de validación de 512 tokens (+3.14% en 32); entrenar sin ella da 54.39 frente a 54.76 de FO-b-PMX-K16 (−0.68%). El autor concluye que el valor de la pair force en este modelo de primer orden es negativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 76.4 M parámetros en fp32 los pesos ocupan aproximadamente 0.3 GB, y el repo completo pesa 0.9 GB.
- GPU recomendadas: no especificadas por el autor; por tamaño, el modelo cabe en cualquier GPU consumer moderna (por ejemplo, RTX 3060/4060/4090) con margen amplio.
- Cabe en GPU consumer: sí, con toda probabilidad, dado el tamaño de parámetros.
- Opciones de despliegue: el autor solo declara `library_name: pytorch`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (el formato de pesos es PyTorch, no GGUF).
- Latencia y throughput: no disponibles; el autor reporta 0.974 s por paso de entrenamiento y pico de memoria de 17.5 GB (24.6 GB con evaluación), datos de entrenamiento, no de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL (OpenWebText val, block 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| **este modelo (FO-b-PMX-K16-NP)** | 76,440,514 | 512 (bloques de evaluación) | 53.39 | CC-BY-4.0 | Hugging Face |
| FO-b-PMX-K16 | 76,578,318 | 512 | 53.73 | CC-BY-4.0 (según colección del autor) | Hugging Face |
| PMX-K16 | 76,578,318 | 512 | 54.24 | CC-BY-4.0 (según colección del autor) | Hugging Face |
| gpt2-matched | no disponible | no disponible | 49.81 | no disponible | Hugging Face |

La comparativa se limita a los brazos del propio ladder del autor; no se dispone de datos de benchmarks frente a modelos externos de la misma categoría (no-transformer, attention-free) en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para producción ni para tareas de usuario final; no hay documentación de instrucciones, seguridad ni alineación.
- Solo inglés: el tokenizador y el corpus (OpenWebText) son en inglés; no hay soporte multilingüe.
- Riesgo de alucinación: como modelo de lenguaje base sin RLHF ni DPO, puede generar contenido plausible pero incorrecto; no hay evaluación de factualidad.
- Brecha frente a transformers: su PPL settled (53.39) es un 7.19% peor que el brazo `gpt2-matched` (49.81), por lo que no es competitivo con transformers del mismo presupuesto en calidad de modelado.
- Contexto corto: la evaluación se realiza con bloques de 512 tokens; no se documenta una ventana de contexto mayor.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no incluye garantías ni documentación de uso responsable.
- Benchmarks no verificados: el resultado de perplejidad está marcado como `verified: false` en el model-index; procede de evaluaciones del propio autor.
- Sin soporte de cuantización documentado ni formatos GGUF/ONNX; el despliegue requiere PyTorch.
- Formulación experimental con integradores exactos (BAOAB/cfc) y métrica de Jacobi: la reproducibilidad depende de código externo no incluido en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2-fob
- Modelo padre (FO-b-PMX-K16): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob
- Gemelo de segundo orden (PMX-K16): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2
- Gemelo de segundo orden sin pair force (PMX-K16-NP): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2
- Brazo sin pozos (SR2-NP): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- Brazo de referencia gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3 (ladder de gradientes vivos): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Colección primer vs segundo orden: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Nota metodológica Stage 3e (predicciones y scoring): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/productization/Stage3e_FO_b_PMX_K16_Without_Pair_Force.md
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
