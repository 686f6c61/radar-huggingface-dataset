# BashCache/temp-llada-instruct-wikitext-semi-3of10-snr-weighted

## Resumen

`BashCache/temp-llada-instruct-wikitext-semi-3of10-snr-weighted` es una versión podada de forma semi-estructurada de `GSAI-ML/LLaDA-8B-Instruct`, el modelo de difusión discreta para texto de 8.000 millones de parámetros publicado por el GSAI. El autor del repositorio, BashCache, aplica una máscara de poda que anula 3 de cada 10 pesos consecutivos en cada matriz de atención y MLP (proporción keep:group de 7:10), conservando la forma densa original con ceros en las posiciones eliminadas. La selección de qué pesos podar se realiza mediante puntuaciones K-FAC ponderadas por SNR y calibradas sobre WikiText-2.

El interés de esta ficha es doble: por un lado, documenta un experimento de investigación sobre poda semi-estructurada aplicada a un modelo no autoregresivo basado en difusión; por otro, sirve como referencia para quienes quieran evaluar cómo se degrada el rendimiento de LLaDA-8B-Instruct al reducir su densidad efectiva en un 30 %. El modelo se publica con los pesos en formato `safetensors` y con adaptadores LoRA enmascarados asociados en un repositorio aparte.

Se trata de un modelo recién creado (28 de diciembre de 2026), con 0 descargas y 0 likes, sin licencia declarada y sin model card descriptiva más allá de una nota técnica de una línea. Conviene tratarlo como un artefacto experimental y no como un modelo listo para producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión discreta para texto (LLaDA), con poda semi-estructurada 7:10 |
| Parametros totales | 8.015.581.184 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio; los pesos se distribuyen en safetensors sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formas densas con ceros en las posiciones podadas), código personalizado (`custom_code`) |

Metadatos adicionales del Hub: el repositorio ocupa 16,0 GB, el modelo base es `GSAI-ML/LLaDA-8B-Instruct` (relación `finetune`) y la etiqueta de región es `us`.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LLaDA del modelo base: un transformer de difusión discreta que genera texto de forma no autoregresiva, enmascarando tokens y reconstruyéndolos por denoising en lugar de predecir un token cada vez. Sobre esa base, el autor aplica poda semi-estructurada: en cada matriz de atención y MLP se anulan 3 de cada 10 pesos consecutivos, de modo que la densidad efectiva es del 70 % y la forma de los tensores no cambia.

La importancia de cada bloque de pesos se estima con puntuaciones K-FAC ponderadas por SNR y calibradas con WikiText-2, una aproximación de segundo orden frente a las magnitudes o hessianos habituales. No se indica si hubo reentrenamiento posterior a la poda, ni número de tokens de entrenamiento, ni método de alineación. Existen adaptadores LoRA enmascarados publicados aparte (`BashCache/temp-llada-instruct-wikitext-semi-3of10-snr-weighted-adapters`), lo que sugiere un proceso de recuperación parcial del rendimiento tras la poda.

## Capacidades

- Generación de texto no autoregresiva mediante denoising de difusión discreta, heredada de LLaDA-8B-Instruct.
- Razonamiento y respuesta a instrucciones, al derivar de una versión `Instruct` del modelo base.
- Generación de código y tareas de matemáticas dentro de las capacidades generalistas del modelo base.
- Capacidades multilingües no verificadas en esta ficha (la model card no documenta idiomas).
- Uso de etiquetas think si el modelo base las emplea; no se confirma en la información disponible.
- Compatibilidad con el ecosistema de `transformers` mediante `trust_remote_code=True` (etiqueta `custom_code`).

En la información disponible no se detalla soporte de tool calling, agentes, visión ni audio.

## Casos de uso

- Investigación en compresión de modelos: servir como referencia experimental para medir la pérdida de calidad de LLaDA bajo poda semi-estructurada al 70 % de densidad, comparando con la poda por magnitud.
- Estudio de generación no autoregresiva: analizar cómo afecta la poda a la calidad del proceso de denoising y al número de pasos de difusión necesarios.
- Validación de métodos K-FAC/SNR: replicar la metodología de poda sobre WikiText-2 y comparar las puntuaciones de importancia entre capas de atención y MLP.
- Base para investigaciones posteriores de recuperación: emparejar los pesos podados con los adaptadores LoRA publicados para estudiar técnicas de recobro del rendimiento tras compresión.
- Benchmarking interno de memoria: evaluar el ahorro de memoria efectivo al cargar pesos con ceros, que en safetensors denso no se materializa en ahorro de almacenamiento pero sí puede aprovecharse con kernels dispersos o reordenamiento posterior.
- Reproducción de experimentos académicos: punto de partida para trabajos que comparan modelos de difusión discreta frente a modelos autoregresivos bajo regímenes de compresión equivalentes.

No se recomienda su uso directo en atención al cliente, generación de código en producción, agentes o pipelines CI/CD, ya que no hay evidencia publicada de rendimiento ni de licencia que lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye perplejidad, MMLU, HumanEval, GSM8K ni métricas de degradación tras la poda. Tampoco se indican cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada en inferencia: aproximadamente 32 GB en `bfloat16`/`fp16` para 8.015 millones de parámetros densos (16 GB de pesos más la caché de atención y activaciones); en cuantizaciones de 8 bits o 4 bits bajaría a 8-10 GB y 4-6 GB respectivamente, aunque el repositorio no distribuye pesos cuantizados.
- GPU recomendadas: A100 40/80 GB o H100 para ejecución en precisión completa; una RTX 4090 de 24 GB puede quedar justa en `bfloat16` por la activación y debería recurrir a cuantización.
- Cabe en GPU de consumo: RTX 4090 24 GB con cuantización de 4-8 bits; RTX 3090 24 GB con la misma limitación; no cabe en GPUs de 16 GB sin cuantización agresiva.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (obligatorio por la etiqueta `custom_code`); vLLM y llama.cpp no están confirmados como compatibles con este modelo personalizado y no se ha publicado stock GGUF. TGI no confirmado.
- Latencia y throughput: no disponibles. La poda semi-estructurada no reduce automáticamente el coste de cómputo con kernels densos estándar, por lo que no cabe esperar las ganancias que sí daría una poda estructurada (cabezas o capas completas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Densidad | Licencia | Notas |
|---|---|---|---|---|---|
| `BashCache/temp-llada-instruct-wikitext-semi-3of10-snr-weighted` | 8.015 M | no disponible | 70 % (poda 7:10) | no disponible | Derivado de LLaDA-8B-Instruct |
| `GSAI-ML/LLaDA-8B-Instruct` | ~8.000 M | no disponible | 100 % | no disponible en esta ficha | Modelo base original, rendimiento de referencia |
| Other LLaDA pruning variants | no disponible | no disponible | no disponible | no disponible | No se han encontrado en la información proporcionada |

Comparativa con modelos de otro autor y mismo tamaño no disponible.

## Limitaciones y advertencias

- La poda 7:10 no reduce la memoria del archivo en safetensors: los ceros siguen almacenados, por lo que el repositorio ocupa lo mismo que el modelo base (16 GB).
- Riesgo de degradación de calidad no cuantificado: no hay benchmarks publicados que permitan estimar la pérdida real frente a `LLaDA-8B-Instruct`.
- No se indica licencia; en la práctica esto implica que no hay autorización explícita para uso comercial ni para redistribución derivada, y que cualquier uso queda sujeto a las condiciones del modelo base, no documentadas aquí.
- Modelo recién creado, con 0 descargas y 0 likes y sin validación comunitaria: requiere auditoría propia antes de cualquier evaluación.
- Depende de `custom_code`: ejecutarlo exige `trust_remote_code=True` y revisar el código incluido en el repositorio.
- No se documentan idiomas soportados, longitud de contexto ni sesgos conocidos; no se puede presumir el comportamiento multilingüe ni el rango de contexto de LLaDA-8B-Instruct sin consultar el modelo base.
- Riesgo de alucinación no evaluado específicamente tras la poda; en general los modelos LLaDA requieren validación adicional por su paradigma de denoising.
- No apto para pipelines de producción con SLA mientras no haya números de rendimiento ni licencia clara.

## Enlaces

- [Hugging Face: BashCache/temp-llada-instruct-wikitext-semi-3of10-snr-weighted](https://huggingface.co/BashCache/temp-llada-instruct-wikitext-semi-3of10-snr-weighted)
- [Hugging Face: adaptadores LoRA enmascarados](https://huggingface.co/BashCache/temp-llada-instruct-wikitext-semi-3of10-snr-weighted-adapters)
- [Hugging Face: GSAI-ML/LLaDA-8B-Instruct (modelo base)](https://huggingface.co/GSAI-ML/LLaDA-8B-Instruct)
