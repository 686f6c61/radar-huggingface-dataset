# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2

## Resumen

semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2 es un modelo de lenguaje de investigación desarrollado por el autor independiente dimitarpg13 dentro de su familia "semsimula". No es un transformer: se trata de un modelo de lenguaje conservativo, sin atención, basado en mecánica lagrangiana y en un potencial escalar, donde cada fuerza aplicada sobre el estado es el gradiente exacto de una energía. Esta variante concreta (generación 3, "PMX") añade 64 registros de modo Poisson compartidos: pozos gaussianos cuya profundidad crece con su ocupación, de forma que el contexto anterior profundiza los pozos en los que caen los tokens posteriores.

El modelo tiene 384 dimensiones de estado (d384), 2 capas (L2), 76,6 millones de parámetros y se entrenó sobre OpenWebText con un presupuesto de 532,48 millones de tokens, es decir, unos 7 tokens por parámetro, aproximadamente un tercio de la ratio compute-optimal. Su relevancia es fundamentalmente científica: forma parte de un estudio de ablación de mecanismos ("ladder study") pre-registrado que compara variantes conservativas y no conservativas bajo presupuesto de tokens idéntico, y sirve para medir si los registros de modo Poisson aportan ganancia real sobre su modelo base SR2.

El resultado declarado es una perplejidad de validación de 54,63 en OpenWebText (bloque 512), un 6,3 % mejor que SR2 (58,32) y 1,097 veces la perplejidad de GPT-2 en la misma configuración. No es un modelo para producción: es un artefacto de investigación sobre arquitecturas alternativas al transformer con inferencia de memoria constante.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No transformer, sin atención; modelo de lenguaje conservativo (potencial escalar, flujo lagrangiano con integrador exacto BAOAB/CfC) con registros de modo Poisson |
| Parámetros totales | 76,6 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenado y evaluado con bloques de 512 tokens) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (librería pytorch); repo de 0,6 GB; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura sustituye la atención por dinámica física. Cada token ocupa un estado de 384 dimensiones que evoluciona bajo un flujo conservativo: todas las fuerzas son gradientes de un potencial escalar Vθ, y el paso temporal se integra con un esquema BAOAB (damped flow) que trata exactamente los modos rígidos del potencial y las partes de curvatura indefinida. La innovación de esta variante PMX es la integración exacta de los pozos de los registros: al inicio de cada paso se congela la cuadrática de cada pozo y se suma al flujo amortiguado exacto, de modo que la fuerza y la curvatura isotrópica α de cada pozo, más la parte de rango de los 16 pozos más fuertes del token, forman un resorte en las 384 direcciones. Ese resorte es indefinido (la pendiente exterior de un pozo atractivo es inestable radialmente), por lo que se diagonaliza con una resolución de autovalores de ancho 32 que maneja curvatura negativa, y cada modo se integra como oscilador amortiguado exacto o movimiento hiperbólico exacto. El "kick" explícito solo transporta el resto.

Los registros de modo Poisson son 64 modos compartidos, cada uno con centro μ, anchura κ, probabilidad de supervivencia λ por token y una profundidad por capa. El token s crea partículas en el modo v según su solapamiento exp(−κ²‖h − μ‖²); las partículas sobreviven de token a token con probabilidad λ, de modo que la ocupación φ que ve el token t es un recuento con decaimiento sobre los tokens estrictamente anteriores. El token t siente una suma de pozos gaussianos con profundidad φ × depth y su fuerza es el gradiente de esa suma. La ocupación es exactamente la media de un proceso de inmigración-muerte de Poisson (estado coherente del formalismo bosónico de Doi–Peliti), pero el acoplamiento es lineal en la ocupación, así que el modelo no puede ver fluctuaciones bosónicas, solo su media. El entrenamiento usó OpenWebText con 32.500 pasos × 32 × 512 = 532.480.000 tokens, el mismo corpus, tokenizer y lotes de validación que el resto de la escalera. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto autoregresiva en inglés, con decodificación bajo el flujo conservativo descrito.
- Modelado de lenguaje a nivel de token con perplejidad medible en OpenWebText (bloque 512).
- Memoria de inferencia constante: al ser sin atención, el coste de memoria no crece con la longitud de contexto de la forma habitual en transformers.
- Contexto modelado mediante ocupación de registros (pozos que se profundizan con el historial), no mediante atención.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del inglés.
- No se documentan modos especiales (thinking, visión, audio).
- Capacidad de investigación: ablación de mecanismos con criterio pre-registrado y verificación de que cada fuerza es un gradiente exacto sobre los pesos entrenados.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: sirve como punto de comparación controlado (mismo corpus, tokenizer y presupuesto de tokens) frente a SR2, F3.1, Fock-PARFLM y el brazo gpt2-matched para aislar el efecto de los registros de modo Poisson.
- Estudio de modelos conservativos y energy-based: al ser todas las fuerzas gradientes exactos de un potencial, permite analizar estabilidad, rigidez y comportamiento del integrador sin la ambigüedad de arquitecturas no conservativas.
- Experimentos de memoria constante en inferencia: útil para prototipar escenarios de secuencias largas donde el coste de memoria de la atención es el cuello de botella, aunque el modelo solo se haya validado a bloques de 512.
- Reproducción de estudios pre-registrados: el modelo forma parte de una escalera con criterios fijados de antemano, por lo que sirve para replicar el protocolo de evaluación y la comparación de perplejidad.
- Docencia e investigación sobre mecánica lagrangiana aplicada a aprendizaje automático: los registros Poisson, el integrador BAOAB y la geometría riemanniana (métrica de Jacobi) son material concreto para cursos avanzados.
- Análisis de ablación de mecanismos: comparar PMX con PM1 (pozos explícitos sobre F3.1, PPL 55,17) cuantifica cuánto aporta la integración exacta de los pozos frente a la explícita.
- Evaluación de coste computacional de alternativas: medir el sobrecoste de 2,98 s por paso frente a 1,72 s de SR2 en A100 para decidir si la ganancia de perplejidad justifica el coste en futuras variantes.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre OpenWebText, split de validación, perplejidad en bloque 512:

| Modelo | PPL asentada | Frente a este modelo | Frente a GPT-2 |
|---|---:|---:|---:|
| Este modelo (PMX) | 54,63 | — | 1,097× |
| SR2 (mismo modelo sin registros) | 58,32 | −6,3 % | 1,171× |
| F3.1 (conservativo con paso dividido) | 57,76 | −5,4 % | 1,160× |
| PM1 (pozos explícitos sobre F3.1, no publicado) | 55,17 | −1,0 % | 1,108× |
| Fock-PARFLM, L=2, gradientes vivos (no conservativo) | 53,12 | +2,8 % | 1,066× |
| Brazo gpt2-matched | 49,81 | +9,7 % | 1,000× |

Detalles declarados: la PPL asentada es la media de las tres últimas evaluaciones (56,07; 54,61; 53,21); la mejor fue 53,15 en el paso 30.500. El coste es de 2,98 s por paso frente a 1,72 s de SR2 en una A100, debido a una resolución de autovalores por lotes de ancho 32 por token y capa. Salud del entrenamiento: 0 activaciones del watchdog, 0 picos; la norma global del gradiente superó 1,0 en 15 de 490 pasos registrados tras la sonda (máximo 1,50). Bajo su criterio pre-registrado, el modelo no está listo para refinamiento; SR2 sí.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 76,6 M de parámetros y pesos en fp32 el modelo ocupa del orden de 0,3 GB, pero no se documentan requisitos oficiales ni cuantizaciones.
- GPU recomendadas: el autor reporta entrenamiento y medición de tiempos en A100 (2,98 s por paso). No se especifican GPU de inferencia.
- Cabe en GPU de consumo: por tamaño (76,6 M de parámetros) sí cabría en cualquier GPU consumer moderna, aunque no se documenta soporte ni rendimiento en ellas.
- Opciones de despliegue: solo se indica la librería PyTorch. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y al no ser un transformer es improbable que estos motores lo soporten sin adaptación.
- Latencia y throughput: no disponibles. El único dato de coste es el tiempo de paso de entrenamiento en A100 (2,98 s/paso).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL OpenWebText (bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (PMX) | 76,6 M | No disponible (evaluado a 512) | 54,63 | CC-BY-4.0 | Hugging Face |
| SR2 | No disponible | No disponible | 58,32 | No disponible en esta ficha | Hugging Face |
| Fock-PARFLM L=2 | No disponible | No disponible | 53,12 | No disponible en esta ficha | Hugging Face |
| gpt2-matched | No disponible | No disponible | 49,81 | No disponible en esta ficha | Hugging Face |

La comparación relevante es interna a la escalera del autor: todos comparten corpus, tokenizer, presupuesto de tokens y lotes de validación, lo que hace las cifras directamente comparables entre sí. Frente a GPT-2, el autor declara una ratio de perplejidad de 1,097×, pero no se aportan los valores absolutos de GPT-2 en la información disponible.

## Limitaciones y advertencias

- Modelo de investigación, no de producción: sin soporte documentado de tool calling, agentes, multilingüismo ni modos especiales.
- Infraentrenado: 532,48 M de tokens para 76,6 M de parámetros, unos 7 tokens por parámetro, un tercio de la ratio compute-optimal; el autor advierte que todos los resultados son de un modelo infraentrenado.
- Solo inglés y evaluado únicamente a bloques de 512 tokens; no se documenta comportamiento en contextos más largos.
- Riesgo de alucinación no cuantificado; no hay evaluaciones de veracidad ni de sesgo.
- El acoplamiento de los registros es lineal en la ocupación, por lo que el modelo no captura fluctuaciones bosónicas, solo su media; el propio autor lo señala.
- Bajo el criterio pre-registrado del autor, el modelo no está listo para refinamiento (SR2 sí lo está).
- Coste computacional elevado para su tamaño: 2,98 s por paso en A100 frente a 1,72 s de SR2, por la resolución de autovalores por token y capa.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero no se ofrece garantía alguna sobre calidad o idoneidad.
- Los resultados de benchmarks son declarados por el autor y están marcados como no verificados.
- No se documentan cuantizaciones ni formatos GGUF/safetensors, lo que dificulta el despliegue en herramientas estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2
- Modelo base SR2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- F3.1 (conservativo con paso dividido): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Fock-PARFLM L=2 con gradientes vivos: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3 (escalera de gradientes vivos): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Notas del paper (test de flujo por capa): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/The_Per_Layer_Flow_Test.md#n-kick-share
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
