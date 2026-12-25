# ggufvault/cohere-transcribe-2.0-GGUF

## Resumen

`ggufvault/cohere-transcribe-2.0-GGUF` es una conversión a GGUF del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, publicada por el usuario ggufvault el 13 de diciembre de 2026. El modelo base es un sistema de transcripción de audio a texto con arquitectura `CohereAsrV2ForConditionalGeneration` (familia `cohere_asr_v2`) y 2,15 mil millones de parámetros, pensado para transcribir voz en ocho idiomas (árabe, alemán, griego, inglés, español, francés, italiano y japonés).

La relevancia de esta conversión es práctica: empaqueta los pesos en formato GGUF con cuantizaciones estáticas K-Quants (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`), lo que permite ejecutar la transcripción en local sobre llama.cpp, Ollama, LM Studio, Jan y Open WebUI, sin necesidad de GPU de datacenter. La versión `Q4_K_M` ocupa 0,10 GB y cabe en equipos de consumo; la `Q8_0` ocupa 0,16 GB y requiere unos 0,8 GB de RAM o VRAM.

El modelo soporta word timestamps y forced alignment, se publica bajo licencia Apache 2.0 y está asociado al hf-asr-leaderboard, lo que lo hace útil para pipelines de subtitulado, análisis de llamadas y transcripción multilingüe con requisitos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `CohereAsrV2ForConditionalGeneration` (familia `cohere_asr_v2`) |
| Parametros totales | 2,15 B (metadatos del Hub: 151.024.640 parámetros de pesos completos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M` (K-Quants estáticas); iQuants ponderados (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) en repo separado `ggufvault/cohere-transcribe-2.0-i1-GGUF` |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja (la plantilla de chat admite además ko, nl, pl, pt, vi y zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), compatibles con Ollama, LM Studio, Jan y Open WebUI |

## Arquitectura y entrenamiento

El modelo pertenece a la familia `cohere_asr_v2` y se implementa con la clase `CohereAsrV2ForConditionalGeneration`. Es un modelo condicional de generación de texto a partir de audio (speech-to-text), no un transformer de texto puro: la plantilla de chat incluye tokens especiales de contexto y transcripción (`startofcontext`, `startoftranscript`, `pnc`, `unklang`, marcadores de idioma y modo de transcripción `verbatim` o `clean`). El pipeline declarado en el Hub es `text-generation`, aunque la tarea real es reconocimiento automático del habla, y los tags incluyen `audio`, `speech-recognition`, `transcription`, `word-timestamps` y `forced-alignment`.

El proceso de cuantización documentado en la model card de ggufvault usa conversión estática K-Quant mediante llama.cpp con un corpus de calibración denominado `bartowski_v6` (mezcla híbrida de chat, tool calling, código y chain-of-thought, compuesta por `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`). Los parámetros de calibración indicados son `--chunks 40` y `--chunk 512`, aproximadamente 20.480 tokens. No se dispone de información detallada del entrenamiento del modelo base (número de horas de audio, composición del dataset, uso de RLHF o DPO).

## Capacidades

- Transcripción de voz a texto en 8 idiomas declarados (árabe, alemán, griego, inglés, español, francés, italiano y japonés).
- Detección automática de idioma cuando no se especifica el código de idioma (token `unklang`).
- Dos modos de salida: `verbatim` (transcripción literal) y `clean` (transcripción normalizada).
- Marcas de tiempo por palabra (word timestamps) y alineación forzada (forced alignment).
- Control de idioma explícito mediante tokens de idioma en la plantilla de chat.
- Compatible con la plantilla Jinja2 embebida en cada GGUF (`--jinja` en llama.cpp), con token EOS `<|endoftext|>`.
- Integración con endpoints compatibles y runtimes de inferencia local (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).
- No se documenta soporte de tool calling, razonamiento multi-paso, visión ni generación de código en la información disponible.

## Casos de uso

- Subtitulado automático de vídeo: el modelo genera word timestamps, lo que permite construir ficheros SRT con marcas temporales por palabra usando la alineación forzada; su tamaño (0,10 GB en `Q4_K_M`) permite ejecutarlo en una máquina de desarrollo sin GPU dedicada.
- Transcripción de reuniones y llamadas en local: al ser un GGUF ejecutable en Ollama o llama.cpp, el audio no sale del dispositivo, lo que encaja en escenarios con requisitos de privacidad o RGPD.
- Análisis de atención al cliente multilingüe: con soporte para español, francés, alemán, italiano, griego, árabe, inglés y japonés, permite procesar grabaciones de soporte en distintos idiomas con la misma instancia, eligiendo el idioma en la plantilla para reducir errores de detección.
- Generación de actas y búsqueda sobre audio: la salida en modo `clean` produce transcripciones normalizadas aptas para indexación y búsqueda semántica, mientras que `verbatim` conserva muletillas y repeticiones para análisis acústico o pericial.
- Integración en pipelines de ASR como preprocesado de datos de entrenamiento: al usar el formato GGUF y llama.cpp, se puede desplegar en clústeres CPU para transcribir grandes cantidades de audio sin coste de GPU, con cuantización `Q8_0` cuando se prioriza fidelidad.
- Aplicaciones de accesibilidad en tiempo real sobre hardware modesto: los 0,8 GB de RAM/VRAM estimados para `Q8_0` permiten transcripción en dispositivos de bajo consumo (portátiles, mini-PC, incluso Raspberry Pi en los casos más exigentes) para subtitulado de conversaciones en vivo.
- Prototipado rápido en entornos de desarrollo con LM Studio o Jan: la disponibilidad de fichero único da un flujo de prueba sin configuración de servidores, útil para validar calidad de transcripción antes de escalar a despliegues productivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de la conversión de ggufvault no incluye métricas (WER, MMLU, HumanEval u otras) del modelo base ni de la versión cuantizada. El repositorio está etiquetado con `hf-asr-leaderboard`, pero las puntuaciones no aparecen en la documentación proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~0,8 GB para `Q8_0`, según la tabla del autor. Para el resto de cuantizaciones no se dan cifras explícitas, pero al ser un modelo de 2,15 B de parámetros, las `Q6_K`, `Q5_K_M` y `Q4_K_M` se sitúan por debajo.
- Tamaño de fichero: `Q8_0` = 0,16 GB; `Q4_K_M` = 0,10 GB (el repositorio completo ocupa 0,5 GB).
- GPU recomendadas: no disponible. Dado el tamaño, cualquier GPU consumer con 1 GB libre (GTX 1650, RTX 3050, RTX 4060, Apple Silicon) es suficiente incluso en `Q8_0`; GPUs de datacenter (A100, H100) no aportan valor añadido aquí.
- Cabe en consumer GPU y en CPU sin problemas; también en placas como Raspberry Pi 4/5 con 4 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y endpoints compatibles. El fichero incluye plantilla Jinja2 para usar con `--jinja` en llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada. La conversión documenta únicamente los parámetros de calibración, no métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Formato GGUF | Disponibilidad |
|---|---|---|---|---|---|
| `ggufvault/cohere-transcribe-2.0-GGUF` (esta ficha) | 2,15 B | 8 (ar, de, el, en, es, fr, it, ja) | Apache 2.0 | Sí (Q8_0, Q6_K, Q5_K_M, Q4_K_M, más iQuants en repo i1) | Público en HF |
| `CohereLabs/cohere-transcribe-2.0` (modelo base) | 2,15 B | 8 | Apache 2.0 | No (pesos originales) | Público en HF |
| Alternativas de ASR de tipo Whisper (family) | No disponible en la información | Hasta ~100 idiomas | No disponible en la información | No disponible en la información | No disponible en la información |

Nota: no se dispone de datos suficientes en la información proporcionada para elaborar una comparativa cuantitativa con alternativas como Whisper, Parakeet o Canary. La única comparación fiable es con el modelo base del que procede esta conversión.

## Limitaciones y advertencias

- Alucinaciones en audio ruidoso o con voces superpuestas: como todo modelo ASR, puede generar texto que no corresponde al audio cuando la señal está degradada.
- Cobertura lingüística limitada: 8 idiomas declarados. La plantilla interna admite 14 códigos, pero por encima de los 8 listados en el Hub la calidad no está garantizada ni documentada.
- Sesgos no documentados: no se han publicado análisis de sesgo (acentos, dialectos, género, edad del hablante) en la información disponible.
- Limitación de longitud de contexto: no disponible. No se especifica duración máxima de audio por segmento ni cómo se trocean audios largos; los proyectos que transcriban reuniones deberán implementar su propio chunking.
- La cuantización introduce pérdida de precisión: `Q4_K_M` es el equilibrio recomendado por el autor, pero para aplicaciones sensibles (peritaje, subtitulado broadcast) se recomienda `Q8_0` o comparar con el modelo base en BF16.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base podría tener condiciones adicionales (Cohere publica modelos con términos propios en algunas familias). Conviene revisar la model card del modelo base `CohereLabs/cohere-transcribe-2.0` antes de producción.
- Etiqueta `pipeline_tag: text-generation`: la etiqueta es engañosa; el modelo espera entradas de audio procesadas según la plantilla, no texto libre. Integrar con el pipeline `automatic-speech-recognition` de transformers o con la ruta de audio de llama.cpp, no invocándolo como un LLM.
- No dispone de tool calling, capacidades de agente ni visión; no debe usarse como modelo conversacional ni como componente de agentes.
- Descarga y uso: el autor ggufvault es una cuenta de cuantización, no el desarrollador original. Verificar integridad y reproducibilidad frente al modelo base en entornos regulados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/cohere-transcribe-2.0-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Cuantizaciones iQuant relacionadas: https://huggingface.co/ggufvault/cohere-transcribe-2.0-i1-GGUF
- Perfil del autor de cuantizaciones: https://huggingface.co/ggufvault
- Descarga directa Q4_K_M: https://huggingface.co/ggufvault/cohere-transcribe-2.0-GGUF/resolve/main/cohere-transcribe-2.0-Q4_K_M.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
