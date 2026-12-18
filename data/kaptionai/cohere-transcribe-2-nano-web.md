# kaptionai/cohere-transcribe-2-nano-web

## Resumen

Cohere Transcribe 2.0 Nano for the browser es una exportación a ONNX del modelo de reconocimiento automático de voz (ASR) Cohere Transcribe 2.0 Nano, realizada por Kaption. El modelo original lo desarrollan Cohere y Cohere Labs bajo licencia Apache 2.0, y está pensado para transcripción de audio en 14 idiomas. Esta versión concreta convierte el modelo a grafos ONNX optimizados para ejecutarse en el navegador mediante onnxruntime-web (WebAssembly o WebGPU) o en CPU con ONNX Runtime.

La exportación de Kaption reorganiza la arquitectura en dos grafos: un encoder que devuelve las claves y valores de cross-attention de cada capa del decoder, y un decoder de un solo paso con caché de clave/valor para decodificación greedy. Incluye cuatro variantes cuantizadas (`q8/`, `q4/`, `q4g/` y `q4enc-fp32dec/`) que reducen el tamaño del modelo desde 568 MB hasta 291 MB, lo que permite inferencia local en dispositivos de consumo sin GPU dedicada.

Su relevancia actual radica en que habilita ASR multilingüe de calidad prácticamente idéntica al modelo original (WER de 5,36 en la variante `q8/`, idéntico al export fp32 según las mediciones de Kaption) ejecutándose íntegramente en el navegador, sin enviar audio a servidores externos. Es un modelo de investigación: ninguna versión pública de Kaption lo descarga todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (exportación ONNX del modelo base Cohere Transcribe 2.0 Nano) |
| Parametros totales | No disponible (el repo base no los declara; el export fp32 ocupa 1.838 MB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Audio de hasta 35 s por pasada; decodificación de hasta 512 tokens |
| Tipos de cuantizacion | 8-bit (`q8/`), 4-bit (`q4/`), 4-bit con embedding de tokens en 4-bit (`q4g/`), encoder 4-bit + decoder fp32 (`q4enc-fp32dec/`) |
| Idiomas soportados | 14: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos `encoder.onnx` y `decoder.onnx` por variante) |

## Arquitectura y entrenamiento

El modelo base es un transformer encoder-decoder para reconocimiento de voz. La exportación de Kaption mantiene el encoder y lo modifica para que devuelva las claves y valores de cross-attention de las cuatro capas del decoder (`cross_key.{0..3}` y `cross_value.{0..3}`, con forma [1, 8, posiciones, 128]). El decoder se exporta como un grafo de un solo paso con caché de clave/valor: 4 capas de decoder, 4 cabezas de clave/valor y dimensión de cabeza 128, con estado `past_key`/`past_value` que se realimenta en cada paso.

El frontend de características es el log-mel del procesador original: 16 kHz, 128 bandas mel, n_fft 512, hop 160, preenfásis 0.97 y normalización por banda. El prompt de decodificación (`cohere.json`) fija el modo verbatim o clean, el token de idioma (o 21 para idioma desconocido) y decodifica por argmax greedy hasta el token EOS (id 3), con máximo de 512 tokens. Kaption eliminó las cabezas de timestamps por palabra y cuantizó los pesos a 8 y 4 bits. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Reconocimiento automático de voz multilingüe en 14 idiomas, con detección automática de idioma (token 21).
- Transcripción en modo verbatim (mantiene muletillas) o clean (texto limpio), seleccionable mediante el prompt.
- Procesamiento de audio de hasta 35 s por pasada.
- Ejecución en navegador mediante onnxruntime-web 1.31 sobre WebAssembly o WebGPU, y en CPU con ONNX Runtime.
- Decodificación greedy con caché de clave/valor para inferencia de un paso por token.
- No soporta tool calling, function calling, agentes ni generación de texto libre: es exclusivamente un modelo ASR.
- No tiene visión, audio de salida ni modo de razonamiento.

## Casos de uso

- Transcripción en el navegador sin servidor: la variante `q4g/` (291 MB) se carga en onnxruntime-web sobre WebAssembly y transcribe audio del usuario localmente, evitando enviar grabaciones a la nube y cumpliendo requisitos de privacidad.
- Subtitulado y actas de reuniones en tiempo casi real: con audio en fragmentos de hasta 35 s y detección automática de idioma, el modelo puede transcribir reuniones multilingües en el cliente.
- Accesibilidad web: integrar la transcripción en aplicaciones web para convertir voz en texto para usuarios con discapacidad auditiva, usando WebGPU cuando esté disponible y WebAssembly como fallback.
- Aplicaciones de notas de voz en móvil y portátil: el tamaño reducido de `q4/` (347 MB) y `q4g/` (291 MB) permite empaquetar el modelo en aplicaciones de escritorio o PWA para dictado offline.
- Evaluación de calidad ASR en pipelines de investigación: el contrato de grafos (encoder + decoder con caché) facilita comparar precisiones y medir WER en conjuntos como FLEURS sin depender de PyTorch.
- Procesamiento por lotes en CPU: la variante `q4enc-fp32dec/` (602 MB) es la más rápida en WebAssembly según las pruebas de Kaption, adecuada para transcripción de archivos en servidores sin GPU.
- Filtrado de contenido en plataformas de audio: la capacidad de devolver texto vacío en clips sin voz (0 clips con texto en 36 clips de no-voz según Kaption) sirve para detectar segmentos silenciosos o sin habla.

## Benchmarks y rendimiento

Mediciones de Kaption con ONNX Runtime 1.32 en CPU (4 hilos), decodificación greedy, modo verbatim, idioma automático, sobre 61 clips (36 FLEURS + 24 en inglés, español y portugués; WER number-fair) y 36 clips sin voz:

| Variante | Tamano | WER | Mismo texto que el modelo transformers fp32 | Clips sin voz con texto |
|---|---:|---:|---:|---:|
| Export fp32 (no alojado) | 1.838 MB | 5,36 | 100 % | 0 |
| `q8/` | 568 MB | 5,36 | 100 % (tras normalizar mayúsculas/puntuación) | 0 |
| `q4/` | 347 MB | 4,98 | 90 % (normalizado) | 0 |
| `q4enc-fp32dec/` | 602 MB | 5,06 | No disponible | No disponible |
| `q4g/` | 291 MB | No medido aún; carga y ejecuta en onnxruntime-web 1.31.1 sobre WebAssembly (portátil Windows) | No disponible | No disponible |

El ruido de medición es de aproximadamente ±0,4 puntos. Un clip limpio de portugués brasileño de 13 s devuelve texto vacío en todas las precisiones, incluido el modelo original. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 291 MB (`q4g/`) y 602 MB (`q4enc-fp32dec/`) de pesos; el export fp32 completo ocupa 1.838 MB. El consumo real de memoria depende del runtime y del tamaño del audio de entrada.
- GPU recomendadas: no se especifican; el modelo está diseñado para WebGPU en el navegador o CPU con ONNX Runtime. No hay datos de rendimiento en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, por tamaño de pesos; la variante `q4g/` (291 MB) es la más ligera y está pensada para portátiles.
- Opciones de despliegue: onnxruntime-web 1.31 (WebAssembly y WebGPU) en navegador, y ONNX Runtime en CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ASR ONNX).
- Latencia y throughput: no disponibles; Kaption solo indica que `q4enc-fp32dec/` es la más rápida en WebAssembly en sus pruebas y que `q4g/` carga y ejecuta en onnxruntime-web 1.31.1 sobre WebAssembly en un portátil Windows.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (base, PyTorch) | No disponible | Hasta 35 s por pasada | 14 | Apache 2.0 | Hugging Face (CohereLabs) |
| Esta exportación ONNX (Kaption) | No disponible (291–602 MB en pesos cuantizados) | Hasta 35 s por pasada | 14 | Apache 2.0 | Hugging Face (kaptionai) |
| Whisper (variantes pequeñas) | 39M–244M | 30 s | ~99 | MIT | Hugging Face / OpenAI |
| Otros modelos ASR ONNX para navegador | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de comparativas de rendimiento con Whisper u otros modelos ASR en la información proporcionada; la única referencia de calidad es el WER de 5,36 medido por Kaption sobre 61 clips.

## Limitaciones y advertencias

- Es un modelo de investigación: ninguna versión pública de Kaption lo descarga todavía, por lo que no hay garantía de soporte ni de estabilidad de la API de grafos.
- No está respaldado por Cohere ni Cohere Labs; todo el crédito del modelo base pertenece a sus autores.
- El audio se procesa en pasadas de hasta 35 s; audios más largos requieren segmentación externa.
- Un clip limpio de portugués brasileño de 13 s devuelve texto vacío en todas las precisiones, incluido el modelo original: hay casos de fallo silencioso.
- El WER medido tiene un ruido de ±0,4 puntos y se calculó sobre solo 61 clips, por lo que la generalización a otros dominios e idiomas no está validada.
- La variante `q4g/` no tiene WER medido; solo se verificó que carga y ejecuta.
- La variante `q4/` produce el mismo texto que el fp32 en solo el 90 % de los clips (tras normalización), frente al 100 % de `q8/`.
- Riesgo de alucinación en segmentos sin voz: aunque Kaption midió 0 clips sin voz con texto en 36 pruebas, no hay garantía en otros dominios.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el archivo `NOTICE` debe conservarse y refleja las modificaciones de Kaption.
- No soporta otras tareas (traducción, resumen, generación de texto); es exclusivamente ASR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaptionai/cohere-transcribe-2-nano-web
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Revisión del modelo base usada: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano/tree/5c711e69110b7a9759876fe2e1ad4d831ab7bdc8
