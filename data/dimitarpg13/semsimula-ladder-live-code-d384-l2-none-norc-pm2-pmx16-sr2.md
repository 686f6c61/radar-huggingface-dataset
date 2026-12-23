# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2

## Resumen

`semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2` es un modelo de lenguaje experimental de tipo "conservative language model" desarrollado por el usuario dimitarpg13 dentro del proyecto Semantic Simulation (SemSimula). No es un transformer: carece de bloques de atención y se basa en un núcleo conservativo con potencial escalar, dinámica de segundo orden (tipo lagrangiano, integrador BAOAB) y dos "pozos" de modo Poisson (PM2, con 16 modos), entrenado sobre código Python de CodeParrot.

El modelo forma parte de un estudio de ablación pre-registrado ("ladder study", generación 3) que compara dinámica de primer orden frente a segundo orden con presupuesto de tokens idéntico. Su relevancia es principalmente científica: sirve como punto de control para evaluar si el núcleo conservativo necesita inercia (segundo orden) o si un gemelo de primer orden entrenado igual rinde mejor. En este caso, el modelo de segundo orden alcanza una perplejidad de validación de 5,7113 a bloque 512, mientras que su gemelo de primer orden llega a 5,62, y un GPT-2 emparejado (d=384, L=8) se queda en 4,96.

El repositorio ocupa 0,3 GB y está orientado a investigación, no a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atención; núcleo conservativo con potencial escalar, dinámica de segundo orden, integrador BAOAB, 2 pozos de modo Poisson (PM2, 16 modos), métrica de Jacobi / geodésicas riemannianas |
| Parametros totales | No disponible (dimensión d=384, L=2 según el identificador; recuento total no publicado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (evaluado a bloque 512) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SemSimula "conservative language model": en lugar de la atención estándar de un transformer, emplea un núcleo conservativo derivado de un potencial escalar, con dinámica de segundo orden integrada mediante el esquema BAOAB y una formulación geométrica basada en geodésicas riemannianas y métrica de Jacobi. El identificador indica d=384, L=2, sin bloque de atención ("none"), configuración "norc" y dos pozos de modo Poisson con 16 modos (pm2-pmx16), en modo de segundo orden (sr2).

El entrenamiento se realizó sobre exactamente 315.392.000 tokens de Python de CodeParrot (`codeparrot/codeparrot-clean-train`), en una única sesión de 19.250 pasos (32 × 512 tokens por paso), con el schedule WSD de la escalera durante 16.250 pasos y 3.000 pasos adicionales a la tasa de aprendizaje mínima. Los cuatro modelos de código de la comparación parten del paso 0 con semilla 0 sobre los mismos lotes, de modo que las evaluaciones están emparejadas paso a paso (correlación de cambios entre pasos de 0,987). No se menciona RLHF ni DPO. El estudio está pre-registrado en notas públicas del repositorio `semsimula-paper`.

## Capacidades

- Generación de texto autoregresiva en inglés, orientada específicamente a código Python.
- Modelado de lenguaje con perplejidad de validación de 5,7113 a bloque 512 sobre CodeParrot clean.
- Capacidad de investigación: sirve como brazo de ablación para comparar dinámica de primer y segundo orden y el efecto de los pozos de modo Poisson.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento ("thinking"), visión ni audio.
- Multilingüe: no; solo inglés según la model card.

## Casos de uso

- Estudio de ablación de arquitecturas: el modelo es un brazo experimental para medir el efecto de los pozos de modo Poisson y de la dinámica de segundo orden frente a su gemelo de primer orden (FO-b-PM2-CODE), con evaluaciones emparejadas paso a paso.
- Investigación en modelos basados en energía: permite reproducir y verificar los resultados pre-registrados del estudio "first vs second order" sobre código Python.
- Comparación con transformers emparejados: sirve para cuantificar la brecha frente a un GPT-2 de d=384 y L=8 entrenado con los mismos tokens y schedule (4,96 frente a 5,71, +15,1%).
- Docencia y divulgación de mecánica lagrangiana aplicada a NLP: el modelo ilustra cómo un potencial escalar y un integrador BAOAB pueden sustituir a la atención en un modelo de lenguaje.
- Generación de código experimental en entornos de investigación: puede usarse para muestrear completaciones de Python, aunque su calidad es inferior a la de un transformer emparejado.
- Base para experimentos de escalado de la escalera SemSimula: el checkpoint a 315M tokens permite continuar estudios de profundidad y comparar con los brazos de OpenWebText y TinyStories.

## Benchmarks y rendimiento

| Modelo | Corpus, tokens | Orden | Perplejidad (bloque 512) |
|---|---|---|---|
| PM2-CODE (este modelo) | Python, 315M | Segundo | 5,71 (mejor 5,60 en paso 18.000) |
| FO-b-PM2-CODE | Python, 315M | Primero | 5,62 |
| SO-CODE (sin pozos) | Python, 315M | Segundo | 6,00 |
| FO-b-CODE (sin pozos) | Python, 315M | Primero | 6,55 |
| GPT-2 emparejado (d=384, L=8) | Python, 315M | Transformer | 4,96 |

Datos declarados por el autor (no verificados). La perplejidad asentada de este modelo es la media de las evaluaciones en los pasos 18.000, 18.500 y 19.000 (5,60; 5,73; 5,80). Los pozos mejoran un 4,7% frente a SO-CODE. Frente al GPT-2 emparejado, este modelo queda un 15,1% por detrás (SO-CODE, un 20,9%).

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,3 GB, lo que sugiere un modelo pequeño que probablemente cabe en GPU de consumo, pero no se publica el recuento de parámetros ni la huella de inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la librería declarada es PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tokens de entrenamiento | Perplejidad (bloque 512) | Licencia |
|---|---|---|---|---|
| PM2-CODE (este) | Conservativa, segundo orden, 2 pozos | 315M | 5,71 | CC-BY-4.0 |
| FO-b-PM2-CODE | Conservativa, primer orden, 2 pozos | 315M | 5,62 | CC-BY-4.0 |
| SO-CODE | Conservativa, segundo orden, sin pozos | 315M | 6,00 | CC-BY-4.0 |
| GPT-2 emparejado (d=384, L=8) | Transformer | 315M | 4,96 | No disponible (no publicado en el Hub) |

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para producción ni para tareas generales de generación de código.
- Solo inglés y solo Python; no hay soporte multilingüe documentado.
- Perplejidad un 15,1% peor que un GPT-2 emparejado del mismo presupuesto de tokens.
- Su gemelo de primer orden (FO-b-PM2-CODE) obtiene mejor perplejidad (5,62 frente a 5,71), lo que cuestiona la necesidad de la dinámica de segundo orden en este régimen.
- Riesgo de alucinación no evaluado; no hay benchmarks de exactitud funcional de código (HumanEval, MBPP).
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no está validado para ello.
- No se documentan cuantizaciones ni formatos de despliegue estándar (GGUF, safetensors), lo que dificulta su integración en stacks habituales.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- Gemelo de primer orden: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob
- SO-CODE (sin pozos): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- FO-b-CODE (sin pozos): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- Colección first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Notas de pre-registro: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Set_First_vs_Second_Order.md
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validación: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
