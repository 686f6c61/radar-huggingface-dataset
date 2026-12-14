# alphaedge-ai/whisper-large-v3-turbo-heb-16384

## Resumen

`whisper-large-v3-turbo-heb-16384` es una version podada (trimmed) de `openai/whisper-large-v3-turbo` publicada por alphaedge-ai, especializada en reconocimiento automatico del habla en hebreo. La poda consiste en reducir el vocabulario del tokenizador de 51.865 a 16.384 tokens, eliminando los tokens poco frecuentes en hebreo, lo que reduce el numero de parametros del modelo en un 5,61% y el tamano del repositorio a 1,5 GB.

El modelo conserva la arquitectura encoder-decoder de Whisper (transformer con encoder convolucional inicial) y la licencia Apache 2.0 del modelo original. Su relevancia practica esta en el despliegue de ASR en hebreo con una huella de memoria menor y una salida de tokens mas corta, lo que puede reducir coste de inferencia y latencia frente al modelo completo, a cambio de perder capacidad multilingue.

No se han publicado resultados de benchmarks especificos para esta variante podada en la informacion disponible; el autor indica que el rendimiento deberia ser similar al original en hebreo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder con encoder convolucional) |
| Parametros totales | 763.461.120 (frente a 808.878.080 del original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo; cuantizacion GGUF/ONNX no documentada) |
| Idiomas soportados | hebreo (he) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un modelo ASR de tipo encoder-decoder entrenado por OpenAI con supervision debil a gran escala (paper arXiv:2212.04356). La variante turbo del original reduce el numero de capas del decoder respecto a `whisper-large-v3` para acelerar la inferencia.

Sobre esa base, alphaedge-ai aplica la tecnica de *trimming* documentada por Hugging Face: se minan 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para estimar la frecuencia de uso de tokens en hebreo y se recorta el vocabulario a 16.384 entradas, un 68,41% menos que las 51.865 originales. No se indica que se haya realizado reentrenamiento adicional de los pesos tras la poda; el modelo se presenta como una version cuantizada/podada del original.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en hebreo.
- Traduccion de audio a texto mediante la tarea `translate` de Whisper (soporte no verificado en esta variante podada).
- Procesamiento de audio a 16 kHz con ventanas de 30 segundos, propio de la arquitectura Whisper.
- Integracion directa con el pipeline `automatic-speech-recognition` de `transformers`.
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- No soporta tool calling, agentes ni modos de razonamiento: es un modelo puramente ASR.
- Capacidad multilingue muy limitada: el vocabulario recortado elimina tokens de otros idiomas, por lo que el rendimiento fuera del hebreo sera degradado segun el propio autor.

## Casos de uso

- Transcripcion de reuniones y llamadas en hebreo: el modelo convierte audio de 16 kHz en texto mediante el pipeline de transformers, con un peso en disco de 1,5 GB que facilita el despliegue en servidores modestos.
- Subtitulado de contenido audiovisual en hebreo: se puede segmentar el audio en ventanas de 30 s y transcribir cada una, aprovechando la reduccion de vocabulario para disminuir el coste por token generado.
- Atencion al cliente con grabaciones en hebreo: transcripcion por lotes de llamadas para analitica y busqueda de texto, con una huella de memoria menor que el modelo completo.
- Archivado y busqueda de audio en hebreo: indexacion de grabaciones historicas o podcasts convirtiendo el audio a texto para busqueda posterior.
- Integracion en pipelines de datos para fine-tuning: generacion de transcripciones pseudo-etiquetadas en hebreo que alimenten datasets de entrenamiento de otros modelos.
- Despliegue en edge o entornos con GPU consumer: al ocupar menos VRAM que el modelo original, cabe en GPUs de gama media para inferencia en tiempo casi real sobre audio corto.
- Accesibilidad: generacion de transcripciones en tiempo real o diferido para contenido en hebreo dirigido a personas con discapacidad auditiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo declara que el modelo podado "deberia comportarse de forma similar al original" en hebreo, sin cifras de WER ni comparativas medidas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5-2 GB en fp32 para los 763 M de parametros (los pesos safetensors del repo ocupan 1,5 GB); en fp16 o bf16 se reduce a unos 1,5 GB o menos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100, etc.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (incluso integradas con suficiente memoria compartida, con latencia mayor).
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de Hugging Face (tag `endpoints_compatible`), y en general cualquier runtime que cargue safetensors; no se documentan conversiones a GGUF, ONNX ni soporte en llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; la version turbo del modelo original esta disenada para reducir latencia frente a `whisper-large-v3`, pero no hay cifras para esta variante.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-large-v3-turbo-heb-16384 | 763 M | 16.384 | hebreo | Apache 2.0 | Version podada para hebreo, 1,5 GB |
| openai/whisper-large-v3-turbo | 809 M | 51.865 | multilingue | Apache 2.0 | Modelo base, mayor huella y soporte multilingue |
| openai/whisper-large-v3 | no disponible en la informacion | no disponible | multilingue | Apache 2.0 | Version no turbo, mayor coste de inferencia |
| openai/whisper-small | no disponible en la informacion | no disponible | multilingue | Apache 2.0 | Alternativa mas ligera, menor precision esperada |

La ventaja de esta variante es el menor tamano de vocabulario y de pesos (5,61% menos parametros) con licencia Apache 2.0; la contrapartida es la perdida de capacidad multilingue y la ausencia de benchmarks publicados que cuantifiquen la degradacion en hebreo.

## Limitaciones y advertencias

- El vocabulario recortado elimina tokens de otros idiomas: el rendimiento fuera del hebreo sera degradado, segun advierte el propio autor.
- No hay benchmarks publicados para esta variante; la afirmacion de rendimiento similar al original en hebreo no esta respaldada con cifras.
- Riesgo de alucinacion propio de Whisper en audio con ruido, silencios o habla no hebrea, especialmente al forzar el idioma `hebrew`.
- La poda del vocabulario puede afectar a nombres propios, terminos tecnicos o prestamos linguisticos poco frecuentes en hebreo.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones del modelo base de OpenAI.
- El modelo esta pensado solo para ASR; no debe usarse para tareas de generacion de texto, razonamiento o agentes.
- El pipeline requiere audio remuestreado a 16 kHz; no hacerlo degrada la transcripcion.
- El numero de descargas (25) y likes (0) es muy bajo, por lo que la validacion comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-large-v3-turbo-heb-16384
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Imagen de estadisticas del autor: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/whisper-large-v3-turbo-16384.png
