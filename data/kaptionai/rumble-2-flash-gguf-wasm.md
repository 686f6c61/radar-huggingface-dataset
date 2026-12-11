# kaptionai/Rumble-2-Flash-GGUF-wasm

## Resumen

Rumble-2-Flash-GGUF-wasm es una distribución en formato GGUF del modelo de reconocimiento automático del habla (ASR) Reson8/Rumble-2-Flash, empaquetada por Kaption AI para su ejecución en CPU dentro de un navegador mediante una compilación WebAssembly de llama.cpp con libmtmd. El modelo base es un ajuste fino de Qwen/Qwen3-ASR-0.6B en el que se ha recortado el decodificador a 14 capas y el vocabulario a 99.630 tokens, lo que deja un total de 322.255.360 parámetros. La licencia es Apache 2.0 tanto en el modelo base como en esta conversión.

El repositorio no aporta un modelo nuevo, sino una conversión y cuantización optimizada para WebAssembly: los pesos int8 (Q8_0) ofrecen los kernels SIMD más rápidos en wasm, y el proyector multimodal (mmproj) se ha reconvertido para que las convoluciones 2D se ejecuten como im2col más una multiplicación de matrices int8. Además se ofrecen variantes de menor precisión (Q5_K_S, Q4_0) para un runtime wasm con SIMD relajado. El paquete completo Q8_0 ocupa unos 550 MB y el repo total 1,2 GB.

Su relevancia actual radica en que permite transcripción multilingüe (45 idiomas) directamente en el navegador sin servidor ni GPU, con latencias y tasas de error medidas sobre FLEURS. Es una opción práctica para aplicaciones web de dictado, subtitulado o asistentes de voz que necesitan privacidad y despliegue sin infraestructura.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder ASR (fine-tune de Qwen3-ASR-0.6B; decodificador recortado a 14 capas) |
| Parámetros totales | 322.255.360 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (decoder y proyector), Q5_K_S + proyector Q5_0, Q4_0 + proyector Q4_0 |
| Idiomas soportados | 45: af, ar, bn, bs, ca, ceb, cs, da, de, el, en, es, eu, fa, fi, fil, fr, hi, hr, hu, id, is, it, ja, ko, lt, lv, mk, ms, mt, nb, nl, pl, pt, ro, ru, sq, sr, sv, th, tr, uk, vi, yue, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector mmproj GGUF |

## Arquitectura y entrenamiento

El modelo base Reson8/Rumble-2-Flash es un fine-tune de Qwen/Qwen3-ASR-0.6B, un sistema ASR con encoder de audio y decodificador transformer. En este fine-tune el decodificador se ha reducido a 14 capas y el vocabulario a 99.630 tokens, lo que explica el tamaño final de 322 millones de parámetros. La conversión a GGUF y la cuantización original corresponden a AtomicChat/Rumble-2-Flash-GGUF; Kaption AI ha añadido una reconversión del proyector multimodal para WebAssembly.

La innovación técnica de esta distribución está en el proyector: se han modificado únicamente tres tensores (`a.conv2d.2.weight`, `a.conv2d.3.weight` y `a.conv_out.weight`), reordenando las convoluciones 3x3 de 480 canales de 4-D a 2-D y cuantizándolas a Q8_0, de modo que el runtime wasm las ejecuta como im2col más multiplicación int8. El script `retype-mmproj.py` reproduce el fichero de forma exacta (mismo SHA-256). El prompt requiere los tokens de control de Reson8 (`<digits><nofiller><verbatim>`) en el turno de sistema, un turno de audio y el turno del asistente; la decodificación es greedy. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en 45 idiomas.
- Salida de texto plano, sin marcas de tiempo por palabra.
- Control de formato mediante tokens especiales de sistema: dígitos, supresión de muletillas y transcripción verbatim.
- Ejecución en CPU dentro del navegador mediante WebAssembly (llama.cpp + libmtmd), sin GPU ni servidor.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso conversacional según metadatos.
- No soporta hebreo pese a que el modelo base Qwen3-ASR-0.6B tenga 45 idiomas listados; los idiomas válidos son los del metadato.
- No se documentan tool calling, function calling, agentes ni modo thinking en la información disponible.

## Casos de uso

- Dictado por voz en aplicaciones web: el modelo corre en el navegador vía wasm, de modo que el audio no sale del dispositivo; adecuado para editores de texto o formularios con privacidad estricta.
- Subtitulado de vídeo en tiempo casi real en el cliente: con cuantización Q5_K_S o Q4_0 y un gate de actividad de voz, se puede transcribir audio de forma local en Chrome o Edge.
- Asistentes de voz embebidos en páginas estáticas: al no requerir backend, se integra en aplicaciones Jamstack o PWA con el paquete Q8_0 de 550 MB.
- Transcripción multilingüe de reuniones: los 45 idiomas y las tasas de error medidas en FLEURS (WER 4,30 en en/es/pt con Q8_0) lo hacen viable para actas en varios idiomas.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva directamente en el navegador, sin coste de servidor.
- Procesamiento por lotes en entornos sin GPU: despliegue con llama.cpp en CPU para pipelines de transcripción de bajo volumen donde no hay acelerador disponible.

## Benchmarks y rendimiento

Datos medidos por Kaption sobre clips públicos de FLEURS (WER, salvo indicación):

| Configuración | en/es/pt (48 clips) | Otros 9 idiomas (135 clips) |
|---|---|---|
| Q8_0 + proyector Q8_0 | 4,51 | 10,7 |
| Q5_K_S + proyector Q5_0 | 5,00 | 11,3 |
| Q4_0 + proyector Q4_0 | 5,21 | 13,9 |

Comparación con Qwen3-ASR-0.6B en el runtime de Kaption: en chino, CER de 7,4 frente a 6,6 en 15 clips FLEURS (dentro del ruido), y 7,4 frente a 5,4 en la prueba nativa de 40 clips. En inglés, español y portugués el modelo es mejor: WER de 4,30 frente a 6,35 en 48 clips FLEURS. Sin corrección del padding, clips de 1 a 3 s alcanzan un WER de 56,8; con la corrección baja a 25,1 (106 clips).

## Requisitos de hardware

- VRAM: no aplica; la inferencia es en CPU (WebAssembly). El paquete Q8_0 ocupa unos 550 MB en memoria; Q5_K_S ronda 360 MB y Q4_0 unos 296 MB.
- GPU recomendadas: no aplica para el runtime wasm; para el decoder con llama.cpp nativo puede ejecutarse en CPU o en GPU compatible con llama.cpp.
- GPU de consumo: no requiere GPU; funciona en cualquier CPU moderna con soporte SIMD (wasm SIMD; SIMD relajado para Q4_0/Q5_0/Q4_K/Q5_K).
- Despliegue: build WebAssembly de llama.cpp + libmtmd con el parche de Kaption para convoluciones 2D; llama.cpp estándar no ejecuta este proyector (usar los ficheros de AtomicChat con llama.cpp estándar). Navegadores probados: Chrome y Edge.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Rumble-2-Flash-GGUF-wasm (este) | 322 M | no disponible | 45 | Apache 2.0 | GGUF wasm |
| Qwen3-ASR-0.6B | 0,6 B (aprox.) | no disponible | 45 (incluye hebreo según card) | Apache 2.0 | safetensors/GGUF |
| AtomicChat/Rumble-2-Flash-GGUF | 322 M | no disponible | 45 | Apache 2.0 | GGUF (llama.cpp estándar) |

El modelo base Qwen3-ASR-0.6B es la referencia directa: Rumble-2-Flash mejora en en/es/pt (WER 4,30 frente a 6,35) pero empeora en chino (CER 7,4 frente a 5,4 en la prueba de 40 clips). La variante de AtomicChat es funcionalmente equivalente en pesos, pero requiere llama.cpp estándar en lugar del runtime wasm de Kaption.

## Limitaciones y advertencias

- El chino es más débil que en Qwen3-ASR-0.6B (CER 7,4 frente a 5,4 en la prueba nativa de Kaption).
- Inventa texto ante silencio digital: en 36 clips sintéticos sin habla generó frases en bucle en 10 de ellos (hasta 28 repeticiones). Es obligatorio anteponer un detector de actividad de voz.
- Los clips cortos (1 a 3 s) requieren la corrección de padding de llama.cpp; sin ella el WER sube al 56,8.
- No soporta hebreo, pese a figurar en la lista de idiomas del modelo base.
- No genera marcas de tiempo por palabra; la salida es solo texto.
- Solo probado en Chrome y Edge; otros navegadores no verificados.
- El proyector no funciona con llama.cpp estándar: requiere el parche de Kaption o los ficheros de AtomicChat.
- Riesgo de alucinación en audio ruidoso o sin habla; validar en producción con gates de VAD.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está avalado por Reson8, AtomicChat ni Alibaba Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/kaptionai/Rumble-2-Flash-GGUF-wasm
- Modelo base: https://huggingface.co/Reson8/Rumble-2-Flash
- Modelo original Qwen3-ASR-0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Conversión GGUF de AtomicChat: https://huggingface.co/AtomicChat/Rumble-2-Flash-GGUF
- Distribución wasm de referencia: https://huggingface.co/kaptionai/Qwen3-ASR-0.6B-GGUF-wasm
