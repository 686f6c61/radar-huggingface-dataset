# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2

## Resumen

semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2 (abreviado PM2-CODE) es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro del proyecto Semantic Simulation. No es un transformer: se trata de un modelo de lenguaje conservativo basado en un potencial escalar y en mecánica lagrangiana, con dinámica de segundo orden y sin mecanismo de atención. Está entrenado exclusivamente sobre código Python del corpus CodeParrot clean y forma parte de un estudio pre-registrado (generación 3, "first vs second order") que compara pares de modelos idénticos salvo por el orden de la dinámica.

El modelo tiene dimensión d=384 y L=2 capas, con dos "pozos" de modo Poisson (PM2) y 16 registros de modo (PMX16). Se entrenó sobre exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) en una única sesión con schedule WSD. Su resultado principal es una perplejidad de validación de 5,7113 en el bloque 512 sobre los primeros 2M tokens de validación de CodeParrot, lo que supone una mejora del 4,7% frente a su gemelo sin pozos (SO-CODE, 6,00).

La relevancia es fundamentalmente de investigación: explora si la dinámica de segundo orden (con velocidad e inercia) aporta ventajas frente a la de primer orden en un núcleo conservativo, y si los pozos de potencial ayudan según el corpus. En código, los pozos ayudan y el gemelo de primer orden (FO-b-PM2-CODE, 5,62) supera ligeramente a este modelo. No es un modelo pensado para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo (no transformer, sin atención), potencial escalar con 2 pozos de modo Poisson, dinámica de segundo orden, geometría riemanniana (métrica de Jacobi) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado a bloque 512) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (pytorch); tamaño del repo 0,3 GB |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Semantic Simulation y se describe como "conservative-language-model": un núcleo conservativo con un potencial escalar, dinámica de segundo orden (posición y velocidad, con inercia) e integración mediante BAOAB, con formulación en espacio de Fock y potencial gaussiano anisotrópico. Incorpora dos pozos de modo Poisson (PM2) y 16 registros de modo (PMX16). La inferencia es de memoria constante por no usar atención. La configuración indica d=384, L=2 y ausencia de "rc" (norc) en la variante.

El entrenamiento se realizó sobre exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) en una sola sesión, con el schedule WSD de la escalera durante 16.250 pasos y después 3.000 pasos a la tasa de aprendizaje mínima. Los cuatro modelos de código parten del paso 0 con semilla 0 sobre los mismos lotes, de modo que las evaluaciones están emparejadas por paso (correlación de cambios paso a paso de 0,987 con su gemelo). El corpus es CodeParrot clean (Python) con split a nivel de fichero. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto autoregresiva orientada a código Python.
- Modelado de lenguaje y estimación de perplejidad sobre código.
- Inferencia de memoria constante gracias a la ausencia de atención.
- Entrenamiento y evaluación con dinámica de segundo orden (velocidad e inercia) sobre potencial conservativo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: solo inglés declarado; el corpus es código Python.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: sirve como punto de comparación controlado frente a un GPT-2 emparejado (d=384, L=8) sobre los mismos tokens y schedule, para medir la brecha de perplejidad (+15,1% en este caso).
- Estudio de ablación de mecanismos: permite aislar el efecto de los pozos de potencial (PM2) comparando con SO-CODE sin pozos (−4,7%) y con el gemelo de primer orden.
- Reproducción de experimentos pre-registrados: las predicciones CODE3 y CODE4 están documentadas antes del entrenamiento, lo que facilita la verificación de hipótesis.
- Modelado de código a pequeña escala: útil para estudiar distribuciones de código Python con un modelo de 315M tokens de entrenamiento y perplejidad 5,71 a bloque 512.
- Docencia y divulgación: ejemplo didáctico de modelo sin atención con memoria constante en inferencia.
- Prototipado de dinámicas físicas en NLP: base para explorar integradores BAOAB y geometría riemanniana en modelos de lenguaje.
- No se recomienda su uso en atención al cliente, generación de código en producción ni pipelines de CI/CD, dado que es un artefacto de investigación sin validación operativa.

## Benchmarks y rendimiento

| Modelo | Corpus | Orden | Perplejidad (bloque 512) |
|---|---|---:|---:|
| PM2-CODE (este modelo) | Python, 315M tokens | 2.º | 5,7113 |
| FO-b-PM2-CODE | Python, 315M tokens | 1.º | 5,62 |
| SO-CODE (sin pozos) | Python, 315M tokens | 2.º | 6,00 |
| FO-b-CODE (sin pozos) | Python, 315M tokens | 1.º | 6,55 |
| GPT-2 emparejado (d=384, L=8) | Python, mismos tokens | transformer | 4,96 |

El valor 5,7113 es la media de las evaluaciones en los pasos 18.000, 18.500 y 19.000 (5,60, 5,73 y 5,80); el mejor es 5,60 en el paso 18.000. La evaluación se hizo sobre los primeros 2M tokens de validación de CodeParrot. El resultado está declarado por el autor y no verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,3 GB, lo que sugiere un modelo pequeño que probablemente cabe en GPU de consumo, aunque no se confirma.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? Probablemente sí por el tamaño del repo, pero no se documenta.
- Opciones de despliegue: librería PyTorch; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la arquitectura sin atención implica memoria constante en inferencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (código) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PM2-CODE (este) | no disponible | no disponible | 5,71 | cc-by-4.0 | Hugging Face |
| FO-b-PM2-CODE | no disponible | no disponible | 5,62 | no disponible | Hugging Face |
| SO-CODE | no disponible | no disponible | 6,00 | no disponible | Hugging Face |
| GPT-2 emparejado (d=384, L=8) | no disponible | no disponible | 4,96 | no disponible | No publicado en el Hub |

La comparación relevante es interna a la escalera de Semantic Simulation; no se dispone de datos frente a modelos de código convencionales de tamaño comparable.

## Limitaciones y advertencias

- Modelo de investigación: no validado para uso en producción.
- Entrenado solo con código Python y declarado únicamente en inglés; el rendimiento en texto general o en otros idiomas no está documentado.
- Riesgo de alucinación no evaluado; no hay métricas de fidelidad ni de generación cualitativa.
- Sesgos no documentados.
- Longitud de contexto no especificada; las evaluaciones se hacen a bloque 512.
- Queda por detrás de un GPT-2 emparejado en perplejidad (+15,1%), y su gemelo de primer orden lo supera ligeramente (−1,6%).
- Licencia CC BY 4.0: permite uso comercial con atribución, pero al ser un artefacto de investigación conviene revisar las condiciones del proyecto antes de integrarlo.
- Los resultados de benchmarks están declarados por el autor y no verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- Gemelo de primer orden FO-b-PM2-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob
- SO-CODE (sin pozos): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- FO-b-CODE (sin pozos): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- PM2-PMX16 en OpenWebText: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2
- Colección first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Nota pre-registrada (Code_Set_First_vs_Second_Order.md): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Set_First_vs_Second_Order.md
- Dataset CodeParrot clean train: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset CodeParrot clean valid: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
