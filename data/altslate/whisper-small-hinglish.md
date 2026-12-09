# altslate/whisper-small-hinglish

## Resumen

Whisper small Hinglish es un modelo de reconocimiento automatico del habla (ASR) desarrollado por altslate, un ajuste fino de `openai/whisper-small` (244M parametros) especializado en transcribir habla hindi, ingles y mezcla hindi-ingles (code-mixing) a **escritura romana** ("Hinglish"), tal como se escribe en mensajeria instantanea. Resuelve un problema concreto: los hablantes de hindi en contextos informales y de telefonia movil producen audio con mezcla de idiomas y la mayoria de modelos ASR devuelven Devanagari, lo que no encaja con los flujos de trabajo reales de transcripcion de llamadas y reuniones.

El modelo se presenta como una alternativa ligera y local: 175 MB en cuantizacion q5_0, con un rendimiento de aproximadamente 19 veces tiempo real en un Apple M1 Pro (una hora de audio en unos 3 minutos). Su punto fuerte es la transcripcion de llamadas telefonicas reales, donde supera a modelos hasta seis veces mas grandes en la metrica de word error rate normalizado.

Es relevante ahora porque la demanda de transcripcion de habla code-mixed en el mercado indio (call centers, reuniones de trabajo, notas de voz) no esta bien cubierta por los modelos ASR generalistas ni por los ajustes que fuerzan la salida en Devanagari, y este modelo ofrece una solucion lista para produccion con pesos en formato Transformers y whisper.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 241.734.912 (244M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s por chunk (Whisper estandar) |
| Tipos de cuantizacion | GGML q5_0 (175 MB) y q8_0 (264 MB); fp16 en Transformers |
| Idiomas soportados | hi, en (y mezcla hindi-ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers), ggml (whisper.cpp) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `openai/whisper-small`, un transformer encoder-decoder con 244M parametros y ventana de audio de 30 segundos por chunk. La innovacion principal no esta en la arquitectura sino en los datos y el objetivo: el modelo se entrena para producir salida en **escritura romana** en lugar de Devanagari, con palabras inglesas conservando su ortografia inglesa ("meeting", "office", "problem") y palabras hindi en romanizacion comun ("hai", "nahi", "kya"). La salida es en minusculas y sin puntuacion.

Los datos de entrenamiento provienen del split TRAIN de `ai4bharat/IndicVoices` (escenario "Conversation" de hindi, llamadas telefonicas reales) y de `openslr/librispeech_asr`. Las transcripciones objetivo en hindi se convirtieron de Devanagari a escritura romana mediante un modelo generativo con un prompt fijo, preservando cada palabra. El modelo se entrena con el token de idioma `en` para forzar la salida en script romano, un detalle critico para el uso correcto en produccion. No se menciona en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Transcripcion de habla hindi, ingles y mezcla hindi-ingles (code-mixing) a escritura romana.
- Salida en minusculas sin puntuacion, con ortografia inglesa para palabras inglesas y romanizacion comun para hindi.
- Timestamps a nivel de segmento (inicio y fin de cada tramo de habla); sin etiquetas de hablante.
- Reconocimiento de numeros dictados como palabras ("eight zero two point one one") en lugar de digitos.
- Ejecucion local en hardware de consumo (Mac con Apple Silicon) mediante whisper.cpp.
- Compatibilidad con el pipeline `automatic-speech-recognition` de Hugging Face Transformers.
- No soporta tool calling, agentes ni vision; es un modelo puramente ASR.

## Casos de uso

- **Transcripcion de llamadas de atencion al cliente en India**: el modelo esta optimizado para llamadas telefonicas reales (WER normalizado de 0.253 en el conjunto de prueba de IndicVoices), por lo que puede transcribir conversaciones de soporte con mezcla hindi-ingles a texto romano listo para analisis de calidad o CRM.
- **Actas de reuniones de trabajo**: con timestamps por segmento y salida en formato SRT, se puede generar subtitulos y actas de reuniones donde los participantes alternan hindi e ingles, un patron habitual en equipos tecnologicos indios.
- **Transcripcion local en portatil sin GPU dedicada**: los pesos q5_0 (175 MB) corren en un M1 Pro a unas 19 veces tiempo real, lo que permite transcribir una hora de audio en unos 3 minutos sin enviar datos a la nube, util para entornos con requisitos de privacidad.
- **Analisis de notas de voz de mensajeria**: al producir escritura romana tal como se escribe en WhatsApp, el texto transcrito se puede indexar y buscar directamente sin conversion posterior de script.
- **Generacion de subtitulos para contenido audiovisual**: la opcion `-ml 60 -sow` de whisper.cpp divide segmentos largos en lineas de tamano de subtitulo, lo que facilita la produccion de SRT para videos con habla code-mixed.
- **Pipelines de mineria de conversaciones**: el texto romano se integra sin friccion en herramientas de NLP entrenadas sobre texto romanizado (analisis de sentimiento, clasificacion de intenciones) que no manejan Devanagari.
- **Prototipado rapido con Transformers**: el pipeline de Hugging Face permite integrar el modelo en un script Python en pocas lineas con `chunk_length_s=30` y `return_timestamps=True`.

## Benchmarks y rendimiento

Resultados de word error rate (menor es mejor) tras normalizacion ortografica, comparados con modelos de la misma categoria. Todos ejecutados con Transformers, decodificacion greedy y fp16.

| Test | Este modelo (244M) | Oriserve Prime (1.55B) | Oriserve Swift (74M) | whisper-tiny-hinglish (39M) |
|---|---|---|---|---|
| Llamadas telefonicas hindi reales (400 clips) | **0.253** | 0.267 | 0.385 | 0.546 |
| Hindi leido, FLEURS (418 clips) | 0.233 | **0.211** | 0.268 | 0.493 |
| Ingles leido, FLEURS (300 clips) | 0.125 | **0.103** | 0.203 | 0.327 |

WER bruto, WER normalizado y CER normalizado:

| Test | Metrica | Este modelo | Prime | Swift | tiny-hinglish |
|---|---|---|---|---|---|
| Llamadas | raw WER / norm WER / norm CER | .315 / .253 / .128 | .421 / .267 / .137 | .525 / .385 / .210 | .663 / .546 / .300 |
| FLEURS hi | raw WER / norm WER / norm CER | .299 / .233 / .092 | .367 / .211 / .084 | .414 / .268 / .111 | .566 / .493 / .198 |
| FLEURS en | raw WER / norm WER / norm CER | .128 / .125 / .062 | .107 / .103 / .057 | .208 / .203 / .093 | .329 / .327 / .169 |

Notas: en llamadas telefonicas supera a Prime, un modelo seis veces mas grande. En hindi leido e ingles leido Prime es mejor. En ingles, el `openai/whisper-small` original obtiene 0.071; gran parte de la diferencia se debe a que este modelo escribe numeros como palabras habladas mientras las referencias usan digitos (en los 238 clips ingleses sin digitos: este modelo 0.092, whisper-small original 0.062, Prime 0.068, Swift 0.171). En los 43 clips de hablantes no vistos en entrenamiento: este modelo 0.250, Prime 0.273, Swift 0.354. El modelo `shunyalabs/zero-stt-hinglish` obtuvo 0.985 en el test de llamadas por escribir Devanagari, por lo que no se incluye en la tabla.

## Requisitos de hardware

- **VRAM estimada**: el modelo completo en fp16 ocupa aproximadamente 0.5 GB de VRAM; la version q5_0 en whisper.cpp requiere unos 175 MB de memoria.
- **GPU recomendadas**: cualquier GPU consumer moderna es suficiente; el modelo esta pensado para ejecucion local. En Apple Silicon (M1 Pro, 8 hilos) transcribe 11.1 minutos de audio en 35 segundos con q5_0.
- **Cabe en GPU consumer**: si, en cualquier GPU con al menos 1 GB de memoria, e incluso en CPU.
- **Opciones de despliegue**: Transformers (pipeline `automatic-speech-recognition`), whisper.cpp (recomendado para local, con `-l en -nf`), y presumiblemente vLLM/TGI no aplican por ser un modelo ASR. Ollama no esta documentado en la informacion disponible.
- **Latencia y throughput**: aproximadamente 19 veces tiempo real en M1 Pro con q5_0; una hora de audio en unos 3 minutos. La cuantizacion q5_0 obtiene practicamente la misma precision que el modelo completo en el conjunto de desarrollo (0.231 frente a 0.233 de WER).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | WER llamadas (norm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| altslate/whisper-small-hinglish | 244M | 30 s/chunk | 0.253 | Apache 2.0 | Hugging Face, whisper.cpp |
| Oriserve/Whisper-Hindi2Hinglish-Prime | 1.55B | 30 s/chunk | 0.267 | no disponible en la informacion | Hugging Face |
| Oriserve/Whisper-Hindi2Hinglish-Swift | 74M | 30 s/chunk | 0.385 | no disponible en la informacion | Hugging Face |
| abhishekgautamm/whisper-tiny-hinglish | 39M | 30 s/chunk | 0.546 | no disponible en la informacion | Hugging Face |

El modelo de altslate ofrece el mejor equilibrio entre tamano y precision en llamadas telefonicas, superando a Prime pese a ser seis veces mas pequeno. En habla leida Prime es superior, y el whisper-small original es mejor en ingles puro.

## Limitaciones y advertencias

- **Salida sin puntuacion ni mayusculas**: el texto generado es en minusculas y sin signos de puntuacion, lo que puede requerir postprocesado para ciertos usos.
- **Sesgo de script**: el modelo solo produce escritura romana; no genera Devanagari. Para flujos que requieran Devanagari hay que usar otro modelo o convertir la salida.
- **Numeros como palabras**: escribe los numeros dictados como palabras habladas ("eight zero two point one one") en lugar de digitos, lo que infla el WER frente a referencias con digitos.
- **Riesgo de alucinacion**: como todo modelo Whisper, puede generar texto plausible en tramos de silencio o ruido; no se han publicado tasas de alucinacion en la informacion disponible.
- **Sin etiquetas de hablante**: solo proporciona timestamps de segmento, no diarizacion; para separar interlocutores hay que anadir un modulo externo.
- **Sesgos demograficos**: el conjunto de prueba de llamadas comparte hablantes con el de entrenamiento (33 de 37), aunque en los 4 hablantes no vistos el rendimiento se mantiene (0.250), lo que sugiere cierta robustez pero con muestra pequena.
- **Licencia Apache 2.0**: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (IndicVoices CC BY 4.0, LibriSpeech) si se redistribuye el modelo.
- **Idiomas limitados**: solo hindi e ingles; no cubre otras lenguas indias ni code-mixing con otros idiomas.
- **Configuracion delicada en whisper.cpp**: requiere `-l en` y `-nf` para un rendimiento correcto; sin `-nf` el tiempo de transcripcion se multiplica por cinco.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/whisper-small-hinglish
- Modelo base: https://huggingface.co/openai/whisper-small
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- Oriserve Prime: https://huggingface.co/Oriserve/Whisper-Hindi2Hinglish-Prime
- Oriserve Swift: https://huggingface.co/Oriserve/Whisper-Hindi2Hinglish-Swift
- whisper-tiny-hinglish: https://huggingface.co/abhishekgautamm/whisper-tiny-hinglish
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
