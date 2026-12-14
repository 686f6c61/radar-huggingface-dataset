# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob

## Resumen

`semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob` es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro del programa Semantic Simulation (SemSimula), una línea de trabajo que explora modelos de lenguaje conservativos basados en mecánica lagrangiana en lugar de la atención transformer. Este checkpoint concreto es la variante de primer orden (FO-b, "first-order") de un par experimental entrenado sobre código Python, y su propósito no es el uso en producción sino la ablación controlada de un mecanismo: comparar si la dinámica de segundo orden (con velocidad e inercia) del núcleo conservativo aporta algo frente a un flujo de gradiente estrictamente de primer orden.

El modelo tiene 384 dimensiones de estado (d=384) y 2 capas (L=2), se entrenó sobre exactamente 315.392.000 tokens de CodeParrot con un presupuesto de tokens idéntico al de su gemelo de segundo orden, y solo soporta inglés (en la práctica, código Python). Su resultado principal es una perplejidad de validación de 6,5487 en bloques de 512 tokens sobre los primeros 2M tokens de validación de CodeParrot, un 9,2% por detrás de su gemelo de segundo orden (6,00) y un 32,0% por detrás de un GPT-2 de referencia con d=384 y L=8 entrenado con los mismos tokens y el mismo schedule (4,96).

Es relevante ahora porque forma parte de un estudio pre-registrado de ablación de mecanismos ("ladder study") con predicciones escritas antes de entrenar, y porque cuantifica con precisión dónde se pierde el rendimiento: el déficit se concentra en identificadores y crece con la distancia a su aparición previa. Es un artefacto de investigación reproducible, no un modelo listo para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no transformer, sin atención, derivado de mecánica lagrangiana con potencial gaussiano anisotrópico; variante de primer orden (flujo de gradiente verdadero, sin velocidad) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado en bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (entrenado sobre código Python) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (repo de 0,3 GB); no se indica safetensors ni GGUF |
| Dimension del estado | d = 384 |
| Capas | L = 2 |
| Tokens de entrenamiento | 315.392.000 (19.250 pasos × 32 × 512) |
| Dataset | codeparrot/codeparrot-clean-train y codeparrot/codeparrot-clean-valid |
| Integrador / esquema | BAOAB, potencial gaussiano anisotrópico, formulación de espacio de Fock (parFLM) |
| Memoria de inferencia | constante (constant-memory-inference, según tags del autor) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SemSimula, que sustituye la atención por un núcleo conservativo: el estado se propaga siguiendo una dinámica derivada de un potencial escalar (gaussiano anisotrópico) sobre una geometría riemanniana con métrica de Jacobi, integrada numéricamente con el esquema BAOAB. Esta variante concreta es la rama "first-order" (sufijo `fob`): los modos rígidos se relajan exactamente y no existe variable de velocidad en ningún punto del cálculo, de modo que el modelo se comporta como un flujo de gradiente puro. La ablación compara esta formulación con la de segundo orden sobre exactamente los mismos datos, el mismo seed (0) y los mismos lotes por paso, lo que permite un emparejamiento paso a paso.

El entrenamiento consumió 315.392.000 tokens en una única sesión de 5,65 horas y 19.250 pasos: el schedule WSD del estudio durante 16.250 pasos y después 3.000 pasos a la tasa de aprendizaje suelo, con la curva de learning rate de TinyStories. El corpus es Python con cada nivel de indentación de cuatro espacios codificado como un tabulador. El run se registró como saludable: 0 activaciones del watchdog, norma de gradiente mediana de 0,67 y máxima de 1,83 (en warmup), monitor de fuga SCAF limpio en las 4 auditorías y sonda de fuga entrenada limpia en el paso 10.000. Las predicciones CODE1 y CODE2 se registraron por escrito antes de entrenar y ambas se cumplieron.

## Capacidades

- Generación de texto y código Python autorregresiva, en modo `text-generation`.
- Modelado de lenguaje a nivel de token con perplejidad medible en bloques de 512.
- Recuperación de identificadores a distancia: el modelo localiza ocurrencias previas de un identificador igual de bien que su gemelo de segundo orden, pero obtiene menos rendimiento de ellas.
- Inferencia con memoria constante, según la formulación del autor (sin caché KV de atención al uso).
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de modo de razonamiento extendido, visión ni audio.
- Multilingüismo: únicamente inglés/código; no se declaran otras lenguas.
- No se documentan capacidades de matemáticas, instrucción ni alineación por RLHF/DPO.

## Casos de uso

- Ablación de mecanismos en investigación: servir como brazo de control de primer orden frente a su gemelo de segundo orden para aislar el efecto de la inercia en el núcleo conservativo, con lotes emparejados y comparación paso a paso.
- Estudio de la longitud de contexto efectiva en código: analizar cómo decae la perplejidad en función de la distancia entre un identificador y su definición previa, aprovechando que el autor documenta que el déficit se concentra exactamente ahí.
- Reproducibilidad de estudios pre-registrados: validar las predicciones CODE1 y CODE2 con un checkpoint público de 0,3 GB que se puede descargar y reevaluar sin infraestructura especial.
- Investigación sobre alternativas a la atención: medir el coste en calidad de prescindir de atención y de dinámica de segundo orden en un dominio estructurado como Python, frente a un GPT-2 de referencia con los mismos tokens.
- Docencia y divulgación: ilustrar con un modelo pequeño y rápido de entrenar (5,65 h en una sesión) conceptos de modelos conservativos, integradores simplécticos y geometría riemanniana aplicada al lenguaje.
- Pruebas de infraestructura de evaluación: usar el checkpoint como carga ligera para validar pipelines de evaluación de perplejidad sobre CodeParrot con ventanas de 512 tokens.
- No se recomienda su uso en atención al cliente, generación de código en producción ni ningún escenario que requiera instrucciones, tool calling o calidad cercana a un transformer del mismo tamaño.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Perplejidad de validación, bloque 512, asentada (media de las evaluaciones en pasos 18.000, 18.500 y 19.000) | 6,5487 |
| Mejor perplejidad observada (paso 18.000) | 6,43 |
| Evaluaciones individuales (pasos 18.000 / 18.500 / 19.000) | 6,43 / 6,57 / 6,65 |
| Dataset de evaluación | CodeParrot clean (Python), split validation, primeros 2M tokens, split a nivel de fichero |

Comparación dentro del estudio (perplejidad de validación, mismo presupuesto de tokens):

| Par | Segundo orden | Primer orden | Diferencia del primer orden |
|---|---:|---:|---:|
| OpenWebText, sin pozos (532,5M tokens) | 58,32 | 61,16 | +4,9% |
| TinyStories, FO-b, sin pozos (315M tokens) | 5,16 | 5,28 | +2,3% |
| Python, FO-b, sin pozos (315M tokens) | 6,00 | 6,55 | +9,2% |
| Python, con 2 pozos de modo Poisson (315M tokens) | 5,71 | 5,62 | −1,6% |

Otras referencias declaradas por el autor: un GPT-2 emparejado (d=384, L=8) entrenado con los mismos tokens y schedule se asienta en 4,96, por lo que este modelo queda un 32,0% por detrás (su gemelo, un 20,9%). La comparación emparejada por paso da +9,1% a +9,5% en las últimas siete evaluaciones (pasos 16.000–19.000, correlación entre brazos de 0,996), y el modelo es peor en el 98% de 512 ventanas de validación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo completo ocupa 0,3 GB, por lo que los pesos en fp32 caben holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño del repositorio y la formulación de memoria constante.
- Opciones de despliegue: al ser un modelo PyTorch no transformer, no es compatible con vLLM, TGI ni llama.cpp/Ollama de forma estándar; el despliegue requiere el código del proyecto SemSimula y ejecución directa en PyTorch.
- Latencia y throughput: no disponibles. El autor solo reporta coste de entrenamiento (19.250 pasos en 5,65 h en una sesión), no métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad en Python (bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (FO-b-CODE) | no disponible (d=384, L=2) | no disponible | 6,55 | CC BY 4.0 | Hugging Face |
| SO-CODE (gemelo de segundo orden) | no disponible (d=384, L=2) | no disponible | 6,00 | CC BY 4.0 | Hugging Face |
| FO-b-PM2-CODE (con 2 pozos) | no disponible (d=384, L=2) | no disponible | 5,62 | CC BY 4.0 | Hugging Face |
| GPT-2 emparejado (d=384, L=8) | no disponible | no disponible | 4,96 | no disponible | No publicado en el Hub según el autor |

La comparación relevante es interna al estudio: mismo corpus, mismos tokens, mismo seed y mismos lotes. Frente a modelos de código convencionales de tamaño pequeño (por ejemplo, variantes de CodeParrot o GPT-2 small), no hay datos comparables publicados en la información disponible.

## Limitaciones y advertencias

- Artefacto de investigación: no está entrenado para seguir instrucciones ni para uso conversacional; su única tarea declarada es `text-generation` sobre código Python.
- Calidad muy por debajo de un transformer del mismo presupuesto: un 32,0% peor en perplejidad que un GPT-2 emparejado, y peor en el 98% de las ventanas de validación frente a su gemelo.
- El autor reconoce que ambas ramas fallan por la letra la comprobación de asentamiento (−0,020 y −0,023 nats en los últimos 3.000 pasos frente a una dispersión residual de 0,015), aunque la brecha emparejada apenas se mueve (0,003 nats).
- Sesgos conocidos: no documentados; al entrenarse solo con CodeParrot, hereda los sesgos y la distribución de ese corpus (código público de GitHub, predominantemente en inglés).
- Riesgo de alucinación: alto en cualquier uso generativo fuera del dominio; el modelo no tiene alineación ni filtros.
- Limitaciones de idioma: solo inglés/código; no se declara soporte de castellano ni de otras lenguas.
- Longitud de contexto: no se especifica una ventana máxima; las evaluaciones se hacen en bloques de 512 y el comportamiento más allá no está documentado.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero el modelo no es apto para producción por calidad y por falta de soporte de tooling estándar.
- Incompatibilidad con el ecosistema de inferencia habitual (vLLM, llama.cpp, Ollama, TGI): requiere el código propio del proyecto.
- Los resultados de benchmarks son declarados por el autor y están marcados como no verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- Gemelo de segundo orden (SO-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Variante con dos pozos de modo Poisson (PM2-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- Variante de primer orden con dos pozos (FO-b-PM2-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Par de OpenWebText (SR2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Par de OpenWebText de primer orden (FO-b-OWT): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob
- Par de TinyStories (SO-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2
- Par de TinyStories de primer orden (FO-b-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob
- Colección first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Nota de pre-registro del estudio en código: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Set_First_vs_Second_Order.md
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validación: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
