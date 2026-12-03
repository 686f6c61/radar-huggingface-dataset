# kaack/slaprf-voices

## Resumen

SlapRF Voices es una colección de dos modelos de síntesis de voz (text-to-speech) en formato ONNX, publicada por el usuario kaack bajo licencia Apache-2.0. Está construida sobre la arquitectura Piper VITS en variante `medium`, con una frecuencia de muestreo de 22.050 Hz, y está pensada específicamente para el sistema de cronometraje de carreras de drones FPV SlapRF. El paquete incluye dos voces en inglés estadounidense: `en_US-slaprf_fola-medium` y `en_US-slaprf_orus-medium`, cada una de unos 60,6 MB.

El modelo resuelve un problema muy concreto: anunciar tiempos y eventos de carrera en tiempo real sin depender de servicios en la nube. Toda la síntesis se ejecuta localmente en el dispositivo mediante WebAssembly y una caché en el sistema de archivos privado del origen (OPFS), de modo que durante una carrera en vivo no se realiza ninguna llamada a API externa. El autor declara una latencia inferior a 85 ms en inferencia sobre CPU.

Por su naturaleza, no es un modelo de propósito general ni compite con los grandes sistemas TTS neuronales: es un componente de un producto vertical (cronometraje de drones) empaquetado como artefacto reutilizable. Su relevancia radica en el despliegue en el navegador con latencia muy baja y sin red, un patrón cada vez más habitual en aplicaciones de tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper VITS (variante `medium`), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`, voces `en_US`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |
| Frecuencia de muestreo | 22.050 Hz |
| Tamano por voz | 60,6 MB |
| Tamano del repositorio | 0,8 GB |
| Latencia declarada | < 85 ms en inferencia sobre CPU |
| Runtime | WebAssembly (`@diffusionstudio/piper-wasm`) con caché OPFS |

## Arquitectura y entrenamiento

Los modelos siguen la arquitectura VITS tal como la implementa el proyecto Piper: un sistema TTS neuronal de extremo a extremo que combina un codificador de texto, un predictor de duración y un decodificador generativo basado en flujo, entrenado de forma adversarial con un discriminador. La variante `medium` de Piper es un compromiso entre calidad y coste computacional, adecuado para ejecución en CPU y en entornos WASM. Los pesos se distribuyen en formato ONNX, lo que permite su carga en runtimes portables.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens o muestras utilizadas, la composición del corpus, ni sobre si se aplicaron técnicas de ajuste fino, destilación o alineación. La model card tampoco detalla innovaciones técnicas más allá del propio diseño de Piper y del empaquetado para WebAssembly con caché en OPFS.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés estadounidense a 22.050 Hz.
- Dos voces diferenciadas: `fola` y `orus`.
- Inferencia 100 % local en el navegador mediante WebAssembly, sin llamadas a API en la nube.
- Latencia declarada inferior a 85 ms por inferencia en CPU.
- Caché de recursos en OPFS para evitar descargas repetidas.
- Integración con el sistema de cronometraje de carreras de drones FPV SlapRF.
- No dispone de tool calling, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Anuncios de tiempos en carreras de drones FPV: el modelo lee en voz alta vueltas, tiempos parciales y resultados durante la competición, con latencia inferior a 85 ms y sin depender de conectividad en el circuito.
- Paneles de cronometraje en navegador: cualquier aplicación web que necesite locución en tiempo real puede cargar el ONNX vía `piper-wasm` y mantener la voz en caché OPFS entre sesiones.
- Aplicaciones de campo sin red: entornos con conectividad intermitente o inexistente (pistas rurales, eventos al aire libre) donde un TTS en la nube sería inviable.
- Prototipado de interfaces de voz en web: sirve como componente de bajo coste para validar flujos de anuncios hablados antes de invertir en un TTS de mayor calidad.
- Sistemas de megafonía local para eventos deportivos pequeños: sustituye a un operador humano para mensajes repetitivos y estructurados.
- Demos y pruebas de integración de Piper en WASM: permite verificar el pipeline completo (carga ONNX, síntesis, caché OPFS) con dos voces de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento declarado por el autor es una latencia de inferencia inferior a 85 ms sobre CPU y una frecuencia de muestreo de 22.050 Hz.

## Requisitos de hardware

- Inferencia sobre CPU: el autor declara < 85 ms por síntesis, sin especificar el hardware de referencia.
- VRAM: no aplica de forma directa; la ejecución es en CPU vía WebAssembly en el navegador.
- GPU recomendadas: no disponibles; el diseño está orientado a CPU.
- Compatibilidad con GPU de consumo: no relevante para el caso de uso previsto.
- Despliegue: `@diffusionstudio/piper-wasm` en navegador; al ser ONNX, también podría ejecutarse con runtimes ONNX nativos (onnxruntime) o con el ecosistema Piper, aunque no se documenta en la model card.
- Almacenamiento: 60,6 MB por voz, con caché en OPFS.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| SlapRF Voices (este) | Piper VITS medium | en | ONNX | Apache-2.0 | TTS en navegador, baja latencia, vertical FPV |
| Piper (voces oficiales) | VITS | múltiples | ONNX | MIT / varias | TTS ligero para CPU y dispositivos embebidos |
| Coqui TTS | VITS y otras | múltiples | PyTorch | MPL-2.0 | TTS de propósito general con entrenamiento |
| Kokoro | StyleTTS2 | en y otros | ONNX / PyTorch | Apache-2.0 | TTS neuronal ligero de alta calidad |

La comparación con Piper oficial es la más directa: SlapRF Voices es esencialmente un empaquetado de voces Piper adaptadas a un producto concreto. Frente a Coqui TTS o Kokoro, el alcance es mucho más estrecho (dos voces, solo inglés) pero el objetivo es distinto: latencia mínima y ejecución en WASM.

## Limitaciones y advertencias

- Solo soporta inglés estadounidense; no hay voces en castellano ni otros idiomas.
- Únicamente dos voces disponibles, ambas orientadas a anuncios cortos y estructurados.
- No hay información sobre sesgos, calidad prosódica ni comportamiento en textos largos o complejos.
- Riesgo de pronunciación incorrecta en nombres propios, siglas o terminología técnica no contemplada en el entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento de las voces originales de Piper, no documentada en esta model card.
- El modelo está diseñado para un producto concreto (SlapRF); su reutilización fuera de ese contexto no está validada por el autor.
- Sin datos publicados de benchmarks, no es posible comparar su calidad subjetiva (MOS) con alternativas.
- El repositorio tiene 0 descargas en el momento de la consulta, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaack/slaprf-voices
- Sistema SlapRF: https://slaprf.app
- Paquete de ejecución `@diffusionstudio/piper-wasm`: no disponible como enlace directo en la información proporcionada
- Proyecto Piper (referencia de la arquitectura): no disponible en la información proporcionada
