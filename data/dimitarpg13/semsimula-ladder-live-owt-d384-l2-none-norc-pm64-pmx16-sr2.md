# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2` es un modelo de lenguaje de investigación de 76,6 millones de parámetros publicado por el usuario dimitarpg13 dentro de la familia SemSimula, un programa de estudio de mecanismos que explora arquitecturas no transformer basadas en mecánica lagrangiana, potenciales escalares y modelos energéticos. En concreto, es la tercera generación (Gen 3) de la escalera y el primer modelo publicado con "registros de modo Poisson" (Poisson-mode registers): 64 modos compartidos que los tokens van poblando a medida que pasan, donde cada modo es un pozo gaussiano cuya profundidad crece con su ocupación, de modo que el contexto anterior profundiza los pozos en los que caen los tokens posteriores.

El modelo se entrena sobre OpenWebText con 532.480.000 tokens (32.500 pasos × 32 × 512) y una ventana de bloque de 512 tokens, y se compara dentro de un estudio pre-registrado con presupuesto de tokens idéntico frente a variantes como SR2 (sin registros), F3.1 o GPT-2 con parámetros igualados. Su interés radica en la ablación: los registros aportan una mejora del 6,3 % de perplejidad sobre la base de flujo exacto SR2 (54,63 frente a 58,32), con la integración exacta de los pozos dentro del mismo flujo amortiguado, manteniendo que toda fuerza sea un gradiente. El modelo está etiquetado como "fully-conservative", sin bloque de atención (non-transformer, no-attention-block) y con licencia CC-BY-4.0.

Tamaño del repositorio: 0,6 GB. Idiomas: inglés. Descargas: 966. Likes: 0. Creado el 2026-10-12 y actualizado el 2026-12-28.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo (fully-conservative) basado en mecánica lagrangiana y potencial escalar, sin bloque de atención (non-transformer); 2 capas (l2), sin conexión residual ("norc"), con registros de modo Poisson (pm64, 64 modos) e integración exacta de pozos (pmx16, rank 16 de pozos más fuertes por token) |
| Parámetros totales | 76,6 M (aprox. 76,6 millones, según la model card) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (tamaño de bloque usado en el entrenamiento y evaluación) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (librería: pytorch); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura se aparta por completo del transformer: no hay bloque de atención y las fuerzas se derivan de un potencial escalar, de modo que cada fuerza es un gradiente exacto. El modelo combina el flujo amortiguado exacto de SR2 (con modos rígidos amortiguados integrados de forma exacta) con las contribuciones de 64 registros de modo Poisson. Cada modo tiene un centro μ, una anchura κ, una probabilidad de supervivencia λ por token y una profundidad por capa; un token s crea partículas en el modo v según su solapamiento `exp(−κ²‖h − μ‖²)`, las partículas sobreviven de token a token con probabilidad λ, y la ocupación φ que ve un token t es una cuenta decreciente sobre los tokens anteriores (solo pasado estricto). El token t siente una suma de pozos gaussianos con profundidades `φ × depth` y su fuerza es el gradiente de esa suma en sus propias coordenadas. La ocupación es exactamente la media de un proceso de inmigración-muerte de Poisson (estado coherente del formalismo bosónico de Doi–Peliti), aunque el acoplamiento es lineal en la ocupación, por lo que ninguna medida del modelo puede observar fluctuaciones bosónicas, solo su media. Como la ocupación depende solo de tokens anteriores, a contexto fijo la fuerza de cada token es un gradiente exacto (verificado sobre los pesos entrenados). La integración exacta de los pozos (PMX) congela la parte cuadrática de cada pozo al inicio de cada paso y la añade al flujo amortiguado exacto: la fuerza y curvatura isotrópica α de cada pozo, más la parte de rango de los 16 pozos más fuertes del token, forman un muelle en las 384 direcciones. En cuanto a entrenamiento, el cómputo total es de 532.480.000 tokens —32.500 pasos × 32 × 512— sobre OpenWebText con el mismo corpus, tokenizador y lotes de validación que el resto de modelos de la tabla; no se menciona RLHF ni DPO. A 76,6 M de parámetros, la relación es de unos 7 tokens por parámetro, un tercio de la ratio compute-optimal, por lo que todos los resultados corresponden a un modelo subentrenado. La model card menciona también un estudio de escalera con criterio pre-registrado, modo de gradientes "live-gradients", integrador exacto, espacio de Fock (Fock-space), PARFLM, potencial gaussiano anisotrópico, cfc y baoab; el coste computacional del paso es de 2,98 s frente a 1,72 s de SR2 en una A100, debido a una resolución de autovalores vectorizada de 32 de ancho por token y capa. Régimen de ejecución: 0 disparos de watchdog, 0 picos; la norma de gradiente global superó 1,0 en 15 de los 490 pasos registrados tras el probe (máximo 1,50).

## Capacidades

- Generación de texto en inglés mediante pipeline `text-generation`, con ventana de bloque de 512 tokens.
- Modelo de investigación: su propósito principal es la ablación de mecanismos (comparación pre-registrada de variantes) más que la aplicación directa.
- No implementa tool calling, function calling ni capacidades de agente; no hay evidencia de soporte de razonamiento multi-paso ni de modo de pensamiento.
- No soporta visión ni audio: la model card solo describe texto.
- Modelo monolingüe (inglés).
- Las fuerzas son gradientes exactos (modelo "fully-conservative"), propiedad verificada sobre los pesos entrenados; la interpretación física de los registros es de partículas bosónicas medias sin fluctuaciones observables.
- No se describen capacidades específicas de código o matemáticas más allá de las plausibles por entrenamiento sobre OpenWebText; no hay benchmarks que las acrediten.

## Casos de uso

- Reproducción de la escalera de ablaciones: el modelo se usa como punto de comparación en estudios controlados de mecanismos (registros Poisson frente a SR2 sin registros o F3.1) con presupuesto de tokens y corpus idénticos, lo que permite aislar el efecto de los registros con una mejora medida del 6,3 % de perplejidad.
- Investigación en modelos energéticos y físicos: sirve de banco de pruebas para validar formalismos lagrangianos, integradores exactos y potenciales escalares en modelos de lenguaje, y para estudiar si las fuerzas conservativas son una alternativa viable a la atención.
- Experimentación en geometría riemanniana aplicada al aprendizaje profundo: los tags y notas (geodésicas riemannianas, métrica de Jacobi) indican que el modelo se emplea para probar ideas de transporte de tokens sobre variedades, no para despliegue productivo.
- Docencia y divulgación sobre arquitecturas no transformer: con 76,6 M de parámetros y 0,6 GB de repositorio, puede cargarse en una GPU de consumo para demostraciones de dinámica hamiltoniana y de integración exacta de pozos.
- Estudio de efectos de contexto largo a 512 tokens: la ocupación φ depende del pasado estricto, por lo que el modelo permite analizar cómo el contexto previo modifica la dinámica de los tokens posteriores (pozos más profundos) en tareas de continuidad textual.
- Evaluación de perplejidad comparada: como referencia de perplejidad 54,63 en validación de OpenWebText (bloque 512) para establecimiento de líneas base de investigación.
- No se recomienda para despliegue en producción, dado que es un modelo de investigación subentrenado (7 tokens/parámetro frente a la ratio óptima) y sin datos de robustez fuera de su corpus de evaluación.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en OpenWebText, split de validación, perplejidad a bloque 512.

| Modelo | Perplejidad (settled) | Respecto a este modelo | Vs GPT-2 |
|---|---:|---:|---:|
| **semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2 (PMX)** | **54,63** | — | 1,097× |
| SR2 (mismo modelo sin registros) | 58,32 | −6,3 % | 1,171× |
| F3.1 (conservativo solo con paso dividido) | 57,76 | −5,4 % | 1,160× |
| PM1 (registros con pozos explícitos sobre F3.1, no publicado) | 55,17 | −1,0 % | 1,108× |
| Fock-PARFLM, L=2, live gradients (no conservativo) | 53,12 | +2,8 % | 1,066× |
| brazo gpt2-matched | 49,81 | +9,7 % | 1,000× |

Notas de la model card:
- "Settled" es la media de las tres últimas evaluaciones (56,07, 54,61 y 53,21); mejor valor 53,15 en el paso 30.500.
- Los registros aportan 6,3 % sobre la base de flujo exacto; la integración exacta de los pozos mantiene la ganancia que PM1 encontró con pozos explícitos (PM1: 55,17).
- El coste: 2,98 s por paso frente a 1,72 s de SR2 en A100.
- Con su criterio pre-registrado, este modelo no está listo para refinamiento dentro de cada capa (per-layer flow); SR2 sí.
- El presupuesto de tokens de entrenamiento es de 532.480.000 tokens, idéntico al resto de la tabla.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 0,6 GB y el modelo tiene 76,6 M de parámetros, por lo que en precisión nativa ocupa del orden de 0,3 GB en pesos (más estados de optimización solo si se reentrena); no se indican cuantizaciones soportadas ("no disponible").
- GPU recomendadas: no hay recomendaciones oficiales para inferencia; la model card informa de tiempos de entrenamiento de 2,98 s por paso en una A100.
- Cabe con holgura en cualquier GPU de consumo (por ejemplo, RTX 4090/3090/4090 y, previsiblemente, tarjetas con 8 GB o menos), aunque no se dan medidas específicas.
- Opciones de despliegue: la librería indicada es PyTorch; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. Dado el tag "no-attention-block" y la naturaleza de investigación, es probable que requiera el código de referencia de SemSimula más que un servidor estándar, pero no está confirmado.
- Latencia y throughput: no disponibles; solo el coste de paso en A100 en entrenamiento (2,98 s) y el de SR2 (1,72 s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad OWT val. | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| **semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2** | 76,6 M | 512 | 54,63 | CC-BY-4.0 | Hugging Face (dimitarpg13) |
| SR2 (dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2) | 76,6 M (presumiblemente el mismo presupuesto) | 512 | 58,32 | no disponible en esta ficha (misma familia) | Hugging Face (dimitarpg13) |
| F3.1 (dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc) | no disponible | 512 | 57,76 | no disponible en esta ficha | Hugging Face (dimitarpg13) |
| Fock-PARFLM L=2, live gradients (dimitarpg13/semsimula-ladder-live-owt-d384-l2-none) | no disponible | 512 | 53,12 | no disponible en esta ficha | Hugging Face (dimitarpg13) |
| gpt2-matched (dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched) | no disponible (brazo "gpt2-matched") | 512 | 49,81 | no disponible en esta ficha | Hugging Face (dimitarpg13) |

No se han identificado en la información proporcionada modelos comparables fuera de la propia familia SemSimula; GPT-2 se menciona solo como referencia relativa (rating 1,097×) sin datos propios en la ficha.

## Limitaciones y advertencias

- Modelo subentrenado: unos 7 tokens por parámetro, un tercio de la ratio compute-optimal; los resultados son propios de un estudio de mecanismos, no de un modelo de uso general.
- Ventana de contexto corta: 512 tokens, fijada por el tamaño de bloque del entrenamiento; no apto para tareas que requieran más contexto.
- Monolingüe (inglés): el soporte multilingüe no está documentado.
- Investigación pre-registrada: la model card indica explícitamente que, bajo el criterio pre-registrado, el modelo no está listo para refinamiento dentro de cada capa (per-layer flow), a diferencia de SR2.
- Interpretación bosónica limitada: el acoplamiento es lineal en la ocupación, por lo que ninguna medida del modelo puede ver fluctuaciones bosónicas, solo la media.
- Sin datos publicados de robustez, sesgos ni alucinación más allá de la perplejidad en OpenWebText; al ser un modelo de investigación sin alineación documentada, no se recomienda su uso en producción ni en aplicaciones sensibles.
- Licencia CC-BY-4.0: permite uso comercial con atribución y cumplimiento de las condiciones de la licencia; no se indican restricciones adicionales.
- No hay datos de cuantización ni de compatibilidad con frameworks de despliegue estándar, lo que limita la portabilidad.
- Rendimiento no verificado: el resultado del model-index está marcado como `verified: false`; todas las cifras son declaraciones del autor.
- Coste computacional del paso superior al de la variante sin registros (2,98 s frente a 1,72 s en A100).
- Riesgo de alucinación no cuantificado; no hay evaluación de generación cualitativa en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2
- SR2 (mismo modelo sin registros): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- F3.1 (conservativo solo con paso dividido): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Fock-PARFLM, L=2, live gradients: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3 (ladder live gradients): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota de investigación "The Per-Layer Flow Test": https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/The_Per_Layer_Flow_Test.md#n-per-layer-flow
- Nota de investigación "Refinement Experiments and Variable Step Training": https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md#n-gates
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
