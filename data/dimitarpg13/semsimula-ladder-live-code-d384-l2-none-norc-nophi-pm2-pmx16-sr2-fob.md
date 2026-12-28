# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-nophi-pm2-pmx16-sr2-fob

## Resumen

`semsimula-ladder-live-code-d384-l2-none-norc-nophi-pm2-pmx16-sr2-fob` es un modelo de lenguaje de investigación de 76,4 millones de parámetros desarrollado por el usuario `dimitarpg13` dentro de la familia **semsimula**, una línea de trabajo sobre "modelos de lenguaje conservativos" con potencial escalar y mecánica lagrangiana. La arquitectura no es un transformer: prescinde por completo del bloque de atención y utiliza un núcleo conservativo de primer orden con dos pozos de modo Poisson (etiquetas `poisson-mode-registers`, `first-order`, `scalar-potential`), derivado de mecánica lagrangiana y geometría riemanniana.

Esta variante concreta (`...-nophi-pm2-pmx16-sr2-fob`) pertenece a la "Generación 3" del proyecto y forma parte de un estudio pre-registrado en escalera (*ladder study*) sobre ablaciones de mecanismo. Su propósito es medir cuánto aporta una "fuerza de pares" (*pair force*) sobre el núcleo conservativo de primer orden; esta versión corre **sin** dicha fuerza de pares, con exactamente el mismo presupuesto de 315.392.000 tokens de Python (CodeParrot clean) que sus hermanos `FO-b-PM2-CODE` (con fuerza enrutada) y `FO-b-PM2-CODE-mix` (con mezcla), lo que permite comparaciones emparejadas paso a paso.

Es relevante ahora porque ejemplifica una línea heterodoxa de I+D (modelos generativos no-transformer con sesgo físico inductivo) y porque su autor hace una práctica poco común: publica predicciones pre-registradas y resultados (aciertos y fallos) contra ellas, algo útil para investigadores que evalúan la reproducibilidad y el diseño experimental en modelos pequeños de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No-transformer; nucleo conservativo de primer orden con potencial escalar gaussiano anisotropo y dos registros de modo Poisson (`pm2`); sin bloque de atencion; integrador BAOAB/CFC; metricas riemannianas (geodesicas riemanniano, metrica Jacobi) |
| Parametros totales | 76.435.083 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; las evaluaciones usan bloques de 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`pytorch`, `safetensors` no confirmado; repositorio de 0,3 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la línea **parflm** (conservative language model): sustituye el mecanismo de auto-atención por un sistema dinámico conservativo donde el logit o la energia se deriva de un potencial escalar `V`. La variante `pm2` introduce dos registros de modo Poisson, `pmx16` indica un escalado de los pozos (16 módulos de modo), `sr2` una tasa de silencio/recalentamiento, y `fob` referencia el régimen de primer orden (*first-order*). La integración utiliza aproximantes como CFC y BAOAB, con interpretación lagrangiana/riemanniana. En esta variante concreta se retiran las cuatro cabezas de fuerza de pares, la *score head* y el escalado por capa del modelo hermano `FO-b-PM2-CODE`, lo cual explica la diferencia de 137.803 parámetros a la baja respecto a aquel.

El entrenamiento se realizó sobre **CodeParrot clean** (código Python) con exactamente **315.392.000 tokens** (19.250 pasos × batch 32 × 512 tokens) en una única sesión de 4 horas, siguiendo una schedule WSD con plana de 16.250 pasos y 3.000 pasos de ajuste fino a learning rate mínimo. Se parte de semilla 0 y de los mismos *batches* que los dos runs hermanos, garantizando evaluaciones emparejadas. No se usa RLHF ni DPO (es un entrenamiento autoregresivo puro). Sobre una A100 80 GB de Colab, el paso mediano fue de 0,72 s y el pico de memoria registrado de 15,6 GB.

## Capacidades

- Generación de texto autoregresiva en inglés, orientada al dominio de código Python.
- Completado de código fuente (modelado de lenguaje a nivel de token) dentro de ventanas de 512 tokens.
- Capacidades de razonamiento y matemáticas a nivel de un modelo de 76 M de parámetros: no optimizado para ellas.
- Soporte de *tool calling* / *function calling*: no disponible.
- Soporte de agentes y razonamiento de múltiples pasos: no disponible.
- Multilingüismo: limitado a inglés; no se reportan capacidades en otras lenguas.
- Sin capacidades especiales reportadas (no hay *thinking mode*, visión, audio, ni modo herramienta). Es una variante de investigación orientada a ablación de mecanismo, no a uso interactivo general.

## Casos de uso

- **Estudio de ablación reproducible en investigación**: el uso directo recomendado; replicar la comparación emparejada entre `fob`, `FO-b-PM2-CODE` y `FO-b-PM2-CODE-mix` sobre exactamente el mismo dataset, semilla y schedule para medir el efecto aislado de la fuerza de pares.
- **Punto de partida para pre-entrenamiento pequeño sobre Python**: dado el coste (4 h en una A100 80 GB) y el presupuesto de 315 M de tokens, sirve como *baseline* reproducible para experimentos de arquitectura alternativa a transformer en código.
- **Investigación en modelos basados en energía y sesgo físico**: útil para validar si un potencial escalar gaussiano anisotropo con registros de modo Poisson puede aprender distribuciones léxicas razonables en dominios estructurados como código.
- **Prototipado de autocompletado de código en entornos de investigación**: pese a la ventana de 512 tokens, puede completar fragmentos cortos de Python en *pipelines* offline para explorar arquitecturas conservativas.
- **Validación de hipótesis pre-registradas**: el modelo se acompaña de predicciones (CN1, CN2, CX2, CX3) que permiten reproducir el protocolo de análisis y comprobar aciertos y fallos.
- **Generación condicionada por simulación dinámica**: dado que el estado latente evoluciona como un sistema físico integrado con BAOAB/CFC, es un banco de pruebas para investigar la dinámica de generación (trayectorias, atractores) en lugar de la atención.
- **Docencia en arquitecturas no-transformer**: ejemplo didáctico completo de cómo entrenar y evaluar un LM sin bloque de atención con métricas estándar (perplejidad).

## Benchmarks y rendimiento

Los resultados provienen del `model-index` y de la tabla de la *model card* del autor (no verificados por terceros; `verified: false`):

| Modelo | Fuerza de pares | Parámetros | PPL (CodeParrot clean, val, bloque 512, settle) |
|---|---|---|---|
| **Este modelo (FO-b-PM2-CODE-NP)** | Ninguna | 76.435.083 | **5,6783** |
| FO-b-PM2-CODE | Enrutada (16 tokens previos vía score head) | 76.572.886 | 5,62 (+1,02 % vs este) |
| FO-b-PM2-CODE-mix | Mixture sobre todos los tokens previos | 76.586.366 | 5,69 (−0,24 % vs este) |
| GPT-2 emparejado (mismos tokens, L=8) | (transformer) | no disponible | 4,96 (+14,48 % vs este) |

Notas sobre la evaluación: "settle" se define como la media de las tres últimas evaluaciones cada 500 pasos (5,58 / 5,69 / 5,77 en los pasos 18.000, 18.500 y 19.000); el mejor valor observado en este modelo es 5,58 en el paso 18.000. Las métricas pre-registradas fueron: CN1 (hit), CN2 (hit), CX2 (miss), CX3 (miss). El aumento de perplejidad frente al GPT-2 emparejado es del 14,48 % y la fuerza enrutada aporta un 1,0 % frente a esta variante sin pares.

## Requisitos de hardware

- **VRAM de inferencia**: no se reporta específicamente, pero por tamaño (~76 M de parámetros) el checkpoint FP32 ocupa ~305 MB y FP16/BF16 ~153 MB, holgado en cualquier GPU moderna; el pico de entrenamiento registrado fue de 15,6 GB en una A100 80 GB.
- **GPU recomendadas**: RTX 3060/4060 o superior para inferencia; para replicar entrenamiento, A100 80 GB (configuración original) o H100 80 GB.
- **Consumer GPU**: sí, ampliamente — cualquier GPU con ≥4 GB de VRAM en FP16/BF16 es suficiente para inferencia del modelo. Sin datos de cuantización publicados (INT8/GGUF), la cuantización sería trabajo adicional no soportado oficialmente.
- **Despliegue**: no se ofrecen conversiones a vLLM, llama.cpp, TGI u Ollama (arquitectura no-transformer, dependiente de código PyTorch específico del proyecto semsimula). Despliegue esperado: script PyTorch directo.
- **Latencia y throughput**: el paso de entrenamiento mediano fue de 0,72 s en A100 80 GB (batch 32 × bloque 512 tokens). No se reportan mediciones de latencia de inferencia por token.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | PPL (CodeParrot clean val, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| **Este modelo** | Conservativa de 1er orden, sin atención | 76,4 M | no disponible (evaluado a 512) | 5,6783 | CC-BY-4.0 | Hugging Face |
| FO-b-PM2-CODE | Conservativa de 1er orden, con fuerza enrutada | 76,6 M | igual | 5,62 | CC-BY-4.0 | Hugging Face (dimitarpg13) |
| FO-b-PM2-CODE-mix | Conservativa de 1er orden, con fuerza mixture | 76,6 M | igual | 5,69 | CC-BY-4.0 | Hugging Face (dimitarpg13) |
| GPT-2 emparejado (L=8) | Transformer | no disponible | igual | 4,96 | no disponible (no en Hub) | no público |

No se identifican modelos de terceros estrictamente comparables (misma tarea y tamaño) en la información disponible más allá de los tres hermanos del propio autor. Un GPT-2 pequeño estándar (124 M) sería el referente obvio pero no aparece explícitamente en los datos proporcionados.

## Limitaciones y advertencias

- **Ventana de contexto corta**: las evaluaciones usan bloques de 512 tokens; no se reporta extensión de contexto mayor, lo que limita casos de uso con contexto largo.
- **Solo inglés y solo código Python en entrenamiento**: cualquier uso fuera de ese idioma o dominio es extrapolación no verificada.
- **Arquitectura experimental no-transformer**: no es compatible con stacks estándar (transformers, vLLM, llama.cpp, TGI, Ollama); requiere código del proyecto semsimula para inferencia.
- **Un solo seed**: el autor advierte explícitamente que "the pairing removes the evaluation noise, not the training-seed spread, which has not been measured"; el 1,0 % de la fuerza enrutada y el 0,24 % de la mezcla caen dentro de la dispersión esperada de un solo seed.
- **Métricas no verificadas**: los valores de PPL aparecen con `verified: false`; no hay validación independiente.
- **Distancia frente a transformer emparejado**: +14,48 % de PPL respecto al GPT-2 L=8 de referencia del propio autor, es decir, este núcleo conservativo es todavía claramente worse que un transformer equivalente en código.
- **Riesgo de alucinación**: alto por tamaño (76 M) y dominio restringido; no es un modelo para uso en producción general.
- **Licencia**: CC-BY-4.0 permite uso comercial con atribución, pero el modelo no está diseñado ni validado para producción.
- **Sin cuantizaciones publicadas**: dificulta despliegue estándar en consumer GPU más allá de FP16/BF16.
- **Uso previsto**: investigación y reproducción de estudios de ablación; no se recomienda para aplicaciones de usuario final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-nophi-pm2-pmx16-sr2-fob
- Hermano FO-b-PM2-CODE (con fuerza enrutada): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Hermano FO-b-PM2-CODE-mix (con fuerza mixture): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob-vfmix
- Colección Generación 3 (mean-field pair force): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-mean-field-pair-force-6b27f6814f572e3dc39e9e0e
- Notas de configuración del experimento (repo del autor): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/mean_field/The_Mixture_Pair_Force_Arm.md
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validación: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
