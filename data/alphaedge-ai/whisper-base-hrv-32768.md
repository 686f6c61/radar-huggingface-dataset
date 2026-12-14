# alphaedge-ai/whisper-base-hrv-32768

## Resumen

`alphaedge-ai/whisper-base-hrv-32768` es una variante podada (trimmed) de `openai/whisper-base`, el modelo de reconocimiento automático del habla de OpenAI presentado en el paper *Robust Speech Recognition via Large-Scale Weak Supervision* (Radford et al., 2022). El autor, alphaedge-ai, ha aplicado la técnica de trimming descrita en el blog de Hugging Face para reducir el vocabulario del tokenizador de 51.865 a 32.768 tokens, especializándolo para el idioma croata (`hr`).

El resultado es un modelo un 13,47 % más pequeño en número de parámetros (62.816.256 frente a 72.593.920 del original), con un repositorio de apenas 0,1 GB en formato safetensors y compatible con la librería `transformers`. La reducción de vocabulario disminuye la huella de memoria y el tamaño de la matriz de embeddings, manteniendo la arquitectura encoder-decoder original de Whisper.

Es relevante porque demuestra una vía práctica de especialización de modelos ASR multilingües para un idioma concreto sin reentrenar: se eliminan los tokens poco frecuentes en croata, lo que abarata el despliegue en entornos con recursos limitados. La contrapartida es que el modelo pierde capacidad para otros idiomas distintos del croata.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder seq2seq para ASR) |
| Parametros totales | 62.816.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estándar de transformers) |
| Idiomas soportados | croata (`hr`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamaño del repo 0,1 GB, pipeline `automatic-speech-recognition`, librería `transformers`, 26 descargas, 0 likes, creado el 2026-05-29 y actualizado el 2026-12-14. Etiquetas relevantes: `trimmed`, `region:eu`, `endpoints_compatible`.

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper base: un transformer encoder-decoder con encoder de audio y decoder de texto, entrenado originalmente por OpenAI con supervisión débil a gran escala (paper arXiv:2212.04356). El modelo no se ha reentrenado desde cero; la modificación consiste en el podado del vocabulario del tokenizador y de las filas/columnas correspondientes de la matriz de embeddings.

El proceso de trimming se realizó minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens más frecuentes en croata, y se conservaron los 32.768 tokens más relevantes. Esto supone una reducción del 36,82 % en el tamaño del vocabulario y del 13,47 % en parámetros totales. No se dispone de información sobre fine-tuning adicional, RLHF/DPO ni datos de audio empleados en el proceso.

## Capacidades

- Reconocimiento automático del habla (ASR) en croata, con salida de transcripción en texto.
- Tareas de traducción y transcripción propias de Whisper, controladas mediante `generate_kwargs` (`language: "croatian"`, `task: "transcribe"`).
- Entrada de audio muestreada a 16 kHz, tal como exige el modelo (ejemplo con `librosa.load(..., sr=16000)`).
- Compatible con el pipeline `automatic-speech-recognition` de `transformers` y con `AutoProcessor`.
- No dispone de soporte de tool calling, agentes, visión, audio de salida ni modo de razonamiento.
- Capacidad multilingüe limitada: al eliminar tokens no frecuentes en croata, el rendimiento en otros idiomas puede degradarse.

## Casos de uso

- Transcripción de reuniones y llamadas en croata: el modelo puede procesar audio en ventanas de 30 s y devolver texto plano, adecuado para generar actas automáticas en entornos corporativos croatas.
- Subtitulado de vídeo en croata: integrado en un pipeline que segmenta el audio y pasa cada fragmento al modelo para producir subtítulos sincronizados.
- Atención al cliente con voz en croata: transcripción de grabaciones de centros de contacto para análisis de calidad y extracción de motivos de llamada.
- Archivado y búsqueda de contenido audiovisual: indexación de audio histórico en croata para permitir búsquedas textuales posteriores.
- Aplicaciones de accesibilidad: generación de transcripciones en tiempo casi real para personas con discapacidad auditiva en contextos de habla croata.
- Despliegue en dispositivos con recursos limitados: gracias a su tamaño reducido (62,8 M de parámetros, repo de 0,1 GB), es viable en CPU o GPUs de gama baja para tareas de transcripción por lotes.
- Prototipado de pipelines ASR específicos para croata: sirve como punto de partida para fine-tuning adicional sobre dominios concretos (legal, médico, etc.).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica que el modelo "debería comportarse de forma similar al original" en croata, sin aportar métricas de WER ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 0,25 GB de pesos, más overhead de activaciones; en la práctica cabe en cualquier GPU con 1-2 GB de VRAM.
- En cuantización a 8 bits o 4 bits, la huella se reduce por debajo de 100 MB, apta para CPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en GPUs de datacenter (A100, H100) aunque no son necesarias.
- Cabe en GPU consumer y en CPU; el repo de 0,1 GB facilita el despliegue en entornos edge.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), potencialmente `whisper.cpp` u `Ollama` si se convierte a GGUF (no confirmado en la información disponible); el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto audio |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-base-hrv-32768 | 62,8 M | 32.768 | croata | apache-2.0 | 30 s (Whisper) |
| openai/whisper-base | 72,6 M | 51.865 | multilingüe | apache-2.0 | 30 s |
| openai/whisper-small | 244 M | 51.865 | multilingüe | apache-2.0 | 30 s |
| openai/whisper-tiny | 39 M | 51.865 | multilingüe | apache-2.0 | 30 s |

El modelo podado se sitúa entre `whisper-tiny` y `whisper-base` en tamaño, pero especializado en croata. Frente a `whisper-base` original, sacrifica cobertura multilingüe a cambio de menor huella de memoria. Frente a `whisper-small`, es mucho más ligero pero con menor capacidad general. No se dispone de datos de rendimiento comparativo (WER) en la información proporcionada.

## Limitaciones y advertencias

- Especialización en un único idioma: el rendimiento en idiomas distintos del croata puede degradarse significativamente porque se eliminaron tokens no frecuentes en croata.
- Riesgo de alucinación: como todos los modelos Whisper, puede generar texto inventado en segmentos de silencio o audio ruidoso.
- No se han publicado métricas de WER ni evaluaciones cuantitativas; la afirmación de rendimiento "similar al original" no está respaldada con datos.
- La ventana de audio está limitada a 30 s por fragmento (característica de Whisper); audios más largos requieren segmentación previa.
- Licencia apache-2.0: permite uso comercial con atribución, pero conviene revisar las condiciones del modelo base y del dataset de minado.
- El modelo tiene muy poca tracción (26 descargas, 0 likes), por lo que no hay validación comunitaria ni reportes de uso en producción.
- No se especifica si el trimming afecta a tokens especiales de tareas (transcribe/translate) o de control de idioma; conviene validar el comportamiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-base-hrv-32768
- Modelo base: https://huggingface.co/openai/whisper-base
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
