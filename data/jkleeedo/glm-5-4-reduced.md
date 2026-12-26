# jkleeedo/GLM-5.4-Reduced

## Resumen

GLM-5.4 Reduced es un checkpoint de texto de contexto corto derivado del modelo GLM-5.4 de Z.AI, publicado por el usuario jkleeedo en Hugging Face. Se trata de una reducción del checkpoint original que conserva la totalidad de los 19.200 expertos enrutados (cada capa sigue seleccionando 8 de sus 256 expertos por token), pero con archivos de menor tamaño que permiten intercambiar ancho de banda de almacenamiento por memoria de GPU. El repositorio ocupa 410,76 GB repartidos en 685 archivos de pesos verificados.

La relevancia de esta ficha radica en que no es un modelo estándar cargable con Transformers, vLLM o GGUF: incluye su propio runtime en PyTorch y Triton que lee un layout personalizado, y está diseñado para ejecutarse bien con un solo GPU mediante streaming de expertos desde NVMe (probado en una NVIDIA RTX PRO 6000 Blackwell de 96 GB) o bien con ocho GPU manteniendo todos los expertos residentes en memoria. La licencia es la del modelo base (GLM-5.4), etiquetada como "other".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada de GLM-5.4; 256 expertos por capa, 8 seleccionados por token, 19.200 expertos enrutados totales, con expertos compartidos y un bloque intermedio repetido |
| Parametros totales | no disponible (el repositorio indica 410,76 GB de pesos de inferencia; no se publica el recuento de parametros) |
| Parametros activos | no disponible (8 de 256 expertos enrutados por token y por capa; no se especifica el numero exacto de parametros activos) |
| Longitud de contexto | no disponible (descrito como "short-context", sin cifra concreta) |
| Tipos de cuantizacion | 4-bit (tag del repositorio); no se detallan esquemas adicionales |
| Idiomas soportados | Ingles (en) |
| Licencia | glm-5.4 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | Layout personalizado con runtime propio en PyTorch y Triton; manifiesto en `weights.json`. No compatible con Transformers, vLLM ni GGUF |

## Arquitectura y entrenamiento

El modelo es una reducción del checkpoint GLM-5.4 de Z.AI, con relación `quantized` respecto al modelo base. Mantiene la estructura MoE completa: todas las capas conservan sus 256 expertos y la selección de 8 por token, incluyendo el bloque intermedio repetido (un paso de decodificación realiza 103 visitas a capas dispersas). La reducción afecta al tamaño en disco de los archivos de pesos, no al número de expertos, de modo que el conjunto de pesos de inferencia queda en 410,76 GB con 373,71 GB correspondientes a expertos enrutados (frente a 747,42 GB en el original, según el gráfico del repositorio).

No se proporciona información sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. La innovación técnica destacable de esta release no está en el entrenamiento, sino en el runtime de inferencia: un motor en PyTorch y Triton que implementa streaming de expertos seleccionados desde almacenamiento local hacia memoria de GPU mediante búferes fijados (pinned) en host, y un modo multi-GPU donde cada proceso posee 8 cabezas de atención y 32 expertos por capa dispersa, con suma de salidas de expertos en FP32 entre rangos y los expertos compartidos añadidos una sola vez por el rango cero.

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`).
- Razonamiento y respuesta a preguntas de formato corto (en la prueba publicada responde correctamente a "What follows 207?" con "208 follows 207.").
- Ejecución en modo de un solo prompt a la vez: tanto el ejecutor de una GPU como el de ocho GPU procesan una petición cada vez.
- Inferencia con expertos en streaming desde NVMe (un GPU) o con expertos residentes en memoria (ocho GPU).
- No se documentan capacidades de código, matemáticas avanzadas, visión, audio, tool calling ni modo de razonamiento extendido (etiquetas think).
- Soporte multilingüe no documentado; la model card solo declara inglés.

## Casos de uso

- Evaluación de modelos MoE de gran escala en un único GPU: el runtime permite cargar el backbone y una zona de staging de unos 37,67 GB en una RTX PRO 6000 Blackwell de 96 GB, dejando el resto de expertos en NVMe. Es adecuado para equipos que quieren inspeccionar el comportamiento de GLM-5.4 sin un clúster de ocho GPU.
- Investigación sobre offloading y streaming de expertos: el modelo expone un caso real donde cada posición evaluada mueve 16,04 GB hacia la GPU, lo que permite medir el impacto de la velocidad de disco, el acierto de la caché del sistema operativo y el ancho de banda host-a-dispositivo en la latencia final.
- Inferencia en clúster de ocho GPU con pesos residentes: en configuraciones DGX A100 (8 × 80 GB) o DGX H100 (8 × 80 GB), cada rango gestiona 8 cabezas de atención y 32 expertos por capa, adecuado para entornos con interconexión rápida donde se prioriza evitar la lectura de disco.
- Pruebas de verificación de integridad de checkpoints: el manifiesto `weights.json` y el comando `runtime.verify --sha256` permiten validar los 685 archivos y sus digests, útil en pipelines de auditoría de modelos.
- Benchmarking de latencia en escenarios de contexto corto: con 18 tokens de prompt y 13 tokens de salida documentados, sirve como referencia para comparar tiempos de carga (16,17 s), tiempo hasta el primer token (57,98 s) y velocidad de decodificación (0,41 tokens/s) en configuraciones de un solo GPU.
- Desarrollo de runtimes alternativos: al usar un layout propio no compatible con Transformers, vLLM ni GGUF, el repositorio es un caso de estudio para implementar cargadores personalizados en PyTorch y Triton con requisitos de compute capability 8.0 o superior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni métricas de precisión). Los únicos datos de rendimiento son de una prueba puntual en una RTX PRO 6000 Blackwell Server Edition con 96 GB de VRAM, 128 GiB de RAM de host y NVMe local:

| Metrica | Valor |
|---|---|
| Carga del modelo | 16,17 s |
| Tiempo hasta el primer token | 57,98 s |
| Decodificacion de 12 tokens adicionales | 29,25 s (0,41 tokens/s) |
| Pico de asignacion de PyTorch | 37,70 GB (35,11 GiB), sin contar overhead del driver |
| Lectura de disco durante la prueba | 146,88 GB leidos; 481,15 GB de pesos preparados en 30 posiciones |
| Memoria de GPU antes de KV cache y contexto CUDA | ~37,67 GB |

La propia model card advierte que se trata de una ejecución corta sin calentamiento y que no establece rendimiento medio ni precisión general.

## Requisitos de hardware

- VRAM para un GPU con streaming de expertos: unos 37,67 GB para backbone y zona de staging, más KV cache, contexto CUDA y tensores temporales. Probado en una RTX PRO 6000 Blackwell Server Edition de 96 GB.
- RAM de host: unos 156 MB de búferes fijados de staging, además de Python, el sistema operativo y la caché de archivos. Con 384 GiB de RAM de host se podría cachear el conjunto completo de expertos (373,71 GB).
- Almacenamiento: al menos 420 GB libres en un disco local rápido para el snapshot, más espacio para Python, PyTorch y el toolchain de CUDA. Las cifras de disco usan GB decimales.
- GPUs recomendadas: RTX PRO 6000 Blackwell Server Edition (96 GB, probada), RTX PRO 6000 Blackwell Workstation Edition (96 GB, misma clase de capacidad, no probada en este repositorio), DGX A100 640 GB (8 × 80 GB, encaja en el presupuesto de memoria de ocho rangos; la variante 8 × 40 GB no), DGX H100 (8 × 80 GB, compatibilidad estimada). DGX Spark (hasta 128 GB unificados) requeriría streaming de expertos y su compatibilidad ARM está sin probar.
- Compatibilidad: Linux, Python 3.11–3.13, PyTorch con CUDA, Triton y GPU con compute capability 8.0 o superior. La ejecución de referencia usó Python 3.13, PyTorch 2.10.0 con CUDA 13.0, Triton 3.6.0, NumPy 2.3.5 y tokenizers 0.22.2.
- Opciones de despliegue: solo el runtime propio del repositorio (`runtime.wor...`). No es compatible con Transformers, vLLM, llama.cpp, Ollama ni GGUF.
- Latencia y throughput: 0,41 tokens/s en la prueba de un GPU con 13 tokens generados y contexto corto. No hay datos de throughput para la configuración de ocho GPU ni para cargas sostenidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4 Reduced (jkleeedo) | no disponible (410,76 GB de pesos; 19.200 expertos enrutados) | no disponible (short-context) | 0,41 tokens/s en 1 GPU RTX PRO 6000; sin benchmarks de precisión | glm-5.4 ("other") | Hugging Face, runtime propio |
| GLM-5.4 (zai-org) | no disponible en la informacion proporcionada | no disponible | no disponible | glm-5.4 ("other") | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados en la información proporcionada para comparar con otros modelos MoE de escala similar.

## Limitaciones y advertencias

- Sesgos conocidos: no se documenta ningún análisis de sesgos en la model card.
- Riesgo de alucinación: sin benchmarks ni evaluaciones de calidad, el riesgo no está cuantificado; la única prueba publicada es una pregunta aritmética trivial.
- Limitación de contexto: el modelo se describe como de contexto corto, aunque no se indica la longitud máxima; no es adecuado para tareas que requieran ventanas largas.
- Idioma: solo se declara inglés; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Licencia: es la licencia glm-5.4 de Z.AI, etiquetada como "other"; antes de cualquier uso comercial es imprescindible revisar el enlace a la licencia incluido en el repositorio, ya que no se especifican aquí las restricciones concretas.
- Compatibilidad: los archivos no se pueden cargar con Transformers, vLLM ni GGUF; cualquier integración en producción exige el runtime personalizado del repositorio o la escritura de un cargador propio.
- Rendimiento: la configuración de un GPU depende de la velocidad del disco, la caché del sistema operativo y el ancho de banda host-a-dispositivo, con 0,41 tokens/s medidos en un caso puntual; los requisitos mínimos de memoria están sin probar.
- Ejecución de un solo prompt a la vez: ambos ejecutores procesan una petición por vez, lo que limita el despliegue en servicios concurrentes sin batching propio.
- Hardware: el soporte para DGX A100, DGX H100 y DGX Spark es una estimación de capacidad, no una compatibilidad verificada; la compatibilidad ARM está sin probar.
- Repositorio: 0 descargas y 0 likes en el momento de la consulta, publicación reciente (creado y actualizado el 25 de diciembre de 2026), sin evidencia comunitaria de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jkleeedo/GLM-5.4-Reduced
- Modelo base GLM-5.4: https://huggingface.co/zai-org/GLM-5.4
- Licencia GLM-5.4: https://huggingface.co/zai-org/GLM-5.4/blob/e123c583d8cea643b7fec941d9b4b925a4ca4c2b/LICENSE
- Directorio de GLM-5.4 en Hugging Face: https://huggingface.co/zai-org/GLM-5.4/tree/e123c583d8cea643b7fec941d9b4b925a4ca4c2b
- Manifiesto de pesos: https://huggingface.co/jkleeedo/GLM-5.4-Reduced/blob/main/weights.json
- Instancias AWS g7e (RTX PRO 6000 Blackwell Server Edition): https://aws.amazon.com/ec2/instance-types/g7e/
- RTX PRO 6000 Blackwell Workstation Edition: https://www.nvidia.com/en-us/products/workstations/professional-desktop-gpus/rtx-pro-6000/
- NVIDIA DGX A100: https://docs.nvidia.com/dgx/dgxa100-user-guide/introduction-to-dgxa100.html
- NVIDIA DGX Spark: https://www.nvidia.com/en-us/products/workstations/dgx-spark/
