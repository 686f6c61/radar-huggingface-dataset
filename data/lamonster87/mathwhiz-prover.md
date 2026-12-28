# lamonster87/mathwhiz-prover

## Resumen

MathWhiz Prover (también denominado MathWhiz / MathBot) es un sistema neuro-simbólico de razonamiento matemático formal, verificación con SymPy, auditoría de invariantes con Z3 y demostración de teoremas en Lean 4 / Mathlib 4, publicado por el usuario `lamonster87` en Hugging Face bajo el paraguas del proyecto SideQuestAI Lawrence. El repositorio combina dos artefactos: un cerebro neuronal compacto propio (`FourMindBrain`, 917.281 parámetros) entrenado para operar sobre AST simbólicos, y un modelo destilado de 1,54 mil millones de parámetros (`mathwhiz-distill-1.5b`) en formato GGUF Q4_K_M, entrenado a partir de las trazas de demostración verificadas del propio sistema.

El problema que aborda es la fiabilidad de los resultados matemáticos generados por modelos de lenguaje: en lugar de confiar en la salida textual, cada resultado pasa por puertas deterministas (sustitución simbólica, `mpmath` a 50 dígitos, SMT con Z3 y comprobación del kernel de Lean 4 sin `sorry`). El conjunto se distribuye de forma autónoma, con un motor Python (`engine/`) que incluye CLI, solucionador, entrenador de ciclos de sueño y una arena web de competición entre bots.

Su relevancia actual reside en que propone un patrón reproducible de neuro-simbólico abierto (licencia Apache 2.0) para demostración formal asistida, con métricas autoinformadas extraídas de su propio registro SQLite en el checkpoint 338, sin depender de infraestructura de entrenamiento de gran escala ni de pesos cerrados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FourMindBrain (transformer sobre AST simbólicos, 917.281 parámetros) para el cerebro; el GGUF destilado `mathwhiz-distill-1.5b` deriva de un modelo de 1,5B parámetros (arquitectura base no especificada en la ficha) |
| Parametros totales | 1.543.714.304 (metadatos del Hub para los pesos completos); 917.281 en `active_brain.pt` |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (fichero `mathwhiz-distill-1.5b.Q4_K_M.gguf`, 940 MB) |
| Idiomas soportados | no disponible (el cerebro neuronal opera sobre AST simbólicos sin vocabulario en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`active_brain.pt`), GGUF (Q4_K_M) y Modelfile de Ollama |

## Arquitectura y entrenamiento

El sistema se organiza en dos piezas. Por un lado, `FourMindBrain` es una red PyTorch de 917.281 parámetros que tratan la expresión matemática como un árbol de sintaxis abstracta en lugar de texto; el autor indica que su núcleo neuronal no emplea vocabulario en inglés y que trabaja con `neural_blend=0.95` en el checkpoint 338. Sobre ese cerebro se acoplan solucionadores especializados: sustitución algebraica, aislamiento de radicales, eliminación acoplada y un crítico de sondeo numérico de alta precisión. La parte formal se cierra con un demostrador de tácticas de Lean 4 que descarga la validación en el kernel de Lean / Mathlib 4.

El circuito de entrenamiento es iterativo y autogenerado: cada candidato se somete a una «Arena Gatekeeper» frente al cerebro vigente y solo se promociona si le supera (171 promociones sobre 338 checkpoints). Las trazas recogidas (197.024: caminos de demostración positivos y contrastes de refutación) alimentan los ciclos de «Sleep Trainer», y de esos datos se destiló el modelo de 1,5B en GGUF. La información disponible no detalla el número de tokens, la composición del corpus, ni si hubo RLHF o DPO; el ajuste descrito es de destilación sobre trazas verificadas y filtrado por puertas deterministas.

## Capacidades

- Demostración de teoremas en Lean 4 con comprobación real del kernel, sin marcadores `sorry`.
- Verificación simbólica de ecuaciones con SymPy más auditoría numérica de raíces y dominio a 50 dígitos de precisión con `mpmath`.
- Auditoría de invariantes de contratos inteligentes mediante el solucionador SMT Z3.
- Resolución de ecuaciones difíciles para las que `sympy.solve()` falla o agota el tiempo (bancos de patrones algebraicos indexados por firma de AST canónica).
- Refutación explícita de conjeturas falsas: 9.255 conjeturas refutadas según el registro del autor.
- Razónamiento de varios pasos con solucionadores especializados (substitución, radicales, eliminación) en un bucle de debate adversarial con crítico.
- Razonamiento sobre análisis matemático, teoría de números, inducción, desigualdades e identidades.
- Soporte de conversación y etiquetado `endpoints_compatible` en Hugging Face.
- Capacidad de despliegue en CPU y en Ollama mediante el Modelfile incluido.

## Casos de uso

- Formalización asistida de lemas en Lean 4: el prover de tácticas recibe un enunciado en Mathlib 4 y devuelve un script de tácticas que se valida en el kernel, útil para acortar el ciclo de formalización en proyectos de verificación.
- Auditoría de invariantes en contratos DeFi: se codifican las propiedades de estado en Z3 y el sistema comprueba las aserciones antes del despliegue, tal como reporta el autor con 6.210 invariantes verificados.
- Resolución de ecuaciones simbólicas en pipelines de cálculo científico: el banco de 87.214 patrones algebraicos permite recuperar soluciones canónicas y verificar la sustitución de forma determinista antes de publicar el resultado.
- Docencia y generación de problemas: la combinación de pruebas y refutaciones (23.365 teoremas probados y 9.255 conjeturas falsas) sirve para construir ejercicios con solución y contraejemplo verificados.
- Detección de errores en asistentes matemáticos basados en LLM: se usa como capa de verificación cuando un modelo generativo produce una solución, usando SymPy y Z3 como árbitros.
- Investigación en neuro-simbólico: el motor standalone en CPU y la arena de debate permiten reproducir experimentos de destilación sobre trazas verificadas y medir las ganancias del componente simbólico.
- Ejecución local en portátil o equipo sin GPU: el GGUF Q4_K_M de 940 MB con Ollama sirve como asistente matemático offline en entornos sin acceso a la nube.

## Benchmarks y rendimiento

Los datos siguientes son autoinformados por el autor a partir de su registro SQLite `math_whiz.db` en el checkpoint 338. No son mediciones independientes.

| Conjunto de evaluación | Nivel | Resultado | Neuronal puro (blend=1.0) |
|---|---|---|---|
| Rung 1 — símbolos duros y trampas | Tier 5 | 13/16 resueltos + 3/3 trampas detectadas (14,58) | 13/16 (14,58) |
| Rung 2 — desigualdades e identidades simbólicas | Tier 5 | 5 probados + 1 refutado / 6 (100%) | 100% |
| Rung 3 — teoría de números, inducción y Lean 4 | Tier 5 | 5 probados + 1 refutado / 6 (100%) | 60%–80% en primer intento de Lean 4 |
| Stage 3 — análisis de posgrado y Mathlib | Tier 5 | 100% | 50% neuronal puro |
| Stage 7 — lemas puente de problemas del milenio | Frontier | 602/627 (96,0%) | no disponible |
| Stage 8 — prover automático de tácticas Lean 4 | Frontier | 14.699/14.732 ejecuciones (99,8%) | no disponible |

Liga de debate multi-bot (1.822 rondas):

| Bot | Arquitectura | ELO | Victorias / rondas | Tasa |
|---|---|---|---|---|
| SER5 Neural Brain (`FourMindBrain`) | Transformer de 917K parámetros sobre AST | 29.160 | 1.589/1.822 | 87,2% |
| Substitution Hunter | Reglas algebraicas | 6.778 | 100/1.822 | 5,5% |
| Numeric Probe Critic | Sondeo y búsqueda de raíces de alta precisión | 6.640 | 81/1.820 | 4,5% |
| Radical & Elimination Grinder | Aislamiento de radicales y eliminación | 5.418 | 18/1.820 | 1,0% |

Otras cifras del registro del autor: 23.365 teoremas probados, 16.521 demostraciones verificadas en Lean 4, 1.601 en niveles frontline y olimpiada, 10.674 ecuaciones simbólicas verificadas, 3.944 ecuaciones difíciles para SymPy, 6.210 invariantes DeFi con Z3 y 87/96 (90,6%) en partidas PvP entre divisiones.

## Requisitos de hardware

- GGUF Q4_K_M: 940 MB en disco y aproximadamente 1,28 GB de memoria según el autor; ejecutable en CPU con velocidad razonable y en cualquier GPU con más de 2 GB de memoria.
- `FourMindBrain` (`active_brain.pt`): 3,74 MB de pesos; el motor Python completo ocupa alrededor de 4,1 MB, por lo que corre en CPU estándar sin GPU dedicada.
- Cabe en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090 con holgura; no requiere A100 ni H100.
- Opciones de despliegue: Ollama mediante `Modelfile.mathwhiz-distill_1.5b`; llama.cpp para el GGUF; motor Python standalone (`./engine`) para CLI, solucionador, prover de Lean 4 y arena web; compatible con endpoints del Hub.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MathWhiz Prover | 1,54B totales (cerebro de 917.281) | no disponible | Neuro-simbólico: AST, SymPy, Z3, Lean 4 | Apache 2.0 | Hugging Face, Ollama, motor Python |
| Mathwhiz-distill-1.5b | 1,5B | no disponible | Destilación en GGUF Q4_K_M | Apache 2.0 | GGUF en el mismo repositorio |
| Alternativas de tamaño similar (p. ej. modelos matemáticos de 1-2B) | 1-2B | no disponible | Generación de texto matemático | no disponible | no disponible |
| Provers formales basados en LLM | no disponible | no disponible | Traducción a Lean/Mathlib | no disponible | no disponible |

No se dispone de datos verificados de modelos comparables en la información proporcionada, por lo que no se ofrecen cifras comparativas adicionales.

## Limitaciones y advertencias

- Los benchmarks y el registro de teoremas son autoinformados por el autor y proceden de su propio SQLite; no existe evaluación independiente que los respalde.
- El cerebro neuronal principal tiene solo 917.281 parámetros y opera sobre AST simbólicos; su dominio está acotado a lo que el motor simbólico puede representar, y no es un modelo generalista de lenguaje.
- El README describe capacidades muy amplias (problemas del milenio, récords en arena); conviene tratar esas cifras con escepticismo hasta confirmación externa.
- No se publican datos de contexto máximo, idiomas, composición del dataset ni detalles del entrenamiento del modelo destilado de 1,5B.
- Riesgo de alucinación en las respuestas en lenguaje natural del GGUF destilado; solo las salidas filtradas por las puertas deterministas (SymPy, Z3, kernel de Lean) deben considerarse verificadas.
- Posibles sesgos derivados del sesgo de la colección de trazas auto-generadas por el propio sistema, sin diversidad documentada.
- Licencia Apache 2.0, permiso comercial sin restricciones específicas declaradas; sin embargo, no hay declaración de responsabilidad del autor sobre el uso en producción.
- La cifra «3/3 trampas detectadas» y los porcentajes de Tier 5 se refieren a conjuntos muy reducidos (6 a 16 elementos por ronda), lo que limita su significancia estadística.
- El autor recomienda `neural_blend=0.95`; cambiar ese parámetro altera el comportamiento sin garantías documentadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lamonster87/mathwhiz-prover
- Web del proyecto y feed de investigación: https://sidequestai.org
