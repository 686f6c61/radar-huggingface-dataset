# kjarni-ai/ecapa-voxceleb

## Resumen

`kjarni-ai/ecapa-voxceleb` es una conversión a `safetensors` del modelo `speechbrain/spkrec-ecapa-voxceleb`, un sistema de extracción de embeddings de hablante basado en la arquitectura ECAPA-TDNN y entrenado sobre VoxCeleb 1 y 2. El modelo transforma fragmentos de audio de voz a 16 kHz en un vector de 192 dimensiones que representa la identidad de la voz, de modo que dos grabaciones de la misma persona producen vectores próximos en el espacio de embeddings. Es la base técnica de tareas de verificación de hablante (comparar dos audios para decidir si son la misma voz) y de diarización (etiquetar quién habla en cada tramo de una transcripción).

La relevancia de esta réplica concreta es de empaquetado: los pesos son idénticos tensor a tensor a los del checkpoint original `embedding_model.ckpt` de SpeechBrain, con los mismos nombres, eliminando únicamente los contadores de paso de BatchNorm que no se usan en inferencia. Según la model card, la implementación de Kjarni reproduce la salida de `encode_batch` de SpeechBrain hasta precisión de coma flotante. El modelo tiene 20.805.952 parámetros y el repositorio ocupa unos 0,1 GB.

Se trata de un modelo de clasificación de audio (pipeline `audio-classification`) con licencia Apache-2.0, publicado por kjarni-ai como parte de su librería `kjarni`. En el momento de la consulta el soporte de Kjarni para este modelo está en desarrollo y los ejemplos de uso se publicarán con la versión que lo incorpore.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (red neuronal convolucional con atención y estadísticas de pooling) |
| Parametros totales | 20.805.952 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de audio; procesa segmentos de voz a 16 kHz) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (modelo independiente del idioma; entrenado sobre VoxCeleb) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) |
| Dimensión del embedding | 192 |
| Frecuencia de muestreo | 16 kHz |
| Pipeline | audio-classification |
| Modelo base | speechbrain/spkrec-ecapa-voxceleb |
| Librería | kjarni |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

ECAPA-TDNN (Emphasized Channel Attention, Propagation and Aggregation Time Delay Neural Network) es una arquitectura convolucional de tipo TDNN pensada para reconocimiento de hablante. Combina capas convolucionales con dilatación creciente, atención por canales (SE-Res2Block), agregación de estadísticas multicapa y pooling con atención, y produce un embedding de 192 dimensiones por segmento de audio. El modelo se entrena con pérdida de clasificación de hablante y funciona como extractor de características: el embedding resultante se compara mediante distancia coseno o una función de puntuación aprendida.

Los pesos proceden del modelo de SpeechBrain entrenado sobre VoxCeleb 1 y 2, un corpus de audio de voz extraído de vídeos de YouTube con miles de hablantes. La model card no detalla el número de tokens, la composición exacta del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO (no aplicables a este tipo de modelo). La conversión a `safetensors` mantiene los tensores originales con los mismos nombres y omite solo los contadores de paso de BatchNorm, no usados en inferencia. La model card indica que la versión de Kjarni coincide con `encode_batch` de SpeechBrain hasta precisión de coma flotante.

## Capacidades

- Extracción de embeddings de hablante de 192 dimensiones a partir de audio de voz a 16 kHz.
- Verificación de hablante: comparar dos grabaciones para determinar si pertenecen a la misma voz.
- Identificación de hablante: asignar un audio a un hablante conocido mediante comparación con embeddings de referencia.
- Diarización de hablantes: etiquetar qué hablante interviene en cada tramo de una transcripción, reutilizando el embedding para reconocer voces posteriormente.
- Procesamiento por lotes (`encode_batch` en la implementación original de SpeechBrain).
- Independencia del idioma: el modelo modela características de voz, no contenido lingüístico.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni modo de pensamiento; es un modelo exclusivamente de audio.

## Casos de uso

- Verificación biométrica de voz en autenticación: comparar la voz de un usuario con su embedding de referencia almacenado y aplicar un umbral de distancia coseno para aceptar o rechazar el acceso. El modelo es adecuado porque su embedding de 192 dimensiones está diseñado específicamente para separar voces distintas y agrupar la misma voz entre grabaciones.
- Diarización de reuniones y transcripciones: tras transcribir una reunión, extraer un embedding por tramo de voz y agruparlos para asignar etiquetas de hablante. El modelo permite reconocer de nuevo a un hablante ya visto en otras grabaciones.
- Búsqueda de hablante en archivos de audio: indexar los embeddings de miles de fragmentos y recuperar por similitud coseno todos los tramos que corresponden a una voz de consulta.
- Detección de reutilización de audio o suplantación: comparar la voz de un audio sospechoso con las voces registradas para detectar si una grabación nueva corresponde a un hablante ya conocido.
- Etiquetado de datasets de voz: generar embeddings para agrupar y deduplicar hablantes en corpus de audio antes de entrenar otros modelos de reconocimiento de voz.
- Control de calidad en atención al cliente: verificar que la persona que llama coincide con el titular registrado antes de aplicar políticas de cuenta, usando el embedding como señal adicional en el flujo de autenticación.
- Análisis de podcasts y medios: separar y contar hablantes en emisiones largas dividiendo el audio en segmentos y agrupando los embeddings resultantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de EER (Equal Error Rate), precisión de verificación ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene aproximadamente 20,8 millones de parámetros (unos 83 MB en float32 y unos 42 MB en float16). El consumo de memoria es muy bajo y está dominado por el búfer de audio y las activaciones intermedias, no por los pesos.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no requiere A100, H100 ni tarjetas de gama alta. Funciona correctamente en GPUs consumer como RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en cualquier GPU consumer y en CPU; el cuello de botella en producción será el preprocesado de audio y el número de segmentos a procesar, no la memoria.
- Opciones de despliegue: la librería `kjarni` (soporte en desarrollo según la model card) y SpeechBrain, dado que los pesos son compatibles con el checkpoint original. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son adecuadas para un modelo de audio de este tipo.
- Latencia y throughput estimados: no disponibles. La model card no proporciona cifras de latencia ni de segmentos por segundo.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/ecapa-voxceleb | ECAPA-TDNN | 20,8 M | 192 | Apache-2.0 | Hugging Face (formato safetensors) |
| speechbrain/spkrec-ecapa-voxceleb | ECAPA-TDNN | 20,8 M | 192 | Apache-2.0 | Hugging Face (checkpoint SpeechBrain) |
| Modelos x-vector de SpeechBrain | TDNN con pooling estadístico | No disponible en la información | No disponible | Apache-2.0 | Hugging Face |
| WavLM / HuBERT fine-tuned para hablante | Transformer | Cientos de millones | Variable | Variable según checkpoint | Hugging Face |

La comparativa más directa es con `speechbrain/spkrec-ecapa-voxceleb`: son el mismo modelo con distinto empaquetado de pesos. La réplica de kjarni-ai ofrece `model.safetensors` y nombres de tensor idénticos, mientras que el original usa el formato de checkpoint de SpeechBrain. No se dispone de datos de rendimiento comparativo entre ambos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrenó sobre VoxCeleb, un corpus de vídeos de YouTube con una distribución demográfica concreta; puede rendir peor en voces fuera de esa distribución (acentos, edades, condiciones de grabación no representadas).
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y falsos negativos en la verificación de hablante; el umbral de decisión debe calibrarse por caso de uso.
- Limitaciones de contexto o idioma: el modelo no procesa texto ni tiene ventana de contexto lingüística; espera audio de voz a 16 kHz. La model card no declara idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución. Se debe mantener el aviso de licencia y la atribución al equipo de SpeechBrain.
- Caveat de producción: el soporte de Kjarni está en desarrollo según la model card; los ejemplos de uso no están disponibles todavía. Para producción inmediata conviene usar el checkpoint original de SpeechBrain o validar la réplica de kjarni-ai contra él.
- La conversión omite los contadores de paso de BatchNorm; esto es seguro para inferencia, pero no para reanudar entrenamiento desde estos pesos.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/ecapa-voxceleb
- Modelo base en Hugging Face: https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb
- Sitio de Kjarni: https://kjarni.ai
- Paper de SpeechBrain (arXiv:2106.04624): https://arxiv.org/abs/2106.04624
