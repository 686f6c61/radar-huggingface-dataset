# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob

## Resumen

semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro del proyecto Semantic Simulation. Se trata del brazo de primer orden (FO-b, "first-order") del par experimental SR2 sobre código Python: una arquitectura no-transformer, sin atención, que modela la generación de texto como un flujo de gradiente conservativo sobre un potencial escalar, en lugar de usar mecanismos de atención. Este modelo concreto relaja exactamente los modos rígidos del sistema, sin variable de velocidad en ningún punto.

El modelo forma parte de un estudio pre-registrado de ablación de mecanismos ("ladder study") que compara, con idéntico presupuesto de tokens, idéntica semilla y los mismos lotes de entrenamiento, si el núcleo conservativo de Semantic Simulation necesita dinámica de segundo orden (velocidad e inercia) o si un modelo de primer orden entrenado igual rinde de forma comparable. Sobre código Python, la respuesta es negativa: este modelo queda un 9,2% por detrás de su gemelo de segundo orden (perplejidad 6,55 frente a 6,00), la mayor brecha de todos los corpus probados.

Su relevancia es fundamentalmente metodológica: aporta evidencia cuantitativa sobre el papel de la dinámica de segundo orden en modelos de energía conservativos, con resultados pareados por paso, pre-registro público y controles de salud del entrenamiento. No es un modelo orientado a producción, sino una pieza de un experimento científico reproducible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No-transformer, sin atención; modelo de lenguaje conservativo con potencial escalar (Semantic Simulation, SR2), flujo de gradiente de primer orden |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado a bloques de 512 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch; repo de 0,3 GB) |

## Arquitectura y entrenamiento

La arquitectura pertenece a la familia Semantic Simulation (SR2): un modelo de lenguaje conservativo que representa el texto mediante un potencial escalar y describe la evolución del estado como un flujo sobre una variedad riemanniana (métrica de Jacobi, geodésicas riemannianas), con integración mediante esquemas tipo BAOAB y potencial gaussiano anisotrópico. No emplea atención ni mecanismo transformer alguno, y declara inferencia con memoria constante. La variante "fob" (FO-b) sustituye la dinámica de segundo orden por un flujo de gradiente verdadero de primer orden: los modos rígidos se relajan de forma exacta y no existe variable de velocidad. El sufijo "d384" indica dimensión de modelo 384 y "l2" el número de capas; "norc" y "sr2" identifican la configuración del estudio.

El entrenamiento usó exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) sobre CodeParrot clean en una única sesión de 5,65 horas, con el schedule WSD del estudio durante 16.250 pasos y 3.000 pasos adicionales a la tasa de aprendizaje mínima (curva de TinyStories). El preprocesado escribe cada nivel de indentación de cuatro espacios como un tabulador. Ambos gemelos del par arrancan en el paso 0 con semilla 0 sobre los mismos lotes. No se reporta uso de RLHF ni DPO. Controles de salud: 0 activaciones del watchdog, norma de gradiente mediana 0,67 (máximo 1,83 en warmup), monitor de fuga SCAF limpio en las 4 auditorías y sonda de fuga entrenada limpia en el paso 10.000.

## Capacidades

- Generación de texto autorregresiva sobre código Python, con perplejidad de validación de 6,55 a bloques de 512 tokens.
- Modelado de dependencias de largo alcance: recupera identificadores definidos mucho antes en el contexto, aunque según el autor "los encuentra tan bien como su gemelo y hace menos con ellos".
- Inferencia con memoria constante gracias a la ausencia de atención (atención-free).
- No dispone de tool calling ni function calling documentado.
- No dispone de soporte de agentes ni razonamiento multi-paso documentado.
- Capacidades multilingües: solo inglés.
- No dispone de modo thinking, visión ni audio.
- No se documentan capacidades de matemáticas ni de instrucciones; es un modelo base de investigación.

## Casos de uso

- Estudio de ablación de mecanismos: sirve como brazo de control de primer orden frente a su gemelo de segundo orden (SO-CODE) para aislar el efecto de la dinámica de segundo orden en modelos conservativos, con presupuesto de tokens, semilla y lotes idénticos.
- Reproducción de investigación en modelos de energía: el par pre-registrado y los controles de salud publicados permiten replicar el experimento y verificar las predicciones CODE1 y CODE2 del pre-registro.
- Exploración de alternativas sin atención: útil para investigadores que estudian arquitecturas con memoria constante en inferencia y coste lineal en longitud de contexto.
- Análisis de recuperación de identificadores: el modelo permite medir cómo decae la perplejidad en función de la distancia a la ocurrencia previa de un identificador en código Python.
- Docencia y divulgación: ejemplo concreto de flujo de gradiente conservativo aplicado a lenguaje, con métricas pareadas y comparación contra un GPT-2 de referencia (d=384, L=8).
- Línea base en experimentos de física-ml: punto de comparación para estudios que añadan pozos de potencial Poisson (variantes PM2) u otras modificaciones del potencial escalar.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Modelo | Corpus | Tokens | Perplejidad (bloque 512) | Brecha frente a segundo orden |
|---|---|---:|---:|---:|
| SR2 (segundo orden) | OpenWebText | 532,5M | 58,32 | — |
| FO-b-OWT (primer orden) | OpenWebText | 532,5M | 61,16 | +4,9% |
| SO-TS (segundo orden) | TinyStories | 315M | 5,16 | — |
| FO-b-TS (primer orden) | TinyStories | 315M | 5,28 | +2,3% |
| SO-CODE (segundo orden) | Python (CodeParrot) | 315M | 6,00 | — |
| **FO-b-CODE (este modelo)** | Python (CodeParrot) | 315M | **6,55** | **+9,2%** |
| PM2-CODE (2 pozos, segundo orden) | Python (CodeParrot) | 315M | 5,71 | — |
| FO-b-PM2-CODE (2 pozos, primer orden) | Python (CodeParrot) | 315M | 5,62 | −1,6% |

Detalle de este modelo: perplejidad asentada 6,55 (media de las evaluaciones en los pasos 18.000, 18.500 y 19.000: 6,43, 6,57 y 6,65); mejor valor 6,43 en el paso 18.000. Evaluación sobre los primeros 2M tokens de los ficheros de validación de CodeParrot (split a nivel de fichero). Comparación pareada por paso: +9,1% a +9,5% en las últimas siete evaluaciones (pasos 16.000–19.000; correlación entre brazos de 0,996), y peor en el 98% de 512 ventanas de validación. Frente a un transformer GPT-2 emparejado (d=384, L=8) entrenado con los mismos tokens y schedule (perplejidad 4,96), este modelo queda un 32,0% por detrás (su gemelo, un 20,9%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repo ocupa 0,3 GB, lo que sugiere un modelo de pequeño tamaño, pero no se publican parámetros totales ni requisitos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. El modelo se distribuye como pesos PyTorch.
- Latencia y throughput: no disponible. El autor solo reporta el coste de entrenamiento (19.250 pasos en 5,65 horas en una única sesión).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (CodeParrot, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FO-b-CODE (este modelo) | no disponible | no disponible | 6,55 | CC-BY-4.0 | Hugging Face |
| SO-CODE (gemelo de segundo orden) | no disponible | no disponible | 6,00 | CC-BY-4.0 | Hugging Face |
| FO-b-PM2-CODE (2 pozos Poisson, primer orden) | no disponible | no disponible | 5,62 | CC-BY-4.0 | Hugging Face |
| GPT-2 emparejado (d=384, L=8) | no disponible | no disponible | 4,96 | no disponible | No publicado en el Hub |

## Limitaciones y advertencias

- Rendimiento inferior a su gemelo de segundo orden en todos los corpus sin pozos, con la mayor brecha en código (+9,2%); el autor atribuye la pérdida a un peor aprovechamiento de los identificadores recuperados.
- Queda un 32,0% por detrás de un transformer GPT-2 emparejado en los mismos tokens y schedule.
- Solo soporta inglés; no se documentan capacidades multilingües.
- Es un modelo base de investigación: no está ajustado a instrucciones, no soporta tool calling y no se recomienda para uso en producción.
- No se publican parámetros totales, requisitos de hardware ni opciones de despliegue, lo que dificulta su evaluación operativa.
- La perplejidad reportada no está verificada de forma independiente (verified: false) y el modelo no ha sido evaluado en benchmarks estándar como MMLU, HumanEval o GSM8K.
- Riesgo de alucinación y sesgos: no documentados por el autor; al ser un modelo base entrenado sobre CodeParrot, puede reproducir sesgos y errores del corpus.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero el carácter experimental del modelo desaconseja su uso en entornos reales.
- La comprobación de asentamiento falla por su letra (−0,020 y −0,023 nats en los últimos 3.000 pasos frente a una dispersión residual de 0,015), aunque ambos brazos caen juntos y la brecha pareada apenas varía (0,003 nats).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- Gemelo de segundo orden (SO-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Par con dos pozos Poisson (PM2-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- Par con dos pozos Poisson, primer orden (FO-b-PM2-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Gemelo de segundo orden en OpenWebText (SR2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Primer orden en OpenWebText (FO-b-OWT): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob
- Segundo orden en TinyStories (SO-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2
- Primer orden en TinyStories (FO-b-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob
- Colección first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Pre-registro del experimento (Code_Set_First_vs_Second_Order.md): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Set_First_vs_Second_Order.md
- Dataset CodeParrot clean: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
