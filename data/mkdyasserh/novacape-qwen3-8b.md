# mkdyasserh/NovaCAPE-Qwen3-8B

## Resumen

NovaCAPE-Qwen3-8B es un modelo de decisión ("System One") construido por el usuario de Hugging Face mkdyasserh sobre el encoder congelado de Qwen/Qwen3-8B. No es un modelo generativo: dados un estado (texto) y un conjunto de opciones descritas en lenguaje natural, devuelve una distribución de probabilidad sobre esas opciones en una sola pasada, sin producir tokens. Es una reproducción desde cero de CLM-8B (Contrastive-LM/CLM-v0.1-8B) y utiliza el mismo formato y código de servicio, por lo que funciona como reemplazo directo.

Técnicamente consiste en dos cabezas de proyección pequeñas (una para el estado y otra para la acción, 18,9 M de parámetros en total) montadas sobre las embeddings de Qwen3-8B, entrenadas con una pérdida InfoNCE bidireccional. El encoder permanece congelado, de modo que el ajuste fino solo afecta a las cabezas. El resultado es un verificador y reranker rápido y barato de adaptar, orientado a pipelines de agentes y selección entre candidatos.

Su relevancia actual radica en que demuestra que un modelo de 8B congelado más unas cabezas ligeras puede competir con CLM-8B en tareas de ranking y verificación (70,8 % top-1 frente a 68,6 % en Q&A difícil con hasta 10 negativos duros), con un coste de entrenamiento muy inferior y un despliegue que reutiliza la infraestructura existente de CLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer (Qwen3-8B congelado) con dos cabezas de proyección (state head y action head) entrenadas con InfoNCE bidireccional |
| Parámetros totales | 8B (encoder) + 18,9 M (cabezas entrenables) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (según el comando de servicio con `--max-model-len 2048`) |
| Tipos de cuantización | no disponible (el checkpoint se sirve en bfloat16) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | `best.pt` (checkpoint PyTorch); el encoder se sirve desde Qwen/Qwen3-8B en vLLM |
| Librería | contrastive-lm |
| Pipeline | text-ranking |
| Revisión del encoder | Qwen/Qwen3-8B `b968826d9c46dd6066d109eabc6255188de91218` |

## Arquitectura y entrenamiento

El modelo sigue el diseño de CLM (Contrastive Language Models): un encoder Qwen3-8B congelado del que se extraen embeddings con pooling del último token, sobre los que se aplican dos cabezas de proyección (estado y acción). El entrenamiento usa una pérdida InfoNCE bidireccional que alinea la representación del estado con la de la opción correcta frente a negativos. Solo se entrenan las cabezas, 18,9 M de parámetros, lo que reduce drásticamente el coste computacional y de memoria frente al ajuste completo.

El proceso de entrenamiento se organiza en tres fases: preentrenamiento sobre 62,45 M de pares Q&A de Nemotron; entrenamiento intermedio sobre 26,7 M de negativos duros sintéticos; y postentrenamiento con una receta general que incluye pasos de agente de terminal, elecciones dentro de entornos de agente, repetición de Q&A y preferencias de respuesta con críticas. La innovación principal es el enfoque de "decisión en una pasada": en lugar de generar texto y evaluarlo, el modelo puntúa directamente cada candidato, lo que permite servir verificadores y rerankers con latencia muy baja.

## Capacidades

- Puntuación de opciones: dada una descripción de estado y un conjunto de opciones, devuelve una probabilidad por opción en una sola pasada.
- Ranking y reranking de candidatos mediante el endpoint `/v1/rank` y preguntas de tipo `Choice`, `Noul` (sí/no) y `Score` (niveles ordenados).
- Verificación de soluciones en pipelines de agentes (por ejemplo, seleccionar el mejor de varios intentos).
- Clasificación semántica de textos según criterios definidos en lenguaje natural (memoria, categoría, tipo de contenido).
- Tareas de elección dentro de entornos de agente, entrenado con pasos de terminal y elecciones en entornos.
- No genera texto: solo puntúa los candidatos proporcionados.
- Capacidades multilingües limitadas al inglés.
- Sin razonamiento numérico: compara significados, no cantidades.

## Casos de uso

- Verificador en pipelines de agentes de código: dado un conjunto de parches o soluciones candidatas generadas por un modelo generativo, NovaCAPE las puntúa y permite seleccionar la mejor (best-of-N). El modelo fue entrenado con pasos de agente de terminal y elecciones en entornos, y la model card reporta resultados de verificación tras ajuste fino de las cabezas.
- Reranking de respuestas en sistemas RAG: tras recuperar documentos y generar varias respuestas candidatas, el modelo puntúa cada una frente al estado (la consulta) y ordena por probabilidad, aprovechando el endpoint `/v1/rank`.
- Clasificación semántica de textos: asignar etiquetas definidas como frases cortas (por ejemplo, tipo de memoria, categoría de contenido) calculando la distribución de probabilidad sobre las opciones en una sola pasada.
- Selección de acciones en agentes de terminal: en cada paso, describir el estado del entorno y las acciones posibles, y usar las probabilidades para elegir la siguiente acción, como en el entrenamiento con pasos de agente de terminal.
- Filtrado de candidatos en generación best-of-N: generar varias continuaciones con un modelo generativo y usar NovaCAPE como verificador para descartar las de menor probabilidad antes de una revisión humana o de un segundo modelo.
- Detección de respuestas preferidas con críticas: usar preguntas de tipo `Choice` con criterios descriptivos para seleccionar entre respuestas alternativas en tareas de preferencia, aprovechando el postentrenamiento con preferencias de respuesta y críticas.
- Preguntas de sí/no y escalas ordenadas: usar `Noul` y `Score` para validar afirmaciones o asignar niveles ordenados (por ejemplo, calidad o relevancia) sin generar texto.

## Benchmarks y rendimiento

| Prueba | NovaCAPE | CLM-8B | Aleatorio | Perfecto |
|---|---:|---:|---:|---:|
| Q&A difícil, top-1 entre hasta 10 negativos duros (191.161 preguntas reservadas) | 70,8 % | 68,6 % | ≈ 10 % | 100 % |
| DeepSWE, tareas resueltas de 38, best-of-4, tras ajuste fino como verificador (5 semillas) | 30,4 | 31,0 | 28 | 34 |
| SWE-bench Verified, éxito esperado best-of-4 en 95 issues, zero-shot | 71,3 % | 69,4 % | 70,7 % | 83,3 % |
| Juego T-Rex, acuerdo con el planificador (5 recorridos nuevos, escudo activado) | 36,1 % | 66,9 % | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: unos 17 GB de memoria para Qwen3-8B en bfloat16, según la model card (válido para una GPU de 24 GB o un Mac con Apple Silicon).
- GPU recomendadas: cualquier GPU CUDA con al menos 24 GB para servir el encoder en bfloat16; el servicio con vLLM requiere Linux y GPU CUDA.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB como la RTX 4090, siempre que se disponga de Linux y CUDA para vLLM; en macOS se puede ejecutar con PyTorch y transformers.
- Opciones de despliegue: vLLM (`vllm serve Qwen/Qwen3-8B --runner pooling`) más `clm-serve` para las cabezas; alternativa sin vLLM con PyTorch y transformers mediante el repositorio `system-one-model`, que reproduce los números de `clm-serve` con una diferencia de hasta 0,005.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Q&A difícil top-1 | DeepSWE (best-of-4) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| NovaCAPE-Qwen3-8B | 8B + 18,9 M cabezas | 2048 | 70,8 % | 30,4 | apache-2.0 | Hugging Face |
| CLM-8B | 8B + cabezas | no disponible | 68,6 % | 31,0 | no disponible | Hugging Face (Contrastive-LM/CLM-v0.1-8B) |
| Aleatorio (referencia) | — | — | ≈ 10 % | 28 | — | — |

## Limitaciones y advertencias

- Encoder bloqueado: las cabezas requieren las embeddings con pooling del último token de Qwen3-8B en la revisión `b968826d`, lo que impide sustituir el encoder sin reentrenar.
- Sin generación: solo puntúa los candidatos proporcionados y sus probabilidades son relativas a ese conjunto, no absolutas.
- Sensible a la redacción en uso zero-shot: conviene describir cada opción con una frase corta y preguntar de qué trata un texto en lugar de qué hacer con él; se recomienda validar con ejemplos etiquetados antes de confiar en el modelo.
- Sin razonamiento numérico: compara significados, no cantidades; los estados descritos con distancias o velocidades requieren ajuste fino.
- Los resultados de verificador (DeepSWE) provienen de cabezas ajustadas finamente, no de este checkpoint en zero-shot.
- El resultado en el juego T-Rex es notablemente inferior al de CLM-8B (36,1 % frente a 66,9 %), lo que sugiere peor comportamiento en ese escenario concreto.
- Idiomas: solo inglés según la model card; no se declaran capacidades multilingües.
- Licencia apache-2.0, que permite uso comercial, aunque la model card remite a citar el trabajo original de CLM.
- Riesgo de alucinación no aplica en el sentido generativo, pero la asignación de probabilidades puede ser incorrecta si las opciones están mal descritas o el estado queda fuera de la distribución de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mkdyasserh/NovaCAPE-Qwen3-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- CLM-8B (modelo reproducido): https://huggingface.co/Contrastive-LM/CLM-v0.1-8B
- Blog de la serie Decision Models: https://khalafaoui.com/blog/series/decision-models/
- Repositorio de código (system-one-model): https://github.com/MKDYasserH/system-one-model
- Repositorio de CLM: https://github.com/Contrastive-LM/CLM
- Blog de Contrastive Language Models: https://contrastive-lm.notion.site
