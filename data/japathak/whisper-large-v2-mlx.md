# japathak/whisper-large-v2-mlx

## Resumen

`japathak/whisper-large-v2-mlx` es una conversion del modelo `openai/whisper-large-v2` de reconocimiento automatico del habla (ASR) al formato que consume `mlx-whisper`, la implementacion de Whisper sobre el framework MLX de Apple para silicio propio (Apple Silicon). El modelo original fue desarrollado por OpenAI; el repositorio lo publica el usuario `japathak` y no introduce ningun entrenamiento, ajuste fino ni cuantizacion: es una conversion directa de los pesos oficiales a floats de 16 bits mediante el script `whisper/convert.py` de `ml-explore/mlx-examples` (commit `796f5b53cab69a3d48a44233ce21aae889e94a08`).

Su relevancia es practica: permite ejecutar Whisper large-v2 (aproximadamente 1550 millones de parametros, arquitectura encoder-decoder transformer) de forma local en equipos con chip de Apple usando MLX, sin depender de PyTorch ni de CUDA. El repositorio ocupa 3,1 GB y el archivo de pesos se denomina `weights.safetensors` por compatibilidad con versiones antiguas de `mlx-whisper`.

Al ser una conversion sin modificaciones, sus capacidades, limitaciones y rendimiento son los del modelo `whisper-large-v2` original de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Whisper large-v2 de OpenAI) |
| Parametros totales | Aproximadamente 1550 millones (heredados de `openai/whisper-large-v2`; no se indica cifra explicita en la model card) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (Whisper opera sobre ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en floats de 16 bits sin cuantizar |
| Idiomas soportados | No disponible en la model card (heredados del modelo base) |
| Licencia | MIT |
| Formato de pesos | `weights.safetensors` (safetensors, 16 bits) |
| Tamano del repositorio | 3,1 GB |
| Libreria | mlx |
| Pipeline | automatic-speech-recognition |
| Modelo base | openai/whisper-large-v2 |
| SHA-256 del peso fuente | 81f7c96c852ee8fc832187b0132e569d6c3065a3252ed18e56effd0b6a73e524 |
| SHA-256 de weights.safetensors | e1bf57484e77aee77eb4f2b84783b8e58e9aa2861d13974192a4ba656c943f18 |

## Arquitectura y entrenamiento

El repositorio no contiene entrenamiento propio: los pesos provienen del archivo `large-v2.pt` que descarga el paquete `openai-whisper` y se han convertido, sin cambios en el script, a floats de 16 bits con `whisper/convert.py` de `ml-explore/mlx-examples`. La model card indica explicitamente que "nada fue entrenado, ajustado ni cuantizado". La arquitectura resultante es, por tanto, la del encoder-decoder transformer de Whisper large-v2 de OpenAI: el encoder procesa ventanas de audio de 30 segundos y el decoder genera la transcripcion de forma autorregresiva.

El unico detalle tecnico de la conversion que se documenta es el nombre del archivo de salida, `weights.safetensors`, elegido para que versiones antiguas de `mlx-whisper` puedan leerlo. No se detallan datos de entrenamiento (tokens, composicion del dataset, RLHF o DPO), ya que corresponden al modelo base y no se reproducen en esta model card.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) mediante la libreria `mlx-whisper`.
- Ejecucion nativa en Apple Silicon a traves del framework MLX, sin necesidad de PyTorch ni CUDA.
- Compatibilidad con versiones antiguas de `mlx-whisper` gracias al nombre del archivo de pesos.
- Uso sencillo mediante una unica llamada a `mlx_whisper.transcribe(...)` indicando el repositorio de Hugging Face.
- Capacidades adicionales inherentes a Whisper large-v2 (traduccion, deteccion de idioma, marcas de tiempo): no disponibles de forma explicita en la model card, aunque corresponden al modelo base.
- Soporte de tool calling, agentes, vision, audio distinto de ASR o modo de razonamiento: no disponible.

## Casos de uso

- Transcripcion local en portatiles Mac: ejecutar `mlx_whisper.transcribe` sobre grabaciones o notas de voz en un Mac con Apple Silicon, aprovechando MLX para evitar dependencias de PyTorch y CUDA.
- Subtitulado de video en flujos de postproduccion: generar transcripciones de material audiovisual en equipos de edicion Mac sin enviar el audio a servicios en la nube.
- Prototipado de aplicaciones de voz en macOS: integrar la transcripcion en herramientas de escritorio (reuniones, dictado) mediante la API de `mlx-whisper` y el repositorio de pesos.
- Investigacion en procesamiento de audio en entornos sin GPU NVIDIA: disponer de Whisper large-v2 en laboratorios o equipos con chips de Apple, gracias a la licencia MIT.
- Pipelines de transcripcion en CI o entornos de desarrollo locales: descargar el repositorio de 3,1 GB y ejecutar pruebas de ASR sin montar infraestructura CUDA.
- Evaluacion comparativa de frameworks: usar este repositorio para medir el rendimiento de Whisper large-v2 bajo MLX frente a otras implementaciones, al conservar los pesos originales sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas (WER, MMLU u otras) y se limita a documentar la conversion de pesos.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El repositorio ocupa 3,1 GB y los pesos estan en 16 bits, pero la model card no detalla requisitos de memoria.
- GPU recomendadas: no disponible. El modelo esta orientado a MLX (Apple Silicon); no se mencionan GPU NVIDIA ni AMD.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; al estar en formato MLX, el destino son equipos con chips de Apple.
- Opciones de despliegue: `mlx-whisper` (libreria indicada en la model card), con la llamada `mlx_whisper.transcribe("speech.wav", path_or_hf_repo="japathak/whisper-large-v2-mlx")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|
| japathak/whisper-large-v2-mlx | Aproximadamente 1550 millones (modelo base) | MLX / safetensors 16 bits | MIT | Conversion sin cambios de Whisper large-v2 para `mlx-whisper` |
| openai/whisper-large-v2 | Aproximadamente 1550 millones | PyTorch (.pt) | MIT | Modelo base original de OpenAI; misma arquitectura y pesos |
| Versiones grandes de Whisper en MLX de otros autores | No disponible | MLX / safetensors | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una conversion directa, hereda todas las limitaciones de `openai/whisper-large-v2`, incluidas posibles alucinaciones en audio ruidoso o silencioso; la model card no las detalla.
- No se indica la lista de idiomas soportados en la model card; debe consultarse la del modelo base.
- Los pesos no estan cuantizados (16 bits), por lo que el repositorio ocupa 3,1 GB y no se ofrecen variantes mas ligeras.
- La licencia MIT se aplica segun la model card a los pesos de OpenAI y al convertidor de Apple; conviene verificar el archivo `LICENSE` del repositorio antes de uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y no aparece documentacion adicional sobre validacion de la conversion.
- La model card no especifica requisitos de memoria, latencia ni compatibilidad con versiones concretas de `mlx-whisper` mas alla de la nota sobre el nombre de `weights.safetensors`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/japathak/whisper-large-v2-mlx
- Modelo base: https://huggingface.co/openai/whisper-large-v2
- Codigo de Whisper de OpenAI: https://github.com/openai/whisper
- Script de conversion y ejemplos MLX: https://github.com/ml-explore/mlx-examples/tree/main/whisper
- Peso original large-v2.pt: https://openaipublic.azureedge.net/main/whisper/models/81f7c96c852ee8fc832187b0132e569d6c3065a3252ed18e56effd0b6a73e524/large-v2.pt
