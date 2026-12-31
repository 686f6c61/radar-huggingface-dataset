# kmgk/stt-engine-packs

## Resumen

`kmgk/stt-engine-packs` no es un modelo único, sino un repositorio de paquetes de modelos comprimidos para un motor de reconocimiento de voz local (speech-to-text) diseñado para ejecutarse sobre la NPU de procesadores AMD Ryzen AI. El repositorio lo mantiene el usuario `kmgk` y actúa como capa de distribución: recopila, modifica y empaqueta en formato ONNX modelos de voz de distintos autores (NVIDIA, Cohere Labs, AI4Bharat, ARTPARK-IISc, Helsinki-NLP, Silero) junto con sus licencias y avisos legales.

El problema que resuelve es la orquestación de varias tareas de voz —transcripción en streaming, transcripción final, detección de actividad vocal (VAD), diarización de hablantes y traducción de voz— sobre hardware NPU de AMD, con paquetes instalables mediante `python -m engine.ctl install <pack>`. Cada paquete incluye un `manifest.json` con tamaños y sumas SHA-256 de cada archivo, los archivos comprimidos con zstd (`<path>.zst`) y los textos de licencia correspondientes.

Es relevante ahora por dos motivos: la dependencia estricta de los paquetes `ryzenai-1.9.0/` con Ryzen AI Software 1.9.0 (las cachés compiladas para NPU solo funcionan con esa versión) y la naturaleza mixta de licencias de los modelos subyacentes, que obliga a revisar el `NOTICE.md` de cada paquete antes de cualquier despliegue comercial. El repositorio ocupa 3,1 GB en total.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Paquete de modelos ONNX heterogéneos (ASR encoder-decoder/streaming, VAD, diarización y traducción); no aplica un único tipo de arquitectura |
| Parámetros totales | no disponible (varía por modelo subyacente; el modelo de voz Nemotron del paquete `core` es de 0,6B) |
| Parámetros activos | no disponible (no se indica que ningún componente sea MoE) |
| Longitud de contexto | no disponible (no aplica a ASR; se menciona una ventana NPU de 6 s para Canary en `european_short`) |
| Tipos de cuantización | no disponible (los paquetes usan ONNX compilado para NPU de Ryzen AI 1.9.0; se desconoce si se aplica int8 u otra precisión) |
| Idiomas soportados | No listados explícitamente en la model card. Por los modelos subyacentes: inglés y europeos (Canary), indic (SraVaani, IndicTrans2, OPUS-MT hi-en), árabe (Cohere Transcribe y OPUS-MT ar-en) |
| Licencia | `other` con `license_name: multiple`. Cada componente mantiene su licencia: openmdw-1.1, cc-by-4.0, mit, apache-2.0 |
| Formato de pesos | ONNX (empaquetados como `.zst` con zstd); el repositorio también está etiquetado con `safetensors` en los metadatos de Hugging Face |

Tabla de paquetes del repositorio:

| Paquete | Contenido | Requerido | Licencias |
|---|---|---|---|
| `core` | Borradores de streaming (Nemotron) y detección de actividad vocal (Silero VAD) | Sí | openmdw-1.1, cc-by-4.0 (Silero VAD: MIT) |
| `multi_session` | Dos sesiones simultáneas en NPU (encoder Nemotron batch-2) | No | openmdw-1.1, cc-by-4.0 |
| `european` | Finales para idiomas europeos (Canary) y traducción de voz | No | cc-by-4.0 |
| `european_short` | Finales europeos más rápidos para segmentos cortos (ventana NPU de 6 s, Canary) | No | cc-by-4.0 |
| `indic` | Finales indic (SraVaani), IndicTrans2 y OPUS-MT hindi-inglés | No | mit, cc-by-4.0, apache-2.0 |
| `arabic` | Finales árabe (Cohere Transcribe, solo NPU) y OPUS-MT árabe-inglés | No | apache-2.0, cc-by-4.0 |
| `diarization` | Diarización de hablantes | No | openmdw-1.1, cc-by-4.0 |

## Arquitectura y entrenamiento

No se trata de un único modelo entrenado, sino de un conjunto de builds ONNX preparados para la NPU de AMD Ryzen AI. Los paquetes de la carpeta `ryzenai-1.9.0/` se compilan con AMD Ryzen AI Software 1.9.0; las cachés NPU generadas son específicas de esa versión y el motor verifica cada caché comparando su salida contra una referencia de CPU al cargarla, ejecutando el modelo en CPU si la comprobación falla. No se detallan datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO, porque estos modelos proceden de autores upstream y han sido solo redistribuidos y modificados.

Los componentes son una mezcla de modelos de reconocimiento de voz y traducción: Nemotron streaming 0.6B para borradores en tiempo real y su encoder batch-2 para sesiones múltiples, Canary 1B v2 para transcripción final en lenguas europeas, SraVaani 1.0 y Cohere Transcribe para indic y árabe respectivamente, IndicTrans2 y OPUS-MT para traducción, Silero VAD para detección de actividad vocal y Nemotron-3-Diarization para separación de hablantes. Como innovación operativa destaca el mecanismo de fallback a CPU ante cachés NPU inválidas o incompatibles.

## Capacidades

- Transcripción de voz en streaming mediante borradores continuos con el modelo Nemotron.
- Transcripción final (finals) de mayor calidad tras el cierre de segmento, con Canary para lenguas europeas, SraVaani para lenguas indic y Cohere Transcribe para árabe.
- Detección de actividad vocal (VAD) con Silero VAD para segmentar el audio antes de transcribir.
- Diarización de hablantes con Nemotron-3-Diarization para atribuir tramos de audio a voces distintas.
- Traducción de voz: traducción de idiomas europeos mediante Canary y traducciones a inglés desde hindi (IndicTrans2 y OPUS-MT) y desde árabe (OPUS-MT).
- Multi-sesión en NPU: el paquete `multi_session` permite dos sesiones simultáneas usando el encoder Nemotron batch-2.
- Ejecución híbrida NPU/CPU: validación de cada caché NPU frente a referencia de CPU con fallback automático.
- Gestión de paquetes integrada: instalación mediante `install <pack>` o `install --missing`, con verificación de integridad por SHA-256 y tamaño de cada archivo.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento o visión.

## Casos de uso

- Transcripción de reuniones en tiempo real: el paquete `core` combina VAD y borradores en streaming para mostrar texto conforme se habla, mientras los paquetes `european` o `indic` generan la transcripción final por segmento.
- Transcripción y traducción para soporte en lenguas europeas: Canary produce la transcripción final y la traducción de la voz en el mismo flujo, útil para atención al público multilingüe.
- Integración de voz para contenido en hindi o árabe: los paquetes `indic` y `arabic` proporcionan transcripción final (SraVaani, Cohere Transcribe) y traducción a inglés (IndicTrans2, OPUS-MT) para generate subtítulos o resúmenes en inglés.
- Diarización para análisis de llamadas o entrevistas: el paquete `diarization` separa hablantes para atribuir cada intervención dentro de una grabación antes o después de transcribir.
- Ejecución en portátiles o equipos de sobremesa con Ryzen AI: con NPU integrada, se puede ejecutar transcripción local en dispositivos con AMD Ryzen AI sin GPU dedicada, evitando enviar audio a la nube.
- Procesamiento por lotes de grabaciones cortas en lenguas europeas: el paquete `european_short` usa una ventana NPU de 6 s de Canary para segmentos breves con menor coste de finalización.
- Dos sesiones simultáneas (por ejemplo, dos llamadas o dos micrófonos): el paquete `multi_session` multiplica por dos el batch del encoder Nemotron en NPU.
- Fallback en entornos con NPU incompatible: el motor verifica la caché contra la salida de CPU y continúa en CPU si falla, lo que permite desplegar en equipos sin la versión exacta de Ryzen AI 1.9.0.
- Verificación de integridad en despliegues: `manifest.json` con tamaños y SHA-256 permite comprobar paquetes instalados en sistemas gestionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no disponible como cifra explícita; el repositorio completo ocupa 3,1 GB comprimidos en zstd, pero cada paquete es una fracción de ese tamaño y los modelos ONNX se ejecutan en NPU o CPU, no necesariamente en GPU.
- Hardware objetivo: NPU de procesadores AMD Ryzen AI con AMD Ryzen AI Software 1.9.0 para los paquetes de la carpeta `ryzenai-1.9.0/`. Si la caché NPU no coincide con la versión instalada, el modelo se ejecuta en CPU.
- GPU recomendadas: no disponible; el stack está orientado a NPU y CPU de AMD, sin requisitos de GPU en la documentación.
- Compatibilidad con GPU de consumidor: no disponible; la arquitectura de despliegue documentada no es CUDA.
- Opciones de despliegue: motor propio con gestor de paquetes (`python -m engine.ctl install <pack>`, `install --missing`), paquetes en ONNX comprimidos con zstd y validación de caché NPU contra referencia de CPU. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; se menciona una ventana NPU de 6 s para Canary en `european_short` y soporte de dos sesiones simultáneas en `multi_session`, pero sin cifras.

## Comparativa con modelos similares

| Modelo / paquete | Tipo | Tamaño | Idiomas / alcance | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kmgk/stt-engine-packs` | Paquete de builds ONNX para NPU Ryzen AI | 3,1 GB total; Nemotron 0,6B, Canary 1B v2, SraVaani, Cohere árabe, IndicTrans2 200M, OPUS-MT, diarización, VAD | Europeos, indic, árabe, inglés (según componentes) | Múltiple (openmdw-1.1, cc-by-4.0, mit, apache-2.0) | Hugging Face, 0 descargas |
| `nvidia/nemotron-3.5-asr-streaming-0.6b` | ASR streaming | 0,6B | no disponible | openmdw-1.1 | Modelo upstream, publicación separada |
| `nvidia/canary-1b-v2` | ASR y traducción | 1B | Lenguas europeas | cc-by-4.0 | Modelo upstream |
| `CohereLabs/cohere-transcribe-arabic-07-2026` | ASR árabe | no disponible | Árabe | apache-2.0 | Modelo upstream |
| `openai/whisper-large-v3` | ASR + traducción | ~1,55B | Multilingüe (no se detalla en la información disponible para esta ficha) | no disponible en esta información | Referencia del sector, pero no está incluida en el repo `kmgk` y se menciona solo como comparación; datos no obtenidos de la búsqueda |

No se dispone de comparativas de calidad, throughput ni memoria entre estos modelos en la información proporcionada. La comparación se limita a licencias, parámetros conocidos y alcance geográfico/lingüístico.

## Limitaciones y advertencias

- Los paquetes de `ryzenai-1.9.0/` dependen de AMD Ryzen AI Software 1.9.0: las cachés NPU compiladas no son portables entre versiones. Si la versión no coincide, se ejecuta en CPU con la penalización de rendimiento asociada.
- La licencia del repositorio es `multiple`; cada componente conserva la suya (openmdw-1.1, cc-by-4.0, mit, apache-2.0). El uso comercial requiere revisar el `NOTICE.md` y los textos de `licences/` de cada paquete.
- Los archivos son redistribuciones y modificaciones de modelos upstream, no producidas ni respaldadas por sus autores originales.
- `Cohere Transcribe` del paquete `arabic` es solo para NPU; sin NPU compatible no hay final árabe en ese paquete.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de error de transcripción (WER).
- Los idiomas no están listados explícitamente en la model card, solo inferidos a través de los modelos upstream; la cobertura exacta de lenguas y acentos por paquete no está disponible.
- El paquete `european_short` limita la ventana NPU de Canary a 6 s, lo que puede degradar la precisión en segmentos largos si se usa fuera de su ámbito.
- No se documentan cifras de latencia, throughput, consumo ni número de descargas (0 descargas, 0 likes en el momento de la ficha), lo que dificulta validar su madurez o soporte de la comunidad.
- El repositorio es un mecanismo de distribución con verificación por SHA-256 y comparación frente a CPU; la integridad de los archivos descargados depende de que esa comprobación se ejecute correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/kmgk/stt-engine-packs
- Modelo upstream Nemotron streaming: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Modelo upstream SraVaani: https://huggingface.co/ARTPARK-IISc/SraVaani-1.0
- Modelo upstream Canary 1B v2: https://huggingface.co/nvidia/canary-1b-v2
- Modelo upstream Cohere Transcribe Arabic: https://huggingface.co/CohereLabs/cohere-transcribe-arabic-07-2026
- Modelo upstream IndicTrans2: https://huggingface.co/ai4bharat/indictrans2-indic-en-dist-200M
- Traducción OPUS-MT hindi-inglés: https://huggingface.co/Helsinki-NLP/opus-mt-hi-en
- Traducción OPUS-MT árabe-inglés: https://huggingface.co/Helsinki-NLP/opus-mt-ar-en
- Diarización Nemotron-3: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Silero VAD: licencia MIT incluida en `models/silero-vad/` del paquete `core`; no se proporciona URL.
