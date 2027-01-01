# kweiza/nemotron-3-diarization-gguf

## Resumen
`kweiza/nemotron-3-diarization-gguf` es una conversión no oficial a un único archivo GGUF del modelo `nvidia/Nemotron-3-Diarization` de NVIDIA, orientado a diarización de hablantes y detección de actividad de voz (VAD). El objetivo es facilitar su despliegue en tiempos de ejecución basados en ggml personalizados sin modificar los pesos originales. Se trata de una conversión puramente de formato: los valores se conservan en BF16 y no se ha realizado fine-tuning.

El repositorio es muy reciente (creado el 1 de enero de 2027) con cero descargas y cero likes, y declara explícitamente ser una conversión no oficial no avalada por NVIDIA. El modelo base contiene aproximadamente 99,26 millones de parámetros totales y el archivo GGUF ocupa unos 198,5 MB, lo que indica pesos BF16 íntegros sin cuantización agresiva.

La relevancia práctica es acotada: sirve a quien necesite ejecutar el pipeline de diarización de Nemotron 3 en un runtime ggml propio, pero el archivo no es compatible con llama.cpp ni con el GGUF `q8_0` oficial. Para producción con soporte estándar conviene usar el checkpoint original en NeMo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Streaming Sortformer con codificador tipo Transformer y módulo de submuestreo/sobremuestreo convolucional; pipeline de VAD y diarización (arquitectura exacta no detallada en la información disponible) |
| Parametros totales | 99.259.800 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (sin cuantizar); el archivo no es compatible con `q8_0` de llama.cpp |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (heredada del modelo base; el campo de licencia en Hub figura como "other") |
| Formato de pesos | GGUF (archivo único `nemotron-3-diarization-bf16.gguf`, 198.540.480 bytes) |

## Arquitectura y entrenamiento
El modelo base es un sistema de diarización de hablantes basado en Streaming Sortformer, que combina detección de actividad de voz con encuadernado de hablantes en modo streaming. La conversión conserva los tensores de inferencia en BF16 verificando el retorno exacto a float32; se excluyeron las dos cabezas usadas solo en entrenamiento (`sortformer_modules.hidden_to_spks` y `sortformer_modules.activity_head`). También se conservan las ventanas y el banco de filtros mel del checkpoint para que la extracción de características coincida con NeMo, y se reformateó el peso `subpixel_upsample` (Conv1d de 192 a 1536, kernel 3) como matriz de 1536 x 576 sobre `[x(t-1) | x(t) | x(t+1)]`.

No se dispone de información sobre volumen de datos de entrenamiento, composición del dataset ni si el modelo base empleó RLHF, DPO u otras técnicas de ajuste. Los parámetros de configuración (mel, tamaños del codificador y caché de hablantes) quedan almacenados en los metadatos del GGUF junto con el repositorio de origen, la revisión `52a432672732425e4c19765b9fec9b5810e6f4ba` y el SHA-256 del archivo `.nemo` original (`867c53f552998f772e5b5e5c082962ae85ee7ca5669c2bc17d7f615133d4e96d`).

## Capacidades
- Diarización de hablantes (identificación de quién habla y cuándo).
- Detección de actividad de voz (VAD) como parte del pipeline.
- Procesamiento en streaming mediante Sortformer, que permite asignación incremental de hablantes a medida que llega audio.
- Extracción de características reproducible respecto a NeMo gracias a la inclusión de ventanas mel y banco de filtros.
- Metadatos GGUF autocontenidos con parámetros del modelo, origen y trazabilidad.
- No se documentan capacidades de generación de texto, visión, tool calling, agentes ni multilingüismo; el pipeline declarado es `voice-activity-detection`.

## Casos de uso
- Transcripción con etiquetado de hablantes: el modelo permite segmentar audio en turnos atribuidos a cada hablante antes de pasar a un sistema ASR, lo que resulta adecuado para reuniones y entrevistas.
- Análisis de llamadas de atención al cliente: al soportar streaming, permite asignar hablantes en tiempo real y calcular métricas como tiempos de habla y solapamientos.
- Generación de subtítulos y actas con atribución de voz: la salida de diarización en streaming puede combinarse con ASR para producir transcripciones etiquetadas por rol (agente, cliente).
- Investigación sobre diarización: el GGUF sirve como artefacto reproducible para comparar el runtime ggml frente a NeMo con pesos BF16 idénticos.
- Prototipado en entornos ggml personalizados: proyectos que no pueden usar PyTorch/NeMo obtienen los pesos listos para un runtime propio con configuración embebida.
- Filtrado de silencios en pipelines de audio: la componente de VAD permite descartar segmentos sin voz antes de costosos pasos de reconocimiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: unos 200 MB para el archivo BF16, más el estado del streaming Sortformer y la caché de hablantes (cuyo tamaño depende de la configuración y no está detallada).
- Cabe holgadamente en cualquier GPU de consumo (por ejemplo, RTX 3060 o superiores) y probablemente también en CPU con el runtime ggml adecuado.
- GPUs de centro de datos como A100 o H100 son innecesarias para este modelo.
- Despliegue: solo mediante un runtime ggml personalizado; no es compatible con llama.cpp, y no se documenta soporte para vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Compatibilidad |
|---|---|---|---|---|---|
| `kweiza/nemotron-3-diarization-gguf` | 99.259.800 | no disponible | OpenMDW-1.1 | GGUF BF16 | ggml personalizado; incompatible con llama.cpp |
| `nvidia/Nemotron-3-Diarization` (base) | ~99.259.800 | no disponible | OpenMDW-1.1 | `.nemo` (NeMo) | runtime NeMo; GGUF `q8_0` oficial |
| Otras soluciones de diarización open source | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Conversión no oficial: no está avalada por NVIDIA y cualquier incidencia debe atribuirse al conversor, no al modelo base.
- Incompatibilidad explícita con llama.cpp y con el GGUF `q8_0` publicado en el repositorio de NVIDIA, lo que reduce drásticamente las opciones de despliegue estándar.
- Estado de adopción nulo: 0 descargas y 0 likes; no hay evidencia pública de uso en producción ni validación de terceros.
- Licencia OpenMDW-1.1: es necesario revisar sus términos para uso comercial, ya que no es una licencia permisiva tipo MIT o Apache.
- Los parámetros de la caché de hablantes determinen requisitos y comportamiento en streaming, pero no se detallan en la información disponible.
- No hay información sobre sesgos, idiomas soportados ni límites de audio; no se recomienda emplearlo en producción sin evaluar el modelo base en NeMo primero.
- Se han eliminado cabezas solo de entrenamiento; cualquier flujo que esperase esos tensores no funcionará.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/kweiza/nemotron-3-diarization-gguf
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Archivo GGUF: `nemotron-3-diarization-bf16.gguf` (SHA-256 `302e6a90d354bc43b112a9a416e54f91be9c61bf761d8f52a61489f06cdd0f32`)
