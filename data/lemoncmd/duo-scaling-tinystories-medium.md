# lemoncmd/duo-scaling-tinystories-medium

## Resumen

`lemoncmd/duo-scaling-tinystories-medium` es un repositorio de investigación que contiene checkpoints intermedios de dos modelos de difusión discreta de estado uniforme (algoritmo `duo_base`) entrenados sobre el dataset TinyStories. El objetivo del proyecto es un estudio de leyes de escalado centrado en la fracción de datos: los dos modelos son idénticos en arquitectura y configuración de entrenamiento y solo difieren en el tamaño del subconjunto de datos utilizado (1 % y 10 % de los bloques de entrenamiento de TinyStories, en subconjuntos anidados).

El backbone es un DiT (Diffusion Transformer) de configuración `medium`: 24 bloques, dimensión oculta 1.024, 16 cabezas de atención y 424.477.010 parámetros, con longitud de contexto de 1.024 tokens y tokenizador GPT-2 (vocabulario de 50.258). El entrenamiento está en curso: el objetivo es de 1.000.000 de pasos y, en el momento de la publicación, la ejecución con fracción 0,01 iba por el paso 30.000 y la de fracción 0,1 por el paso 50.000.

Es relevante para investigadores interesados en modelos de difusión discreta para lenguaje, en el régimen limitado por datos y en el análisis de trayectorias de entrenamiento, ya que el repositorio publica checkpoints completos (pesos crudos, pesos EMA, estado del optimizador y del sampler) junto con métricas de NELBO y normas de pesos a lo largo de todo el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer), backbone de 24 bloques, hidden size 1.024, 16 cabezas |
| Parametros totales | 424.477.010 (backbone) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (checkpoints en bf16/PyTorch Lightning) |
| Idiomas soportados | no disponible (dataset TinyStories en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch Lightning `.ckpt` (pesos crudos + EMA + estado del optimizador y del sampler) |

## Arquitectura y entrenamiento

El modelo es un transformer de difusión (DiT) para difusión discreta de estado uniforme, entrenado con el algoritmo `duo_base` sobre el NELBO exacto y un schedule de ruido log-lineal, sin currículum ni destilación. Usa tokenizador GPT-2 con vocabulario de 50.258, embeddings no atados (*untied*) y dropout de 0,1. El backbone tiene 24 bloques, dimensión oculta de 1.024 y 16 cabezas de atención, con un total de 424.477.010 parámetros.

La optimización emplea AdamW con learning rate 3e-4 constante tras 2.500 pasos de warm-up, weight decay 0, gradient clipping 1.0, EMA con decaimiento 0,9999, precisión mixta bf16 y batch global de 512 secuencias de 1.024 tokens (4 GPUs × micro-batch 16 × acumulación de gradiente 8). Los datos son TinyStories (revisión `f54c09fd`), tokenizados con GPT-2 y empaquetados en bloques de 1.024 tokens: 462.709 bloques de entrenamiento (~474M tokens) y 4.647 de validación. Cada fracción usa los primeros `floor(f × N + 0.5)` bloques de una permutación fija (semilla 20250927), de modo que los subconjuntos son anidados. El código es una versión modificada de `s-sahoo/duo` (rama de scaling-study).

## Capacidades

- Generación de texto mediante muestreo iterativo de difusión discreta (no es un modelo autorregresivo).
- Modelado de lenguaje a nivel de token con objetivo NELBO exacto.
- Entrenamiento y evaluación reproducibles: checkpoints con pesos crudos, EMA, optimizador y estado del sampler.
- Análisis de trayectorias de entrenamiento: métricas de NELBO de validación cada 500 pasos y normas de pesos (espectral, Frobenius, L1, (2,1) por filas y columnas, complejidad espectral de Bartlett `log_R`).
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles; el entrenamiento se limita a TinyStories en inglés.

## Casos de uso

- Investigación en leyes de escalado con datos limitados: comparar las curvas de NELBO de validación entre las fracciones 0,01 y 0,1 permite estudiar el régimen *data-limited* con subconjuntos anidados y una permutación fija que elimina la varianza por orden de datos.
- Estudio de modelos de difusión discreta para lenguaje: los checkpoints permiten reproducir el muestreo de `duo_base` y analizar cómo evoluciona la calidad de generación con los pasos de entrenamiento.
- Análisis de normas y complejidad espectral: los ficheros `norms/*.jsonl` con estadísticas por matriz en float64 y `log_R` (complejidad espectral de Bartlett) sirven para estudiar la dinámica de pesos y su relación con la generalización.
- Reanudación exacta de entrenamientos: al incluir estado del optimizador, del sampler y del orden de datos, los checkpoints permiten continuar la ejecución desde cualquier paso publicado sin deriva.
- Benchmarking de eficiencia de entrenamiento: los ficheros `segments.jsonl` y `metrics.csv` permiten normalizar horas de reloj por tipo de GPU (H100/H200) y comparar coste por paso.
- Docencia y experimentación con difusión discreta: el modelo `medium` sobre TinyStories es un banco de pruebas manejable para entender el objetivo NELBO y el schedule de ruido log-lineal.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados son el NELBO de validación (EMA, primeros 4.608 bloques de validación, ruido fijo):

| Fraccion | Bloques de entrenamiento | Paso | Epocas | NELBO val (nats/token) | Horas de entrenamiento |
|---|---|---|---|---|---|
| 0,01 | 4.627 | 30.000 | 3.320 | 4,8823 | 15 |
| 0,1 | 46.271 | 50.000 | 553 | 1,6533 | 25 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; con 424M parámetros en bf16 el peso ronda los 0,85 GB, pero el repositorio no publica recetas de inferencia ni requisitos medidos.
- GPU recomendadas: el entrenamiento se realizó en 4 GPUs H100/H200 (mezcla de segmentos según `segments.jsonl`); para inferencia no se especifican.
- GPU de consumo: no confirmado; por tamaño de parámetros cabría en GPUs de consumo con suficiente VRAM, pero no hay datos publicados de despliegue.
- Opciones de despliegue: no disponible; los checkpoints son PyTorch Lightning `.ckpt` y no se mencionan exportaciones a GGUF, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lemoncmd/duo-scaling-tinystories-medium | 424.477.010 | 1.024 | Difusión discreta (DiT, `duo_base`) | Apache 2.0 | Checkpoints intermedios en HF |
| lemoncmd/duo-scaling-tinystories-small / tiny | no disponible | 1.024 | Difusión discreta (misma familia) | Apache 2.0 | Mencionados en la model card |
| s-sahoo/duo (código base) | no disponible | no disponible | Difusión discreta de estado uniforme | no disponible | Repositorio GitHub |

No se dispone de datos de benchmarks comparativos con modelos autorregresivos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Entrenamiento incompleto: el objetivo es de 1.000.000 de pasos y las ejecuciones publicadas están en 30.000 y 50.000 pasos; los modelos no están convergidos.
- No es un modelo de producción: es un artefacto de investigación con checkpoints de respaldo, sin pipeline declarado ni guía de uso para inferencia.
- El NELBO de validación de la fracción 0,01 (4,8823 nats/token) refleja un régimen severamente limitado por datos (3.320 épocas sobre 4.627 bloques), no una comparación de calidad final.
- Las horas de reloj mezclan segmentos en H100 y H200; para comparaciones temporales hay que normalizar por tipo de GPU o usar pasos.
- El repositorio ocupa 237,8 GB por almacenar checkpoints completos con estado del optimizador; descargarlo tiene un coste de almacenamiento considerable.
- Sesgos y alucinaciones: el entrenamiento se limita a TinyStories (inglés, historias infantiles sintéticas), por lo que no hay evaluación de sesgos ni de robustez fuera de dominio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el dataset TinyStories y el código base de `s-sahoo/duo` deben verificarse por separado.
- Idiomas: no disponibles; no hay evidencia de capacidades multilingües.

## Enlaces

- Hugging Face: https://huggingface.co/lemoncmd/duo-scaling-tinystories-medium
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Código base: https://github.com/s-sahoo/duo
