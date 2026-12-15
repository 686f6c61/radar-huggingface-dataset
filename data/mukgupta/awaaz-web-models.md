# mukgupta/awaaz-web-models

## Resumen

`mukgupta/awaaz-web-models` es un paquete de artefactos de modelo, no un modelo entrenado desde cero: reúne las conversiones a ONNX y float16 de los pesos de Chatterbox Multilingual (Resemble AI) y de Whisper large-v3-turbo (OpenAI), junto con Silero VAD v5, empaquetadas para que una aplicación web de clonación de voz ("awaaz") las descargue en el navegador y ejecute la inferencia mediante WebGPU. El repositorio ocupa 2,8 GB e incluye tanto la etapa 1 del TTS (T3, 30 capas estilo Llama, en float16 y troceada en shards) como la etapa 2 (encoder de tokens, un paso de flow-matching y vocoder HiFT), además del stack de transcripción y detección de actividad de voz.

El propósito del paquete es habilitar un flujo completo en local: el usuario graba unos diez minutos de audio, la app lo transcribe con Whisper, ajusta la etapa de estilo de habla de Chatterbox en la GPU del propio equipo vía WebGPU y después sintetiza texto con esa voz. Los archivos son conversiones de formato y precisión de pesos públicos, sin voces preentrenadas ni clonadas incluidas, y según el autor no son útiles por sí solos fuera de la aplicación.

Su relevancia es de tipo práctico más que de investigación: documenta un caso real de despliegue de TTS con clonación de voz íntegramente en navegador, sin subida de datos, con cuantización de 4 bits para el ASR y exportación de STFT como convoluciones para poder ejecutar el vocoder en ONNX. La licencia es mixta (MIT para Chatterbox, Whisper y Silero VAD; Apache-2.0 para los componentes derivados de CosyVoice, S3Tokenizer, Resemblyzer y 3D-Speaker).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS en dos etapas: etapa 1 T3 (transformer estilo Llama, 30 capas) + etapa 2 con encoder de tokens, flow-matching y vocoder HiFT; ASR auxiliar Whisper large-v3-turbo y VAD Silero v5 |
| Parametros totales | No disponible (el repo declara tamanos de archivo, no recuento de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | float16 (etapa 1 T3), ONNX float32 (etapa 2 y features de audio), ONNX q4f16 de 4 bits (Whisper encoder y decoder) |
| Idiomas soportados | No disponibles en la ficha; el modelo base se llama Chatterbox Multilingual y el archivo de pesos es `t3_23lang.safetensors`, lo que sugiere 23 idiomas, aunque no se detalla la lista |
| Licencia | MIT y Apache-2.0 (licencia compuesta, `mit-and-apache-2.0`) |
| Formato de pesos | Shards binarios float16 (`t3/shard_*.bin` + `manifest.json`), ONNX (`s3tok.onnx`, `ve.onnx`, `s3gen_ref.onnx`, `t3_cond.onnx`, `s3gen_flow.onnx`, `s3gen_step.onnx`, `s3gen_hift.onnx`, `whisper/encoder_q4f16.onnx`, `whisper/decoder_q4f16.onnx`, `whisper/vad.onnx`), `tokenizer.json` y binarios auxiliares (`mel_filters.bin`) |

## Arquitectura y entrenamiento

El paquete no entrena nada: es una conversión de pesos. La etapa 1 corresponde a T3 de Chatterbox Multilingual (`t3_23lang.safetensors`), un transformer de 30 capas de estilo Llama almacenado en float16 y troceado en shards para su carga progresiva en el motor WebGPU de la aplicación; se acompaña de 34 vectores de condicionamiento (`t3_cond.onnx`) y de un embedding de voz (`ve.onnx`, 6 MB). La etapa 2 comprende el tokenizador de voz S3 (`s3tok.onnx`, 474 MB, que convierte audio de 16 kHz en tokens de habla S3), un encoder de tokens, un paso de flow-matching y el vocoder HiFT (`s3gen_flow.onnx`, `s3gen_step.onnx`, `s3gen_hift.onnx`, 530 MB en total), más una referencia de prompt mel y x-vector (`s3gen_ref.onnx`, 43 MB). Las partes de features de audio, condicionamiento y etapa 2 se exportaron a ONNX en float32 con las STFT escritas como convoluciones, y el autor indica que se verificaron contra los originales de PyTorch.

El componente de ASR es Whisper large-v3-turbo de OpenAI en la build ONNX q4f16 de onnx-community (537 MB entre encoder y decoder), copiada sin cambios, junto con Silero VAD v5 (2 MB) para cortar el audio en pausas y los ficheros auxiliares de tokens, prompts y banco de filtros mel. El ajuste fino que realiza la aplicación se aplica únicamente a la etapa de estilo de habla de Chatterbox Multilingual, sobre la GPU local del usuario mediante WebGPU, a partir de unos diez minutos de audio transcrito en el propio equipo. No se documentan en la información disponible datos de entrenamiento (número de tokens, composición del dataset) ni fases de RLHF o DPO para los modelos base.

## Capacidades

- Síntesis de voz (text-to-speech) con clonación de voz a partir de audio del usuario, ejecutada en el navegador.
- Transcripción de audio mediante Whisper large-v3-turbo en cuantización de 4 bits (q4f16).
- Detección de actividad de voz (VAD) con Silero v5 para segmentar el audio en pausas.
- Ajuste fino en local de la etapa de estilo de habla (fine-tuning de la etapa 1) sobre WebGPU.
- Flujo sin subida de datos: todos los archivos necesarios se descargan una sola vez y la inferencia ocurre en el cliente.
- Verificación de integridad y reanudación de descargas mediante `assets.json` con tamaño y SHA-256 de cada archivo.
- Multilingüismo heredado de Chatterbox Multilingual (el archivo de pesos se denomina `t3_23lang`, aunque la lista de idiomas no está detallada).
- No se documentan tool calling, function calling, razonamiento multi-paso ni capacidades de visión o audio distintas de las descritas.

## Casos de uso

- Clonación de voz personal en el navegador: el usuario graba unos diez minutos de su propia voz, la app transcribe con Whisper q4f16, ajusta la etapa de estilo de Chatterbox en la GPU local y sintetiza cualquier texto con esa voz sin enviar audio a un servidor.
- Accesibilidad y lectura en voz alta: integración del paquete en una aplicación web para leer contenido con la voz del propio usuario, aprovechando que la inferencia ocurre en el cliente y no requiere backend de TTS.
- Prototipado de TTS en local para desarrolladores: uso de los ONNX exportados (`s3tok.onnx`, `s3gen_flow.onnx`, `s3gen_hift.onnx`) como referencia para montar un pipeline de dos etapas con flow-matching y vocoder HiFT fuera del navegador.
- Evaluación de despliegue WebGPU: el repositorio sirve como ejemplo concreto de troceado de un transformer de 30 capas en shards float16, exportación de STFT como convoluciones y cuantización q4f16 de un ASR para caber en el presupuesto de memoria de un navegador.
- Generación de audiolibros o locuciones con voz propia: síntesis por lotes de textos largos con la voz clonada del usuario, añadiendo la nota "AI-generated" en los metadatos WAV que genera la app.
- Investigación sobre marcas de agua y consentimiento en voz sintética: el paquete documenta un flujo con frase de consentimiento hablada antes del entrenamiento y metadatos de audio generado, útil como base para estudiar controles de uso responsable (aún sin marca de agua de audio).
- Doblaje o contenido multilingüe experimental: al partir de Chatterbox Multilingual (23 idiomas según el nombre del archivo de pesos), permite probar síntesis en varios idiomas con la misma voz, siempre que el usuario tenga derechos sobre ella.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia de tamaños en disco, la etapa 1 T3 ocupa 1013 MB en float16, la etapa 2 unos 573 MB en ONNX float32 y Whisper q4f16 unos 537 MB; el total del repo es de 2,8 GB.
- GPU recomendadas: no disponible. El diseño apunta a ejecución en navegador mediante WebGPU, por lo que se requiere un navegador con soporte WebGPU y una GPU compatible; no se especifican modelos concretos.
- Cabe en GPU de consumo: no confirmado en la información disponible; el autor indica que el ajuste fino se hace "en tu propia GPU" a través de WebGPU, sin detallar VRAM mínima.
- Opciones de despliegue: motor WebGPU propio de la aplicación awaaz para la etapa 1; runtime ONNX para `s3tok.onnx`, `s3gen_*.onnx`, `t3_cond.onnx`, `ve.onnx` y el stack de Whisper; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mukgupta/awaaz-web-models | No disponible | No disponible | Sin benchmarks publicados | MIT y Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| ResembleAI/chatterbox (modelo base) | No disponible | No disponible | No disponible en la informacion | MIT | Hugging Face; el autor lo describe como investigación retirada, sin mantenimiento desde agosto de 2026 |
| openai/whisper-large-v3-turbo (modelo base del ASR) | No disponible | No disponible | No disponible en la informacion | MIT | Hugging Face, ampliamente disponible |

No se dispone de datos de parámetros, contexto ni benchmarks de los modelos comparados en la información proporcionada, por lo que la comparación se limita a licencia, disponibilidad y relación de dependencia (ambos son modelos base del paquete).

## Limitaciones y advertencias

- El propio autor advierte de que estos archivos son conversiones de formato de pesos públicos hechas para una aplicación concreta y que no son útiles por sí solos.
- No incluye ninguna voz de persona: solo los modelos base, sin voces ajustadas ni clonadas.
- Chatterbox es investigación retirada de Resemble AI, sin mantenimiento desde agosto de 2026, según la model card; esto implica riesgo de falta de soporte y de correcciones de seguridad.
- Riesgo de uso indebido en clonación de voz: la model card pide clonar solo la propia voz o una voz con consentimiento del propietario, y la app solicita una frase de consentimiento hablada antes del entrenamiento.
- El audio generado lleva una nota "AI-generated" en los metadatos WAV, pero todavía no se añade marca de agua de audio, lo que limita la trazabilidad de los ficheros si se recodifican.
- Licencia compuesta (MIT y Apache-2.0) con textos en `licenses/` y `LICENSES.md`; es necesario revisar las obligaciones de atribución de los componentes Apache-2.0 (CosyVoice, S3Tokenizer, Resemblyzer, 3D-Speaker) antes de uso comercial.
- Idiomas soportados no detallados en la ficha; el nombre `t3_23lang.safetensors` sugiere 23 idiomas, pero no se enumeran ni se indica su calidad.
- Sin benchmarks publicados, sin datos de latencia ni de VRAM mínima: la viabilidad en un equipo concreto debe medirse empíricamente.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo día (15 de diciembre de 2026), por lo que no hay evidencia de uso en producción ni de mantenimiento continuado.
- Riesgo de alucinación en la transcripción de Whisper en cuantización de 4 bits y en la síntesis de TTS con voces poco representadas; no se documentan evaluaciones al respecto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mukgupta/awaaz-web-models
- Licencias del paquete: https://huggingface.co/mukgupta/awaaz-web-models/blob/main/LICENSES.md
- Modelo base TTS: https://huggingface.co/ResembleAI/chatterbox
- Modelo base ASR: https://huggingface.co/openai/whisper-large-v3-turbo
