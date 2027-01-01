# japathak/whisper-base-mlx

## Resumen

`japathak/whisper-base-mlx` es una conversion de los pesos oficiales del modelo Whisper `base` de OpenAI al formato consumido por `mlx-whisper`, la implementacion de inferencia del framework MLX de Apple. No se trata de un modelo nuevo entrenado por el autor: es un fine-tune en sentido estricto del repositorio (etiquetado como `finetune` de `openai/whisper-base`), generado aplicando sin cambios el script `whisper/convert.py` de `ml-explore/mlx-examples` sobre el fichero `base.pt` original y guardando el resultado en `weights.safetensors` en precision de 16 bits.

El modelo resuelve un problema muy concreto de despliegue: ejecutar reconocimiento automatico del habla (ASR) de Whisper en hardware Apple (chips M1/M2/M3/M4) con la pila MLX, sin depender de PyTorch ni de conversion manual de pesos. Su relevancia practica radica en la ligereza del checkpoint (el repositorio ocupa 0,1 GB) y en la simplicidad de uso, ya que una unica llamada a `mlx_whisper.transcribe()` con `path_or_hf_repo="japathak/whisper-base-mlx"` descarga y ejecuta el modelo.

Whisper `base` es un transformer encoder-decoder para ASR con unos 74 millones de parametros, ventana de audio de 30 segundos y 448 tokens de contexto en el decoder. El repositorio no declara idiomas soportados en sus metadatos y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper `base` de OpenAI), conversion a formato MLX |
| Parametros totales | no disponible (Whisper `base` de OpenAI tiene aproximadamente 74 millones) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion; Whisper procesa audio en ventanas de 30 segundos y el decoder usa hasta 448 tokens de contexto |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en 16 bits (float16); no se han aplicado tecnicas de cuantizacion |
| Idiomas soportados | no disponible (los metadatos no declaran idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`weights.safetensors`), compatible con `mlx-whisper` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper `base`: un transformer encoder-decoder que toma espectrogramas log-Mel de audio, los codifica con el encoder y genera la transcripcion token a token con un decoder autorregresivo. Whisper fue entrenado por OpenAI sobre una gran cantidad de audio etiquetado, incluyendo datos multilingues y tareas auxiliares como deteccion de idioma; sin embargo, la model card de este repositorio no detalla el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La publicacion en Hugging Face no implica entrenamiento adicional: el autor parte del fichero `base.pt` oficial de OpenAI (SHA-256 `ed3a0b6b1c0edf879ad9b11b1af5a0e6ab5db9205f891f668f8b0e6c6326e34e`), lo convierte con `whisper/convert.py` de `ml-explore/mlx-examples` en el commit `796f5b53cab69a3d48a44233ce21aae889e94a08` a float de 16 bits y lo guarda como `weights.safetensors`. El fichero resultante tiene SHA-256 `bcaccc4b5f07591f463f04f93044cc20d0a19dc01bfaf593fe8b20d5a700a971`. El nombre en formato `.safetensors` se eligio para mantener compatibilidad con versiones antiguas de `mlx-whisper`.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) mediante el pipeline `automatic-speech-recognition`.
- Deteccion de idioma y transcripcion en multiples idiomas, en la medida en que lo soporte el modelo Whisper `base` original.
- Traduccion de audio a texto en otro idioma (funcionalidad estandar de Whisper), sujeta a las capacidades del checkpoint base.
- Segmentacion basica de audio en ventanas de 30 segundos, gestionada por la libreria `mlx-whisper`.
- Ejecucion en hardware Apple mediante MLX, con carga directa desde Hugging Face.
- No soporta de forma nativa tool calling, function calling, agentes ni modos de razonamiento extendido: es un modelo especificamente de ASR.

## Casos de uso

- Transcripcion local de notas de voz en macOS o iOS: integrando `mlx_whisper.transcribe()` en una aplicacion nativa, se puede convertir audio grabado en texto sin enviar los datos a la nube, gracias a la ejecucion sobre el chip Apple y al tamano reducido del checkpoint.
- Subtitulado rapido de videos cortos: el modelo puede procesar clips de hasta 30 segundos por ventana, lo que permite generar subtitulos para contenido breve en un flujo de postproduccion local.
- Prototipado de aplicaciones de dictado: con una sola llamada a `mlx_whisper.transcribe()` y el identificador del repositorio, un desarrollador puede incorporar dictado por voz en una prueba de concepto en minutos.
- Anotacion de conjuntos de datos de audio en entornos de investigacion con Mac: el bajo coste de despliegue y la licencia MIT facilitan el uso para transcribir muestras a pequena escala sin infraestructura GPU.
- Sistemas de accesibilidad en escritorio: transcripcion de reuniones o mensajes de voz en tiempo casi real en un portatil Apple, sin GPU dedicada.
- Generacion de borradores de actas o resumenes a partir de audio: como paso previo de un pipeline, la transcripcion se puede pasar a un modelo de lenguaje para extraer tareas o resumenes, aunque el Whisper `base` no realiza ese resumen por si mismo.
- Busqueda por voz en aplicaciones locales: convertir consultas habladas a texto para motores de busqueda o comandos de aplicacion sin dependencias externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye metricas de WER, MMLU ni de ningun otro conjunto, y el repositorio no presenta evaluaciones propias. Cualquier cifra de rendimiento del Whisper `base` de OpenAI debe consultarse en la documentacion oficial de OpenAI y en el paper de Whisper, no en esta ficha.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion; al tratarse de un checkpoint de 16 bits de aproximadamente 0,1 GB de peso, la huella de memoria es baja, pero no se publican cifras exactas.
- GPU recomendadas: hardware Apple con soporte MLX (chips de la serie M). No se mencionan GPUs NVIDIA ni CUDA.
- Compatibilidad con GPU de consumo: por diseno, el modelo esta pensado para ejecutarse en Apple Silicon; no se indica compatibilidad con RTX 4090 ni otras GPU de consumo.
- Opciones de despliegue: `mlx-whisper` (libreria principal), con soporte de carga desde Hugging Face mediante `path_or_hf_repo="japathak/whisper-base-mlx"`. No se ofrece compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| `japathak/whisper-base-mlx` | aprox. 74 M (Whisper base) | ventanas de audio de 30 s | MIT | Hugging Face, formato MLX |
| `openai/whisper-base` | aprox. 74 M | ventanas de audio de 30 s | MIT | Hugging Face y OpenAI, formato PyTorch |
| `openai/whisper-small` | aprox. 244 M | ventanas de audio de 30 s | MIT | Hugging Face y OpenAI, formato PyTorch |
| `openai/whisper-tiny` | aprox. 39 M | ventanas de audio de 30 s | MIT | Hugging Face y OpenAI, formato PyTorch |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. Las cifras de parametros de los modelos de OpenAI son aproximadas y deben contrastarse con la documentacion oficial.

## Limitaciones y advertencias

- No existe evaluacion propia del autor: al ser una conversion sin entrenamiento, el comportamiento coincide con el Whisper `base` de OpenAI, con sus sesgos y errores conocidos.
- Riesgo de alucinacion en audio con ruido, silencios largos o voces poco claras, especialmente en modelos de tamano reducido como `base`.
- La model card no declara la lista de idiomas soportados; debe asumirse la del modelo original de OpenAI.
- El contexto de audio se limita a ventanas de 30 segundos por segmento, gestionadas por la libreria.
- La licencia MIT permite uso comercial sin restricciones adicionales siempre que se respeten las condiciones de atribucion.
- El despliegue esta atado al ecosistema MLX y a hardware Apple; no es portable directamente a CUDA.
- El repositorio tiene cero descargas y cero likes en la fecha de consulta, por lo que no hay evidencia de uso en produccion.
- Existen versiones mas recientes del script de conversion; esta ficha refleja el commit concreto usado por el autor.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/japathak/whisper-base-mlx
- Modelo base: https://huggingface.co/openai/whisper-base
- Codigo y pesos de Whisper de OpenAI: https://github.com/openai/whisper
- Script de conversion de MLX Examples: https://github.com/ml-explore/mlx-examples/tree/main/whisper
- Fichero original de pesos: https://openaipublic.azureedge.net/main/whisper/models/ed3a0b6b1c0edf879ad9b11b1af5a0e6ab5db9205f891f668f8b0e6c6326e34e/base.pt
- Paper de Whisper: no disponible en la informacion proporcionada.
