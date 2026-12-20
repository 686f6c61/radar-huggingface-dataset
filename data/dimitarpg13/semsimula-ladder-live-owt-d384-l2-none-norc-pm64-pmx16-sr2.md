# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2` es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face `dimitarpg13` dentro de la familia Semsimula. No es un transformer: se trata de un modelo de lenguaje conservativo basado en mecánica lagrangiana con potencial escalar, sin atención y con memoria constante en inferencia. Concretamente, esta variante (PMX, generación 3) añade 64 registros de modo Poisson: pozos gaussianos compartidos cuya profundidad crece con la ocupación acumulada de tokens anteriores, integrados de forma exacta dentro del flujo amortiguado.

El modelo tiene 76,6 millones de parámetros, una dimensión oculta de 384 y 2 capas, y se entrenó sobre OpenWebText con un presupuesto de 532.480.000 tokens (32.500 pasos × 32 × 512). Su resultado principal es una perplejidad de validación de 54,63 en bloques de 512 tokens, un 6,3 % mejor que el modelo base SR2 sin registros (58,32) y 1,097× la de GPT-2.

Es relevante ahora porque forma parte de un estudio pre-registrado de ablación mecánica (ladder study) que compara arquitecturas no-transformer con presupuesto de tokens idéntico, y porque demuestra que los registros de modo Poisson mejoran de forma medible el flujo conservativo exacto. No obstante, el propio autor indica que el modelo no está listo para refinamiento por capas según su criterio pre-registrado y que está infraentrenado (unos 7 tokens por parámetro).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin atención; modelo de lenguaje conservativo con potencial escalar, mecánica lagrangiana, flujo amortiguado tipo BAOAB y registros de modo Poisson (64 modos) |
| Parametros totales | 76,6 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado en bloques de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo sustituye la atención por un sistema dinámico conservativo: cada token evoluciona bajo fuerzas que son gradientes exactos de un potencial escalar, integradas con un esquema amortiguado y estable (BAOAB, con modos rígidos tratados de forma exacta). La dimensión oculta es 384 con 2 capas. La innovación de esta variante PMX son los registros de modo Poisson: 64 modos compartidos, cada uno con centro μ, anchura κ, probabilidad de supervivencia λ por token y profundidad por capa. Un token crea partículas en un modo según su solapamiento gaussiano `exp(−κ²‖h − μ‖²)`; las partículas sobreviven con probabilidad λ, de modo que la ocupación que ve un token es un recuento decayente sobre el pasado estricto. El token siente entonces una suma de pozos gaussianos cuyas profundidades son ocupación × profundidad, y su fuerza es el gradiente de esa suma. La ocupación es exactamente la media de un proceso de inmigración-muerte de Poisson (estado coherente del formalismo bosónico de Doi-Peliti); el acoplamiento es lineal en la ocupación, por lo que no se observan fluctuaciones bosónicas, solo su media.

En PMX los pozos se integran de forma exacta: al inicio de cada paso se congela la parte cuadrática de cada pozo y se añade al flujo amortiguado exacto de SR2, incluyendo la curvatura isotrópica α y la parte de rango de los 16 pozos más fuertes de cada token. El entrenamiento usa OpenWebText con tokenizador y lotes de validación compartidos con el resto de la escalera de modelos, 32.500 pasos de 32 secuencias × 512 tokens. El autor declara 0 disparos de watchdog y 0 picos; la norma global del gradiente superó 1,0 en 15 de 490 pasos registrados (máximo 1,50). No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto en inglés mediante modelado autorregresivo de tokens.
- Modelado de lenguaje con memoria constante en inferencia (sin coste de atención creciente con la longitud).
- Integración conservativa verificada sobre los pesos entrenados: a contexto fijo, la fuerza de cada token es un gradiente exacto.
- Registros de modo Poisson que permiten que el contexto anterior module la dinámica de tokens posteriores (efecto de memoria a través de la ocupación de los 64 modos).
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de comparación reproducible (mismo corpus, tokenizador y presupuesto de tokens) para estudiar modelos conservativos y sin atención.
- Ablación de mecanismos: permite aislar el efecto de los registros de modo Poisson comparando directamente con SR2 (58,32 frente a 54,63 de perplejidad) en condiciones idénticas.
- Experimentos de física informada en aprendizaje automático: útil para validar integradores exactos (BAOAB, modos rígidos) y formulaciones lagrangianas en modelos de lenguaje.
- Inferencia con memoria constante: escenarios de investigación donde el coste de memoria no debe crecer con la longitud de la secuencia, aunque el contexto evaluado es de 512 tokens.
- Estudio de dinámicas de ocupación y memoria de largo alcance: los 64 modos con supervivencia λ permiten analizar cómo el contexto previo modifica la trayectoria de tokens futuros.
- Docencia y reproducción de papers: el repositorio de 0,6 GB y la licencia CC-BY-4.0 facilitan reproducir los resultados del estudio pre-registrado en entornos académicos.
- No es adecuado para despliegues de producción en atención al cliente, generación de código o agentes: no hay soporte declarado de tool calling, el modelo está infraentrenado y solo cubre inglés.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre OpenWebText, split de validación, perplejidad en bloque 512 (media de las tres últimas evaluaciones de 500 pasos):

| Modelo | Perplejidad (bloque 512) | Diferencia frente a este modelo | Ratio frente a GPT-2 |
|---|---:|---:|---:|
| Este modelo (PMX) | 54,63 | — | 1,097× |
| SR2 (sin registros) | 58,32 | −6,3 % | 1,171× |
| F3.1 (solo conservativo, paso dividido) | 57,76 | −5,4 % | 1,160× |
| PM1 (registros con pozos explícitos, no publicado) | 55,17 | −1,0 % | 1,108× |
| Fock-PARFLM, L=2, gradientes vivos (no conservativo) | 53,12 | +2,8 % | 1,066× |
| Brazo gpt2-matched | 49,81 | +9,7 % | 1,000× |

Detalles adicionales declarados: la perplejidad "settled" es la media de las tres últimas evaluaciones (56,07; 54,61; 53,21); el mejor valor fue 53,15 en el paso 30.500. El coste de los registros es de 2,98 s por paso frente a 1,72 s de SR2 en una A100, debido a una resolución de autovalores por lotes de anchura 32 por token y capa. El autor señala que el modelo ha sido superado por FO-b-PMX-K16-NP (53,39) y, con ocho capas, por SR2-NP-L8 (49,27) y L8-PMX-K16-NP (48,55).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 76,6 M de parámetros en precisión completa (fp32) serían aproximadamente 0,3 GB de pesos, más estados de inferencia no cuantificados.
- GPU recomendadas: el autor reporta tiempos de entrenamiento en A100 (2,98 s por paso); no se especifican GPU de inferencia.
- GPU de consumo: por tamaño (76,6 M de parámetros) cabría en cualquier GPU de consumo moderna, aunque no hay datos de latencia ni de compatibilidad de kernels.
- Opciones de despliegue: el modelo es PyTorch puro (`library_name: pytorch`); no se declara soporte de vLLM, llama.cpp, Ollama ni TGI. El pipeline declarado es `text-generation`.
- Latencia y throughput: no disponibles para inferencia; solo se conoce el coste de entrenamiento por paso en A100.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (PMX) | 76,6 M | No disponible | 54,63 | CC-BY-4.0 | Hugging Face, pytorch |
| SR2 | No disponible | No disponible | 58,32 | No disponible | Hugging Face |
| F3.1 | No disponible | No disponible | 57,76 | No disponible | Hugging Face |
| Fock-PARFLM L=2 (no conservativo) | No disponible | No disponible | 53,12 | No disponible | Hugging Face |
| gpt2-matched | No disponible | No disponible | 49,81 | No disponible | Hugging Face |

Todos los modelos comparables pertenecen a la misma escalera de ablación del autor, con corpus, tokenizador y presupuesto de tokens idénticos. No se dispone de comparativas con modelos externos de la misma categoría (no-transformer, sin atención) en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: el autor lo describe como infraentrenado (unos 7 tokens por parámetro, un tercio de la ratio óptima de cómputo).
- Según el criterio pre-registrado del autor, el modelo no está listo para refinamiento por capas (el flujo por capa falla el test); SR2 sí lo está.
- Solo inglés; no se declara soporte multilingüe.
- Longitud de contexto no especificada; las evaluaciones se realizan en bloques de 512 tokens.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no está pensado ni validado para producción.
- Riesgo de alucinación: no evaluado; con una perplejidad de 54,63 y un entrenamiento limitado, la calidad de generación es propia de un modelo pequeño de investigación.
- Sin soporte declarado de tool calling, agentes, visión ni modo de razonamiento.
- El coste computacional de los registros (resolución de autovalores por token y capa) incrementa el tiempo por paso un 73 % frente a SR2 en A100.
- Los resultados de benchmarks son declarados por el autor y están marcados como no verificados.
- Sesgos conocidos: no disponibles; el corpus es OpenWebText, con los sesgos habituales de texto web en inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2
- SR2 (modelo base sin registros): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- F3.1 (solo conservativo): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Fock-PARFLM L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Notas del paper (test de flujo por capa): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/The_Per_Layer_Flow_Test.md
- Notas del paper (experimentos de refinamiento): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
