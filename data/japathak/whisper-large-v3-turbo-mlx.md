# japathak/whisper-large-v3-turbo-mlx

## Resumen
`japathak/whisper-large-v3-turbo-mlx` es una conversion a formato MLX del modelo `large-v3-turbo` de Whisper de OpenAI, el sistema de reconocimiento automatico del habla (ASR) de codigo abierto mas utilizado. Lo publica el usuario `japathak` y no introduce ningun entrenamiento, ajuste fino ni cuantizacion: se limita a convertir los pesos oficiales en punto flotante de 16 bits con el script `convert.py` de `ml-explore/mlx-examples`, de modo que puedan ejecutarse con la libreria `mlx-whisper` en hardware de Apple Silicon.

La relevancia practica de esta ficha es directa: permite ejecutar un modelo ASR de ultima generacion en local sobre Macs con chip M-series sin depender de PyTorch ni de GPU dedicadas, un escenario habitual en desarrolladores que quieren transcripcion privada en escritorio. El repositorio ocupa 1,6 GB y se publica con licencia MIT, heredada de la liberacion de Whisper por parte de OpenAI.

Al tratarse de una redistribucion de pesos existentes y no de un modelo nuevo, los datos de arquitectura, contexto de audio y entrenamiento corresponden a Whisper large-v3-turbo y no a un desarrollo propio del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de Whisper (modelo base `openai/whisper-large-v3-turbo`) |
| Parametros totales | ~809 millones (85M encoder + 724M decoder, segun Whisper large-v3-turbo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por fragmento (arquitectura Whisper); contexto de texto no disponible |
| Tipos de cuantizacion | No cuantizado; los pesos se convierten a float16 desde el checkpoint oficial de OpenAI |
| Idiomas soportados | No disponibles en la model card; Whisper large-v3 es multilingue (cerca de 100 idiomas), pero esta ficha no dispone de la lista verificada para este repo |
| Licencia | MIT |
| Formato de pesos | `weights.safetensors` (safetensors, float16), consumible por `mlx-whisper` |

## Arquitectura y entrenamiento
Es exactamente el checkpoint `large-v3-turbo` de OpenAI, con su arquitectura encoder-decoder transformer: el encoder procesa log-mel spectrograms de ventanas de 30 segundos y el decoder autoregresivo genera tokens de texto. Turba es la variante destilada de `large-v3` en la que el decoder pasa de 32 a 4 capas, lo que reduce tanto el numero de parametros totales como el coste de inferencia sin cambiar el encoder ni el tokenizador.

No hubo entrenamiento, fine-tuning, RLHF ni cuantizacion en este repositorio. La model card indica que la conversion se hizo con `whisper/convert.py` del repositorio `ml-explore/mlx-examples` en el commit `796f5b53cab69a3d48a44233ce21aae889e94a08`, sin modificar el script, partiendo del archivo oficial `large-v3-turbo.pt` (SHA-256 `aff26ae408abcba5fbf8813c21e62b0941638c5f6eebfb145be0c9839262a19a`). Portanto, todas las decisiones de entrenamiento subyacentes son las de OpenAI y no se documentan en esta ficha.

## Capacidades
- Reconocimiento automatico del habla monolingue y multilingue (segun el soporte del checkpoint base de Whisper).
- Transcripcion de audio de hasta 30 segundos por fragmento, con truncamiento o particionado automatico para audio mas largo en `mlx-whisper`.
- Traduccion de habla a ingles integrada en el modelo base.
- Generacion de marcas temporales (timestamps) a nivel de segmento y de palabra si se habilita.
- Deteccion de idioma automatica en la entrada de audio.
- API Python de alto nivel via `mlx_whisper.transcribe(...)`, mas la CLI correspondiente.
- Ejecucion local en Apple Silicon con `mlx` y `mlx-whisper` (Metal).
- No ofrece tool calling, function calling, soporte de agentes, vision ni audio output; es exclusivamente un modelo ASR.

Uso minimo documentado:

```python
import mlx_whisper
mlx_whisper.transcribe("speech.wav", path_or_hf_repo="japathak/whisper-large-v3-turbo-mlx")
```

## Casos de uso
- Transcripcion de reuniones en local: convertir grabaciones de Zoom/Meet en actas en un Mac Studio con M-series usando `mlx_whisper.transcribe`, manteniendo el audio dentro del equipo y sin enviar datos a APIs externas. Es adecuado por la licencia MIT y porque el modelo esta en formato float16 para MLX.
- Subtitulado de video en pipelines de edicion: procesar lotes de clips en `ffmpeg` + `mlx_whisper`, generando ficheros SRT con timestamps. La velocidad del decoder turbo reduce el tiempo por minuto de audio.
- Aplicaciones de escritorio privadas: integrar transcripcion en apps Mac (notas de voz, dictado) invocando el repo directamente por identificador de Hugging Face, sin empaquetar TODO el entorno de PyTorch.
- Investigacion en NLP y ASR: punto de partida reproducible para comparar calidad de transcripcion del checkpoint turbo frente a `large-v3`, o para hacer fine-tuning posterior despues de convertirlo a otro formato (por ejemplo PyTorch o GGUF).
- Servicio self-hosted de transcripcion sobre red local: exponer un endpoint HTTP alrededor de `mlx_whisper` en un Mac mini anfitrion para podcasts, llamadas de soporte o archivos de accesibilidad.
- Prototipado de agentes de voz: usarlo como bloque ASR en un pipeline con un LLM local que produce respuestas y horizonte de automatizacion de voz domotica en una red sin conexion.
- Generacion de corpus etiquetados: transcripcion masiva de una biblioteca de audio propia para construir datasets de texto, aprovechando que la conversacion fue directa desde los pesos oficiales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta metricas propias (WER, MMLU, etc.) y este repositorio no modifica el modelo base, por lo que la evaluacion deberia tomarse la publicada por OpenAI para Whisper large-v3-turbo.

## Requisitos de hardware
- Repositorio de 1,6 GB en float16; la carga en memoria añade la sobrecarga del runtime MLX. Una reserva estimada de 2 a 4 GB de memoria unificada es suficiente para inferencia.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4) con Metal; el codigo usa `mlx`, que no funciona en CPU CUDA ni en Linux/Windows.
- En Macs con 16 GB de RAM unificada el modelo cabe con holgura; en Macs de 8 GB puede funcionar con audio largo en segmented chunks, pero con margen escaso.
- Despliegue: `mlx-whisper` (libreria Python) y la CLI asociada; el repo no ha sido probado en este informe con vLLM, TGI, llama.cpp, Ollama o TensorRT, que no consumen formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del chip y del ratio tiempo real del audio. Como referencia generica, el sufijo turbo esta diseñado para transcripcion mas rapida que `large-v3` en cargas de produccion, pero hace falta medirlo en el hardware objetivo.
- No hay GPU compatibles tipo A100/H100 con MLX; para esas tarjetas debe usarse el checkpoint original `openai/whisper-large-v3-turbo` en PyTorch, vLLM o faster-whisper.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Rendimiento comparado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `japathak/whisper-large-v3-turbo-mlx` | ~809M | 30 s por fragmento | No disponible en la model card | MIT | Solo Hugging Face, libreria MLX |
| `openai/whisper-large-v3-turbo` | ~809M | 30 s por fragmento | Referencia original del modelo | MIT | Hugging Face + paquete `openai-whisper` |
| `openai/whisper-large-v3` | ~1550M | 30 s por fragmento | No disponible en esta ficha | MIT | Hugging Face + paquete `openai-whisper` |
| `faster-whisper` (variantes CTranslate2) | Depende del modelo convertido | 30 s por fragmento | No disponible en esta ficha | MIT (codigo) | Hugging Face, varios formatos |

La unica diferencia tecnica real respecto al modelo base es el formato de pesos y el ampliador de ejecucion (MLX frente a PyTorch); no hay datos que indiquen cambios en calidad de transcripcion.

## Limitaciones y advertencias
- Repositorio sin descargas ni likes y con fecha de creacion muy reciente: no tiene historial ni validacion comunitaria, asi que conviene verificar los hashes SHA-256 publicados antes de confiar en los pesos.
- Solo apto para Apple Silicon: no es una solucion portable a servidores con GPU NVIDIA ni a entornos Linux de produccion.
- No se ha documentado la lista de idiomas en esta model card; la cobertura multilingue se hereda de Whisper, pero debe validarse en el caso de uso concreto.
- Whisper es conocido por alucinar texto en silencios, ruido o musica, y por generar repeticiones en segmentos dificiles; para produccion se recomienda un detector de voz previo (VAD) y filtrado de segmentos sin habla. La model card no discute este comportamiento, pero es un riesgo conocido del modelo base.
- La ventana de 30 segundos obliga a segmentar el audio; en dumps con muchos cortes, la calidad de transcripcion puede degradarse por falta de contexto.
- Licencia MIT heredada de OpenAI y del conversor de Apple; aun asi, algunas personas han planteado dudas sobre el origen de los datos de entrenamiento de Whisper, y la responsabilidad legal de las salidas en productos comerciales recae en quien despliega.
- Al ser una conversion directa de los pesos oficiales, no hay mejoras de robustez ni instrucciones adicionales respecto al modelo base.
- No trae codigo de ejemplo mas alla de la llamada de tres lineas; en produccion habra que construir empaquetado, gestion de errores, segmentacion larga y carga de DS de audio.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/japathak/whisper-large-v3-turbo-mlx
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Checkpoint original de OpenAI (pesos grande-v3-turbo): https://openaipublic.azureedge.net/main/whisper/models/aff26ae408abcba5fbf8813c21e62b0941638c5f6eebfb145be0c9839262a19a/large-v3-turbo.pt
- Repositorio de OpenAI Whisper: https://github.com/openai/whisper
- Repositorio de MLX: https://github.com/ml-explore/mlx
- Ejemplos Whisper de MLX (incluye `convert.py`): https://github.com/ml-explore/mlx-examples/tree/main/whisper
