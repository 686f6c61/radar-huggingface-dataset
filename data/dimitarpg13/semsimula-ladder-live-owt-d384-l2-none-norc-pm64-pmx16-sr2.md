# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2

## Resumen

semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2 es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro de la familia "semsimula", una línea de trabajo que explora modelos de lenguaje conservativos basados en mecánica lagrangiana y potenciales escalares en lugar de la arquitectura transformer. Esta variante concreta (Gen 3, PMX) introduce los llamados "registros de modo de Poisson": 64 modos compartidos que los tokens van poblando a su paso, cada uno modelado como un pozo gaussiano cuya profundidad crece con su ocupación, de forma que el contexto previo profundiza los pozos en los que caen los tokens posteriores.

El modelo tiene 384 dimensiones de representación, 2 capas y 76,6 millones de parámetros, y se entrenó sobre OpenWebText con un presupuesto de 532.480.000 tokens (32.500 pasos × 32 × 512), lo que equivale a unos 7 tokens por parámetro, aproximadamente un tercio de la ratio compute-optimal. Su resultado principal es una perplejidad de validación de 54,63 en bloques de 512 tokens, un 6,3 % mejor que su modelo base SR2 (58,32) sin los registros, y 1,097× la perplejidad de GPT-2 según la comparación del autor.

Es relevante ahora porque demuestra empíricamente que los registros de modo de Poisson aportan ganancia real sobre una base de flujo conservativo exacto, y porque integra los pozos de forma exacta (eigensolve de 32 anchos por token y capa) manteniendo cada fuerza como un gradiente exacto. Es un modelo de investigación pre-registrado, con ablaciones de mecanismo y gradientes vivos, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin atención (attention-free), modelo de lenguaje conservativo basado en potencial escalar y mecánica lagrangiana; integrador exacto BAOAB con modos rígidos amortiguados y registros de modo de Poisson (64 modos) |
| Parametros totales | 76,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado y evaluado en bloques de 512 tokens; longitud máxima de contexto no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (librería pytorch); tamaño del repo 0,6 GB; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es no transformer y sin atención: un modelo de lenguaje conservativo en el que cada fuerza es el gradiente de un potencial escalar. Sobre la base SR2 (flujo amortiguado exacto para los modos rígidos de Vθ), esta variante añade 64 registros de modo de Poisson. Cada modo tiene un centro μ, una anchura κ, una probabilidad de supervivencia λ por token y una profundidad por capa. Cada token crea partículas en un modo según su solapamiento exp(−κ²‖h − μ‖²), y esas partículas sobreviven de token a token con probabilidad λ, de modo que la ocupación φ que ve un token es un recuento decreciente sobre el pasado estricto. El token siente entonces una suma de pozos gaussianos con profundidades φ × depth, y su fuerza es el gradiente de esa suma en sus propias coordenadas. La ocupación equivale a la media de un proceso de inmigración-muerte de Poisson (estado coherente del formalismo bosónico de Doi-Peliti), aunque el acoplamiento es lineal en la ocupación, por lo que el modelo solo ve la media y no las fluctuaciones bosónicas.

El entrenamiento usa OpenWebText (split de validación para evaluación), con exactamente 532.480.000 tokens de entrenamiento (32.500 pasos × 32 × 512), el mismo presupuesto, corpus, tokenizador y lotes de validación que el resto de modelos de la tabla del autor. Con 76,6 M de parámetros, son unos 7 tokens por parámetro, un tercio de la ratio compute-optimal: el autor advierte explícitamente que todos los resultados son de un modelo subentrenado. La innovación clave es la integración exacta de los pozos: la cuadrática de cada pozo se congela al inicio de cada paso y se suma al flujo amortiguado exacto; la fuerza y curvatura isotrópica α de cada pozo, más la parte de rango de los 16 pozos más fuertes del token, forman un muelle en las 384 direcciones, que es indefinido (la pendiente exterior de un pozo atractivo es inestable radialmente), se diagonaliza en un eigensolve de 32 anchos que maneja curvatura negativa y cada modo se integra como oscilador amortiguado exacto o movimiento hiperbólico exacto con fricción. El coste es de 2,98 s por paso frente a 1,72 s de SR2 en una A100, por el eigensolve por token y capa. Salud del entrenamiento: 0 disparos de watchdog, 0 picos; la norma global de gradiente superó 1,0 en 15 de 490 pasos registrados tras la sonda (máximo 1,50).

## Capacidades

- Generación de texto en inglés (pipeline text-generation).
- Modelo de lenguaje autorregresivo con memoria constante en inferencia (sin atención, por lo que el coste de memoria no crece con la longitud de contexto).
- Razonamiento y código: no hay evidencia ni benchmarks publicados que respalden estas capacidades; el modelo está entrenado únicamente sobre OpenWebText.
- Tool calling / function calling: no disponible; no se menciona soporte.
- Agentes y razonamiento multi-paso: no disponible; no se menciona soporte.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales: registros de modo de Poisson con pozos gaussianos integrados exactamente, flujo conservativo con integrador exacto (BAOAB), geometría riemanniana con geodésicas y métrica de Jacobi, potencial gaussiano anisotrópico, espacio de Fock (PARFLM), gradientes vivos, estudio en escalera (ladder) con ablación de mecanismo y criterio pre-registrado. No hay modo de pensamiento (think), visión ni audio.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de referencia reproducible para estudiar si los registros de modo de Poisson mejoran una base conservativa exacta; la comparación directa con SR2 (58,32) y F3.1 (57,76) bajo el mismo presupuesto de tokens permite aislar el efecto del mecanismo.
- Ablaciones de mecanismo controladas: al compartir corpus, tokenizador, lotes de validación y presupuesto de 532,48 M de tokens con el resto de la escalera, se puede usar para validar hipótesis pre-registradas sobre integración exacta de pozos frente a pozos explícitos (PM1, 55,17).
- Estudio de modelos energy-based y físicamente informados: útil para investigadores que quieran comprobar que cada fuerza es un gradiente exacto en pesos entrenados y analizar la conservatividad del paso.
- Inferencia con memoria constante: al ser attention-free, es adecuado para experimentos de despliegue en entornos con memoria limitada donde el coste no debe crecer con el contexto, aunque la calidad del modelo es de investigación.
- Generación de texto en inglés para evaluación de perplejidad: puede usarse para reproducir la métrica de validación (54,63 en bloques de 512) y comparar integradores o variantes de registros.
- Docencia y divulgación de mecánica lagrangiana aplicada a modelos de lenguaje: el modelo ilustra de forma concreta cómo un potencial escalar con pozos gaussianos y un proceso de inmigración-muerte de Poisson puede generar texto, con un coste computacional medido (2,98 s/paso en A100).

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| Perplejidad de validación (OpenWebText, bloque 512, asentada) | 54,63 |
| Definición de "asentada" | Media de las tres últimas evaluaciones de 500 pasos en bloque 512 (56,07; 54,61; 53,21) |
| Mejor perplejidad | 53,15 en el paso 30.500 |

Comparativa del autor contra modelos de la misma escalera (mismo presupuesto de tokens, corpus, tokenizador y lotes de validación):

| Modelo | Perplejidad asentada | Este modelo frente a él | Frente a GPT-2 |
|---|---:|---:|---:|
| Este modelo (PMX) | 54,63 | — | 1,097× |
| SR2 (mismo modelo sin registros) | 58,32 | −6,3 % | 1,171× |
| F3.1 (solo conservativo, paso partido) | 57,76 | −5,4 % | 1,160× |
| PM1 (registros con pozos explícitos sobre F3.1, no publicado) | 55,17 | −1,0 % | 1,108× |
| Fock-PARFLM, L=2, gradientes vivos (no conservativo) | 53,12 | +2,8 % | 1,066× |
| Brazo gpt2-matched | 49,81 | +9,7 % | 1,000× |

El autor indica que el modelo fue el mejor conservativo de la escalera cuando se ejecutó, pero fue superado después por FO-b-PMX-K16-NP (53,39) y, a ocho capas, por SR2-NP-L8 (49,27) y L8-PMX-K16-NP (48,55). Bajo su criterio pre-registrado, este modelo no es apto para refinamiento; SR2 sí lo es. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 76,6 M de parámetros y pesos en precisión completa (4 bytes) serían unos 0,3 GB, más estados de inferencia; el repo ocupa 0,6 GB.
- GPU recomendadas: el autor reporta mediciones en A100 (2,98 s por paso de entrenamiento frente a 1,72 s de SR2). No se indican GPU de inferencia recomendadas.
- GPU de consumo: por tamaño (76,6 M de parámetros) cabe previsiblemente en cualquier GPU de consumo moderna, pero no hay datos publicados de VRAM ni latencia de inferencia que lo confirmen.
- Opciones de despliegue: pesos PyTorch (librería pytorch); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al ser una arquitectura no transformer y sin atención es improbable que funcionen sin adaptación específica.
- Latencia y throughput: no disponibles para inferencia; en entrenamiento, 2,98 s por paso en A100, con un eigensolve de 32 anchos por token y capa como principal coste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (OWT, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula PMX (este modelo) | 76,6 M | 512 (entrenamiento) | 54,63 | CC-BY-4.0 | Hugging Face (dimitarpg13) |
| semsimula SR2 | no disponible (misma escala) | 512 (entrenamiento) | 58,32 | no disponible en la información | Hugging Face (dimitarpg13) |
| semsimula F3.1 | no disponible (misma escala) | 512 (entrenamiento) | 57,76 | no disponible en la información | Hugging Face (dimitarpg13) |
| Fock-PARFLM L=2 (no conservativo) | no disponible (misma escala) | 512 (entrenamiento) | 53,12 | no disponible en la información | Hugging Face (dimitarpg13) |
| Brazo gpt2-matched | no disponible (misma escala) | 512 (entrenamiento) | 49,81 | no disponible en la información | Hugging Face (dimitarpg13) |

Todos los comparables pertenecen a la misma escalera del autor y comparten presupuesto de entrenamiento (532,48 M de tokens), corpus y tokenizador; la comparación con GPT-2 se hace mediante la ratio de perplejidad (1,097×) que reporta el autor, no con una tabla de parámetros de GPT-2 en la información disponible.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para producción; el propio autor lo describe como parte de un estudio en escalera con criterio pre-registrado, y bajo ese criterio no es apto para refinamiento.
- Subentrenado: 532,48 M de tokens para 76,6 M de parámetros son unos 7 tokens por parámetro, un tercio de la ratio compute-optimal; todos los resultados son de un modelo subentrenado.
- Solo inglés y solo OpenWebText: no hay datos de otros idiomas ni de dominios como código, matemáticas o diálogo estructurado.
- Riesgo de alucinación: no evaluado; no hay benchmarks de fidelidad ni de instrucciones.
- Sesgos: no se documentan análisis de sesgos; el corpus es OpenWebText, con los sesgos propios de texto web en inglés.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero al ser un artefacto de investigación sin garantías, el uso en producción requiere validación propia.
- Limitaciones técnicas: el acoplamiento de los registros es lineal en la ocupación, por lo que el modelo solo ve la media del proceso de Poisson y no las fluctuaciones bosónicas; el eigensolve por token y capa añade coste (2,98 s/paso frente a 1,72 s de SR2 en A100).
- Estabilidad numérica: la norma global de gradiente superó 1,0 en 15 de 490 pasos registrados tras la sonda (máximo 1,50), aunque sin picos ni disparos de watchdog.
- Longitud de contexto: entrenado y evaluado en bloques de 512; no se documenta comportamiento con contextos más largos.
- Formatos: solo pesos PyTorch; no hay GGUF, safetensors declarado ni cuantizaciones publicadas, lo que dificulta el despliegue en herramientas estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2
- Modelo base SR2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Modelo F3.1: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Fock-PARFLM L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Repositorio del paper (notas complementarias): https://github.com/dimitarpg13/semsimula-paper
- Nota sobre el test de flujo por capa: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/The_Per_Layer_Flow_Test.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
