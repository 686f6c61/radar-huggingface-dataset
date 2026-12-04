# dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2

## Resumen

El modelo `semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2`, abreviado PM2-TS, es un modelo de lenguaje experimental desarrollado por el autor independiente dimitarpg13 dentro de la familia SemSimula. Implementa el "núcleo conservativo" de la Semantic Simulation, un paradigma que sustituye la atención por transformer por dinámicas de mecánica lagrangiana sobre un potencial escalar, con pozos de modo Poisson (Poisson-mode wells) de tipo gaussiano anisotrópico. Es un modelo no-transformer y libre de atención, con inferencia de memoria constante, entrenado sobre el corpus TinyStories con un presupuesto de 315 millones de tokens.

El modelo forma parte de un estudio pre-registrado ("ladder study") de generación 3 que compara modelos de primer y segundo orden entrenados con idéntico presupuesto de tokens y misma curva de learning rate, para aislar el efecto de la dinámica de segundo orden (velocidad e inercia) frente a la de primer orden. Su relevancia es fundamentalmente de investigación: no compite con modelos de producción, sino que sirve para medir si la estructura física del núcleo conservativo aporta ventajas medibles en perplejidad frente a su gemelo de primer orden y frente a un transformer equiparable.

Con 384 dimensiones de modelo y dos capas, el modelo alcanza una perplejidad de validación de 4.99 en TinyStories (bloque 512), lo que supone una mejora del 3,4% respecto al mismo núcleo sin pozos (SO-TS, 5.16) y queda un 11,6% por detrás de un GPT-2 equiparado en tokens y schedule (4.47). Su gemelo de primer orden (FO-b-PM2-TS) obtiene 4.96, por lo que el estudio concluye que la dinámica de segundo orden no aporta ventaja significativa en este régimen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SemSimula: núcleo conservativo con potencial escalar, mecánica lagrangiana, pozos de modo Poisson (2), dinámica de segundo orden, no-transformer, libre de atención |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrenado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (pytorch); repo de 0.3 GB, sin GGUF ni safetensors declarados |
| Dimension del modelo | 384 |
| Numero de capas | 2 |
| Presupuesto de entrenamiento | 315.392.000 tokens (19.250 pasos x 32 x 512) |
| Dataset de entrenamiento | roneneldan/TinyStories |
| Integrador | BAOAB (segundo orden) |
| Métrica de referencia | perplejidad de validación en bloque 512 |

## Arquitectura y entrenamiento

El modelo se construye sobre el núcleo conservativo de SemSimula, que modela la generación de texto como la evolución de un sistema físico con un potencial escalar y dinámica lagrangiana de segundo orden, integrada numéricamente con el esquema BAOAB. La variante PM2 incorpora dos pozos de modo Poisson con potencial gaussiano anisotrópico (anisotropic Gaussian potential), que actúan como atractores en el espacio de estados. El modelo es explícitamente no-transformer y libre de atención, con inferencia de memoria constante, y emplea una formulación de geometría riemanniana con geodésicas y métrica de Jacobi. La etiqueta "l2" indica dos capas y "d384" la dimensión del modelo.

El entrenamiento se realizó en una única sesión sobre exactamente 315.392.000 tokens de TinyStories, con el schedule WSD (warmup-stable-decay) de la escalera durante 16.250 pasos y 3.000 pasos adicionales al learning rate mínimo, replicando la curva de aprendizaje de sus gemelos SO-TS y FO-TS. Ambos gemelos parten del paso 0 con semilla 0, de modo que las evaluaciones están emparejadas paso a paso (correlación de cambios paso a paso de 1.000). El estudio está pre-registrado en el repositorio del autor, con las llamadas TS4 y TS2 confirmadas antes de entrenar el primer brazo. El run reporta 0 activaciones de watchdog, 0 capturas de spikes y el monitor de fuga SCAF limpio en las 4 auditorías.

## Capacidades

- Generación de texto en inglés, orientada a narrativa simple y cuentos cortos por el corpus de entrenamiento (TinyStories).
- Modelado de lenguaje autorregresivo con perplejidad de validación de 4.99 en bloque 512.
- Inferencia de memoria constante gracias a la ausencia de atención y a la formulación conservativa.
- Razonamiento de múltiples pasos no verificado ni declarado por el autor.
- Sin soporte declarado de tool calling ni function calling.
- Sin capacidades de agente ni planificación multi-paso declaradas.
- Monolingüe: únicamente inglés.
- Sin capacidades de visión, audio ni modo thinking.
- Sin cuantizaciones publicadas ni formatos GGUF.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como brazo experimental en estudios controlados que comparan dinámicas de primer y segundo orden con presupuesto de tokens idéntico, gracias a su diseño pre-registrado y a la disponibilidad de su gemelo de primer orden.
- Reproducción de experimentos de física informada en NLP: al emplear integración BAOAB, potencial escalar y geodésicas riemannianas, permite validar si estos formalismos producen mejoras medibles en perplejidad sobre corpus pequeños.
- Estudio de mecanismos de ablation: la inclusión de dos pozos de modo Poisson frente a la variante sin pozos (SO-TS) permite aislar el efecto de los atractores en el espacio de estados, con una diferencia medida del 3,4%.
- Docencia y divulgación sobre modelos de lenguaje no-transformer: su tamaño reducido (384 dimensiones, 2 capas) y su entrenamiento sobre TinyStories lo hacen adecuado para ilustrar conceptos de energía, lagrangianos y dinámica de segundo orden en cursos avanzados.
- Evaluación de inferencia de memoria constante: útil para probar escenarios donde la ventana de contexto crece y el consumo de memoria debe permanecer acotado, aunque el contexto efectivo no está declarado.
- Generación de cuentos cortos y texto narrativo simple en inglés: el corpus TinyStories está diseñado para este dominio y el modelo obtiene una perplejidad baja en él, aunque su calidad fuera de dominio no está evaluada.
- Base para experimentos de escalado de la familia SemSimula: el autor publica variantes sobre OpenWebText y código Python con el mismo diseño, lo que permite estudiar la transferibilidad del hallazgo a otros corpus.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Modelo | Corpus | Orden | Perplejidad validación (bloque 512) | Diferencia vs. segundo orden |
|---|---|---:|---:|---:|
| PM2-TS (este modelo) | TinyStories, 2 pozos | 2.º | 4.99 | referencia |
| FO-b-PM2-TS (gemelo) | TinyStories, 2 pozos | 1.º | 4.96 | −0,5% |
| SO-TS | TinyStories, sin pozos | 2.º | 5.16 | +3,4% |
| FO-b-TS | TinyStories, sin pozos | 1.º | 5.28 | +2,3% |
| GPT-2 equiparado | TinyStories, mismos tokens | transformer | 4.47 | −11,6% (este modelo por detrás) |
| PM2-CODE | Python, 2 pozos | 2.º | 5.71 | referencia |
| FO-b-PM2-CODE | Python, 2 pozos | 1.º | 5.62 | −1,6% |
| PM2-OWT | OpenWebText, 2 pozos | 2.º | 54.71 | referencia |
| FO-b-PM2-OWT | OpenWebText, 2 pozos | 1.º | 53.81 | −1,6% |

Detalle del modelo: perplejidad asentada de 4.99 (media de las evaluaciones en los pasos 18.000, 18.500 y 19.000: 5.06, 4.94 y 4.96); mejor valor de 4.82 en el paso 16.500. La evaluación se realiza sobre los primeros 2 millones de tokens del split de validación de TinyStories. El autor indica que las evaluaciones de TinyStories oscilan aproximadamente ±0,06 entre evaluaciones consecutivas. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,3 GB, lo que sugiere que el modelo cabe holgadamente en cualquier GPU consumer, pero no se declara el número de parámetros.
- GPU recomendadas: no disponible. Por tamaño de repositorio, cualquier GPU con al menos unos pocos GB de VRAM debería ser suficiente.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del repo (0,3 GB) y la dimensión del modelo (384, 2 capas), aunque no se confirma en la model card.
- Opciones de despliegue: no se declaran integraciones con vLLM, llama.cpp, Ollama ni TGI; la librería es PyTorch puro y requiere cargar los pesos con código propio del autor.
- Latencia y throughput estimados: no disponibles. La arquitectura declara inferencia de memoria constante, lo que puede favorecer contextos largos, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Perplejidad (TinyStories) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PM2-TS (este modelo) | SemSimula conservador, 2.º orden, 2 pozos | no disponible (d=384, 2 capas) | no disponible (bloques de 512 en entrenamiento) | 4.99 | cc-by-4.0 | Hugging Face |
| FO-b-PM2-TS | SemSimula conservador, 1.er orden, 2 pozos | no disponible (d=384, 2 capas) | no disponible | 4.96 | cc-by-4.0 | Hugging Face |
| SO-TS | SemSimula conservador, 2.º orden, sin pozos | no disponible (d=384, 2 capas) | no disponible | 5.16 | cc-by-4.0 | Hugging Face |
| GPT-2 equiparado (matched) | Transformer | no disponible | no disponible | 4.47 | no disponible | Hugging Face |

La comparativa se limita a los brazos del propio estudio del autor, ya que no se han identificado modelos externos comparables en la información disponible. Frente al transformer equiparado en tokens y schedule, este modelo queda un 11,6% por detrás en perplejidad.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni para aplicaciones de usuario final; su valor es experimental.
- Dominio muy restringido: entrenado exclusivamente con TinyStories, un corpus de cuentos infantiles sintéticos; el rendimiento fuera de ese dominio no está evaluado y probablemente sea pobre.
- Monolingüe: solo inglés; no se declara soporte de otros idiomas.
- Contexto efectivo limitado: el entrenamiento usa bloques de 512 tokens y no se declara una longitud de contexto extendida.
- Riesgo de alucinación: no evaluado; al ser un modelo pequeño y de dominio estrecho, la generación puede ser incoherente fuera de las narrativas simples.
- Sesgos: no se documentan evaluaciones de sesgo; el corpus TinyStories puede contener sesgos propios de su generación sintética.
- Licencia cc-by-4.0: permite uso comercial con atribución, pero el modelo no está validado para tales fines y el autor no ofrece garantías.
- Sin verificación independiente: los resultados de perplejidad están declarados por el autor y marcados como no verificados en el model-index.
- Sin cuantizaciones publicadas: no hay GGUF ni formatos optimizados, lo que limita el despliegue en herramientas estándar de inferencia.
- Dependencia de código propio: al ser una arquitectura no-transformer, requiere el código del autor para cargar y ejecutar el modelo; no es compatible con pipelines estándar de Hugging Face sin adaptación.
- El estudio concluye que la dinámica de segundo orden no supera a la de primer orden en este régimen, por lo que el interés arquitectónico del modelo es principalmente negativo (evidencia de que la complejidad añadida no compensa).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2
- Gemelo de primer orden (FO-b-PM2-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Variante sin pozos (SO-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2
- Gemelo de primer orden sin pozos (FO-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo
- Gemelo de primer orden sin pozos, FO-b (FO-b-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob
- Variante sobre OpenWebText (PM2-OWT): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2
- Variante sobre OpenWebText, primer orden (FO-b-PM2-OWT): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Variante sobre código Python (SO-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Variante sobre código Python, primer orden (FO-b-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- Variante sobre código Python con pozos (PM2-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- Variante sobre código Python con pozos, primer orden (FO-b-PM2-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob
- GPT-2 equiparado en tokens y schedule: https://huggingface.co/dimitarpg13/semsimula-ladder-ts-d384-gpt2-matched
- Colección del estudio primer vs. segundo orden: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Notas del estudio pre-registrado (First_vs_Second_Order_Series.md): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/First_vs_Second_Order_Series.md
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
