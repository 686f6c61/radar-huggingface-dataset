# clickup/whisper-small-timestamped-onnx

## Resumen

`clickup/whisper-small-timestamped-onnx` es una réplica de los pesos ONNX del modelo Whisper small de OpenAI, exportados originalmente por onnx-community para su uso con transformers.js. No se trata de un modelo nuevo ni de un ajuste fino: es una copia byte a byte de nueve ficheros del repositorio `onnx-community/whisper-small_timestamped` (revisión `65caa70f294b46e1c33ff820aae6b16d048ab818`), publicada por ClickUp para garantizar la disponibilidad de un artefacto del que depende su producto Creative Studio (concretamente el plugin `@time-loop/scene-studio-plugin-transcribe-whisper`).

El interés técnico reside en el formato: incluye el encoder y el decoder fusionado en cuantización de 4 bits (`_q4`) para ejecución en WebAssembly y en media precisión (`_fp16`) para WebGPU, junto con los cinco ficheros JSON que lee transformers.js. El decoder exportado devuelve además las atenciones cruzadas, de las que se derivan las marcas de tiempo a nivel de palabra (word timestamps).

Whisper small es un modelo de reconocimiento automático del habla de tipo encoder-decoder transformer, con aproximadamente 244 millones de parámetros, entrenado por OpenAI con supervisión débil a gran escala. Esta réplica resulta relevante para desarrolladores que necesiten transcripción con timestamps ejecutándose íntegramente en el navegador, sin depender de un repositorio de terceros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parámetros totales | ~244 M (Whisper small) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (ventana nativa de Whisper); contexto de texto de 448 tokens |
| Tipos de cuantización | q4 (4 bits, para WebAssembly) y fp16 (media precisión, para WebGPU) |
| Idiomas soportados | no disponible (la model card no los enumera; Whisper small original es multilingüe) |
| Licencia | MIT (pesos y código de OpenAI); el port `openai/whisper-small` declara Apache-2.0, cuyo texto se incluye como `LICENSE-APACHE` |
| Formato de pesos | ONNX (`encoder_model_q4.onnx`, `decoder_model_merged_q4.onnx`, `encoder_model_fp16.onnx`, `decoder_model_merged_fp16.onnx`) más JSON de configuración y tokenizer |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper small: un encoder transformer que procesa espectrogramas log-Mel de 80 canales en ventanas de 30 segundos y un decoder autorregresivo que genera tokens de texto, con atención cruzada sobre la salida del encoder. El export ONNX fusiona el decoder en un único grafo (`decoder_model_merged`) que soporta tanto la fase de prefill como la decodificación con caché KV, y expone las atenciones cruzadas necesarias para calcular los tiempos por palabra.

No se ha realizado ningún entrenamiento ni ajuste adicional en este repositorio: los ficheros son los bytes originales del export de onnx-community, sin modificación. El entrenamiento original de Whisper small lo llevó a cabo OpenAI con supervisión débil sobre un corpus masivo y heterogéneo de audio y transcripciones (Radford et al., 2022), pero esta réplica no aporta información nueva sobre composición del dataset, número de tokens ni procesos de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) sobre audio en ventanas de 30 segundos.
- Generación de marcas de tiempo a nivel de palabra mediante las atenciones cruzadas del decoder.
- Ejecución en navegador a través de transformers.js, con backend WebAssembly (pesos q4) o WebGPU (pesos fp16).
- Transcripción multilingüe heredada de Whisper small (la model card no detalla la lista de idiomas).
- No incluye tool calling, function calling, capacidades de agente, visión, audio de salida ni modo de razonamiento explícito.

## Casos de uso

- Subtitulado en el navegador: el modelo puede generar transcripciones con timestamps por palabra directamente en el cliente usando transformers.js, sin enviar el audio a un servidor, lo que resulta adecuado para aplicaciones de privacidad estricta.
- Edición de vídeo asistida: los timestamps por palabra permiten alinear cortes y escenas con el habla, como hace el plugin de transcripción de Creative Studio de ClickUp.
- Actas y notas de reuniones: transcripción de grabaciones cortas o segmentadas en ventanas de 30 segundos, con marcas temporales para navegar por la conversación.
- Búsqueda sobre audio: indexar transcripciones con tiempos por palabra para localizar fragmentos concretos dentro de un archivo de audio o vídeo.
- Accesibilidad: generación de subtítulos en tiempo casi real en aplicaciones web, aprovechando la ejecución local con WebGPU para reducir la latencia de red.
- Prototipado y demos: al estar empaquetado para transformers.js, se puede integrar en una aplicación web sin infraestructura de servidor GPU, lo que facilita pruebas de concepto y demos interactivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el caso principal, ya que el modelo está pensado para ejecutarse en el navegador; el repo completo ocupa 0,8 GB y los ficheros individuales van de 66 MB (encoder q4) a 308 MB (decoder fp16).
- GPU recomendadas: cualquier GPU con soporte WebGPU para la variante fp16; la variante q4 funciona en CPU mediante WebAssembly.
- Cabe en GPU de consumo: sí, al tratarse de un modelo de ~244 M de parámetros en cuantizaciones de 4 y 16 bits.
- Opciones de despliegue: transformers.js (principal), y de forma indirecta ONNX Runtime; no se proporcionan artefactos para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `clickup/whisper-small-timestamped-onnx` | ~244 M | 30 s por ventana | ONNX q4/fp16 | MIT | Hugging Face, 46 descargas |
| `onnx-community/whisper-small_timestamped` (origen) | ~244 M | 30 s por ventana | ONNX (múltiples precisiones) | sin licencia declarada | Hugging Face |
| `openai/whisper-small` | ~244 M | 30 s por ventana | safetensors (Transformers) | Apache-2.0 según su card | Hugging Face |

## Limitaciones y advertencias

- Es una copia sin modificaciones: no incorpora mejoras, ajustes ni correcciones respecto al export original de onnx-community.
- La model card no enumera los idiomas soportados ni datos de evaluación; cualquier afirmación sobre calidad por idioma requiere validación propia.
- Whisper puede alucinar texto en segmentos con silencio, ruido o habla muy solapada, y sus marcas de tiempo pueden desviarse en audio con música o cambios bruscos de hablante.
- La ventana nativa es de 30 segundos; audios más largos requieren segmentación y gestión manual de los límites entre ventanas.
- La licencia del repositorio es MIT, pero el port base declara Apache-2.0 y se incluye su texto; conviene revisar ambas antes de un uso comercial para asegurar el cumplimiento.
- El repositorio no se actualiza: cualquier nueva exportación se publicará como una revisión distinta, y los JSON permanecen en `main` porque transformers.js los lee de esa rama.
- Solo se incluyen las precisiones q4 y fp16; otras precisiones del export original no están disponibles aquí.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/clickup/whisper-small-timestamped-onnx
- Export original: https://huggingface.co/onnx-community/whisper-small_timestamped/tree/65caa70f294b46e1c33ff820aae6b16d048ab818
- Modelo base en Transformers: https://huggingface.co/openai/whisper-small
- Código y pesos originales de OpenAI: https://github.com/openai/whisper
- Paper de referencia: A. Radford et al., "Robust Speech Recognition via Large-Scale Weak Supervision", 2022
- Organización onnx-community: https://huggingface.co/onnx-community
- ClickUp: https://clickup.com/
