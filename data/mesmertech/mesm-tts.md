# mesmertech/mesm-tts

## Resumen

mesm-tts es un paquete de síntesis de voz (text-to-speech) en inglés desarrollado por mesmertech, formado por diez voces destiladas y empaquetadas en ONNX y WebAssembly para ejecutarse íntegramente en el navegador o en CPU, sin GPU ni servidor. Parte de modelos base destilados (Kokoro-82M, Phonon-31m-en y Paradee-8M-v1.1) y los reduce a artefactos de entre 0,61 MB y 6,9 MB, con un motor WebAssembly propio (`pdn`) que sustituye a onnxruntime en el navegador.

La propuesta técnica es la velocidad y el tamaño: la voz Heart v5.9 turbo ocupa 0,61 MB de aplicación fría (incluyendo motor WASM de 37 kB y fonemizador estadounidense sin eSpeak NG) y alcanza hasta 1.641× tiempo real en relaxed SIMD (1.199× en la variante HQ, 716×–1.050× en SIMD128), con primer audio en 1,3 ms. Las nueve voces Phonon, más pesadas (5,3–6,5 MB ONNX), mantienen calidad estadísticamente equivalente a su profesor en WER con 82×–106× tiempo real nativo.

Es relevante ahora porque demuestra que TTS de calidad razonable cabe en una pestaña del navegador con privacidad total (el texto no sale del dispositivo), lo que abre casos de accesibilidad, lectura en cliente y asistentes sin backend. El repo tiene 716 descargas, 74 likes y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelos neuronales destilados para TTS; inferencia via ONNX y motor WASM propio `pdn`) |
| Parametros totales | no disponible (el modelo base declarado es Phonon-31m-en, 31 M; Paradee-8M-v1.1, 8 M; Kokoro-82M, 82 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (TTS; frases de longitud arbitraria en una pasada en Heart v5.9) |
| Tipos de cuantizacion | no disponible (artefactos ONNX y pdn ya reducidos; tamaño de 0,61 a 6,9 MB) |
| Idiomas soportados | en (ingles; voces US y UK) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX, pdn (WebAssembly), apps web con brotli-11 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de las redes de síntesis. Lo que sí documenta es la cadena de destilación: los modelos derivan de Kokoro-82M, gradium/phonon-31m-en y sahilmahendrakar/Paradee-8M-v1.1, y se empaquetan en dos familias. Por un lado, las voces Heart (v2, v3, v4, v5.9 y v5.9 turbo), con apps frías de 0,61 a 1,62 MB que incluyen un fonemizador estadounidense sin pérdidas de 237–250 kB con manejo de OOV integrado, sin necesidad de eSpeak NG. Por otro, las nueve voces Phonon (Wren, Everly, Hadley, Bryony, Maeve, Miles, Trevor, Edwin, Hugh), en ONNX de 5,3–6,5 MB (pdn de 5,8–6,9 MB) y con un motor de 56,5 kB.

La innovación principal es el motor `pdn` en WebAssembly, con rutas SIMD128 y relaxed SIMD, y el uso de voces destiladas que en las nueve Phonon igualan estadísticamente a su modelo profesor en WER acotado. La generación v5.9 soporta frases de cualquier longitud en una sola pasada. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Síntesis de voz en inglés con diez voces: Heart (femenina US, en versiones v2, v3, v4, v5.9 y v5.9 turbo), Wren, Everly y Hadley (femeninas US), Bryony y Maeve (femeninas UK), Miles y Trevor (masculinas US), Edwin y Hugh (masculinas UK).
- Ejecución 100 % en dispositivo: navegador (WebAssembly), CPU nativa o móvil, sin GPU ni servidor.
- Privacidad por diseño: el texto no abandona la pestaña del navegador.
- Streaming de audio con latencia de primer sonido de 1,3 a 3,0 ms en navegador con un hilo de CPU.
- Fonemización estadounidense sin pérdidas con tratamiento de palabras fuera de vocabulario (OOV) integrado, sin eSpeak NG.
- Frases de longitud arbitraria en una pasada (Heart v5.9).
- Aceleración SIMD: rutas SIMD128 y relaxed SIMD.
- No dispone de tool calling, agentes, visión, audio de entrada ni capacidades multimodales más allá de TTS.

## Casos de uso

- Lectura de artículos y documentos en el navegador: la app fría de Heart v5.9 (0,61–0,78 MB) se carga en una pestaña y convierte frases largas en audio en una pasada, sin enviar el texto a ningún servidor.
- Accesibilidad web: integrar el motor `pdn` para leer en voz alta contenido dinámico (formularios, avisos, mensajes) con voces US y UK, en dispositivos de gama baja y sin conexión.
- Asistentes y tutoriales offline en aplicaciones web progresivas: las nueve voces Phonon (5,3–6,5 MB ONNX) caben en la caché del navegador y se ejecutan en CPU; útil en entornos sin red.
- Narración de contenidos generados en cliente: lectura de resúmenes o respuestas producidas por modelos que corren en el navegador, manteniendo todo el flujo en el dispositivo.
- Prototipado y demos en CI: el tamaño mínimo (0,61 MB) permite tests automatizados de audio sintetizado en runners sin GPU; con 716 descargas y ejemplos publicados, sirve para evaluar voces antes de decidir un TTS de servidor.
- Sistemas embebidos y móviles: en iPhone 13 Pro rinde unos 50× tiempo real (Heart v2) y unos 33× (Phonon), adecuado para apps de lectura o notificaciones habladas en dispositivo.
- Educación y e-learning: diez timbres distintos para alternar narradores en lecciones sin coste de cómputo en backend, con primer audio inferior a 3 ms.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Heart v5.9 velocidad | 1.199×–1.641× tiempo real | relaxed SIMD, navegador, 1 hilo de CPU |
| Heart v5.9 velocidad | 716×–1.050× tiempo real | SIMD128, navegador |
| Heart v3 velocidad | 547×–1.326× (relaxed SIMD) / 326×–865× (SIMD128) | navegador, 1 hilo de CPU |
| Primer audio | 1,3–3,0 ms | Heart v3 en navegador |
| Heap WASM | 4,7–10,7 MB | Heart v3 |
| Heart v2 nativo | 234×–292× tiempo real | ONNX/pdn |
| Heart v2 navegador | 149×–201× tiempo real | ONNX/pdn |
| Heart v2 calidad | UTMOS 4,45–4,46; WER 5,5–5,6 % | TEST-200 |
| Phonon nativo | 82×–106× tiempo real | ONNX/pdn |
| Phonon navegador | 55×–80× tiempo real | ONNX/pdn |
| Phonon calidad | empate estadístico con su profesor en WER acotado | nueve voces |
| iPhone 13 Pro | ~50× (Heart v2); ~33× (Phonon) | tiempo real |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; los datos anteriores corresponden a rendimiento y calidad de TTS.

## Requisitos de hardware

- Inferencia en CPU: no requiere GPU ni VRAM dedicada; el tamaño de artefacto va de 0,61 MB (Heart v5.9 turbo) a 6,9 MB (Phonon pdn) y el heap WASM de Heart v3 es de 4,7–10,7 MB.
- Navegador de escritorio moderno con WebAssembly SIMD: vía principal de despliegue (motor `pdn`).
- Móvil: iPhone 13 Pro con ~50× tiempo real (Heart v2) y ~33× (Phonon).
- GPU: no aplica; no se documenta uso de GPU en los benchmarks.
- Opciones de despliegue: aplicación web con WebAssembly y brotli-11, ONNX Runtime en nativo (archivos en `onnx/heart/` y `onnx/voices/`) y motor `pdn` nativo.
- Latencia y throughput: primer audio de 1,3–3,0 ms; entre 82× y 1.641× tiempo real según voz y ruta SIMD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento TTS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mesm-tts (Heart v5.9 turbo) | no disponible (base 31M/8M/82M) | no aplica | 1.641× tiempo real; 0,61 MB | Apache 2.0 | ONNX/WASM, HF |
| gradium/phonon-31m-en (base) | 31 M | no aplica | 82×–106× nativo (mesm-tts) | no disponible | HF |
| hexgrad/Kokoro-82M (base) | 82 M | no aplica | no disponible | no disponible | HF |
| sahilmahendrakar/Paradee-8M-v1.1 (base) | 8 M | no aplica | no disponible | no disponible | HF |

Los tres modelos base son profesores de mesm-tts; no se dispone en la información proporcionada de comparativas con otros TTS de navegador (por ejemplo, modelos Piper o VITS cuantizados), por lo que esa comparación es no disponible.

## Limitaciones y advertencias

- Solo inglés: no hay voces en castellano ni otros idiomas, y la fonemización documentada es estadounidense (las voces UK existen, pero el fonemizador citado es US).
- Alucinación en TTS: no se reportan métricas de naturalidad subjetiva (tipo MOS) ni pruebas de pronunciación de nombres propios o texto fuera de dominio; el WER de 5,5–5,6 % en TEST-200 (Heart v2) indica que existe margen de error en la inteligibilidad.
- Voces Phonon: su empate con el profesor se limita a WER acotado; no se detallan otras métricas de calidad.
- Tamaños de modelo exactos por voz: no se publican parámetros por artefacto; los rangos de parámetros citados corresponden a los modelos base.
- Licencia Apache 2.0 para el paquete, pero las licencias de los tres modelos base no se detallan en la información disponible; conviene verificar antes de uso comercial en productos derivados.
- Dependencia de SIMD: las cifras máximas (1.199×–1.641×) requieren relaxed SIMD; en SIMD128 bajan a 716×–1.050×, y en hardware sin SIMD no se documenta rendimiento.
- Motor propio `pdn`: no se documenta en la información disponible su compatibilidad con bibliotecas estándar como vLLM, llama.cpp o TGI (no aplicables a TTS) ni su hoja de ruta.

## Enlaces

- Hugging Face: https://huggingface.co/mesmertech/mesm-tts
- Demo online (TTS Generator): https://mesmer.tools/free-tools/tts-generator
- Modelo base: https://huggingface.co/gradium/phonon-31m-en
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Modelo base: https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.1
- Muestras de audio: https://huggingface.co/mesmertech/mesm-tts/tree/main/samples
