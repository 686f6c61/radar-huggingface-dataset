# ayush99199/cohere-transcribe-2.0-nano-sherpa-onnx-int8

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automático del habla (ASR) de 450 millones de parámetros desarrollado originalmente por Cohere Labs y publicado bajo licencia Apache 2.0. Esta ficha concreta no es el modelo original, sino una reconversión comunitaria a formato ONNX con cuantización int8, empaquetada con el layout de dos grafos (encoder y decoder) que exige el runtime sherpa-onnx. El autor del rehost, ayush99199, la mantiene para que la aplicación Android Emery pueda seguir descargando los pesos desde una revisión fija, ya que el repositorio de conversión original dejó de estar disponible.

El modelo resuelve transcripción de voz a texto en inglés sobre dispositivos de recursos limitados: el paquete completo ocupa unos 0,6 GB y el decoder int8 pesa 126 MB. La conversión no re-exportó ni recuantizó nada: reproduce byte a byte los ficheros de la conversión previa de yeojeonghun, verificables mediante el fichero `SHA256SUMS`. La única adaptación funcional es un grafo decoder que traduce el prompt Cohere de 9 tokens que usaban versiones antiguas de sherpa-onnx al prompt de 6 tokens propio de Nano.

Su relevancia práctica es acotada pero clara: es una vía lista para producción de ASR en inglés sobre Android y CPU, con métricas medidas por terceros (2,09 % WER en clips completos sobre 983 audios) y sin dependencia de GPU. No incorpora detección de idioma, ni puntuación multilingüe, ni capacidades de diálogo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR base Cohere Transcribe 2.0 Nano; exportado como dos grafos ONNX: encoder + decoder) |
| Parametros totales | 450 M (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; el decoder se detiene tras `segundos × 6` tokens en sherpa-onnx 2.0.3 |
| Tipos de cuantizacion | int8 (pesos); no se ofrecen otras variantes en este repo |
| Idiomas soportados | inglés (`en`); sin detección automática, el idioma debe fijarse en la configuración |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.int8.onnx + encoder.int8.onnx.data + decoder.int8.onnx) y tokens.txt |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base CohereLabs/cohere-transcribe-2.0-nano más allá de su tamaño (450 M parámetros) y su naturaleza ASR. Lo que sí está documentado es el proceso de conversión: se generaron pesos int8 y se separó el modelo en dos grafos ONNX, un encoder y un decoder, que es el contrato que espera el reconocedor Cohere de sherpa-onnx. El decoder incluido incorpora una capa de compatibilidad que mapea el prompt de 9 tokens de versiones anteriores de sherpa-onnx al prompt de 6 tokens que usa Nano.

No se han publicado en la información disponible datos sobre volumen de tokens de entrenamiento, composición del corpus, técnicas de alineación (RLHF, DPO) ni innovaciones de decodificación del modelo original. La decodificación en esta conversión es `greedy_search`, configurable con `usePunct` y `useItn` para puntuación y normalización de texto inversa. La conversión no altera el modelo más allá de la cuantización y el reempaquetado.

## Capacidades

- Transcripción de voz a texto en inglés (US English e Indian English verificados en las mediciones del proyecto Emery).
- Puntuación opcional mediante `usePunct = true`.
- Normalización de texto inversa (ITN) opcional mediante `useItn = true`, útil para convertir cifras habladas a formato numérico.
- Ejecución en CPU pura mediante sherpa-onnx, sin requisito de GPU.
- Integración en Android a través de la API Kotlin de sherpa-onnx (`OfflineRecognizerConfig`).
- Procesamiento por fragmentos: admite audio completo o troceado (las mediciones incluyen clips de 5 s).
- No soporta detección de idioma, tool calling, agentes, visión, audio de entrada más allá de la propia señal de voz, ni generación de texto libre.

## Casos de uso

- Transcripción de notas de voz en aplicaciones Android: el paquete de 0,6 GB y el consumo medido de unos 960 MB de memoria de proceso permiten embeberlo en apps móviles y transcribir grabaciones locales sin enviar audio a la nube.
- Subtitulado offline de contenido en inglés: con 2,09 % WER en clips completos sobre el conjunto de evaluación de Emery, es adecuado para generar subtítulos de vídeos o pódcasts en inglés en un servidor sin GPU.
- Dictado por voz en herramientas de productividad: la opción `useItn` convierte cifras y formatos hablados a texto normalizado, lo que reduce la corrección manual en campos de formularios y documentos.
- Procesamiento por lotes en CPU para archivística: al funcionar con `numThreads` configurable y sin GPU, se puede desplegar en flotas de servidores modestos para transcribir grandes volúmenes de audio en inglés.
- Asistentes de accesibilidad en dispositivos de gama media: el rendimiento medido de aproximadamente 0,35x tiempo real en un Snapdragon 695 con 4 hilos hace viable la transcripción cuasi-interactiva en móviles de gama media.
- Transcripción en el borde para cumplimiento de privacidad: al ejecutarse íntegramente en el dispositivo, evita la salida de audio sensible hacia servicios externos, lo que encaja en entornos con requisitos de residencia de datos.
- Integración en pipelines de sherpa-onnx existentes: cualquier proyecto que ya use el reconocedor Cohere de sherpa-onnx puede sustituir los ficheros por estos sin cambiar la API, gracias al mapeo de prompts incluido.

## Benchmarks y rendimiento

Las únicas métricas disponibles son las medidas por el proyecto Emery, no por Cohere, sobre 983 clips en inglés (US e Indian English) con 2 núcleos de CPU:

| Metrica | Valor |
|---|---|
| WER en clips completos | 2,09 % |
| WER en fragmentos de 5 s | 3,72 % |
| Rendimiento en OnePlus Nord CE4 Lite (Snapdragon 695, Android 15, 4 hilos) | ~0,35x tiempo real |
| Memoria de proceso con el modelo cargado | ~960 MB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni equivalentes ASR como LibriSpeech) en la información disponible.

## Requisitos de hardware

- Almacenamiento: ~0,6 GB para el paquete completo; `encoder.int8.onnx.data` (496,5 MB) debe permanecer junto a `encoder.int8.onnx` (594 KB).
- Memoria: ~960 MB de memoria de proceso medidas en Android con el modelo cargado.
- CPU: funciona con 2 núcleos; las mediciones usan 4 hilos (`numThreads = 4`) para el rendimiento de 0,35x tiempo real.
- GPU: no necesaria; el runtime es sherpa-onnx sobre CPU. No hay datos de aceleración por GPU en esta conversión.
- Cabe en cualquier dispositivo Android moderno de gama media; no se requieren GPU de escritorio (A100, H100, RTX 4090) para este paquete.
- Despliegue: sherpa-onnx 2.0.3 o superior (API Kotlin `OfflineCohereTranscribeModelConfig`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia: aproximadamente 0,35x tiempo real en Snapdragon 695 con 4 hilos; el throughput en servidores CPU no está documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (esta conversion int8) | 450 M | no disponible | en | Apache 2.0 | ONNX int8 (sherpa-onnx) | 2,09 % WER medido por terceros; CPU y Android |
| CohereLabs/cohere-transcribe-2.0-nano (original) | 450 M | no disponible | en | Apache 2.0 | safetensors (presumible, no confirmado) | Modelo base; requiere runtime Cohere, no sherpa-onnx |
| Whisper (variantes small/base) | no disponible en la informacion | no disponible | multilingue | MIT (habitual) | multiples | No se dispone de datos comparativos verificados en esta informacion |

No se dispone en la información proporcionada de resultados de benchmarks de alternativas comparables que permitan una comparación cuantitativa rigurosa; la tabla recoge solo lo documentado.

## Limitaciones y advertencias

- Solo inglés: el idioma debe fijarse explícitamente (`language = "en"`); no existe detección automática.
- El decoder de sherpa-onnx 2.0.3 se detiene tras `segundos × 6` tokens, por lo que una transcripción que alcance ese tope puede quedar truncada.
- El WER sube de 2,09 % a 3,72 % al procesar en fragmentos de 5 s, lo que penaliza el troceado agresivo.
- Es un rehost de una conversión comunitaria, no un modelo oficial de Cohere; la calidad de la cuantización int8 no fue validada por el autor original.
- El repositorio de origen ya no es público (HTTP 401); la trazabilidad depende del fichero `SHA256SUMS` incluido.
- No se documentan sesgos específicos del modelo, pero al ser un ASR entrenado presumiblemente con datos mayoritarios de inglés, cabe esperar peor rendimiento en acentos no representados (solo US e Indian English están medidos).
- Riesgo de alucinación en ASR: en segmentos con ruido o silencio el decoder puede generar texto espurio; no hay mecanismo de confianza documentado.
- Licencia Apache 2.0 permite uso comercial, pero el aviso de copyright de Cohere Labs debe conservarse.
- Sin datos publicados sobre rendimiento en servidores de altas prestaciones ni sobre latencia en otros SoC distintos al Snapdragon 695.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ayush99199/cohere-transcribe-2.0-nano-sherpa-onnx-int8
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Conversión de origen (ya no pública): https://huggingface.co/yeojeonghun/slopnote-cohere-transcribe-2-nano-sherpa-onnx-int8
- sherpa-onnx (runtime): https://github.com/k2-fsa/sherpa-onnx
