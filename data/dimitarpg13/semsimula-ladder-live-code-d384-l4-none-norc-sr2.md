# dimitarpg13/semsimula-ladder-live-code-d384-l4-none-norc-sr2

## Resumen

`semsimula-ladder-live-code-d384-l4-none-norc-sr2` (L4-CODE) es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro de la familia SemSimula, un linaje de "conservative language models" que sustituyen el bloque de atención transformer por una integración de segundo orden amortiguada (BAOAB) sobre un potencial escalar aprendido. El modelo tiene 76.625.361 parámetros, 4 capas y una dimensión oculta de 384, y se entrena sobre Python de CodeParrot clean con un presupuesto fijo de 315.392.000 tokens.

Su relevancia es metodológica: forma parte de un estudio pre-registrado en escalera ("depth ladder") que mantiene constante el tiempo total de integración T = L · Δt = 8 y reparte ese tiempo en más pasos más cortos, de modo que la única variable que cambia es la profundidad. Con 4 capas y Δt = 2, L4-CODE alcanza una perplejidad de validación asentada de 5,48 frente a 6,00 de la variante de 2 capas (SO-CODE), una mejora del 8,5%, y cierra aproximadamente el 47% de la brecha que separaba a SO-CODE de un GPT-2 emparejado (4,96).

Es un modelo estrictamente de investigación: no es un transformer, no tiene bloque de atención, solo soporta inglés y no está pensado para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conservative language model no-transformer, sin bloque de atencion; flujo de segundo orden amortiguado (integrador BAOAB) sobre potencial escalar aprendido, con geometria riemanniana (geodesicas de Jacobi) y potencial gaussiano anisotropico |
| Parametros totales | 76.625.361 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; las evaluaciones se realizan con bloques de 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | pytorch (repositorio de 0,3 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la generacion 3 de SemSimula y se describe como "fully-conservative": cada capa avanza los estados de token un paso Δt de un flujo de segundo orden amortiguado en un potencial escalar aprendido V_θ, integrado con el esquema BAOAB. No hay bloque de atencion ni mecanismo de auto-atención; la interaccion entre tokens se modela mediante un banco de pozos ("well bank") compartido entre capas, canales de contexto y escalas V_φ, todo ello con formulacion de espacio de Fock (parflm) y metricas de Jacobi. En esta variante L4 el tiempo total de integracion se mantiene en T = 8 con 4 capas de Δt = 2, frente a las 2 capas de Δt = 4 de SO-CODE; las capas adicionales anaden pasos, no capacidad, y los 53.252 parametros extra corresponden al codigo de profundidad del banco (3.840), las escalas V_φ (2) y las puertas de destruccion de registro (49.410), que en este modelo conservativo puro no tienen camino hacia los tokens.

El entrenamiento consume exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) sobre `codeparrot/codeparrot-clean-train`, con un schedule WSD durante 16.250 pasos seguido de 3.000 pasos a la tasa de aprendizaje minima. SO-CODE y L4-CODE parten del paso 0 con semilla 0 y los mismos lotes, por lo que las evaluaciones estan emparejadas paso a paso. La ejecucion completa duro 10,9 horas en una sola sesion (2,04 s por paso, sin checkpointing de capas en entrenamiento), con 0 activaciones del watchdog, norma de gradiente mediana de 0,38 tras el paso 2.000 y maximo de 2,06 en el paso 550 (warmup); el monitor de fugas SCAF se declaro limpio en las 4 auditorias. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles, orientada a codigo Python.
- Modelado de lenguaje sobre codigo: el autor reporta perplejidad de validacion de 5,4847 en bloques de 512 tokens.
- Razonamiento secuencial implicito a traves de la integracion de pasos multiples (profundidad = numero de pasos de integracion), no mediante atencion.
- Capacidad de copia de contexto largo: la pre-registracion L4b evaluo si la ganancia se concentraba en tokens copiados desde 65-512 posiciones atras; el resultado fue positivo en la letra (+2,9 puntos) pero no distinguible de cero (intervalo del 95%: -1,8 a +7,9 puntos).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: no dispone de modo thinking, vision ni audio; es un modelo de investigacion sobre mecanismos, no un asistente.

## Casos de uso

- Estudio de ablacion de profundidad en arquitecturas no-transformer: el modelo sirve para replicar el protocolo pre-registrado de la escalera de profundidad (L2, L4, L8 con T = 8 fijo) y medir el efecto de repartir el tiempo de integracion en mas pasos, comparando perplejidades emparejadas paso a paso.
- Investigacion en modelos basados en energia y fisica informada: permite validar si un flujo conservativo de segundo orden con potencial escalar aprendido puede competir con transformers pequenos en modelado de codigo, y analizar la contribucion de cada componente (banco de pozos, canales de contexto, escalas V_φ).
- Analisis de copia y dependencias de largo alcance en codigo: con evaluaciones por splits de distancia de copia (1-16 tokens frente a 65-512 tokens), se puede estudiar si la profundidad mejora el uso de contexto lejano en Python.
- Reproduccion de experimentos con presupuesto de tokens controlado: los 315.392.000 tokens exactos y la semilla 0 compartida con SO-CODE permiten reproducir comparativas pareadas de perdida y perplejidad sin reentrenar desde cero.
- Benchmarking de integradores y esquemas numericos: al usar BAOAB y compararse con una variante de flujo de primer orden (FO-b-CODE, perplejidad 6,55), el modelo sirve para medir el impacto del esquema de integracion en la calidad del lenguaje.
- Docencia y divulgacion sobre alternativas a la atencion: el modelo es un ejemplo funcional y pequeno (76,6 M de parametros, 0,3 GB) para ilustrar mecanica lagrangiana, geometria riemanniana y espacio de Fock aplicados a modelado de lenguaje.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Modelo | Capas | Δt | Perplejidad asentada | Frente a SO-CODE |
|---|---:|---:|---:|---:|
| SO-CODE (base) | 2 | 4 | 6,00 | — |
| L4-CODE (este modelo) | 4 | 2 | 5,48 | -8,5% |
| L8-CODE | 8 | 1 | 5,35 | -10,7% |
| GPT-2 emparejado (no en el Hub) | 8 | — | 4,96 | -17,3% |
| FOCK-CODE (no en el Hub) | — | — | 5,66 | -5,6% |
| FO-b-CODE (flujo de primer orden) | 2 | — | 6,55 | +9,2% |

Metrica oficial del model-index: perplejidad de validacion de 5,4847 en bloque 512 sobre los primeros 2M tokens de `codeparrot/codeparrot-clean-valid` (split a nivel de fichero), media de las tres evaluaciones de 500 pasos en los pasos 18.000, 18.500 y 19.000 (5,37, 5,50 y 5,59); mejor valor 5,37 en el paso 18.000.

Diferencias emparejadas por paso (log-perplejidad en nats):

| Pasos | L4-CODE - SO-CODE | L4-CODE - FOCK-CODE |
|---|---:|---:|
| 2.000-4.000 (5 evals) | -0,293 (SD 0,066), -25,4% | -0,095 (SD 0,040), -9,1% |
| 8.000-13.000 (11 evals) | -0,098 (SD 0,007), -9,3% | -0,025 (SD 0,003), -2,5% |
| 16.000-19.000 (7 evals) | -0,088 (SD 0,004), -8,4% | -0,030 (SD 0,003), -3,0% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 76,6 M de parametros en precision completa (fp32) el peso ocupa unos 0,31 GB; en fp16/bf16 unos 0,15 GB, mas el estado de integracion y el banco de pozos. El repositorio ocupa 0,3 GB.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU consumer moderna (RTX 3060 o superior) deberia poder cargar los pesos; no se especifican requisitos de computo por paso de integracion.
- Cabe en GPU consumer: si, por tamano de parametros; el autor no publica requisitos ni latencias.
- Opciones de despliegue: no disponible. El modelo se distribuye con `library_name: pytorch` y no se mencionan vLLM, llama.cpp, Ollama ni TGI; al no ser un transformer con atencion, el soporte en esos motores no esta documentado.
- Latencia y throughput: no disponible. Como referencia de entrenamiento, el autor reporta 2,04 s por paso con lote de 32 y bloques de 512 en su entorno, sin especificar GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Capas / contexto | Perplejidad (CodeParrot valid, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| L4-CODE (este modelo) | 76,6 M | 4 capas, bloques de 512 | 5,48 | cc-by-4.0 | Hugging Face |
| SO-CODE | 76,6 M | 2 capas, bloques de 512 | 6,00 | cc-by-4.0 | Hugging Face |
| L8-CODE | no disponible | 8 capas | 5,35 | cc-by-4.0 | Hugging Face |
| GPT-2 emparejado | no disponible | 8 capas, d = 384 | 4,96 | no disponible | no en el Hub |
| FOCK-CODE | no disponible | no disponible | 5,66 | no disponible | no en el Hub |
| FO-b-CODE | no disponible | 2 capas | 6,55 | cc-by-4.0 | Hugging Face |

## Limitaciones y advertencias

- Es un modelo de investigacion con 76,6 M de parametros y 315 M de tokens de entrenamiento; su calidad de generacion de codigo esta muy por debajo de modelos de produccion y no debe usarse en aplicaciones reales.
- No es un transformer y carece de bloque de atencion; las herramientas y motores de inferencia habituales pueden no soportarlo.
- Solo ingles; no hay capacidades multilingues.
- Riesgo de alucinacion y de generacion de codigo sintacticamente incorrecto: no se han publicado evaluaciones de ejecucion (HumanEval, MBPP) ni de seguridad.
- La mejora de copia de largo alcance (hipotesis L4b) no es estadisticamente distinguible de cero (intervalo del 95%: -1,8 a +7,9 puntos).
- El resultado de perplejidad 5,4847 figura como no verificado en el model-index; los datos provienen del propio autor.
- La licencia cc-by-4.0 permite uso comercial con atribucion, pero el modelo no incluye garantias ni documentacion de seguridad; su uso en produccion no esta respaldado por evaluaciones.
- Los modelos comparados GPT-2 emparejado y FOCK-CODE no estan publicados en el Hub, por lo que esas comparaciones no son reproducibles directamente.
- No se documentan sesgos conocidos ni evaluaciones de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l4-none-norc-sr2
- SO-CODE (base de 2 capas): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- L8-CODE (8 capas): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2
- FO-b-CODE (flujo de primer orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- Coleccion depth-on-code: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-depth-on-code-6ae76925374cab20b1cb7d5e
- Notas de pre-registro (Code_Depth_Runs.md): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Depth_Runs.md
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validacion: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
