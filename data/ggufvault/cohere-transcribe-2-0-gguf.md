# ggufvault/cohere-transcribe-2.0-GGUF

## Resumen

`ggufvault/cohere-transcribe-2.0-GGUF` es la versión cuantizada en formato GGUF del modelo `CohereLabs/cohere-transcribe-2.0`, un modelo de reconocimiento automático de voz (ASR) con `2.15B` parámetros y arquitectura `CohereAsrV2ForConditionalGeneration` (`cohere_asr_v2`). Lo publica el usuario `ggufvault`, que actúa como cuantizador del modelo original de Cohere Labs, y su propósito principal es la transcripción de audio a texto, con soporte adicional de marcas de tiempo a nivel de palabra y alineamiento forzado.

La relevancia de esta conversión reside en que permite ejecutar un modelo ASR de capacidad conversacional en entornos locales sin GPU de gama alta, mediante `llama.cpp`, Ollama, LM Studio, Jan u Open WebUI. El modelo base está publicado bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en productos propios, y opera con una ventana de contexto de audio conversacional gestionada a través de una plantilla Jinja2 específica que admite los modos de transcripción `verbatim` y `clean`.

Este repositorio ofrece cuantizaciones estáticas K-Quant (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`), con tamaños que van desde aproximadamente 0.16 GB en `Q8_0` hasta 0.10 GB en `Q4_K_M`, lo que lo convierte en una opción muy ligera para despliegue en producción o en recursos de borde. Las.iQuants ponderados (`IQ4_NL`, `IQ4_XS`, `IQ3_M`, etc.) se distribuyen en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `CohereAsrV2ForConditionalGeneration` (`cohere_asr_v2`) |
| Parametros totales | `2.15B` (según model card); los metadatos del Hub reportan `151.024.640` parámetros de pesos completos |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M` (cuantizaciones estáticas K-Quant); las iQuants ponderados (`IQ4_NL`, `IQ4_XS`, `IQ3_M`, ...) están en el repositorio `ggufvault/cohere-transcribe-2.0-i1-GGUF` |
| Idiomas soportados | Árabe (`ar`), alemán (`de`), griego (`el`), inglés (`en`), español (`es`), francés (`fr`), italiano (`it`), japonés (`ja`). La plantilla de chat declarada en el GGUF admite además `ko`, `nl`, `pl`, `pt`, `vi` y `zh` |
| Licencia | Apache 2.0 (`apache-2.0`) |
| Formato de pesos | GGUF (compatible con `llama.cpp`, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `CohereAsrV2ForConditionalGeneration`, identificada en los metadatos como `cohere_asr_v2`. Se trata de un modelo de generación condicional orientada a audio-speech recognition, con `2.15B` parámetros. La model card proporcionada no detalla los componentes internos (tipo de encoder de audio, codificador de texto o mecanismo de fusión), ni el número de tokens de entrenamiento, ni los procesos de RLHF/DPO aplicados, ni datos de composición del corpus de entrenamiento.

La cuantización de esta versión fue realizada por `ggufvault` mediante conversión estática K-Quant con `llama.cpp`. El corpus de calibración utilizado fue `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por mezcla de chat multi-turno, tool calling, matemáticas con chain-of-thought y fragmentos de código. La composición declarada incluye el `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parámetros de calibración fueron `--chunks 40` y `--chunk 512`, aproximadamente `20.480` tokens de calibración. No se especifica métrica de degradación respecto al modelo en BF16.

La plantilla Jinja2 embebida impone una estructura conversacional específica: cada conversación debe contener exactamente un bloque de texto de usuario (decoder prompt) con los campos `language` y `transcript_mode`, y el asistente genera el texto de transcripción terminado con `<|endoftext|>`. El prompt está marcado con tokens especiales como `<|startofcontext|>`, `<|startoftranscript|>` y `<|pnc|>`. Los modos de transcripción admitidos son `verbatim` y `clean`.

## Capacidades

- Reconocimiento automático de voz y transcripción de audio a texto en `ar`, `de`, `el`, `en`, `es`, `fr`, `it`, `ja`.
- Modo de transcripción `verbatim` (transcripción literal) y `clean` (limpieza de disfluencias o normalización).
- Marcas de tiempo a nivel de palabra (`word-timestamps`) y alineamiento forzado (`forced-alignment`).
- Detección automática de idioma cuando no se especifica el campo `language` (se emite el token `<|unklang|>`).
- Capacidad de prompt conversacional y soporte de plantilla para chat multi-turno con contexto de audio.
- Integración con el ecosistema `llama.cpp`/Ollama/LM Studio vía plantilla Jinja2 compatible con `--jinja`.
- Compatibilidad de endpoints (tags `endpoints_compatible`).
- No se declaran capacidades de tool calling, agentes, visión, matemáticas o generación de código en la información disponible; el pipeline declarado es `text-generation` pero la tarea de facto es ASR.

## Casos de uso

- **Transcripción de reuniones y llamadas** en inglés, español, alemán, francés, italiano, árabe, griego o japonés: se envía el audio como bloque de contenido, se fija `transcript_mode` en `clean` o `verbatim` y se obtiene transcripción con timestamps a nivel de palabra, útil para generar actas y subtítulos alineados.
- **Subtitulado y sincronización de vídeo**: el modelo devuelve marcas de tiempo por palabra, lo que permite generar archivos SRT/VTT con sincronía fina. El alineamiento forzado es útil cuando ya se dispone del texto y solo se necesita el timing.
- **Atención al cliente telefónica automatizada**: con `2.15B` parámetros en cuantización `Q8_0` (~0.16 GB) se puede mantener el modelo residente en memoria mientras se transcriben flujos de voz en tiempo real o diferido, sin dependencia de API externa.
- **Análisis y archivado de audio en 8 idiomas**: útil para pipelines de periodismo, investigación académica o grabaciones legales que requieren transcripción multilingüe con detección automática de idioma mediante el token `<|unklang|>`.
- **Generación de datos de entrenamiento ASR**: el modo `verbatim` con tokens de inicio de transcripción permite construir corpus etiquetados con marcas de tiempo que después pueden usarse para entrenar o evaluar otros modelos de reconocimiento de voz.
- **Despliegue local en edge y dispositivos de recursos limitados**: el tamaño del archivo `Q4_K_M` (~0.10 GB) y el requisito de memoria de ~0.8 GB en `Q8_0` permiten ejecutarlo en entornos embebidos, Raspberry Pi de gama alta o portátiles sin GPU discreta mediante Ollama o `llama.cpp`.
- **Accesibilidad**: transcripción local de audio para personas con discapacidad auditiva, sin envío de datos sensibles a la nube, lo que responde a requisitos de privacidad en sanidad y sector público.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio está etiquetado con `hf-asr-leaderboard` en sus tags, pero la model card facilitada no incluye cifras de WER, MMLU, HumanEval ni otros indicadores, ni comparativas con modelos similares.

## Requisitos de hardware

- **VRAM/RAM estimada para inferencia** (según la tabla de archivos de la model card):
  - `Q8_0` (~0.16 GB de archivo): memoria mínima estimada ~0.8 GB.
  - `Q6_K`: no disponible en el fragmento de la model card proporcionado.
  - `Q5_K_M`: no disponible en el fragmento de la model card proporcionado.
  - `Q4_K_M` (~0.10 GB de archivo): recomendado como equilibrio calidad/velocidad/memoria; memoria mínima estimada no disponible.
- **GPU recomendadas**: no disponibles en la información proporcionada. Por el rango de memoria, el modelo cabe en GPU consumer como RTX 3060, RTX 4060, RTX 4090 y tarjetas con 4 GB o más de VRAM en cuantizaciones K-Quant, y también en CPU. No se indican GPU profesionales (A100, H100) porque el modelo no las requiere.
- **Cabe en consumer GPU**: sí, en cualquier GPU con ≥1 GB de VRAM usando `Q8_0`, y en CPU mediante `llama.cpp`.
- **Opciones de despliegue**: `llama.cpp`, Ollama, LM Studio, Jan, Open WebUI, Hugging Face Transformers (a través de la librería `transformers` declarada). La plantilla Jinja2 embebida requiere `--jinja` en `llama.cpp`.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Distribución | Rendimiento |
|---|---|---|---|---|---|---|
| `ggufvault/cohere-transcribe-2.0-GGUF` (este) | 2.15B | No disponible | ar, de, el, en, es, fr, it, ja (+ otros en plantilla) | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | No disponible |
| `CohereLabs/cohere-transcribe-2.0` (modelo base) | 2.15B | No disponible | ar, de, el, en, es, fr, it, ja | Apache 2.0 | Safetensors (formato no confirmado) | No disponible |
| `ggufvault/cohere-transcribe-2.0-i1-GGUF` | 2.15B | No disponible | mismos que el base | Apache 2.0 | GGUF iQuant (IQ4_NL, IQ4_XS, IQ3_M, ...) | No disponible |

No se disponen de otras alternativas comparables en la información proporcionada. Para el rango de 2B parámetros dedicadas a ASR, los usuarios pueden considerar modelos como Whisper de OpenAI, pero no se han aportado datos comparativos y, por tanto, no se incluyen números.

## Limitaciones y advertencias

- **Idiomas limitados**: la model card listas 8 idiomas oficiales (`ar`, `de`, `el`, `en`, `es`, `fr`, `it`, `ja`); la plantilla Jinja2 declara `ko`, `nl`, `pl`, `pt`, `vi` y `zh` adicionales, pero no hay garantía de rendimiento equivalente y cualquier idioma fuera de la lista provoca un error de la plantilla.
- **Restricción de estructura de prompt**: la plantilla exige exactamente un bloque de texto de usuario por conversación; no se admiten múltiples bloques ni prompts de sistema sin adaptación. Cualquier otro formato provoca excepción.
- **Riesgo de alucinación**: como todo modelo generativo, puede producir transcripciones incorrectas, inventar palabras o insertar contenido no presente en el audio, especialmente en audio con ruido, solapamiento de hablantes o acentos no representados en entrenamiento.
- **Contexto y longitud de audio**: no se ha publicado ventana de contexto, por lo que audios muy largos requieren troceado previo y reensamblado manual de timestamps.
- **Cuantizaciones y calidad**: las cuantizaciones K-Quant introducen pérdida de precisión; el repositorio recomienda `Q8_0` como máxima calidad GGUF y `Q4_K_M` como equilibrio. No se han publicado métricas de degradación (por ejemplo, delta de WER) frente al modelo en BF16.
- **Licencia**: Apache 2.0 permite uso comercial, modificación y redistribución con obligación de conservar aviso de licencia y copyright; conviene revisar también las condiciones del modelo base `CohereLabs/cohere-transcribe-2.0` (comparte licencia Apache 2.0 según los metadatos).
- **Calibración sesgada hacia texto**: la calibración usó un corpus textual híbrido (chat, tool, code, CoT), no específicamente ASR; no hay evidencia publicada de que la calibración K-Quant preserve de forma óptima las capas de audio, por lo que se recomienda validar con audios propios antes de producción.
- **Ausencia de benchmarks**: no se han publicado métricas de WER ni comparativas con `hf-asr-leaderboard`; la evaluación debe hacerse internamente.
- **Pipeline declarado en Hub**: los metadatos declaran `text-generation` pese a estar etiquetado como `automatic-speech-recognition`, lo que puede provocar que las herramientas de Hugging Face no lo detecten automáticamente como modelo ASR.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/cohere-transcribe-2.0-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio de iQuants ponderados: https://huggingface.co/ggufvault/cohere-transcribe-2.0-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Archivo recomendado `Q4_K_M`: https://huggingface.co/ggufvault/cohere-transcribe-2.0-GGUF/resolve/main/cohere-transcribe-2.0-Q4_K_M.gguf
- Archivo `Q8_0`: https://huggingface.co/ggufvault/cohere-transcribe-2.0-GGUF/resolve/main/cohere-transcribe-2.0-Q8_0.gguf
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
- Corpus de calibración `bartowski` referenciado: no disponible como URL directa en la información proporcionada
- Dataset `teknium/OpenHermes-2.5`: no disponible como URL directa en la información proporcionada
- Dataset `openai/gsm8k`: no disponible como URL directa en la información proporcionada
- Dataset `iamtarun/python_code_instructions_18k_alpaca`: no disponible como URL directa en la información proporcionada
