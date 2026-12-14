# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2

## Resumen

semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2 es un modelo de lenguaje de investigación desarrollado por el autor independiente dimitarpg13 dentro de la familia "semsimula". Se trata de un modelo de lenguaje no-transformer y sin atención, construido sobre un formalismo de mecánica lagrangiana conservativa con un potencial escalar, en el que cada fuerza aplicada a las representaciones es el gradiente exacto de una energía. Esta variante concreta, etiquetada como Generación 3 y PMX, introduce los llamados "registros de modo de Poisson": 64 modos compartidos que los tokens van poblando a su paso, cada uno modelado como un pozo gaussiano cuya profundidad crece con su ocupación.

El modelo resuelve un problema de investigación muy específico: comprobar si un mecanismo de memoria por ocupación (estilo bosónico, formalismo de Doi-Peliti) aporta ganancia medible sobre una base conservativa pura. Según la model card, los registros aportan una mejora del 6,3 % en perplejidad frente al modelo idéntico sin ellos (SR2), manteniendo la integración exacta de los pozos dentro del mismo flujo amortiguado. Tiene 76,6 millones de parámetros, 2 capas, dimensión 384 y una ventana de contexto de 512 tokens, y se entrenó sobre OpenWebText con un presupuesto de 532,48 millones de tokens.

Es relevante ahora como pieza de un estudio de ablación de mecanismos ("ladder study") preregistrado, no como modelo de producción: el propio autor indica que, bajo su criterio preregistrado, este modelo no está listo para refinamiento, y que el mejor modelo conservativo de la escalera ha sido superado después por otras variantes. Su interés es metodológico: demuestra que un integrador exacto permite incorporar pozos explícitos sin la penalización de estabilidad que sufría la variante anterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No-transformer, sin atención; modelo de lenguaje conservativo basado en mecánica lagrangiana con potencial escalar, integrador amortiguado exacto (BAOAB/CFC) y registros de modo de Poisson |
| Parametros totales | 76,6 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de entrenamiento y evaluación) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (librería pytorch); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura abandona el transformer y la atención. Cada token se mueve en un espacio de 384 dimensiones bajo un flujo dinámico conservativo: el potencial escalar Vθ define un campo de fuerzas que es siempre un gradiente, y la integración temporal se realiza con un esquema amortiguado exacto para los modos rígidos del potencial, complementado por un "kick" explícito para el resto. La innovación PMX consiste en congelar la parte cuadrática de los pozos al inicio de cada paso e incorporarla al flujo exacto: la fuerza y curvatura isotrópica de cada pozo, más la parte de rango de los 16 pozos más fuertes del token, forman un resorte en las 384 direcciones. Como ese resorte es indefinido, se diagonaliza mediante una resolución de autovalores de ancho 32 por token y capa, y cada modo se integra como oscilador amortiguado exacto o movimiento hiperbólico exacto, con fricción incluida.

Los registros de modo de Poisson constan de 64 modos, cada uno con centro μ, anchura κ, probabilidad de supervivencia λ por token y profundidad por capa. Un token genera partículas en un modo según su solapamiento exp(−κ²‖h − μ‖²); las partículas sobreviven con probabilidad λ, de modo que la ocupación que ve un token es un recuento decreciente sobre los tokens estrictamente anteriores. El entrenamiento usó OpenWebText con exactamente 532.480.000 tokens (32.500 pasos × 32 × 512), el mismo presupuesto, corpus, tokenizador y lotes de validación que el resto de la escalera. Con 76,6 M de parámetros, la ratio es de unos 7 tokens por parámetro, un tercio de la ratio compute-optimal, por lo que todos los resultados corresponden a un modelo infraentrenado. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto autorregresiva en inglés sobre el corpus OpenWebText.
- Modelado de lenguaje a nivel de token con evaluación por perplejidad.
- Memoria de contexto mediante ocupación de modos: el contexto previo profundiza los pozos en los que caen los tokens posteriores.
- Inferencia con memoria constante respecto a la longitud de contexto (constant-memory-inference), al no usar atención.
- Integración conservativa verificada sobre los pesos entrenados: a contexto fijo, la fuerza de cada token es un gradiente exacto.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Estudio de ablación de mecanismos en investigación: sirve para medir el efecto aislado de los registros de modo de Poisson comparando su perplejidad (54,63) con la del modelo idéntico sin registros, SR2 (58,32), bajo el mismo presupuesto de tokens y corpus.
- Reproducción de experimentos preregistrados: el modelo forma parte de una escalera con criterios fijados de antemano, por lo que es adecuado para replicar resultados y verificar la salud del entrenamiento (cero activaciones del watchdog, cero picos, norma de gradiente global superior a 1,0 en 15 de 490 pasos registrados).
- Validación de integradores numéricos: permite comprobar empíricamente que un esquema exacto para pozos indefinidos mantiene la conservatividad y evita la pared de estabilidad que sufría la variante explícita PM1.
- Investigación sobre modelos sin atención: útil para estudiar alternativas al mecanismo de atención con memoria de inferencia constante en lugar de cuadrática.
- Docencia y divulgación de física aplicada al aprendizaje automático: ilustra cómo un potencial escalar, un proceso de inmigración-muerte de Poisson y la geometría riemanniana pueden integrarse en un modelo de lenguaje entrenable.
- Línea base para experimentos de escalado: al ser un modelo pequeño (76,6 M) y de coste de entrenamiento bajo, sirve como referencia para comparar variantes con más capas o presupuestos mayores, como las citadas SR2-NP-L8 (49,27) y L8-PMX-K16-NP (48,55).
- No se recomienda su uso en aplicaciones de producción, atención al cliente ni generación de código, dado que la model card no documenta capacidades de instrucción ni evaluación en esas tareas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Modelo | Perplejidad de validación (OpenWebText, bloque 512) | Diferencia frente a este modelo | Ratio frente a GPT-2 |
|---|---:|---:|---:|
| Este modelo (PMX) | 54,63 | — | 1,097× |
| SR2 (mismo modelo sin registros) | 58,32 | −6,3 % | 1,171× |
| F3.1 (conservativo con paso dividido) | 57,76 | −5,4 % | 1,160× |
| PM1 (registros con pozos explícitos, no publicado) | 55,17 | −1,0 % | 1,108× |
| Fock-PARFLM, L=2, gradientes vivos (no conservativo) | 53,12 | +2,8 % | 1,066× |
| Brazo gpt2-matched | 49,81 | +9,7 % | 1,000× |

La perplejidad "settled" es la media de las tres últimas evaluaciones (56,07, 54,61 y 53,21); el mejor valor fue 53,15 en el paso 30.500. El coste medido es de 2,98 s por paso frente a 1,72 s de SR2 en una A100, atribuible a la resolución de autovalores de ancho 32 por token y capa. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,6 GB, por lo que en precisión completa cabría holgadamente en cualquier GPU consumer con 4 GB o más; no se dispone de cifras oficiales de VRAM ni de cuantizaciones publicadas.
- GPU recomendadas: el autor reporta tiempos de entrenamiento en A100 (2,98 s por paso); para inferencia, una RTX 4090 o incluso GPUs de gama media serían suficientes por el tamaño del modelo.
- Cabe en GPU consumer: sí, con 76,6 M de parámetros y pesos de 0,6 GB.
- Opciones de despliegue: al ser un modelo PyTorch con arquitectura no estándar, no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el despliegue requeriría el código propio del autor.
- Latencia y throughput: no disponibles; solo se conoce el coste de entrenamiento por paso en A100.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (OWT, bloque 512) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Este modelo (PMX) | 76,6 M | 512 | 54,63 | CC-BY-4.0 | Hugging Face |
| SR2 (sin registros) | 76,6 M | 512 | 58,32 | CC-BY-4.0 (según repositorio) | Hugging Face |
| F3.1 (conservativo, paso dividido) | 76,6 M | 512 | 57,76 | CC-BY-4.0 (según repositorio) | Hugging Face |
| Fock-PARFLM L=2 (no conservativo) | No disponible | 512 | 53,12 | No disponible | Hugging Face |
| gpt2-matched | No disponible | 512 | 49,81 | No disponible | Hugging Face |

La comparación se limita a la propia escalera del autor, ya que no se han identificado modelos externos equivalentes en arquitectura conservativa sin atención. Frente a GPT-2 de referencia, este modelo es 1,097× peor en perplejidad según la tabla de la model card.

## Limitaciones y advertencias

- Modelo de investigación: el propio autor declara que, bajo su criterio preregistrado, no está listo para refinamiento, a diferencia de SR2.
- Infraentrenado: 7 tokens por parámetro, un tercio de la ratio compute-optimal, por lo que el rendimiento absoluto es limitado.
- Solo inglés y contexto de 512 tokens, insuficiente para la mayoría de aplicaciones conversacionales o de documentos largos.
- Sin evaluación en tareas downstream (razonamiento, código, matemáticas, instrucciones); no hay evidencia de que pueda seguirlas.
- Riesgo de alucinación no medido y esperable en un modelo de lenguaje entrenado solo con modelado de next-token sobre OpenWebText.
- Sesgos no documentados; OpenWebText es un corpus web con los sesgos habituales de ese tipo de datos.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero al ser un artefacto de investigación no se recomienda su uso en producción.
- Arquitectura no estándar: no es compatible con las herramientas habituales de inferencia (vLLM, llama.cpp, Ollama, TGI), lo que dificulta su despliegue.
- La ganancia de los registros es pequeña en términos absolutos (3,69 puntos de perplejidad) y el coste computacional por paso aumenta un 73 % (2,98 s frente a 1,72 s).
- Los resultados de benchmarks son declarados por el autor y no están verificados (verified: false).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2
- Modelo SR2 (sin registros): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Modelo F3.1: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Modelo Fock-PARFLM L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Notas del paper (test de flujo por capa): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/The_Per_Layer_Flow_Test.md#n-kick-share
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
