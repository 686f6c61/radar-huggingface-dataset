# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2` es un modelo de lenguaje de investigación de 76,6 millones de parámetros publicado por el autor `dimitarpg13` dentro de su estudio "SemSimula" (generación 3). No es un transformer: se trata de un modelo de lenguaje conservativo basado en mecánica lagrangiana y potenciales escalares, sin bloques de atención, entrenado sobre OpenWebText con un presupuesto de 532.480.000 tokens.

Su interés técnico reside en que introduce los llamados "registros de modo de Poisson" (PMX): 64 modos compartidos que los tokens van poblando al pasar, cada uno modelado como un pozo gaussiano cuya profundidad crece con su ocupación, de modo que el contexto anterior profundiza los pozos en los que caen los tokens posteriores. Las fuerzas siguen siendo gradientes exactos del potencial, y los pozos se integran de forma exacta dentro del flujo amortiguado de SR2, lo que evita la inestabilidad explícita que lastraba a la variante PM1.

El modelo es relevante como experimento de ablación reproducible: aísla el efecto de los registros sobre una base de flujo exacto (SR2), con el mismo corpus, tokenizador y presupuesto de cómputo que el resto de la escalera de modelos comparados. Su perplexity de validación asentada es 54,63 en bloques de 512 tokens, un 6,3 % mejor que SR2 (58,32), aunque sigue por detrás de la referencia GPT-2 con presupuesto igualado (49,81).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atención; modelo de lenguaje conservativo con potencial escalar, integrador exacto (BAOAB / CFC) y registros de modo de Poisson (64 modos) |
| Parametros totales | 76,6 M |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (librería pytorch); repositorio de 0,6 GB |

## Arquitectura y entrenamiento

El modelo sustituye el bloque de atención por un sistema dinámico conservativo: cada token evoluciona bajo un potencial escalar Vθ, con fuerzas que son gradientes exactos de dicho potencial y un integrador amortiguado exacto (BAOAB/CFC) para los modos rígidos. Sobre esa base (SR2) se añaden 64 registros de modo de Poisson: cada modo tiene un centro μ, una anchura κ, una probabilidad de supervivencia λ por token y una profundidad por capa. Un token s crea partículas en el modo v según su solapamiento exp(−κ²‖h − μ‖²); las partículas sobreviven de token a token con probabilidad λ, de forma que la ocupación φ que ve el token t es un recuento con decaimiento sobre el pasado estricto. El token t siente entonces una suma de pozos gaussianos cuyas profundidades son φ × depth, y su fuerza es el gradiente de esa suma. La ocupación coincide con la media de un proceso de inmigración-muerte de Poisson (estado coherente del formalismo bosónico de Doi-Peliti), aunque el acoplamiento es lineal en la ocupación, por lo que el modelo no captura fluctuaciones bosónicas, solo su media.

En PMX los pozos se integran de forma exacta: al inicio de cada paso se congela la parte cuadrática de los pozos y se suma al flujo amortiguado exacto que SR2 ya usaba para los modos rígidos de Vθ. Cada pozo aporta su fuerza y curvatura isotrópica α, más la parte de rango de los 16 pozos más fuertes del token, formando un muelle en las 384 direcciones del estado. El entrenamiento usó 32.500 pasos × 32 × 512 = 532.480.000 tokens de OpenWebText, con tokenizador y lotes de validación idénticos a los del resto de la escalera; a 76,6 M de parámetros son unos 7 tokens por parámetro, un tercio de la ratio compute-optimal, por lo que todos los resultados corresponden a un modelo infraentrenado. No se indica en la información disponible si hubo RLHF, DPO o ajuste por instrucciones.

## Capacidades

- Generación de texto autorregresiva en inglés (pipeline `text-generation`).
- Modelado de lenguaje con contexto dependiente de la ocupación de los registros de modo: el contexto previo modifica el potencial efectivo de los tokens siguientes.
- No dispone de bloque de atención, por lo que no implementa atención dispersa ni ventanas deslizantes clásicas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (modelo de investigación sin ajuste instructivo).
- Capacidades multilingües: solo inglés.
- Capacidades especiales: modelo conservativo con gradientes exactos verificados sobre los pesos entrenados; sin modo "thinking", sin visión ni audio.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: sirve como punto de comparación controlado (mismo corpus, tokenizador y presupuesto de tokens) para medir el efecto de los registros de modo de Poisson frente a SR2, F3.1 y Fock-PARFLM en la escalera de ablación del autor.
- Estudio de modelos de lenguaje basados en energía: al ser un EBM con potencial escalar y fuerzas gradiente exactas, permite analizar estabilidad, rigidez de modos y comportamiento del integrador (BAOAB/CFC) en modelos de lenguaje pequeños.
- Reproducción de experimentos pre-registrados: el modelo forma parte de un estudio con criterios fijados de antemano (por ejemplo, el test de flujo por capa), útil para validar protocolos de evaluación reproducibles en modelos de 76,6 M de parámetros.
- Evaluación de perplexity en OpenWebText: con 54,63 de PPL asentada en bloques de 512, es adecuado como referencia de línea base para experimentos de modelado de lenguaje a pequeña escala con presupuesto de 532,48 M de tokens.
- Análisis de coste computacional de integradores: el autor reporta 2,98 s por paso frente a 1,72 s de SR2 en A100 por el eigensolve batcheado de anchura 32 por token y capa, lo que lo convierte en un caso práctico para estudiar el compromiso entre calidad y coste de un integrador exacto.
- Docencia y divulgación de mecánica lagrangiana aplicada a aprendizaje profundo: la implementación de pozos gaussianos con ocupación de Poisson y su integración exacta es un ejemplo concreto y verificable de física informada en modelos de lenguaje.
- No se recomienda su uso en producción para atención al cliente, generación de código o agentes: no hay ajuste instructivo, licencia CC-BY-4.0 con atribución obligatoria y el modelo está infraentrenado.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| Perplexity (bloque 512, asentada: media de las tres últimas evaluaciones de 500 pasos) | OpenWebText, split validation | 54,63 |

Comparativa reportada por el autor en la model card (misma escalera, mismo presupuesto de tokens):

| Modelo | PPL asentada | Diferencia frente a este modelo | Frente a GPT-2 |
|---|---:|---:|---:|
| Este modelo (PMX) | 54,63 | — | 1,097× |
| SR2 (mismo modelo sin registros) | 58,32 | −6,3 % | 1,171× |
| F3.1 (solo conservativo, paso dividido) | 57,76 | −5,4 % | 1,160× |
| PM1 (registros con pozos explícitos sobre F3.1, no publicado) | 55,17 | −1,0 % | 1,108× |
| Fock-PARFLM, L=2, gradientes vivos (no conservativo) | 53,12 | +2,8 % | 1,066× |
| Brazo gpt2-matched | 49,81 | +9,7 % | 1,000× |

Otros datos de entrenamiento reportados: evaluaciones asentadas individuales de 56,07, 54,61 y 53,21; mejor valor 53,15 en el paso 30.500; 0 activaciones de watchdog y 0 picos; la norma global del gradiente superó 1,0 en 15 de los 490 pasos registrados tras la sonda (máximo 1,50). El autor indica que el modelo ya fue superado por FO-b-PMX-K16-NP (53,39) y, a ocho capas, por SR2-NP-L8 (49,27) y L8-PMX-K16-NP (48,55).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 76,6 M de parámetros en fp32 serían unos 0,31 GB de pesos, y el repositorio ocupa 0,6 GB.
- GPU recomendadas: el autor reporta tiempos de entrenamiento en A100 (2,98 s por paso frente a 1,72 s de SR2); no se indican GPU de inferencia.
- GPU de consumo: por tamaño de parámetros cabe en cualquier GPU de consumo moderna (por ejemplo, RTX 3060 o superior), aunque el coste del eigensolve batcheado por token y capa puede dominar el tiempo de ejecución; no se aportan mediciones.
- Opciones de despliegue: librería `pytorch`; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI, y al no ser un transformer con atención es improbable que funcionen sin adaptación.
- Latencia y throughput estimados: no disponible para inferencia; solo se conoce el coste de entrenamiento por paso en A100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL OpenWebText (512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (PMX) | 76,6 M | no disponible | 54,63 | CC-BY-4.0 | Hugging Face |
| SR2 (sin registros) | ~76,6 M (misma base) | no disponible | 58,32 | CC-BY-4.0 | Hugging Face |
| F3.1 (solo conservativo) | no disponible | no disponible | 57,76 | CC-BY-4.0 | Hugging Face |
| Fock-PARFLM L=2 (no conservativo) | no disponible | no disponible | 53,12 | no disponible | Hugging Face |
| Brazo gpt2-matched | no disponible | no disponible | 49,81 | no disponible | Hugging Face |

Todos los modelos comparables pertenecen a la misma escalera del autor, con el mismo corpus, tokenizador y presupuesto de 532,48 M de tokens; no se dispone de comparativas con modelos de terceros en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación sin ajuste instructivo: no está pensado para uso conversacional ni para seguir instrucciones.
- Infraentrenado: unos 7 tokens por parámetro, un tercio de la ratio compute-optimal; el autor advierte explícitamente que todos los resultados corresponden a un modelo infraentrenado.
- Sesgos conocidos: no se documentan; el corpus es OpenWebText, con los sesgos habituales de texto web en inglés.
- Riesgo de alucinación: no evaluado en la información disponible; la perplexity de 54,63 es alta en términos absolutos.
- Limitaciones de contexto e idioma: solo inglés; no se especifica la longitud máxima de contexto y las evaluaciones se hicieron con bloques de 512 tokens.
- Restricciones de licencia: CC-BY-4.0 exige atribución; no hay cláusula de uso comercial restrictiva, pero tampoco garantías del autor.
- Caveat de producción: el autor indica que, bajo su criterio pre-registrado, el modelo no está listo para refinamiento dentro de cada capa (test de flujo por capa), a diferencia de SR2; además, el coste por paso es un 73 % superior al de SR2 (2,98 s frente a 1,72 s en A100).
- El acoplamiento de los registros es lineal en la ocupación, por lo que el modelo solo ve la media del proceso de Poisson y no fluctuaciones bosónicas.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en el `model-index`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2
- SR2 (modelo base sin registros): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- F3.1 (solo conservativo): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Fock-PARFLM L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Notas del paper, test de flujo por capa: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/The_Per_Layer_Flow_Test.md#n-per-layer-flow
- Notas del paper, experimentos de refinamiento: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md#n-gates
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
