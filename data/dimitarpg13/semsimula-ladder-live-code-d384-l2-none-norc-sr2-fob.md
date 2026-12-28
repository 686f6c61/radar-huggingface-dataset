# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob

## Resumen

FO-b-CODE es un modelo de lenguaje de investigación desarrollado por dimitarpg13, etiquetado como "conservative language model" o "energy-based model" con física lagrangiana. Se trata de una variante del modelo SR2 (Semantic Simulation, generación 3) entrenada sobre código Python (dataset CodeParrot clean) como un flujo de gradiente de primer orden puro, sin dinámica de segundo orden ni término de velocidad.

El modelo forma parte de un estudio de ablación pre-registrado (ladder study) que compara pares de arquitecturas: la misma arquitectura entrenada con dinámica de segundo orden frente a primer orden, con presupuesto de tokens idéntico (315 millones de tokens). Su relevancia radica en medir experimentalmente cómo afecta la ausencia de inercia en el núcleo conservativo a la perplejidad y a la recuperación de identificadores en código Python.

Arquitectura no-transformer (sin bloque de atención), con potencial gaussiano anisotrópico, geometría de Riemann (geodésicas y métrica de Jacobi), espacio de Fock y dinámica BAOAB/CFC. El modelo declara perplejidad 6,5487 en validación sobre CodeParrot clean a bloque 512.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atención; modelo de lenguaje conservativo basado en potencial escalar y mecánica lagrangiana (flujo de gradiente de primer orden, potencial gaussiano anisotrópico, geometría de Riemann) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (evaluado a bloque 512) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (repo de 0,3 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia "semsimula" y se plantea como un núcleo conservativo con potencial escalar y formulación lagrangiana. A diferencia de un transformer, no emplea bloque de atención. La variante FO-b ("true first-order gradient flow") relaja de forma exacta los modos rígidos y suprime cualquier componente de velocidad; frente a la variante SO (segundo orden, con velocidad e inercia) es la contraparte de primer orden. Como nota adicional de la model card, el estudio explora también la inclusión de "pozos" de modo Poisson (variantes PM2) sobre el mismo corpus.

El entrenamiento se realizó en una sola sesión sobre exactamente 315.392.000 tokens (19.250 pasos × 32 × 512), con horario WSD durante 16.250 pasos seguido de 3.000 pasos al learning rate mínimo, replicando la curva empleada en TinyStories. Los datos son código Python de CodeParrot clean (split a nivel de fichero, sin solapamiento entre train y validación). El modelo gemelo de segundo orden (SO-CODE) y esta variante de primer orden parten del paso 0 con semilla 0 sobre los mismos batches, lo que permite comparación pareada por paso.

## Capacidades

- Generación de texto en inglés orientada a código Python (pipeline text-generation).
- Modelo de investigación para experimentos de ablación de mecanismos: permite comparar científicamente dinámica de primer versus segundo orden en el núcleo conservativo.
- Modelado de lenguaje autorregresivo sobre tokens de código Python.
- No dispone de capacidades de tool calling, function calling, agentes, visión ni audio según la información disponible.
- Capacidades multilingües: solo inglés.
- Capacidad especial: variante de primer orden (relajación exacta de modos rígidos, sin velocidad), formulada sobre espacio de Fock y métrica de Jacobi.

## Casos de uso

- Reproducción de experimentos de ablación de mecanismos: permite replicar la comparación pareada frente a SO-CODE con el mismo presupuesto de tokens (315,392,000) y semilla, controlando la dinámica de primer frente a segundo orden.
- Modelado de lenguaje sobre código Python en entornos de investigación: sirve como referencia no-transformer para estudiar la contribución de la atención comparándolo con un GPT-2 de igual tamaño (d=384, L=8).
- Estudio de la recuperación de identificadores lejanos: el modelo declara un déficit del 9,2% en perplejidad cuyo error se concentra en identificadores, lo que permite analizar mecanismos de memoria de largo alcance en arquitecturas sin atención.
- Validación de formulaciones de energía conservativa: utilizable como caso base para experimentos de modelos energéticos y mecánica lagrangiana en nacimiento de lenguaje.
- Documentación de resultados pre-registrados: soporta trabajos académicos que exigen hipótesis escritas antes del entrenamiento (CODE1 a CODE5) con comportamiento observado en métricas de validación.
- Banco de pruebas de dinámica BAOAB/CFC en inferencia: permite evaluar la estabilidad numérica de integradores de primer orden en tareas de generación sobre código.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por terceros) en model-index:

| Modelo | Corpus, tokens | Perplejidad validación (bloque 512) | Variante |
|---|---|---|---|
| SR2 (segundo orden) | OpenWebText, 532,5M | 58,32 | segundo orden |
| FO-b-OWT (este tipo, primer orden) | OpenWebText, 532,5M | 61,16 (+4,9%) | primer orden |
| SO-TS (segundo orden) | TinyStories, 315M | 5,16 | segundo orden |
| FO-b-TS | TinyStories, 315M | 5,28 (+2,3%) | primer orden |
| SO-CODE (segundo orden) | Python code, 315M | 6,00 | segundo orden |
| FO-b-CODE (modelo de esta ficha) | Python code, 315M | 6,55 (+9,2%) | primer orden |
| PM2-CODE (con 2 pozos) | Python code, 315M | 5,71 | segundo orden |
| FO-b-PM2-CODE (con 2 pozos) | Python code, 315M | 5,62 (−1,6%) | primer orden |
| GPT-2 emparejado (d=384, L=8) | Python code, mismos tokens | 4,96 | transformer |

- Detalle del modelo de esta ficha: perplejidad estabilizada 6,55 (media de evaluaciones en pasos 18.000, 18.500 y 19.000: 6,43, 6,57 y 6,65); mejor 6,43 en paso 18.000. Evaluado sobre los primeros 2 millones de tokens de los ficheros de validación de CodeParrot.
- Pareado por paso: entre +9,1% y +9,5% en las últimas siete evaluaciones (pasos 16.000-19.000), con correlación 0,996 entre brazos; FO-b-CODE es peor en el 98% de las ventanas de validación de tamaño 512.
- Frente a transformer emparejado (GPT-2 d=384, L=8): +32,0% peor (su gemelo SO-CODE +20,9%). El GPT-2 no está en el Hub.

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El repositorio ocupa 0,3 GB, lo que sugiere un checkpoint pequeño, pero no se especifican requisitos oficiales.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (sin datos de cuantización ni número de parámetros).
- Opciones de despliegue: PyTorch (library_name: pytorch) y pipeline text-generation de Hugging Face. No se declara soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. Entrenamiento: 19.250 pasos en 5,65 h en una sesión.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Perplexidad (Python code, 315M tokens) | Licencia |
|---|---|---|---|---|---|
| FO-b-CODE (este) | Conservativo, primer orden, sin atención | No disponible | No disponible | 6,55 | cc-by-4.0 |
| SO-CODE | Conservativo, segundo orden, sin atención | No disponible | No disponible | 6,00 | no disponible |
| FO-b-PM2-CODE | Conservativo, primer orden, 2 pozos Poisson | No disponible | No disponible | 5,62 | no disponible |
| GPT-2 emparejado (d=384, L=8) | Transformer | No disponible | No disponible | 4,96 | no disponible |

Referencias del estudio en otros corpus: FO-b-OWT (61,16) frente a SR2 (58,32) en OpenWebText, y FO-b-TS (5,28) frente a SO-TS (5,16) en TinyStories.

## Limitaciones y advertencias

- Modelo de investigación, no orientado a producción; la model card no describe garantías de robustez ni de seguridad.
- Solo inglés y solo código Python (CodeParrot clean); no se declara multidominio.
- Perplejidad declarada por el autor sin verificación independiente (verified: false).
- El modelo es el más retrasado de su colección frente a su gemelo de segundo orden (+9,2%), y se sitúa un 32,0% por detrás de un transformer emparejado en el mismo presupuesto de datos.
- Riesgo de alucinación: no se documenta; al ser un modelo sin atención y entrenado solo en código Python, la generación de texto libre y otros lenguajes es esperablemente limitada.
- Licencia cc-by-4.0: permite uso comercial con atribución, pero al tratarse de un artefacto de investigación sin documentación de uso responsable, su uso en producción debe considerarse bajo propia responsabilidad.
- Las hipótesis CODE1-CODE5 sobre el estudio son pre-registradas y dependen de un protocolo experimental específico; no implican capacidades superiores a otros modelos.
- No se especifican parámetros totales, contexto máximo ni requisitos de hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- Gemelo de segundo orden (SO-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Variante con pozos Poisson (PM2-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- Variante primer orden con pozos (FO-b-PM2-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Par OpenWebText primer orden (FO-b-OWT): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob
- Par TinyStories primer orden (FO-b-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob
- Colección completa (first vs second order): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Notas pre-registradas (CODE1-CODE5): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Set_First_vs_Second_Order.md
- Dataset CodeParrot clean train: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset CodeParrot clean valid: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
