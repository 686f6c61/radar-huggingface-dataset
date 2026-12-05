# lemoncmd/duo-scaling-tinystories-small

## Resumen

Duo-scaling-tinystories-small es un repositorio de investigación publicado por el usuario lemoncmd que contiene cuatro modelos de difusión discreta de lenguaje (discrete diffusion language models) entrenados sobre TinyStories, un corpus de cuentos infantiles sintéticos. Los cuatro modelos comparten exactamente la misma arquitectura y configuración de entrenamiento, y solo se diferencian en el tamaño del conjunto de datos de entrenamiento: subconjuntos anidados que representan el 0,01 %, el 1 %, el 10 % y el 100 % de los bloques de entrenamiento. El objetivo es estudiar leyes de escalado (scaling laws) en función de la fracción de datos disponible.

El modelo utiliza el algoritmo `duo_base` de difusión discreta de estado uniforme (uniform-state discrete diffusion), entrenado sobre la NELBO exacta con un schedule de ruido log-lineal. El backbone es un DiT (Diffusion Transformer) con configuración `small`, 169.627.218 parámetros y una longitud de contexto de 1.024 tokens con tokenizador GPT-2. No es un modelo generativo de propósito general pensado para producción, sino un artefacto experimental para analizar cómo afecta la cantidad de datos al proceso de entrenamiento y a la calidad final.

La relevancia actual reside en que la difusión discreta para texto es una alternativa emergente a los modelos autorregresivos, y este repositorio publica la trayectoria completa de entrenamiento (checkpoints intermedios, métricas, normas de pesos, evaluaciones de recuperación de tokens) para cuatro regímenes de datos distintos. El entrenamiento está en curso, con un objetivo de 1.000.000 de pasos, y el repositorio se actualiza a medida que avanza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con difusión discreta de estado uniforme (Duo, `duo_base`) |
| Parametros totales | 169.627.218 (solo backbone) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (checkpoints en precisión completa, entrenados en bf16) |
| Idiomas soportados | no disponible (entrenado exclusivamente en TinyStories, en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch Lightning checkpoints (`.ckpt`), que incluyen pesos crudos, pesos EMA, estado del optimizador y estado del sampler |

## Arquitectura y entrenamiento

El backbone es un Diffusion Transformer (DiT) de configuración `small` con 169.627.218 parámetros, contexto de 1.024 tokens, tokenizador GPT-2 (vocabulario de 50.258), embeddings no atados (untied) y dropout de 0,1. El algoritmo de entrenamiento es `duo_base`: difusión discreta de estado uniforme optimizada sobre la NELBO exacta con un schedule de ruido log-lineal, sin curriculum ni destilación. La optimización usa AdamW con learning rate de 3e-4 constante tras 2.500 pasos de warm-up, weight decay 0, gradient clipping de 1,0, EMA con decay 0,9999, precisión mixta bf16, batch global de 512 secuencias de 1.024 tokens y semilla 1.

El conjunto de datos es TinyStories (revisión `f54c09fd`), tokenizado con GPT-2 y empaquetado en bloques de 1.024 tokens: 462.709 bloques de entrenamiento (~474M tokens) y 4.647 de validación. Las fracciones se definen como los primeros `floor(f × N + 0,5)` bloques de una permutación fija (semilla 20250927), de modo que los subconjuntos son anidados (0,0001 ⊂ 0,01 ⊂ 0,1 ⊂ 1,0). El orden de los datos depende solo del paso del optimizador, no de la disposición de las GPU. La fracción 0,0001 corresponde a 46 bloques, menos de un batch global, por lo que cada paso contiene cada bloque entre 10 y 13 veces. El código es una versión modificada de `s-sahoo/duo` (rama scaling-study), con commits específicos por ejecución registrados en `code_sha`.

## Capacidades

- Generación de texto mediante muestreo ancestral (ancestral sampler) sobre el proceso de difusión discreta, no mediante decodificación autorregresiva.
- Recuperación de tokens corruptos (corrupt-token recovery): el modelo restaura tokens enmascarados o perturbados en tiempos t = 0,25, 0,5 y 0,75, evaluado con entropías por token.
- Modelado de lenguaje medido mediante NELBO (negative evidence lower bound) en nats por token.
- Entrenamiento sobre un vocabulario GPT-2 completo (50.258 tokens) con embeddings no atados.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe; el corpus es exclusivamente en inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Estudio de leyes de escalado en función de la fracción de datos: el repositorio permite comparar la NELBO de validación a lo largo de 74 pasos de checkpoint para cuatro tamaños de dataset anidados, lo que facilita ajustar curvas de escalado y analizar el régimen limitado por datos.
- Investigación en difusión discreta para texto: sirve como referencia reproducible del algoritmo `duo_base` con schedule log-lineal, útil para comparar con modelos autorregresivos de tamaño similar sobre el mismo corpus.
- Análisis de la dinámica de entrenamiento: las normas de pesos crudas y EMA cada 500 pasos (`norms/*.jsonl`) permiten estudiar la evolución de la magnitud de los parámetros en el camino del token frente al camino de condicionamiento temporal.
- Evaluación de recuperación de tokens: los ficheros `eval/recovery_t*/` permiten medir la capacidad del sampler ancestral para restaurar tokens corruptos en distintos niveles de ruido, una tarea diagnóstica propia de modelos de difusión.
- Reproducción exacta de experimentos: cada checkpoint incluye pesos crudos, EMA, estado del optimizador y estado del sampler, de modo que se puede reanudar el entrenamiento de forma exacta y verificar resultados.
- Docencia y divulgación: TinyStories produce texto sencillo y el modelo es pequeño (169M parámetros), lo que lo hace adecuado para demostrar el funcionamiento de la difusión discreta sin grandes recursos de cómputo.
- Análisis del régimen limitado por datos: la fracción 0,0001 (46 bloques, menos de un batch global) permite estudiar sobreajuste extremo y el efecto de repetir los mismos bloques 10-13 veces por paso.

## Benchmarks y rendimiento

Los únicos datos publicados son la NELBO de validación (nats/token) con pesos EMA sobre los primeros 4.608 bloques de validación, con ruido fijo, cada 500 pasos.

| Fraccion | Bloques de entrenamiento | Paso | Epocas | Val NELBO (nats/token) | Horas de entrenamiento |
|---|---|---|---|---|---|
| 0,0001 | 46 | 400.000 | 4.452.174 | 14,7803 | 103 |
| 0,01 | 4.627 | 100.000 | 11.065 | 5,5188 | 19 |
| 0,1 | 46.271 | 1.000.000 | 11.065 | 1,6703 | 221 |
| 1,0 | 462.709 | 1.000.000 | 1.107 | 1,2900 | 212 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El entrenamiento está en curso y las cifras corresponden a los checkpoints alcanzados hasta la fecha de actualización del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: con 169,6M parámetros en el backbone, en bf16 los pesos ocupan aproximadamente 0,34 GB; en fp32, unos 0,68 GB. El estado del optimizador y el EMA incluidos en los checkpoints incrementan notablemente el espacio en disco (el repositorio completo ocupa 349 GB).
- GPU recomendadas: cualquier GPU consumer con al menos 4-8 GB de VRAM es suficiente para cargar los pesos del backbone en bf16; para reanudar el entrenamiento con estado del optimizador se recomienda al menos 16-24 GB (RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, dado el reducido tamaño del modelo.
- Opciones de despliegue: los checkpoints son de PyTorch Lightning y se cargan con `torch.load`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo autorregresivo y no se distribuyen pesos en formato GGUF o safetensors.
- Latencia y throughput: no disponible. El muestreo requiere múltiples pasos del sampler ancestral, cuyo coste depende del número de pasos de difusión configurados, no documentado en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| duo-scaling-tinystories-small | 169,6M | 1.024 | Difusión discreta (Duo) | Apache 2.0 | Hugging Face |
| Modelos autorregresivos pequeños tipo GPT-2 small | ~124M | 1.024 | Autorregresivo | MIT / varias | Amplia |
| Modelos de difusión discreta tipo SEDD | no disponible | no disponible | Difusión discreta | no disponible | Repositorios académicos |

No se dispone de datos de benchmarks comparables publicados en la información proporcionada para establecer una comparación cuantitativa con alternativas. La comparación cualitativa se limita al enfoque (difusión discreta frente a autorregresivo) y al tamaño del backbone.

## Limitaciones y advertencias

- Entrenamiento en curso: los resultados publicados son parciales y el repositorio se actualiza; las métricas pueden cambiar.
- Corpus restringido: entrenado exclusivamente con TinyStories (cuentos infantiles sintéticos en inglés), por lo que el dominio y el vocabulario efectivo son muy limitados.
- No es un modelo de propósito general: no se ha validado para generación de código, matemáticas, razonamiento complejo ni conversación multi-turno.
- Riesgo de alucinación: no evaluado; el modelo no incorpora mecanismos de verificación factual.
- Sin soporte documentado de tool calling, agentes ni function calling.
- Idiomas: no se documenta capacidad multilingüe; el tokenizador GPT-2 cubre varios idiomas, pero el entrenamiento es solo en inglés.
- Licencia Apache 2.0: permite uso comercial, pero el modelo es un artefacto de investigación sin garantías de calidad para producción.
- Tamaño del repositorio: 349 GB, lo que dificulta su descarga y almacenamiento; los checkpoints incluyen estado del optimizador y EMA.
- Formato no estándar: los pesos no se distribuyen en safetensors ni GGUF, lo que complica su integración con herramientas de inferencia habituales.
- Sesgos: no documentados; el corpus TinyStories es sintético y puede contener sesgos propios de su generación.

## Enlaces

- Hugging Face: https://huggingface.co/lemoncmd/duo-scaling-tinystories-small
- Repositorio de código base: https://github.com/s-sahoo/duo
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
