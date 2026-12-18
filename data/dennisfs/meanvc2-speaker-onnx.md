# DennisFs/MeanVC2-speaker-onnx

## Resumen

MeanVC2-speaker-onnx es la exportación a ONNX del codificador de hablante (speaker encoder) utilizado por MeanVC2, un sistema de conversión de voz. El modelo combina un backbone WavLM-Large con una cabeza ECAPA-TDNN para transformar una grabación de referencia en un vector de hablante de 256 dimensiones. Lo publica el usuario DennisFs en Hugging Face bajo licencia CC BY-SA 3.0.

El repositorio incluye dos variantes del mismo modelo: una en FP32 (1,3 GB) y otra cuantizada a INT8 (388 MB) con cuantización dinámica por canal. La exportación se realizó con el script `export_speaker.py` incluido en el propio repositorio, y se valida frente a la implementación original en PyTorch con diferencias máximas de 3e-6 (FP32) y 0,026 (INT8), con similitud coseno superior a 0,999 en ambos casos.

Su relevancia es práctica: permite ejecutar la extracción de embeddings de hablante sin dependencias de PyTorch, con un runtime ONNX ligero y una versión INT8 unas 2,4 veces más rápida en CPU, lo que facilita integrar MeanVC2 en pipelines de conversión de voz en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WavLM-Large (backbone) + ECAPA-TDNN (cabeza de embedding de hablante) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de audio truncada a los primeros 15 s |
| Tipos de cuantizacion | FP32 y INT8 (cuantizacion dinamica por canal) |
| Idiomas soportados | no disponible (modelo de representacion de hablante, independiente del idioma) |
| Licencia | CC BY-SA 3.0 |
| Formato de pesos | ONNX (`speaker.onnx` FP32 de 1,3 GB; `speaker.int8.onnx` INT8 de 388 MB) |

## Arquitectura y entrenamiento

El modelo es un codificador de hablante compuesto por dos etapas: un backbone WavLM-Large que extrae representaciones del audio y una cabeza ECAPA-TDNN que las agrega en un vector de 256 dimensiones. La salida es un embedding en bruto, sin normalización L2, equivalente al que produce el script `preprocess/extract_spk_emb.py` de la implementación original de MeanVC2.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens o muestras de audio utilizadas, ni sobre si hubo ajuste fino con objetivos específicos de verificación de hablante. La exportación a ONNX se generó a partir del checkpoint original mediante `export_speaker.py`, y la cuantización INT8 se describe como una modificación respecto al modelo original. El repositorio incluye un fichero `NOTICE`, un directorio `licenses/` con las atribuciones correspondientes y un fichero `SHA256SUMS` para verificar las descargas.

## Capacidades

- Extracción de embeddings de hablante de 256 dimensiones a partir de audio de referencia.
- Entrada de audio mono a 16 kHz en formato float32 con forma `[1, samples]`.
- Preprocesado requerido: decodificar el audio, promediar canales a mono, remuestrear a 16 kHz si es necesario y truncar a los primeros 15 segundos.
- Inferencia mediante runtime ONNX, sin dependencia de PyTorch.
- Variante INT8 con cuantización dinámica por canal, aproximadamente 2,4 veces más rápida en CPU que la FP32.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades multimodales: es exclusivamente un codificador de voz.

## Casos de uso

- Conversión de voz (voice conversion) con MeanVC2: el modelo genera el vector de hablante a partir de una grabación de referencia que el sistema de conversión utiliza para transferir la identidad vocal del locutor al audio objetivo. Es el caso de uso principal para el que se publica este repositorio.
- Clonación de voz en pipelines de síntesis: el embedding de 256 dimensiones puede alimentar un modelo TTS condicionado por hablante, permitiendo generar voz con la timbre de un locutor de referencia sin reentrenar el sintetizador.
- Verificación de hablante en aplicaciones de autenticación: comparando la similitud coseno entre embeddings de dos grabaciones se puede construir un sistema de comprobación de identidad vocal; la versión INT8 reduce el coste en CPU para despliegues en servidor sin GPU.
- Indexado y búsqueda de locutores en archivos de audio: extraer embeddings de grandes volúmenes de grabaciones y agruparlas por similitud permite diarización aproximada o recuperación de intervenciones de un mismo hablante.
- Despliegue en entornos con recursos limitados: la variante INT8 de 388 MB cabe en máquinas sin GPU y con poca RAM, lo que facilita integrar la extracción de embeddings en servicios edge o contenedores ligeros.
- Integración en pipelines de procesado de audio en producción: al ser un grafo ONNX estándar, se puede ejecutar con ONNX Runtime en C++, Python, Java o C#, y encadenar con etapas de decodificación y remuestreo sin levantar un entorno PyTorch completo.
- Evaluación comparativa de modelos de voz: los embeddings sirven como métrica objetiva de similitud de hablante entre audio original y audio convertido en experimentos de conversión de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de fidelidad de la exportación frente a la implementación original en PyTorch, medidas en CPU con 6 hilos:

| Variante | Diferencia absoluta máxima | Similitud coseno mínima | Velocidad relativa |
|---|---|---|---|
| FP32 | ~3e-6 | >= 0,9999998 | referencia |
| INT8 | hasta 0,026 | >= 0,999 | ~2,4x más rápida |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con el modelo FP32 de 1,3 GB y la variante INT8 de 388 MB, el consumo en memoria es del orden de esos tamaños más los buffers de activación del backbone WavLM-Large, que no se detallan.
- GPU recomendadas: no disponible. El modelo está exportado a ONNX y puede ejecutarse en CPU; no se especifican GPU concretas.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con varios GB de VRAM, dado el tamaño de los pesos, aunque no hay datos publicados de consumo real.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), con los ficheros `speaker.onnx` o `speaker.int8.onnx`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un codificador de hablante.
- Latencia y throughput: la única referencia es que la variante INT8 es aproximadamente 2,4 veces más rápida que la FP32 en CPU con 6 hilos; no se publican valores absolutos de latencia ni de throughput.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia cualitativa de la categoría (codificadores de hablante), se pueden citar alternativas conocidas del ecosistema, aunque sin datos comparativos verificados en esta ficha:

| Modelo | Backbone / cabeza | Embedding | Licencia | Disponibilidad |
|---|---|---|---|---|
| MeanVC2-speaker-onnx | WavLM-Large + ECAPA-TDNN | 256 dims | CC BY-SA 3.0 | ONNX en Hugging Face |
| SpeechBrain ECAPA-TDNN | ECAPA-TDNN | 192 dims | Apache 2.0 | PyTorch en Hugging Face |
| WavLM-based speaker models (p. ej. Microsoft WavLM) | WavLM | variable | MIT (WavLM base) | Hugging Face |

Los datos de parámetros, contexto y rendimiento de estas alternativas no están disponibles en la información proporcionada y no se comparan numéricamente.

## Limitaciones y advertencias

- Es un codificador de hablante, no un modelo generativo: no produce texto ni audio, solo vectores de 256 dimensiones.
- La entrada debe preprocesarse exactamente como se indica (mono, 16 kHz, truncado a 15 s); no hacerlo degrada la correspondencia con la implementación original.
- El audio se trunca a los primeros 15 segundos, por lo que grabaciones más largas pierden información.
- La salida no está normalizada L2; si se comparan embeddings con similitud coseno hay que normalizar o usar una métrica invariante a escala.
- La cuantización INT8 introduce diferencias de hasta 0,026 en la salida respecto a FP32; para aplicaciones sensibles a la precisión del embedding conviene validar con la variante FP32.
- Licencia CC BY-SA 3.0: permite uso comercial, pero exige atribución y compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo en productos propietarios.
- No se especifican sesgos ni el conjunto de datos de entrenamiento, por lo que no se puede evaluar el comportamiento del modelo en acentos, idiomas o condiciones acústicas concretas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente sin validación de la comunidad.
- Verificar la integridad de las descargas con `SHA256SUMS` antes de usarlas en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DennisFs/MeanVC2-speaker-onnx
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
