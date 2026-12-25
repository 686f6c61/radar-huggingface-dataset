# FunAudioLLM/Fun-ASR-Nano-2512-vllm

## Resumen

Fun-ASR-Nano-2512-vllm es el empaquetado oficial nativo para vLLM del modelo de reconocimiento automático del habla (ASR) Fun-ASR-Nano-2512, desarrollado por el equipo FunAudioLLM (vinculado al ecosistema QwenAudio/FunASR). Su función es transcribir audio a texto en chino, inglés y japonés, ofreciendo una alternativa ligera (alrededor de 985 millones de parámetros) frente a modelos ASR de mayor tamaño. El modelo base está construido sobre una arquitectura basada en Qwen3 con componentes FunASR, e incluye un cabezal de alineación CTC en el checkpoint nativo para obtener marcas de tiempo a nivel de token (esta variante vLLM no incluye esos tensores CTC).

Este repositorio es relevante porque permite desplegar el modelo como un servidor compatible con la API de OpenAI (`/v1/audio/transcriptions`) dentro del ecosistema vLLM, lo que facilita su integración en infraestructuras de inferencia ya existentes sin necesidad de código específico de FunASR. Conserva 1.261 tensores en el diseño requerido por la implementación `FunASRForConditionalGeneration` de vLLM y mantiene correspondencia bit a bit con el checkpoint oficial tras excluir los tensores CTC. La licencia Apache 2.0 favorece su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen3 con componentes FunASR (condicional multimodal audio-texto, `FunASRForConditionalGeneration`) |
| Parametros totales | 985.374.304 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la información proporcionada (la guía de despliegue utiliza `--dtype float32`) |
| Idiomas soportados | Chino (zh), inglés (en), japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (convertido desde `model.pt` original; 1.261 tensores) |

## Arquitectura y entrenamiento

El modelo base Fun-ASR-Nano-2512 emplea una arquitectura condicional de audio a texto basada en Qwen3, empaquetada en vLLM bajo la clase `FunASRForConditionalGeneration`. El checkpoint original contiene 1.347 tensores, de los cuales 84 corresponden a `ctc_decoder.` y 2 a `ctc.`; la conversión oficial excluye esos 86 tensores para dejar 1.261 que coinciden bit a bit con el checkpoint original. El checkpoint nativo oficial incorpora un cabezal CTC entrenado para marcas de tiempo, pero esta variante vLLM no lo incluye; para timestamps por token debe usarse el ejemplo nativo de FunASR.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El empaquetado vLLM se originó en trabajo comunitario (`allendou/Fun-ASR-Nano-2512-vllm`) y en la PR #33247 de vLLM, con correcciones posteriores en las PRs #36108 y #44215. La conversión se puede reproducir con el script `convert_from_official.py`, que verifica el SHA-256 del `model.pt` de entrada antes de cargarlo.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en chino, inglés y japonés.
- Interfaz compatible con la API de OpenAI para transcripciones (`/v1/audio/transcriptions`), incluyendo parámetros `language`, `temperature` y `response_format`.
- Selección de idioma en la petición de transcripción (`language=zh`, `en`, `ja`).
- Despliegue como servidor vLLM con `--dtype float32` y control de uso de memoria mediante `--gpu-memory-utilization`.
- Inferencia determinista verificada con `temperature=0` en la muestra de validación (tres peticiones consecutivas devolvieron el mismo texto).
- No se documentan en esta variante capacidades de tool calling, agentes, razonamiento multi-paso, visión ni marcas de tiempo (estas últimas requieren el ejemplo nativo de FunASR con el cabezal CTC).

## Casos de uso

- Transcripción de reuniones en chino o inglés: el modelo convierte grabaciones a texto mediante una petición HTTP al servidor vLLM, aprovechando la API compatible con OpenAI para integrarse en herramientas de actas sin adaptadores específicos.
- Subtitulado de contenido audiovisual en japonés: se envía cada segmento de audio con `language=ja` y se obtiene la transcripción en JSON para generar subtítulos o archivos de texto temporizados de forma externa.
- Servicio de transcripción como microservicio en producción: el empaquetado nativo vLLM permite exponer el modelo junto a otros modelos LLM en la misma infraestructura de inferencia, reduciendo la fragmentación de despliegues.
- Atención al cliente con transcripción de llamadas: un pipeline puede enviar el audio de cada llamada al endpoint `/v1/audio/transcriptions` y almacenar el texto resultante para análisis de calidad o búsqueda posterior.
- Generación de actas y documentación a partir de notas de voz: el modelo transcribe audios cortos en chino con salida JSON determinista (`temperature=0`), adecuado para flujos automatizados de registro documental.
- Investigación en ASR multilingüe: al estar disponible bajo Apache 2.0 y con pesos verificables (SHA-256 documentado), sirve como línea base reproducible para comparar técnicas de decodificación, cuantización o ajuste fino.
- Evaluación de infraestructura vLLM para audio: la validación documentada en H100 80 GB y L20Z con versiones concretas (vLLM 0.27.1, PyTorch 2.13.0+cu129, Transformers 5.15.0) permite reproducir entornos y medir latencia en nuevos aceleradores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única validación documentada es funcional: en una NVIDIA H100 80 GB con vLLM 0.27.1, PyTorch 2.13.0+cu129 y Transformers 5.15.0, la muestra china fijada (`example/zh.mp3`) devolvió el texto esperado en tres peticiones deterministas consecutivas. En una NVIDIA L20Z, con la instalación base de vLLM se obtuvo HTTP 400; tras instalar el extra de audio (`vllm[audio]>=0.27.1`), las tres peticiones devolvieron HTTP 200 con el texto esperado. No se han publicado métricas de WER, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene unos 985 millones de parámetros; en float32 los pesos ocupan aproximadamente 3,9 GB, más el overhead de vLLM y del codificador de audio. La guía oficial utiliza `--gpu-memory-utilization 0.40`, lo que sugiere que con un 40 % de la VRAM de la GPU basta para el despliegue validado.
- GPU recomendadas: la validación se realizó en una NVIDIA H100 80 GB y en una NVIDIA L20Z. No se documentan pruebas en GPUs de consumo.
- Cabe en consumer GPU: no disponible (no se han validado GPUs de consumo en la información proporcionada).
- Opciones de despliegue: servidor vLLM (`vllm serve FunAudioLLM/Fun-ASR-Nano-2512-vllm --revision vllm-0.27.1-20260830 --served-model-name fun-asr-nano --dtype float32 --gpu-memory-utilization 0.40 --enforce-eager`). Para el runtime Python de FunASR, diarización de hablantes y servicios de streaming, se remite al toolkit FunASR.
- Latencia y throughput estimados: no disponible. La validación solo confirma corrección del texto y códigos HTTP, no tiempos de respuesta.
- Entorno validado: Python 3.12, vLLM 0.27.1, PyTorch 2.13.0+cu129, Transformers 5.15.0, con el extra `vllm[audio]`. La conversión de pesos debe ejecutarse en un entorno separado para no alterar la versión de PyTorch del servidor.

## Comparativa con modelos similares

No se dispone de datos comparativos de rendimiento en la información proporcionada. La comparativa se limita a aspectos estructurales frente a otras variantes del mismo modelo:

| Modelo | Parametros | Idiomas | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Fun-ASR-Nano-2512-vllm (este) | 985.374.304 | zh, en, ja | safetensors, vLLM 0.27.1 | Apache 2.0 | 1.261 tensores, sin cabezal CTC |
| Fun-ASR-Nano-2512 (original) | No disponible (1.347 tensores, incluido CTC) | zh, en, ja | `model.pt`, FunASR | Apache 2.0 | Incluye marcas de tiempo por token |
| allendou/Fun-ASR-Nano-2512-vllm (comunidad) | No disponible | No disponible | safetensors, vLLM | No disponible | Origen del layout vLLM nativo |

No se han identificado en la información proporcionada modelos comparables de otros autores (por ejemplo, otros ASR de tamaño similar) con datos verificables de rendimiento.

## Limitaciones y advertencias

- Idiomas limitados a chino, inglés y japonés; no se documenta soporte para otros idiomas.
- Esta variante no incluye el cabezal CTC, por lo que no produce marcas de tiempo por token; para ello hay que usar el ejemplo nativo de FunASR con el checkpoint original.
- La validación se limita a una única muestra china y a versiones concretas de software; el rendimiento en otros datasets, cuantizaciones, aceleradores y versiones de vLLM requiere validación separada.
- La guía oficial emplea `--dtype float32`, lo que implica mayor consumo de memoria que otras precisiones; los tipos de cuantización soportados no están documentados.
- Se requiere instalar el extra de audio de vLLM (`vllm[audio]>=0.27.1`); sin él, el servidor devolvió HTTP 400 en la prueba documentada.
- Riesgo de alucinación o de errores de transcripción: no se han publicado métricas de WER que permitan cuantificarlo; en producción conviene validar con datos propios.
- La licencia Apache 2.0 permite uso comercial, pero los componentes de terceros, como vLLM, se rigen por sus propias licencias.
- El firmware de pesos debe seleccionarse con una revisión concreta (`vllm-0.27.1-20260830`) para reproducir los resultados; otras revisiones no están validadas.
- El tamaño del repo (2,0 GB) incluye los pesos en float32 y material auxiliar; conviene tener en cuenta el espacio en disco del entorno de inferencia.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512-vllm
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
- Checkpoint original (revisión fijada): https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512/tree/ed5c98c5b042d340472622e03ae56e40ff752bb2
- ModelScope del modelo base: https://modelscope.cn/models/FunAudioLLM/Fun-ASR-Nano-2512
- Repositorio GitHub de Fun-ASR: https://github.com/QwenAudio/Fun-ASR
- Guía de despliegue vLLM: https://www.funasr.com/en/deploy/vllm.html
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/FunAudioLLM/Fun-ASR-Nano
- Toolkit FunASR: https://github.com/modelscope/FunASR
- Conversor de pesos: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512-vllm/blob/main/convert_from_official.py
- Registro de procedencia: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512-vllm/blob/main/MODEL_PROVENANCE.json
- Empaquetado comunitario original: https://huggingface.co/allendou/Fun-ASR-Nano-2512-vllm
- PR de vLLM #33247: https://github.com/vllm-project/vllm/pull/33247
- PR de vLLM #36108: https://github.com/vllm-project/vllm/pull/36108
- PR de vLLM #44215: https://github.com/vllm-project/vllm/pull/44215
