# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob

## Resumen

`semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob` es un modelo de lenguaje experimental de la familia Semantic Simulation (SemSimula), desarrollado por el usuario `dimitarpg13`, que implementa un núcleo conservativo de primer orden (denominado FO-b) entrenado sobre código Python del corpus CodeParrot. No es un transformer: carece de bloques de atención y se basa en mecánica lagrangiana, potencial escalar y geometría riemanniana, con dinámica de gradiente de primer orden en lugar de segundo orden (sin velocidad ni inercia). El modelo forma parte de un estudio emparejado pre-registrado de tipo "ladder" que compara variantes de primer y segundo orden con el mismo presupuesto de tokens.

Con 315.392.000 tokens de entrenamiento exactos (19.250 pasos × 32 × 512) en una única sesión y una ventana de bloque de 512 tokens, el modelo alcanza una perplejidad de validación asentada de 6,5487 en CodeParrot clean. Su relevancia es fundamentalmente investigadora: sirve como ablación controlada para medir cuánto aporta la dinámica de segundo orden en modelos conservativos y cómo varía esa contribución según el corpus (TinyStories, OpenWebText, código Python) y la presencia de "pozos" de modo Poisson.

El resultado principal del estudio es que, sin pozos, el modelo de primer orden queda un 9,2 % por detrás de su gemelo de segundo orden en código (6,55 frente a 6,00), la mayor brecha de todos los corpus evaluados, y que esa pérdida se concentra en la recuperación de identificadores lejanos. El modelo está publicado con licencia CC-BY-4.0 en formato PyTorch nativo y en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo conservativo de primer orden (FO-b) basado en mecánica lagrangiana y potencial escalar anisótropo gaussiano, sin bloques de atención (no transformer) |
| Parametros totales | No disponible (la nomenclatura `d384-l2` sugiere dimensión 384 y 2 capas, sin cifra oficial de parámetros) |
| Parametros activos | No aplica (no es un MoE) |
| Longitud de contexto | 512 tokens (bloque de entrenamiento y evaluación) |
| Tipos de cuantizacion | No disponible (pesos PyTorch nativos; sin versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | Ingles |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (repositorio de 0,3 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la generación 3 del proyecto SemSimula y se enmarca en el subestudio "first-vs-second-order", que compara dos variantes de la misma arquitectura: una con dinámica de segundo orden (SR2) y otra con flujo de gradiente de primer orden verdadero (FO-b, este modelo), en la que los modos rígidos se relajan de forma exacta y no existe variable de velocidad. La arquitectura emplea un potencial escalar con forma gaussiana anisótropa, integración tipo BAOAB (cfC) y formulación en espacio de Fock (`parflm`), descrita con detalle en el repositorio GitHub del proyecto. No hay bloques de atención convencionales, por lo que no es directamente comparable en coste computacional a un transformer.

El entrenamiento se realizó en una única sesión sobre exactamente 315.392.000 tokens (19.250 pasos × 32 × 512), empleando CodeParrot clean train con cada nivel de indentación de cuatro espacios convertido en una tabulación. El esquema de learning rate sigue la curva WSD del proyecto (16.250 pasos de warmup/decay y 3.000 pasos finales al learning rate mínimo), idéntica a la usada en las variantes de TinyStories. El gemelo de segundo orden parte del mismo seed 0 y de los mismos lotes, lo que permite una comparación emparejada por paso. No se indica el uso de RLHF ni DPO. La evaluación se realiza sobre los primeros 2 millones de tokens, a bloque 512, y la división train/valid es a nivel de fichero para evitar solapamiento.

## Capacidades

- Generación de texto autoregresiva sobre código Python (corpus CodeParrot) y texto general en inglés (corpus OpenWebText y TinyStories dentro del mismo estudio).
- Capacidad de modelado de dependencias largas dentro de la ventana de 512 tokens, con especial interés en recuperación de identificadores lejanos (el autor señala que el modelo localiza esas apariciones igual de bien que su gemelo de segundo orden, pero hace menos con ellas).
- No dispone de atención ni de mecanismos de tool calling, function calling o uso de agentes.
- Soporte multilingüe: limitado a inglés (`en`).
- Sin capacidades de visión, audio, razonamiento multi-paso o modo de pensamiento (thinking mode): es un modelo puramente de simulación semántica conservativa.
- Capacidades especiales de investigación: ablación controlada de primer orden frente a segundo orden, estudio pre-registrado, repetición exacta del presupuesto de tokens y comparación con pozos de modo Poisson (`pm2`).

## Casos de uso

- Investigación reproducible sobre dinámica conservativa: sirve como referencia de primer orden en estudios comparativos con su gemelo SR2 sobre código Python, con los mismos tokens y el mismo schedule, para aislar el efecto de la dinámica de segundo orden.
- Ablación de mecanismos no atencionales: uso como línea base en trabajos que exploran arquitecturas physics-informed alternativas a los transformers (energía, potencial escalar, lagrangiano).
- Benchmark científico de perplejidad a bloque 512: útil para validar implementaciones de modelos conservativos y reproducir la cifra de 6,55 frente al gemelo de segundo orden 6,00.
- Estudio de recuperación de identificadores en código: al ser Python, permite analizar si las dependencias lejanas entre variables se capturan mejor con dinámicas de orden superior, como sugiere el patrón de pérdidas descrito por el autor.
- Enseñanza y divulgación de mecánica lagrangiana aplicada a IA: ejemplo concreto de integración BAOAB, espacio de Fock y potencial gaussiano anisótropo publicado con guion de entrenamiento y particiones controladas.
- Análisis de sensibilidad a pozos de modo Poisson: se puede reproducir la variante con pozos (`pm2-pmx16-sr2-fob`, disponible en la colección) y estudiar cómo cambia la brecha de rendimiento, que en ese caso se invierte a favor del primer orden (−1,6 %).
- Evaluación de escalado con más tokens: el modelo se puede contrastar con la variante entrenada con 2,13 mil millones de tokens (`FO-b-2B`), que reduce la brecha a +2,6 %, para estudiar la relación entre orden de la dinámica y presupuesto de entrenamiento.
- Reproducibilidad de experimentos pre-registrados: al estar disponible la notebook MS5 en el repositorio del proyecto, se pueden verificar hipótesis y comparar con GPT-2 de d=384 y L=8 (perplejidad 4,96, aún no en el Hub).

## Benchmarks y rendimiento

| Modelo | Corpus | Tokens | Perplejidad | Brecha frente a segundo orden |
|---|---|---|---|---|
| SO-CODE (segundo orden, gemelo) | Python, CodeParrot clean | 315,392 M | 6,00 | — |
| **FO-b-CODE (este modelo)** | Python, CodeParrot clean | 315,392 M | **6,55** (asentada; mejor 6,43 en paso 18.000) | +9,2 % |
| FO-b-PM2-CODE (con 2 pozos Poisson) | Python, CodeParrot clean | 315,392 M | 5,62 | −1,6 % (a favor del primer orden) |
| FO-b-TS (primer orden) | TinyStories | 315 M | 5,28 | +2,3 % |
| FO-b-OWT (primer orden) | OpenWebText | 532,5 M | 61,16 | +4,9 % |
| FO-b-2B (primer orden, más tokens) | OpenWebText | 2,13 B | 49,84 | +2,6 % |
| GPT-2 matched (d=384, L=8) | CodeParrot clean | — | 4,96 | +32,0 % |

Notas del autor: el valor asentado es la media de las evaluaciones a pasos 18.000, 18.500 y 19.000 (6,43, 6,57 y 6,65); el resultado está emparejado por paso (+9,1 % a +9,5 % en las siete evaluaciones finales) y FO-b-CODE es peor en el 98 % de las 512 ventanas de validación. El modelo GPT-2 de referencia no está aún publicado en el Hub.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 0,3 GB de repositorio en pesos PyTorch en punto flotante (probablemente fp32 o bf16), es esperable que un modelo de dimensiones d=384 y L=2 ocupe del orden de cientos de megabytes en memoria, aunque la cifra exacta no está publicada.
- GPU recomendadas: una GPU consumer con al menos 4-8 GB de VRAM debería bastar para inferencia; no hay requisitos oficiales publicados.
- Cabe en GPU consumer: previsiblemente en tarjetas tipo RTX 3060, RTX 4060, RTX 4070, RTX 4090, así como en Apple Silicon, al ser un modelo pequeño sin atención densa.
- Opciones de despliegue: la model card indica únicamente PyTorch (`library_name: pytorch`); no hay versiones GGUF, Ollama, vLLM ni TGI publicadas. Al no ser un transformer, vLLM y TGI no son compatibles sin integración específica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño / datos | Contexto | Perplejidad (código) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FO-b-CODE (este) | Conservativo de primer orden | d=384, L=2; 315 M tokens | 512 | 6,55 | CC-BY-4.0 | Hub |
| SR2 FO-b-CODE (gemelo) | Conservativo de segundo orden | d=384, L=2; 315 M tokens | 512 | 6,00 | CC-BY-4.0 | Hub (`semsimula-ladder-live-code-d384-l2-none-norc-sr2`) |
| GPT-2 matched | Transformer | d=384, L=8; mismos tokens | 512 | 4,96 | No disponible | No publicado en el Hub según el autor |
| FO-b-PM2-CODE | Conservativo de primer orden con pozos | d=384, L=2; 315 M tokens | 512 | 5,62 | CC-BY-4.0 | Hub (`...-pm2-pmx16-sr2-fob`) |
| FO-b-2B | Conservativo de primer orden | 2,13 B tokens (OpenWebText) | 512 | 49,84 (OWT) | CC-BY-4.0 | Hub (`...-fob-2b`) |

## Limitaciones y advertencias

- Ventana de contexto muy limitada (512 tokens), lo que impide usos en producción que requieran contexto largo o conversaciones multi-turno extensas.
- Solo inglés y solo código Python como dominio principal; no hay capacidades multilingües ni de otros lenguajes de programación.
- Riesgo de alucinación alto en generación libre: ha sido entrenado como modelo de lenguaje de investigación, no como asistente ajustado; no dispone de RLHF, DPO ni alineación de seguridad.
- Brecha de rendimiento significativa frente a su gemelo de segundo orden (+9,2 % de perplejidad) y frente a GPT-2 matched (+32,0 %); por tanto, no es la mejor variante del propio estudio para producción dentro de código.
- No es un transformer: la ausencia de atención y los mecanismos de integración BAOAB implican incompatibilidad con la mayor parte del ecosistema de inferencia acelerada (vLLM, TGI, llama.cpp, Ollama) y sin garantías de rendimiento comparable.
- No se han publicado resultados de benchmarks de tareas downstream (HumanEval, MBPP, MMLU, GSM8K); la única métrica es perplejidad a bloque 512.
- Uso comercial: la licencia CC-BY-4.0 lo permite, pero los datos y el código de entrenamiento provienen de CodeParrot Clean; conviene verificar las condiciones de la fuente original antes de redistribuir pesos en productos.
- Sesgos: no se documenta ningún análisis de sesgo o toxicidad del modelo ni de los datos de entrenamiento.
- Pre-registro: el autor indica que parte de los experimentos son pre-registrados (MS5) y que algunos modelos de la colección no están aún publicados en el Hub, por lo que la reproducibilidad completa depende del repositorio GitHub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- Gemelo de segundo orden (SO-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Variante con dos pozos Poisson (PM2-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- Variante FO-b con pozos Poisson: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Variantes de OpenWebText: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2 y https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob
- Variantes de TinyStories: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2 y https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob
- Variantes con 2,13 B tokens: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-2b y https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob-2b
- Colección First-vs-Second-Order (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Nota pre-registrada MS5: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Set_First_vs_Second_Order.md
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Dataset CodeParrot clean: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train y https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
