# Mixpeek/spkrec-ecapa-voxceleb-safetensors

## Resumen

Mixpeek/spkrec-ecapa-voxceleb-safetensors es una conversion a formato safetensors del modelo de embeddings de hablante ECAPA-TDNN de SpeechBrain, entrenado originalmente sobre VoxCeleb 1 y 2. No es un modelo generativo: su funcion es transformar una grabacion de voz en un vector de 192 dimensiones que representa la identidad del hablante, util para tareas de verificacion e identificacion de locutor.

La relevancia de esta variante concreta es de infraestructura: sustituye el checkpoint original en pickle (`embedding_model.ckpt`) por un fichero safetensors que se carga sin ejecutar codigo arbitrario, lo que elimina el riesgo de deserializacion insegura en pipelines de produccion. Los tensores son identicos a los originales (mismos nombres, formas, dtypes y valores), segun declara el autor de la conversion.

El modelo base fue desarrollado por el equipo de SpeechBrain y publicado bajo licencia Apache-2.0. Esta version tiene 0 descargas y 0 likes en el momento de la consulta, y el repositorio ocupa aproximadamente 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (red neuronal convolucional con atencion y estadisticas de pooling) |
| Parametros totales | no disponible (231 tensores en el fichero safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible; el fichero contiene tensores float32 e int64 sin cuantizar |
| Idiomas soportados | no disponible (modelo independiente del idioma; entrenado sobre VoxCeleb) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`embedding_model.safetensors`) |

## Arquitectura y entrenamiento

ECAPA-TDNN (Emphasized Channel Attention, Propagation and Aggregation in TDNN) es una arquitectura de red temporal convolucional disenada para extraccion de embeddings de hablante. Segun la configuracion incluida en la model card, el modelo usa `input_size=80`, canales `[1024, 1024, 1024, 1024, 3072]`, kernels `[5, 3, 3, 3, 1]`, dilataciones `[1, 2, 3, 4, 1]`, 128 canales de atencion y una capa lineal final de 192 neuronas. La entrada son caracteristicas filterbank de 80 bins extraidas de audio mono a 16 kHz con normalizacion de media a nivel de frase, y la salida es un embedding de 192 dimensiones.

El entrenamiento original lo realizo el equipo de SpeechBrain sobre VoxCeleb 1 y 2, un corpus de audio de celebridades extraido de videos, y esta documentado en el paper ECAPA-TDNN (arXiv:2005.07143). Esta version de Mixpeek no ha sido reentrenada, podada ni cuantizada: la conversion consistio en cargar el checkpoint upstream con `torch.load(..., weights_only=True)` y guardar el state dict con `safetensors.torch.save_file`. El checkpoint upstream de referencia tiene revision `0f99f2d0ebe89ac095bcc5903c4dd8f72b367286` y sha256 `0575cb64845e6b9a10db9bcb74d5ac32b326b8dc90352671d345e2ee3d0126a2`; el fichero resultante tiene sha256 `bf1c1b3420321f17a099f220cac3adab1f86ae4f6eac845f8e26d18b31d24ecb`.

## Capacidades

- Extraccion de embeddings de hablante de 192 dimensiones a partir de audio mono de 16 kHz.
- Verificacion de locutor (comparar dos audios mediante similitud coseno u otra metrica sobre los embeddings).
- Identificacion de locutor (comparar un embedding contra una galeria de embeddings registrados).
- Diarizacion de hablantes como componente de un pipeline mayor (segmentar y agrupar por voz).
- Independencia del contenido linguistico: el modelo no transcribe ni comprende el habla, solo modela la identidad vocal.
- Carga segura sin pickle mediante `safetensors.torch.load_file`.
- No soporta generacion de texto, tool calling, agentes, vision ni audio generation.

## Casos de uso

- Verificacion de identidad por voz en atencion telefonica: el modelo genera un embedding de la llamada entrante y lo compara con el embedding de referencia del cliente almacenado en base de datos; un umbral de similitud coseno decide si se acepta la verificacion. Es adecuado porque el embedding de 192 dimensiones es compacto y rapido de comparar.
- Control de acceso biometrico en aplicaciones internas: registro previo de la voz del empleado y verificacion en cada solicitud; al ser un modelo de 0,1 GB y sin dependencia de pickle, se despliega facilmente en contenedores.
- Diarizacion en transcripcion de reuniones: combinando este modelo con un VAD y un clustering (por ejemplo, agglomerative clustering sobre los embeddings), se separa quien habla en cada segmento antes de pasar el audio a un ASR.
- Deteccion de fraude y suplantacion: comparar la voz de una llamada con la voz historica del titular para marcar posibles suplantaciones; el modelo es independiente del idioma, lo que ayuda en entornos multilingues.
- Analisis forense de audio: agrupar fragmentos de grabaciones no etiquetadas por similitud de hablante para reducir el espacio de busqueda de un investigador.
- Indexacion y busqueda de archivos de audio: generar un embedding por grabacion y almacenarlo en un indice vectorial para recuperar audios del mismo hablante sin etiquetas previas.
- Componente de pipelines de moderacion o compliance: verificar que la voz que aparece en un contenido coincide con la del creador declarado, integrandolo en un servicio de inferencia por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de EER (Equal Error Rate) ni comparaciones numericas; el paper original de ECAPA-TDNN (arXiv:2005.07143) reporta resultados sobre VoxCeleb, pero no se reproducen aqui al no estar en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32; el repositorio completo ocupa 0,1 GB, por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier tarjeta moderna (RTX 3060 o superior, A100, H100) es mas que suficiente y el cuello de botella sera la extraccion de features, no el modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer, e incluso en CPU.
- Opciones de despliegue: carga directa con `safetensors.torch.load_file` y la clase `ECAPA_TDNN` de SpeechBrain; puede envolverse en un servicio FastAPI o TorchServe. No hay soporte nativo de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mixpeek/spkrec-ecapa-voxceleb-safetensors | no disponible (231 tensores, repo 0,1 GB) | no aplica | no disponible | apache-2.0 | Hugging Face, safetensors |
| speechbrain/spkrec-ecapa-voxceleb | mismo modelo base | no aplica | no disponible | apache-2.0 | Hugging Face, checkpoint pickle |
| Otros modelos de speaker embedding (p. ej. x-vector, WavLM-based) | no disponible | no aplica | no disponible | variable | Hugging Face / SpeechBrain |

La unica diferencia verificable entre esta variante y el modelo upstream es el formato de pesos: safetensors frente a pickle, con tensores identicos. Cualquier comparativa de rendimiento frente a otros sistemas de speaker embedding requeriria datos que no estan en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo fue entrenado sobre VoxCeleb 1 y 2, un corpus de celebridades con una distribucion demografica concreta; puede degradarse en voces fuera de esa distribucion (acentos, edades, calidad de microfono).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la verificacion; el umbral de similitud debe calibrarse por caso de uso.
- Limitaciones de contexto o idioma: el modelo no tiene ventana de contexto ni comprende idioma; depende de la calidad de la extraccion de features (audio mono a 16 kHz con normalizacion de media por frase).
- Restricciones de licencia: Apache-2.0, permite uso comercial con atribucion; es necesario citar los papers de ECAPA-TDNN y SpeechBrain.
- Caveats para produccion: el autor de la conversion es Mixpeek, no SpeechBrain; conviene verificar el sha256 del fichero frente al declarado. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su adopcion en produccion es limitada. No se han publicado benchmarks propios de esta variante.
- El modelo no realiza transcripcion ni comprension del habla; no debe usarse como ASR ni como detector de emociones.

## Enlaces

- Hugging Face: https://huggingface.co/Mixpeek/spkrec-ecapa-voxceleb-safetensors
- Modelo base upstream: https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb
- Paper ECAPA-TDNN: https://arxiv.org/abs/2005.07143
- Paper SpeechBrain: https://arxiv.org/abs/2106.04624
