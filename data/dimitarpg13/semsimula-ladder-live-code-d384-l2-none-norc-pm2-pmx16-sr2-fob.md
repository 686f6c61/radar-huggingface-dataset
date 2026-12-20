# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob

## Resumen

`semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob` es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face `dimitarpg13`, perteneciente a la familia SemSimula (Semantic Simulation). Se trata de un modelo de lenguaje conservativo (energy-based, no transformer y sin atención) entrenado específicamente sobre código Python del dataset CodeParrot, con una arquitectura de potencial escalar y mecánica lagrangiana que sustituye la atención por dinámicas de gradiente. El modelo tiene una dimensión de representación d=384, dos capas (L=2) y dos "pozos de modo de Poisson" (PM2) con 16 modos (PMX16).

Este checkpoint concreto es el brazo de primer orden (FO-b, *first-order*) del par experimental PM2-CODE, entrenado como un flujo de gradiente de primer orden verdadero, sin velocidad ni inercia, frente a su gemelo de segundo orden (SR2). La pregunta de investigación es si el núcleo conservativo de SemSimula necesita dinámicas de segundo orden o si un modelo de primer orden entrenado de la misma forma rinde igual. El resultado declarado por el autor es que este modelo de primer orden supera a su gemelo de segundo orden en un 1,6% en perplejidad de validación sobre código (5,62 frente a 5,71).

El modelo es relevante como estudio de ablación de mecanismos pre-registrado, con presupuesto de tokens emparejado (315,4M tokens) y comparaciones paso a paso con sus pares. No es un modelo de producción: es una pieza de una escalera experimental (ladder study) que explora alternativas a la arquitectura transformer con inferencia de memoria constante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SemSimula, modelo de lenguaje conservativo no transformer, sin atención, basado en potencial escalar y mecánica lagrangiana (flujo de gradiente de primer orden, FO-b) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch; formato de fichero no especificado) |

## Arquitectura y entrenamiento

El modelo pertenece a la generación 3 de la familia SemSimula y se describe como un modelo de lenguaje conservativo (*conservative-language-model*) con potencial escalar, informado por física (*physics-informed*) y basado en mecánica lagrangiana. No es un transformer ni usa atención: la arquitectura es *attention-free* y de memoria constante en inferencia. Incorpora "pozos de modo de Poisson" (Poisson-mode registers): en esta variante hay dos pozos (PM2) con 16 modos (PMX16), con un potencial gaussiano anisotrópico y un integrador BAOAB (CfC) sobre geometría riemanniana con geodésicas de Jacobi. En esta variante concreta, el modelo se entrena como un flujo de gradiente de primer orden verdadero (FO-b): el muelle congelado de los pozos y los modos rígidos se relajan exactamente, sin velocidad en ningún punto.

El entrenamiento se realizó sobre exactamente 315.392.000 tokens de Python de CodeParrot (19.250 pasos × 32 × 512) en una sola sesión, con el esquema WSD de la escalera durante 16.250 pasos y 3.000 pasos adicionales a la tasa de aprendizaje mínima. Los cuatro modelos de código de la escalera parten del paso 0 con semilla 0 y los mismos lotes, de modo que las evaluaciones están emparejadas en cada paso (la correlación de cambios paso a paso de este par es de 0,987). La evaluación de perplejidad se hace a bloque 512 sobre los primeros 2M tokens de los ficheros de validación de CodeParrot, con división a nivel de fichero.

## Capacidades

- Generación de texto en inglés, orientada específicamente a código Python.
- Modelado de lenguaje autoregresivo con perplejidad de validación de 5,62 en CodeParrot clean (bloque 512).
- Inferencia de memoria constante gracias a la ausencia de atención (arquitectura *attention-free*).
- No se declara soporte de tool calling, function calling ni agentes.
- No se declara modo de razonamiento (*thinking*) ni capacidades de visión o audio.
- Capacidad multilingüe limitada al inglés según la model card.
- Capacidad de código: entrenado exclusivamente sobre Python de CodeParrot.

## Casos de uso

- Estudio de ablación de mecanismos: el modelo sirve como brazo de primer orden en un experimento pre-registrado que compara dinámicas de primer y segundo orden en el núcleo conservativo de SemSimula. Se usaría para reproducir la comparación emparejada paso a paso con su gemelo SR2 (5,62 frente a 5,71).
- Investigación en arquitecturas alternativas al transformer: permite evaluar si un modelo sin atención y de memoria constante puede aproximarse a un GPT-2 emparejado (d=384, L=8) en modelado de código, donde este modelo queda un 13,3% por detrás (4,96 del GPT-2 frente a 5,62).
- Validación de la hipótesis de los pozos de Poisson: comparar este modelo con su variante sin pozos (FO-b-CODE, 6,55) para medir el efecto de los pozos en primer orden, declarado como una mejora del 14,2%.
- Reproducción de experimentos pre-registrados: el modelo acompaña a notas de pre-registro (CODE3, CODE4) que permiten verificar predicciones hechas antes del entrenamiento.
- Línea base para estudios de escalera (*ladder study*): sirve como punto de referencia de 315M tokens en la escalera de modelos SemSimula sobre código.
- Investigación en modelos informados por física: útil para quienes estudian integradores BAOAB, potenciales gaussianos anisotrópicos y geodésicas de Jacobi aplicados a modelado de lenguaje.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Modelo | Corpus, tokens | Perplejidad validación (bloque 512) | Primer orden frente a segundo orden |
|---|---|---|---|
| SR2 (OpenWebText, sin pozos) | 532,5M | 58,32 | — |
| FO-b-OWT (OpenWebText, sin pozos) | 532,5M | 61,16 | +4,9% |
| PM2-PMX16 (OpenWebText, 2 pozos) | 532,5M | 54,71 | — |
| FO-b-PM2-PMX16 (OpenWebText, 2 pozos) | 532,5M | 53,81 | −1,6% |
| SO-TS (TinyStories, sin pozos) | 315M | 5,16 | — |
| FO-b-TS (TinyStories, sin pozos) | 315M | 5,28 | +2,3% |
| PM2-TS (TinyStories, 2 pozos) | 315M | 4,99 | — |
| FO-b-PM2-TS (TinyStories, 2 pozos) | 315M | 4,96 | −0,5% |
| SO-CODE (Python, sin pozos) | 315M | 6,00 | — |
| FO-b-CODE (Python, sin pozos) | 315M | 6,55 | +9,2% |
| PM2-CODE (Python, 2 pozos) | 315M | 5,71 | — |
| **Este modelo: FO-b-PM2-CODE (Python, 2 pozos)** | 315M | **5,62** | **−1,6%** |

Notas del autor: perplejidad asentada de 5,62 (media de las evaluaciones en los pasos 18.000, 18.500 y 19.000: 5,52, 5,63, 5,71); mejor valor 5,52 en el paso 18.000. Frente al mismo modelo sin pozos (FO-b-CODE, 6,55), los pozos suponen una mejora del 14,2%. Frente a un GPT-2 emparejado (d=384, L=8) entrenado con los mismos tokens y esquema, que se asienta en 4,96, este modelo queda un 13,3% por detrás (SO-CODE queda un 20,9% por detrás). El GPT-2 emparejado no está publicado en el Hub.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,3 GB, lo que sugiere que el checkpoint cabe holgadamente en GPU de consumo, pero no se publican cifras de VRAM.
- GPU recomendadas: no disponible. Dado el tamaño del repositorio (0,3 GB), es plausible que quepa en GPU de consumo como RTX 4090, pero el autor no lo confirma.
- Opciones de despliegue: no disponible. La librería declarada es PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La arquitectura se describe como de memoria constante en inferencia, pero no se publican medidas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Perplejidad (CodeParrot valid, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (FO-b-PM2-CODE) | SemSimula, primer orden, 2 pozos | no disponible | no disponible | 5,62 | CC-BY-4.0 | Hugging Face |
| PM2-CODE (SR2) | SemSimula, segundo orden, 2 pozos | no disponible | no disponible | 5,71 | CC-BY-4.0 | Hugging Face |
| FO-b-CODE | SemSimula, primer orden, sin pozos | no disponible | no disponible | 6,55 | CC-BY-4.0 | Hugging Face |
| SO-CODE | SemSimula, segundo orden, sin pozos | no disponible | no disponible | 6,00 | CC-BY-4.0 | Hugging Face |
| GPT-2 emparejado (d=384, L=8) | Transformer | no disponible | no disponible | 4,96 | no disponible | No publicado en el Hub |

## Limitaciones y advertencias

- Es un modelo de investigación, no un modelo de producción: forma parte de un estudio de ablación pre-registrado y no se ha validado para uso comercial ni para despliegue real.
- Entrenado únicamente sobre Python de CodeParrot (315M tokens); su rendimiento fuera de ese dominio no está caracterizado.
- Solo soporta inglés según la model card.
- La perplejidad de validación (5,62) es peor que la de un GPT-2 emparejado (4,96), un 13,3% por detrás.
- Riesgo de alucinación: no se han publicado evaluaciones de generación, corrección de código ni tasas de alucinación; solo se reporta perplejidad.
- Sesgos conocidos: no disponible. No se documentan análisis de sesgo.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero el modelo es un artefacto de investigación sin garantías.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).
- La arquitectura no es transformer y no es compatible con el ecosistema estándar de despliegue (vLLM, TGI) sin adaptaciones; no se documentan herramientas de inferencia específicas.
- No se publican el número de parámetros totales ni la longitud de contexto máxima.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Colección first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Gemelo de segundo orden PM2-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- Variante sin pozos FO-b-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- Variante sin pozos SO-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Notas de pre-registro (Code_Set_First_vs_Second_Order.md): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Set_First_vs_Second_Order.md
- Dataset CodeParrot clean train: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset CodeParrot clean valid: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
