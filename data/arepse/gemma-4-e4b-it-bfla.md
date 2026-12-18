# Arepse/Gemma-4-E4B-it-BFLA

## Resumen

Gemma-4-E4B-it-BFLA es una variante de despliegue del modelo Gemma-4-E4B-it de Google, publicada por el usuario Arepse, que sustituye la atención densa en las capas de atención global durante la fase de prefill por Block-Filtered Long-Context Attention (BFLA). El objetivo es reducir el coste computacional del prefill en contextos largos sin degradar la calidad, manteniendo intactos los pesos originales y el resto del pipeline de decodificación (atención con ventana deslizante y KV sharing gestionados por vLLM con kernels Triton).

El modelo está pensado para servir en vLLM sobre GPUs SM90 (H100/H200) con pesos y caché KV en BF16, ventana de contexto de 131.072 tokens, prefill troceado y hasta 4 peticiones concurrentes. Su relevancia radica en que demuestra que una técnica de atención dispersa aplicada solo en prefill puede acelerar el TTFT entre 3,9× y 4,0× en 128K tokens manteniendo o mejorando la precisión en benchmarks de contexto largo (LongBench-v2, RULER, InfiniteBench).

La licencia declarada es Apache 2.0 para el launcher, mientras que los pesos subyacentes provienen de Gemma-4-E4B-it y se rigen por la licencia del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención global y atención de ventana deslizante; prefill con BFLA en capas de atención global |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | BF16 (pesos y caché KV); no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (launcher); pesos sujetos a la licencia de google/gemma-4-E4B-it |
| Formato de pesos | Pesos del modelo base (repositorio google/gemma-4-E4B-it); operador BFLA precompilado en huggingface.co/kernels/Arepse/bfla |

## Arquitectura y entrenamiento

El modelo no introduce un entrenamiento nuevo: reutiliza los pesos de Gemma-4-E4B-it (commit 4ecc2ba) y modifica únicamente el mecanismo de atención durante el prefill. En concreto, las capas de atención global aplican BFLA, una atención con filtrado por bloques que selecciona un subconjunto de tokens clave según un presupuesto Ratio-K de 1/3, con un mínimo de 2.048 y un máximo de 32.768 tokens. La decodificación y el resto de la atención (ventana deslizante y KV sharing) siguen ejecutándose con los kernels Triton nativos de vLLM.

La configuración de servicio documentada incluye prefill troceado con `max_num_batched_tokens` de 16.384 tokens por paso del planificador, caché de prefijos automática, tensor parallelism 1 por defecto (configurable a 2 GPUs) y hasta 4 peticiones concurrentes. El operador BFLA se carga desde el Hub como kernel precompilado, lo que evita compilarlo en cada despliegue. No se documentan datos de entrenamiento, composición del dataset ni fases de RLHF/DPO, ya que el modelo hereda íntegramente el entrenamiento del base.

## Capacidades

- Generación de texto en inglés y otros idiomas del modelo base (idiomas exactos no disponibles).
- Razonamiento y respuesta a instrucciones heredados de Gemma-4-E4B-it (variante instruct).
- Procesamiento de contextos muy largos de hasta 131.072 tokens con prefill acelerado mediante BFLA.
- Servicio compatible con la API OpenAI de vLLM (`/v1/chat/completions`).
- Soporte de tensor parallelism para repartir el modelo entre dos GPUs.
- Caché de prefijos automática para reutilizar prefijos comunes entre peticiones.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Análisis de documentos extensos: informes, contratos o expedientes de decenas de miles de tokens que requieren preguntas y respuestas sobre el contenido completo, aprovechando la ventana de 131.072 tokens y el prefill acelerado.
- Resumen de repositorios de código o logs largos: el modelo puede ingerir ficheros completos o trazas de sistema y generar resúmenes o extracciones sin trocear manualmente el contexto.
- Evaluación de benchmarks de contexto largo: investigadores que comparan métodos de atención dispersa pueden reproducir las cifras de LongBench-v2, RULER e InfiniteBench con el mismo launcher.
- Servicio de chat con historial largo: conversaciones multi-turno donde el historial crece hasta decenas de miles de tokens y la caché de prefijos evita recalcular prefijos repetidos.
- Procesamiento por lotes de preguntas sobre una misma base documental: la caché de prefijos automática permite amortizar el prefill del documento común entre peticiones concurrentes (hasta 4 simultáneas).
- Despliegue en infraestructura H100/H200: equipos con GPUs SM90 que necesitan reducir el TTFT en cargas de prefill largas sin cambiar de modelo ni de framework, usando vLLM y el kernel BFLA precompilado.

## Benchmarks y rendimiento

Resultados de LongBench-v2 (503 preguntas, tres ejecuciones, una petición activa, prefill sin trocear, límite de salida de 2.048 tokens):

| Metodo de prefill | Precision | TTFT medio (s) |
|---|---:|---:|
| Dense (Triton) | 35,65 % | 8,891 |
| FlashPrefill V2 | 34,66 % | 2,218 |
| BFLA | 37,11 % | 2,312 |

Resultados de RULER (media de 13 tareas a 32K, 64K y 128K):

| Metodo de prefill | Puntuacion global | Aceleracion TTFT a 128K | Aceleracion E2E a 128K |
|---|---:|---:|---:|
| Dense (Triton) | 90,89 | 1,000× | 1,000× |
| FlashPrefill V2 | 87,00 | 3,780× | 3,537× |
| BFLA | 91,79 | 3,995× | 3,718× |

Resultados de InfiniteBench (media de 12 tareas):

| Metodo de prefill | Media macro | Aceleracion TTFT | Aceleracion E2E |
|---|---:|---:|---:|
| Dense (Triton) | 41,19 | 1,000× | 1,000× |
| FlashPrefill V2 | 40,99 | 3,747× | 2,740× |
| BFLA | 42,25 | 3,906× | 3,222× |

## Requisitos de hardware

- GPU SM90 obligatoria (H100, H200) con memoria suficiente para servir el modelo en BF16, según indica el autor.
- Driver y toolkit CUDA 13.0 compatibles.
- Linux x86-64 y Python 3.12.
- Tensor parallelism opcional a 2 GPUs mediante `TP_SIZE=2`.
- No se documenta el uso en GPUs de consumo (RTX 4090, etc.); el requisito de SM90 lo descarta en la configuración publicada.
- Despliegue mediante vLLM con el launcher `serve.sh` incluido en el repositorio y el kernel BFLA precompilado cargado desde el Hub.
- Latencia: TTFT medio de 2,312 s en LongBench-v2 con BFLA frente a 8,891 s con atención densa; aceleraciones de 3,9× a 4,0× en TTFT a 128K tokens según RULER e InfiniteBench.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Prefill | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-it-BFLA | no disponible | 131.072 | BFLA | Apache 2.0 (launcher) | Hugging Face |
| Gemma-4-E4B-it (base) | no disponible | no disponible | Denso (Triton) | Licencia de Gemma-4-E4B-it | Hugging Face |
| Gemma-4-E4B-it + FlashPrefill V2 | no disponible | 131.072 | FlashPrefill V2 | no disponible | Referenciado en el paper BFLA |

Frente al modelo base, BFLA reduce el TTFT a 128K en torno a 4× y mejora ligeramente la precisión en RULER (91,79 frente a 90,89) e InfiniteBench (42,25 frente a 41,19). Frente a FlashPrefill V2, BFLA obtiene mejor precisión en los tres benchmarks con aceleraciones de prefill comparables o superiores.

## Limitaciones y advertencias

- Requiere GPU SM90 y CUDA 13.0; no es desplegable en GPUs anteriores ni en entornos de consumo con la configuración publicada.
- El repositorio tiene 0 descargas y 3 likes; el soporte de la comunidad y la validación en producción son limitados.
- La licencia Apache 2.0 cubre el launcher; el uso de los pesos está sujeto a la licencia de google/gemma-4-E4B-it, que debe revisarse antes de uso comercial.
- No se documentan idiomas soportados, parámetros totales ni cuantizaciones distintas de BF16.
- El presupuesto de selección de BFLA (Ratio-K 1/3, entre 2.048 y 32.768 tokens) puede afectar a tareas que dependan de tokens clave fuera del subconjunto seleccionado; los benchmarks muestran mejora media, pero no garantizan ausencia de regresiones en casos concretos.
- Los resultados publicados corresponden a una petición activa y prefill sin trocear; el rendimiento con hasta 4 peticiones concurrentes y prefill troceado no está cuantificado en la información disponible.
- Riesgo de alucinación y sesgos heredados del modelo base Gemma-4-E4B-it, no evaluados específicamente en esta variante.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Arepse/Gemma-4-E4B-it-BFLA
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Commit de pesos del modelo base: https://huggingface.co/google/gemma-4-E4B-it/tree/4ecc2ba63bcac23ba4a767fc87025b1450f84c9c
- Repositorio del código BFLA: https://github.com/Alicewithrabbit/BFLA
- Kernel BFLA precompilado: https://huggingface.co/kernels/Arepse/bfla
- Paper BFLA: https://huggingface.co/papers/2605.12193
- Paper BFLA (arXiv HTML): https://arxiv.org/html/2605.12193v2
- Paper BFLA (arXiv): https://arxiv.org/abs/2605.12193
