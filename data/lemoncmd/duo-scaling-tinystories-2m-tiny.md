# lemoncmd/duo-scaling-tinystories-2M-tiny

## Resumen

Duo scaling TinyStories 2M tiny es un conjunto de checkpoints de investigación publicados por el usuario lemoncmd en Hugging Face, que documenta el entrenamiento de dos modelos de difusión discreta de lenguaje (uniform-state diffusion, familia Duo) sobre el dataset TinyStories. Ambos modelos son idénticos salvo por el tamaño del conjunto de entrenamiento: uno usa el 10 % de los bloques de entrenamiento y el otro el 100 %, con subconjuntos anidados extraídos de una permutación fija. El objetivo es estudiar leyes de escalado en función de la fracción de datos, no ofrecer un modelo listo para producción.

La arquitectura es un backbone DiT (Diffusion Transformer) de configuración `tiny`: 8 bloques, dimensión oculta 256, 8 cabezas de atención y 33.789.010 parámetros en el backbone, con longitud de contexto de 1.024 tokens y tokenizador GPT-2 (vocabulario de 50.258 entradas). El algoritmo es `duo_base`, difusión discreta de estado uniforme entrenada con la NELBO exacta y un schedule de ruido log-lineal, sin currículum ni destilación. Cada variante se entrenó hasta 2.000.000 de pasos, continuando desde los 1.000.000 pasos de la publicación anterior `duo-scaling-tinystories-tiny`.

La relevancia es metodológica: el repositorio incluye checkpoints completos cada 50.000 pasos, métricas de entrenamiento y validación, normas de pesos, evaluaciones post-hoc de NELBO y experimentos de recuperación de tokens corruptos, lo que permite analizar la trayectoria completa de entrenamiento y el régimen limitado por datos. El tamaño del repo (22,8 GB) refleja el volumen de checkpoints y estados de optimizador, no el tamaño de los modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con difusion discreta de estado uniforme (Duo, `duo_base`) |
| Parametros totales | 33.789.010 en el backbone |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (checkpoints en bf16/PyTorch Lightning; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (entrenado sobre TinyStories en ingles, segun el dataset) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints de PyTorch Lightning (`.ckpt`) con pesos crudos, pesos EMA, estado del optimizador y estado del sampler |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer (DiT) de 8 bloques, dimensión oculta 256 y 8 cabezas de atención, con 33.789.010 parámetros en el backbone, embeddings no atados (untied), dropout 0,1 y tokenizador GPT-2 de 50.258 entradas. La longitud de contexto es de 1.024 tokens. El algoritmo de entrenamiento es `duo_base`: difusión discreta de estado uniforme optimizada sobre la NELBO exacta, con schedule de ruido log-lineal y sin currículum ni destilación.

La optimización usa AdamW con learning rate 3e-4 constante tras 2.500 pasos de warm-up, weight decay 0, gradient clipping 1.0, EMA con decay 0.9999 y precisión mixta bf16. El batch global es de 512 secuencias de 1.024 tokens (2 GPUs, micro-batch 64, acumulación de gradiente 4) y la semilla es 1. Los datos son TinyStories (revisión `f54c09fd`), tokenizados con GPT-2 y empaquetados en bloques de 1.024 tokens: 462.709 bloques de entrenamiento (unos 474 millones de tokens) y 4.647 bloques de validación. La fracción *f* toma los primeros `floor(f x N + 0.5)` bloques de una permutación fija (semilla 20250927), de modo que los subconjuntos son anidados. El código es una versión modificada de `s-sahoo/duo` (rama de scaling study), con commit `8e5752d13235` para ambas fracciones.

Resultados de entrenamiento declarados en la model card:

| Fraccion | Bloques de entrenamiento | Paso | Epocas | Val NELBO (nats/token) | Horas de entrenamiento |
|---|---|---|---|---|---|
| 0.1 | 46.271 | 2.000.000 | 22.130 | 1,7296 | 289 |
| 1.0 | 462.709 | 2.000.000 | 2.213 | 1,6934 | 300 |

La NELBO de validación se calcula con los pesos EMA sobre los primeros 4.608 de los 4.647 bloques de validación de TinyStories, con ruido fijo, cada 500 pasos.

## Capacidades

- Generacion de texto mediante muestreo ancestral de difusion discreta (no es un modelo autorregresivo clasico).
- Modelado de lenguaje en el dominio de TinyStories: narrativas cortas y sencillas en ingles.
- Recuperacion de tokens corruptos: el repositorio incluye evaluaciones de recuperacion a t = 0,25, 0,5 y 0,75 con el sampler ancestral.
- Analisis de trayectorias de entrenamiento: checkpoints completos cada 50.000 pasos desde 1.050k hasta 2M, con pesos crudos y EMA, estado del optimizador y estado del loop/sampler para reanudar exactamente.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles; el entrenamiento se limita a TinyStories en ingles.

## Casos de uso

- Estudio de leyes de escalado en funcion de la fraccion de datos: comparar los modelos con f = 0,1 y f = 1,0 a lo largo de 2M pasos permite medir como cambia la NELBO de validacion con el presupuesto de datos y detectar el regimen limitado por datos.
- Investigacion en difusion discreta de lenguaje: los checkpoints y metricas permiten reproducir y extender experimentos con `duo_base`, el schedule log-lineal y la NELBO exacta.
- Analisis de normas de pesos y complejidad espectral: los ficheros `norms/*.jsonl` incluyen normas agregadas por bloque, normas espectrales, Frobenius, L1 y `log_R` (complejidad espectral de Bartlett), utiles para estudiar estabilidad y generalizacion.
- Evaluacion de recuperacion de tokens corruptos: los datos de `eval/recovery_t*` permiten medir la capacidad del sampler ancestral para restaurar bloques corruptos a distintos niveles de ruido.
- Reproduccion exacta de entrenamiento: al incluir estado del optimizador y del sampler, los checkpoints sirven para reanudar runs y verificar recetas de entrenamiento en entornos academicos.
- Docencia y experimentacion con modelos pequenos: con 33,8M parametros y contexto de 1.024 tokens, el modelo es adecuado para laboratorios que quieran estudiar difusion discreta sin grandes recursos de computo.
- Referencia para diseno de datasets anidados: la permutacion fija y los subconjuntos anidados son un ejemplo replicable para estudios de ablacion de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son la NELBO de validacion:

| Fraccion | Paso | Val NELBO (nats/token) | Horas de entrenamiento |
|---|---|---|---|
| 0.1 | 2.000.000 | 1,7296 | 289 |
| 1.0 | 2.000.000 | 1,6934 | 300 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 33,8M parametros en bf16, los pesos ocupan aproximadamente 68 MB, por lo que la inferencia cabe en cualquier GPU consumer moderna.
- GPU recomendadas: el entrenamiento se realizo en 2 GPUs (mezcla de segmentos H100 y H200, segun la model card); para inferencia basta una GPU consumer como RTX 3060 o superior.
- Cabe en GPU consumer: si, con margen amplio, dado el tamano del backbone.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el formato es PyTorch Lightning (`.ckpt`) y el codigo de referencia es `s-sahoo/duo`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de difusion discreta de lenguaje en la informacion disponible.

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado para produccion ni para uso general; el dominio es TinyStories (narrativas infantiles en ingles).
- Sesgos conocidos: no documentados, pero el dataset TinyStories esta sesgado hacia vocabulario y estructuras narrativas simples en ingles.
- Riesgo de alucinacion: no evaluado; al ser un modelo de difusion discreta entrenado en un dominio muy acotado, la generacion fuera de dominio no esta caracterizada.
- Limitaciones de contexto o idioma: contexto de 1.024 tokens e idioma limitado al ingles de TinyStories; no hay soporte multilingue documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no ofrece garantias de calidad para aplicaciones reales.
- Caveat de reproducibilidad: el tiempo de pared (`train_hours`) mezcla segmentos en H100 y H200, por lo que las horas no son directamente comparables entre runs.
- Los checkpoints publicados son cada 50.000 pasos (solo la mitad de la rejilla de 25.000); las evaluaciones en `eval/` cubren toda la rejilla.
- El repositorio ocupa 22,8 GB por el volumen de checkpoints y estados de optimizador, no por el tamano del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/lemoncmd/duo-scaling-tinystories-2M-tiny
- Modelo previo (pasos 0-1M): https://huggingface.co/lemoncmd/duo-scaling-tinystories-tiny
- Codigo de referencia: https://github.com/s-sahoo/duo
- Dataset: https://huggingface.co/datasets/roneneldan/TinyStories
