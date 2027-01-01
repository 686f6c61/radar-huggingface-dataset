# japathak/whisper-large-v3-mlx

## Resumen

`japathak/whisper-large-v3-mlx` es una conversión directa de los pesos originales de `openai/whisper-large-v3` al formato que consume `mlx-whisper`, la implementación de Whisper sobre el framework MLX de Apple para silicio propio (M1/M2/M3/M4). El modelo es un sistema de reconocimiento automático del habla (ASR) entrenado originalmente por OpenAI y publicado en 2023, con arquitectura transformer encoder-decoder de tipo secuencia-a-secuencia.

La relevancia de esta ficha es práctica: permite ejecutar el Whisper large-v3 completo en un Mac con GPU unificada sin depender de PyTorch ni de CUDA. La conversión se hizo con el script `whisper/convert.py` de `ml-explore/mlx-examples` sin modificaciones, a coma flotante de 16 bits, sin entrenamiento, ajuste fino ni cuantización. El único cambio respecto al checkpoint original es el formato de serialización y el nombre del fichero (`weights.safetensors`).

El repositorio ocupa 3,1 GB y tiene un uso meramente instrumental: no aporta mejoras de rendimiento ni capacidades nuevas frente a Whisper large-v3, sino que traslada los mismos pesos a un runtime distinto. Quien ya tenga `openai-whisper` funcionando no gana nada; quien trabaje en macOS con MLX sí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | 1.550 millones (1550M, segun la especificacion de Whisper large-v3; no consta en la model card) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (ventana de entrada de audio de 30 s en Whisper) |
| Tipos de cuantizacion | ninguno; los pesos se convierten a coma flotante de 16 bits |
| Idiomas soportados | no disponible en la model card (Whisper large-v3 cubre transcripcion y traduccion multilingue) |
| Licencia | MIT |
| Formato de pesos | safetensors (`weights.safetensors`, 16 bits) |

## Arquitectura y entrenamiento

Se trata del checkpoint `large-v3.pt` distribuido por OpenAI, el mismo que descarga el paquete `openai-whisper`, con SHA-256 `e5b1a55b89c1367dacf97e3e19bfd829a01529dbfdeefa8caeb59b3f1b81dadb`. La conversión se realizó con `whisper/convert.py` del repositorio `ml-explore/mlx-examples`, en el commit `796f5b53cab69a3d48a44233ce21aae889e94a08`, y produce un fichero `weights.safetensors` con SHA-256 `8c41a4ff9596c44de223d104845c98bc222995f34717f3f4214898d53e95a1c0`.

No se ha entrenado, ajustado ni cuantizado nada: es una transposición de formato. La model card no documenta datos de entrenamiento, número de tokens, composición del dataset ni procedimiento de RLHF/DPO, porque el autor no tiene esa información y remite al checkpoint de OpenAI. El nombre `weights.safetensors` se eligió de forma deliberada para que las versiones antiguas de `mlx-whisper` puedan leerlo.

## Capacidades

- Transcripcion automatica del habla en el formato de entrada que acepta Whisper (audio PCM de 16 kHz); la llamada de ejemplo usa un fichero WAV.
- Traduccion de audio a texto en ingles, segun las capacidades heredadas de Whisper large-v3 (la model card lo etiqueta como `automatic-speech-recognition`).
- Deteccion de marcas de tiempo a nivel de segmento, propia de la familia Whisper.
- Ejecucion nativa sobre MLX, aprovechando la GPU unificada en hardware Apple Silicon.
- Interfaz programatica en Python mediante `mlx_whisper.transcribe(...)` con `path_or_hf_repo="japathak/whisper-large-v3-mlx"`.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, modo de razonamiento, vision ni audio generativo.

## Casos de uso

- Transcripcion local en macOS: ejecutar `mlx_whisper.transcribe` sobre grabaciones de reuniones o entrevistas en un Mac para obtener texto con marcas de tiempo, sin enviar audio a servicios externos y aprovechando la GPU unificada.
- Subtitulado de video en flujos de edicion: generar subtitulos sincronizados a partir de la pista de audio de un proyecto, con los timestamps de segmento que produce Whisper, dentro de un entorno de escritorio Apple.
- Dictado y notas de voz: convertir notas grabadas con el movil o el ordenador en texto editable, integrándolo en un script o en una app de linea de comandos en macOS.
- Prototipado de pipelines de ASR en investigacion: servir de checkpoint de referencia `large-v3` en 16 bits para comparar resultados de MLX frente a PyTorch/CUDA manteniendo los mismos pesos.
- Indexacion de archivos de audio: procesar de forma por lotes una carpeta de grabaciones y almacenar la transcripcion en una base de datos para busqueda posterior.
- Transcribir contenido en entornos aislados: al ejecutarse en local con `mlx-whisper`, resulta adecuado en escenarios con requisitos de privacidad o sin conectividad donde no se puede depender de una API en la nube.
- Traduccion de audio a texto en ingles: usar el modelo para traducir contenido hablado a texto en ingles en tareas de documentacion o archivado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye ninguna medicion de WER, latencia ni throughput, y al tratarse de una conversion sin reentrenamiento el rendimiento debe coincidir con el del checkpoint `large-v3` original de OpenAI, cuyos numeros no constan en la documentacion aportada.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 3,1 GB en safetensors a 16 bits; en un Mac con memoria unificada se requiere al menos esa cifra libre, y de forma practica conviene reservar entre 4 y 6 GB para la carga del modelo y los buffers de inferencia (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: hardware Apple Silicon con soporte de MLX (series M1, M2, M3, M4 en sus variantes base, Pro, Max y Ultra). No hay soporte de CUDA en esta conversion; para NVIDIA habria que usar el checkpoint original de OpenAI.
- Cabe en consumer GPU: en el sentido de Apple Silicon, si, cabe en equipos con memoria unificada de 16 GB o superior con margen. En GPUs NVIDIA de consumo no aplica, al no ser ejecutable con MLX.
- Opciones de despliegue: `mlx-whisper` (paquete Python que consume este repo) y, en general, el runtime MLX. No consta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La model card no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `japathak/whisper-large-v3-mlx` | 1550M (Whisper large-v3) | audio de 30 s por ventana | safetensors 16 bits, runtime MLX | MIT | este repo |
| `openai/whisper-large-v3` | 1550M | audio de 30 s por ventana | PyTorch `.pt` / `safetensors` | MIT | Hugging Face |
| `openai/whisper-large-v3-turbo` | no disponible en la informacion | audio de 30 s por ventana | PyTorch / MLX (otras conversiones) | MIT | Hugging Face |

La diferencia relevante no es de calidad sino de runtime: este repo y el checkpoint de OpenAI comparten pesos exactos, por lo que sus transcripciones deberian ser iguales. Frente a `whisper-large-v3-turbo` la comparacion no se puede completar porque la informacion disponible no incluye especificaciones de ese modelo.

## Limitaciones y advertencias

- Menor exposicion y mantenimiento: el repo tiene 0 descargas y 0 likes, con un autor individual y sin historial de actualizaciones; para produccion conviene verificar la integridad con el SHA-256 publicado del `weights.safetensors`.
- Sin cuantizacion: solo se distribuye en 16 bits, por lo que no se puede reducir la huella de memoria por debajo de lo que permita el runtime.
- Dependencia de hardware Apple: no es ejecutable en GPUs NVIDIA ni en servidores Linux con CUDA, lo que limita su uso en despliegues de servidor convencionales.
- Riesgo de alucinacion: inherente a los modelos de transcripcion de este tipo; en silencios o audio muy degradado Whisper puede generar texto inventado. No hay datos especificos publicados para esta conversion.
- Ventana de 30 s: heredada de Whisper, obliga a trocear audios largos y puede introducir errores en las fronteras de los segmentos.
- Idiomas: la model card no lista los idiomas soportados, aunque provienen de Whisper large-v3; comprobar el comportamiento en idiomas de interes antes de desplegar.
- Licencia MIT: permisiva para uso comercial, pero conviene revisar la `LICENSE` adjunta y la del checkpoint original de OpenAI (MIT) y del convertidor (MIT, Copyright 2023 Apple Inc.).
- Al no haber entrenamiento ni ajuste, no debe esperarse ningun cambio de calidad frente al modelo original; cualquier ganancia observada en determinadas tareas seria atribuible al entorno de ejecucion, no a este repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/japathak/whisper-large-v3-mlx
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Repositorio `mlx-examples` (directorio whisper): https://github.com/ml-explore/mlx-examples/tree/main/whisper
- Repositorio de OpenAI Whisper: https://github.com/openai/whisper
- Checkpoint original `large-v3.pt`: https://openaipublic.azureedge.net/main/whisper/models/e5b1a55b89c1367dacf97e3e19bfd829a01529dbfdeefa8caeb59b3f1b81dadb/large-v3.pt
- Paquete `mlx-whisper`: no disponible (enlace no incluido en la model card)
