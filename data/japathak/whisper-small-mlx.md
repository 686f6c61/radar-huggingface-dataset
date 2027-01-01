# japathak/whisper-small-mlx

## Resumen

`japathak/whisper-small-mlx` es una conversion directa a formato MLX (Apple Silicon) del modelo de reconocimiento automatico del habla `small` de OpenAI Whisper, publicada por el usuario japathak. El modelo original tiene 244 millones de parametros y esta disenado para transcribir audio en multiples idiomas, incluyendo traduccion de voz a texto en ingles.

Se trata de un espejo de pesos, no de un modelo reentrenado: los pesos provienen del fichero oficial `small.pt` de OpenAI, convertidos sin cambios a float de 16 bits mediante el script `convert.py` del repositorio `ml-explore/mlx-examples`. Es relevante porque permite ejecutar Whisper small de forma eficiente en Macs con chip Apple Silicon a traves de `mlx-whisper`, sin necesidad de dependencias de CUDA ni de PyTorch.

No he realizado ajuste fino, cuantizacion ni modificacion alguna del modelo base; la utilidad del repositorio es exclusivamente la de proporcionar una version lista para MLX con la nomenclatura de fichero compatible con versiones antiguas de `mlx-whisper`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) |
| Parametros totales | 244 millones (244 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (ventana de audio de 30 segundos en Whisper, segun el modelo base) |
| Tipos de cuantizacion | no disponible (conversion a float de 16 bits, sin cuantizacion) |
| Idiomas soportados | no disponible en la ficha (Whisper small soporta multilingue segun el modelo base) |
| Licencia | MIT |
| Formato de pesos | safetensors (float16) |
| Libreria | mlx |
| Tamano del repositorio | 0,5 GB |
| Modelo base | openai/whisper-small |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura completa de OpenAI Whisper `small`: un transformer encoder-decoder entrenado para reconocimiento automatico del habla, con procesamiento del audio en ventanas de 30 segundos. Este repositorio concreto no ha realizado entrenamiento, ajuste fino ni cuantizacion: los pesos se han convertido sin cambios desde el fichero oficial `small.pt` de OpenAI (SHA-256 `9ecf779972d90ba49c06d968637d720dd632c55bbf19d441fb42bf17a411e794`) a float de 16 bits usando el script `whisper/convert.py` de `ml-explore/mlx-examples` en el commit `796f5b53cab69a3d48a44233ce21aae889e94a08`.

El fichero resultante se denomina `weights.safetensors` (SHA-256 `7408174e70bffbff6a189cadc3621512be0d1d26bb8c9122d3eeace1652d1b54`) para mantener compatibilidad con versiones antiguas de `mlx-whisper`. No hay innovaciones tecnicas adicionales asociadas a esta publicacion.

## Capacidades

- Reconocimiento automatico del habla (ASR): transcripcion de audio a texto mediante el pipeline `automatic-speech-recognition`.
- Traduccion de voz a texto al ingles (capacidad heredada del modelo base Whisper, no documentada explicitamente en la model card).
- Soporte multilingue (heredado del modelo base; los idiomas concretos no se detallan en la model card).
- Compatibilidad con `mlx-whisper` mediante la llamada `mlx_whisper.transcribe("speech.wav", path_or_hf_repo="japathak/whisper-small-mlx")`.
- Ejecucion optimizada en chips Apple Silicon mediante el framework MLX.
- No se documenta soporte de tool calling, function calling, agentes ni vision en la model card.

## Casos de uso

- Transcripcion local en macOS: ejecutar `mlx-whisper` sobre grabaciones en un Mac con Apple Silicon para obtener transcripciones sin enviar audio a servicios en la nube, gracias al formato MLX y a los pesos en float16.
- Dictado y notas de reunion: integrar `mlx_whisper.transcribe` en una aplicacion de escritorio para Mac que procese audio en local respetando la privacidad del usuario.
- Subtitulado de video en local: procesar ficheros de audio extraidos de video para generar subtitulos automaticos con un modelo de 244 M de parametros que cabe comodamente en memoria unificada de un Mac.
- Prototipado de aplicaciones de ASR: emplear la libreria MLX como backend para pruebas rapidas en etapas de desarrollo de un producto de transcripcion antes de decidir el modelo definitivo o el despliegue.
- Pipelines de investigacion en Apple Silicon: transcribir corpus de audio en estudios academicos que trabajen en portatiles o estaciones Mac, evitando configurar CUDA y entornos PyTorch.
- Integracion en scripts y CLI: usar el repositorio como sustituto directo de otros checkpoints de `mlx-whisper` cambiando unicamente la referencia al repositorio de Hugging Face, sin modificar el codigo de transcripcion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: alrededor de 0,5 GB para los pesos en float16 (segun el tamano del repositorio); el pico de memoria de inferencia sera ligeramente superior para las activaciones y el buffer de audio, aunque no se proporcionan medidas concretas.
- GPU recomendadas: chips Apple Silicon con soporte MLX (arquitectura Apple Silicon); no requiere GPUs NVIDIA.
- Cabe en consumer GPU: no aplica en el sentido tradicional de GPUs NVIDIA; esta pensado para ejecucion local en Apple Silicon. La ejecucion en GPU NVIDIA no esta documentada.
- Opciones de despliegue: `mlx-whisper` (libreria `mlx`); no se documentan otros runtimes como vLLM, llama.cpp, Ollama o TGI para este formato de pesos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Libreria / formato | Licencia | Estado |
|---|---|---|---|---|
| japathak/whisper-small-mlx | 244 M | mlx / safetensors (float16) | MIT | 0 descargas, 0 likes |
| openai/whisper-small (modelo base) | 244 M | PyTorch / transformers / openai-whisper | MIT | Modelo de referencia de OpenAI |
| Otras conversiones de Whisper small a MLX | 244 M | mlx / safetensors | MIT (heredada de OpenAI) | no disponible |

La diferencia principal frente al modelo base es el runtime (MLX en lugar de PyTorch) y el formato de pesos; la arquitectura y el numero de parametros son identicos porque los pesos se copiaron sin cambios.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; el modelo base Whisper puede presentar sesgos de reconocimiento en funcion del idioma, acento y ruido ambiental, pero el repositorio no lo detalla.
- Riesgo de alucinacion: el modelo base Whisper puede generar transcripciones plausibles pero incorrectas en audio con ruido, silencios o voces solapadas; este comportamiento no se evalua en la model card.
- Limitaciones de contexto o idioma: los idiomas soportados no se enumeran en la informacion disponible; el proceso de Whisper trabaja con ventanas de 30 segundos, aunque esto corresponde al modelo base y no se detalla en la ficha.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion; el autor indica que la atribucion afecta tanto a los pesos de OpenAI como al convertidor (Copyright Apple Inc., MIT).
- Caveat de produccion: el repositorio tiene 0 descargas y 0 likes, sin validacion colectiva; conviene verificar las huellas SHA-256 indicadas en la model card antes de desplegarlo.
- Dependencia de plataforma: al ser un modelo MLX, requiere Apple Silicon; no esta pensado para entornos CUDA.

## Enlaces

- Hugging Face: https://huggingface.co/japathak/whisper-small-mlx
- Modelo base: https://huggingface.co/openai/whisper-small
- Repositorio mlx-examples (mlx-whisper): https://github.com/ml-explore/mlx-examples/tree/main/whisper
- Repositorio oficial de OpenAI Whisper: https://github.com/openai/whisper
- Peso original de OpenAI: https://openaipublic.azureedge.net/main/whisper/models/9ecf779972d90ba49c06d968637d720dd632c55bbf19d441fb42bf17a411e794/small.pt
