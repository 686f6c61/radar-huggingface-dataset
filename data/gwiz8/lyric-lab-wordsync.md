# Gwiz8/lyric-lab-wordsync

## Resumen

Lyric Lab Word Sync es un repositorio de pesos ONNX re-alojados por Gwiz8 (usuario independiente, no una organizacion de investigacion) para la aplicacion web Lyric Lab. No es un modelo entrenado por el autor: se trata de una recopilacion de tres artefactos de terceros convertidos a ONNX y cuantizados para ejecutarse integramente en el navegador del usuario mediante onnxruntime-web y transformers.js. El objetivo es servir como CDN de modelos para dos funciones concretas de la app: Word Sync (alineamiento forzado de letras conocidas con audio) y Sync lyrics listen (transcripcion con marcas de tiempo a nivel de palabra).

Los componentes son: un export int8 de facebook/wav2vec2-base-960h (95,3 MB) para el alineamiento forzado, un export cuantizado de HT-Demucs v4 (95,6 MB) para separacion opcional de voces, y un export q8 de openai/whisper-base.en con marcas de tiempo (unos 76 MB de pesos) empaquetado en el layout exacto de transformers.js. El repositorio pesa 0,3 GB en total y no publica datos de rendimiento propios.

Su relevancia es practica mas que cientifica: demuestra un patron de despliegue de inferencia de audio 100 % local en navegador, con cache en Cache API e IndexedDB, sin subir audio a servidores. No debe evaluarse como un modelo de proposito general, sino como un paquete de artefactos para un pipeline de letras sincronizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tres modelos independientes: wav2vec2-base (transformer convolucional + atencion), HT-Demucs v4 (hibrido transformer/CNN para separacion de fuentes), Whisper base.en (encoder-decoder transformer) |
| Parametros totales | wav2vec2-base: ~95 M; Whisper base.en: ~74 M; HT-Demucs: no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no son modelos MoE) |
| Longitud de contexto | no disponible (ventanas de audio; Whisper base.en usa ventanas de 30 s por defecto) |
| Tipos de cuantizacion | int8 (wav2vec2), q8 (Whisper y Demucs) en formato ONNX |
| Idiomas soportados | wav2vec2-base-960h: ingles (entrenado en LibriSpeech 960h); Whisper base.en: ingles; Demucs: independiente del idioma |
| Licencia | Apache-2.0 (wav2vec2), MIT (Demucs), MIT (Whisper); el repo declara `apache-2.0-and-mit` |
| Formato de pesos | ONNX (onnxruntime / onnxruntime-web), con configs y tokenizer en JSON para transformers.js |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo; agrega y re-cuantiza pesos existentes. wav2vec2-base-960h es un modelo de representacion auto-supervisada de Meta preentrenado sobre audio sin etiquetar y afinado sobre LibriSpeech 960h para reconocimiento de voz en ingles; en este contexto se usa como base para alineamiento forzado, cruzando la transcripcion conocida con los logits por fotograma para obtener timestamps por palabra. La version incluida es el export int8 de Xenova, con un unico fichero de 95,3 MB y SHA-256 publicado.

HT-Demucs v4 es el modelo hibrido de Meta para separacion de fuentes musicales (voz, bateria, bajo, otros); el fichero `htdemucs-q8.onnx` deriva del proyecto demucs-web-onnx de timcsy y fue re-cuantizado por Lyric Lab para aislar la pista vocal antes del alineamiento. Whisper base.en es el checkpoint de OpenAI afinado en ingles, exportado por onnx-community en formato transformers.js con `dtype: q8` y soporte de word timestamps; se sirve como encoder (23,2 MB) y decoder merged cuantizado (53,7 MB). No se documentan detalles de dataset, numero de tokens de entrenamiento ni tecnicas de RLHF/DPO, ya que son pesos de terceros sin modificaciones de entrenamiento.

## Capacidades

- Alineamiento forzado de letras conocidas sobre audio musical, generando marcas de tiempo por palabra (wav2vec2 + logica de la app).
- Separacion de voces opcional mediante HT-Demucs antes del alineamiento, para mejorar la relacion senal-ruido en mezclas musicales.
- Transcripcion de audio en ingles con marcas de tiempo a nivel de palabra (Whisper base.en con word timestamps).
- Ejecucion 100 % en navegador mediante onnxruntime-web y transformers.js, sin subida de audio a servidores.
- Cache persistente de modelos en Cache API e IndexedDB (`lyriclab-models-v1` / `lyriclab-models`) y `env.useBrowserCache` de transformers.js para evitar descargas repetidas.
- No soporta tool calling, function calling, agentes, vision, audio generativo ni razonamiento multi-paso: son modelos de audio especializados.
- Capacidad multilingue limitada: los dos modelos de reconocimiento estan entrenados solo en ingles.

## Casos de uso

- Sincronizacion de letras en reproductores web: la app carga wav2vec2 int8 y alinea la letra proporcionada por el usuario con la pista, generando timestamps por palabra para karaoke o subtitulos; es adecuado porque el alineamiento forzado no requiere que el modelo transcriba, solo que localice fonemas conocidos.
- Transcripcion de canciones o locuciones en ingles: Whisper base.en con word timestamps produce texto y marcas temporales directamente en el navegador, util para generar subtitulos preliminares sin backend.
- Preprocesado de audio en herramientas de edicion musical: el aislamiento vocal con HT-Demucs permite separar la voz antes de analisis adicional (tono, alineamiento, transcripcion), mejorando la precision en mezclas densas.
- Aplicaciones de aprendizaje de idiomas o canto: la combinacion de alineamiento y transcripcion permite comparar la letra esperada con lo pronunciado y resaltar desviaciones por palabra.
- Herramientas de accesibilidad: generacion de subtitulos sincronizados en ingles para contenido de audio en paginas web, ejecutandose en el cliente y evitando enviar material sensible a terceros.
- Prototipos de inferencia de audio en el navegador: sirve como referencia de integracion de ONNX cuantizado con transformers.js, incluyendo layout `remotePathTemplate` y cache, reutilizable para otros pipelines de audio locales.
- Edicion de video ligera en web: marcas de tiempo por palabra para incrustar subtitulos quemados o pistas SRT sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de WER, precision de alineamiento, latencia ni throughput, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; la inferencia se ejecuta en el navegador con onnxruntime-web (WASM/WebGPU) y consume memoria del dispositivo. Los pesos suman aproximadamente 95 MB (wav2vec2), 96 MB (Demucs) y 77 MB (Whisper q8), por lo que el pico de memoria ronda unos cientos de MB incluyendo buffers de activaciones.
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte WebGPU; en su defecto, CPU moderna con WASM SIMD. No requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo reciente via WebGPU, y en portatiles y moviles de gama media-alta mediante WASM.
- Opciones de despliegue: onnxruntime-web y transformers.js en navegador; los ficheros ONNX tambien pueden servirse con onnxruntime nativo, pero el repositorio esta estructurado para el cliente web (rutas `resolve/main/<path>`).
- Latencia y throughput: no disponibles en la informacion proporcionada. Dependen del hardware del cliente, del backend (WASM frente a WebGPU) y de la duracion del audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lyric Lab Word Sync (este repo) | ~95 M (wav2vec2) + ~74 M (Whisper) + Demucs | Ventanas de audio; Whisper 30 s | Alineamiento forzado, transcripcion con timestamps, separacion vocal | Apache-2.0 + MIT | ONNX en HF, pensado para navegador |
| facebook/wav2vec2-base-960h | ~95 M | Audio variable (ventanas) | ASR en ingles | Apache-2.0 | PyTorch y ONNX (Xenova) en HF |
| openai/whisper-base.en | ~74 M | 30 s por ventana | ASR en ingles con timestamps | MIT (pesos originales) | PyTorch y ONNX (onnx-community) en HF |
| facebookresearch/demucs (HT-Demucs v4) | no disponible | Audio musical completo | Separacion de fuentes | MIT | PyTorch; builds ONNX de terceros |

La diferencia frente a los originales no esta en calidad sino en empaquetado: cuantizacion int8/q8, formato ONNX y layout listo para transformers.js, a costa de una posible perdida menor de precision no documentada.

## Limitaciones y advertencias

- No es un modelo de proposito general ni un servicio de ASR o separacion de fuentes: la model card restringe explicitamente su uso al pipeline local de Lyric Lab.
- Solo ingles: wav2vec2-base-960h y Whisper base.en no cubren otros idiomas, por lo que el alineamiento y la transcripcion fallaran o degradaran en audio en castellano u otras lenguas.
- La cuantizacion int8/q8 puede reducir la precision respecto a los pesos originales en FP32; no se publican mediciones de esa perdida.
- Riesgo de alucinacion en Whisper: puede inventar texto en pasajes musicales, silencios o ruido, comportamiento conocido del modelo base.
- El alineamiento forzado depende de que la letra proporcionada coincida con el audio; discrepancias, ad-libs o repeticiones pueden desalinear palabras.
- La licencia es una combinacion (`apache-2.0-and-mit`); el uso comercial exige respetar cada licencia de origen (Apache-2.0 para wav2vec2, MIT para Demucs y Whisper) y conservar los avisos de copyright incluidos en `licenses/`.
- Repositorio sin descargas ni likes y mantenido por un usuario individual: no hay garantia de soporte, versionado ni actualizaciones.
- El rendimiento real depende del navegador y del hardware del cliente; no se documentan tiempos de inferencia ni limites de tamano de audio.
- Los ficheros se sirven desde `resolve/main`, por lo que cambios en la rama principal afectarian a los clientes sin versionado inmutable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Gwiz8/lyric-lab-wordsync
- Aplicacion Lyric Lab: https://lyric-lab-studio.vercel.app
- facebook/wav2vec2-base-960h: https://huggingface.co/facebook/wav2vec2-base-960h
- Export ONNX de Xenova: https://huggingface.co/Xenova/wav2vec2-base-960h
- openai/whisper-base.en: https://huggingface.co/openai/whisper-base.en
- Export ONNX de onnx-community: https://huggingface.co/onnx-community/whisper-base.en
- Licencia de Whisper (OpenAI): https://github.com/openai/whisper/blob/main/LICENSE
- Demucs (codigo y pesos): https://github.com/facebookresearch/demucs
- Build ONNX para web de Demucs: https://github.com/timcsy/demucs-web-onnx
- Documentacion de transformers.js: https://huggingface.co/docs/transformers.js
