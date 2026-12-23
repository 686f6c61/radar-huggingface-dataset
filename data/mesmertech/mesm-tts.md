# mesmertech/mesm-tts

## Resumen

mesm-tts es una coleccion de diez voces de sintesis de voz (text-to-speech) en ingles desarrollada por mesmertech, disenada para ejecutarse integramente en el navegador mediante WebAssembly y CPU, sin GPU ni servidor. El paquete deriva de destilaciones y cuantizaciones de modelos base como Kokoro-82M, Phonon-31M-en y Paradee-8M-v1.1, y se distribuye en formato ONNX y en un motor WASM propio denominado `pdn`.

Su relevancia radica en el compromiso entre tamano, velocidad y calidad: las variantes Heart v3 ocupan entre 0,74 y 1,62 MB de aplicacion web en frio (incluyendo motor WASM y fonemizador), alcanzan entre 547x y 1.326x tiempo real en un solo hilo de CPU con SIMD relajado, y producen el primer audio en 1,3 a 3,0 ms. Las voces Phonon, de mayor tamano (5,3 a 6,5 MB), ofrecen calidad estadisticamente equivalente a su modelo profesor con UTMOS de 4,45-4,46 y WER de 5,5-5,6% en TEST-200.

El modelo esta orientado a despliegues on-device y en navegador, con licencia Apache 2.0 y soporte exclusivo de ingles. No es un modelo de lenguaje generativo, sino un sistema TTS especializado en convertir texto en audio con baja latencia y huella minima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal destilado (base: Kokoro-82M, Phonon-31M-en, Paradee-8M-v1.1); motor de inferencia WebAssembly `pdn` |
| Parametros totales | No disponible (el repo ocupa 0,1 GB; variantes desde 0,74 MB hasta 6,5 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | ONNX cuantizado; pesos empaquetados en WASM con brotli-11; variantes v2, v3, v4 y pdn |
| Idiomas soportados | Ingles (en); voces US y UK |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, pdn (WebAssembly), MP3 de muestras |

## Arquitectura y entrenamiento

mesm-tts agrupa varias generaciones de voces destiladas a partir de modelos TTS preentrenados: Kokoro-82M (hexgrad), Phonon-31M-en (gradium) y Paradee-8M-v1.1 (sahilmahendrakar). Las voces Heart (v2, v3, v4 y v2g+) son destilaciones propias de mesmertech con reduccion progresiva de tamano: v2 ocupa 2,3-3,4 MB en ONNX/pdn, v3 baja a menos de 1 MB y v4 alcanza 0,74 MB. Las nueve voces Phonon conservan el modelo base de 31M con cuantizacion ONNX de 5,3-6,5 MB.

La innovacion tecnica principal es el motor `pdn`, un runtime WebAssembly minimo (56,5 kB) que sustituye a onnxruntime en el navegador y ejecuta inferencia sobre un solo hilo de CPU con SIMD128 o SIMD relajado. Incluye un fonemizador estadounidense sin perdidas de 250 kB con manejo integrado de OOV (palabras fuera de vocabulario), eliminando la dependencia de eSpeak NG. El entrenamiento incluye destilacion desde los modelos profesores y cuantizacion agresiva; no se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Sintesis de voz en ingles con diez voces diferenciadas: Heart (US femenina, cuatro generaciones), Wren (US femenina), Everly (US femenina, suave), Hadley (US femenina, calmada), Bryony (UK femenina, calida), Maeve (UK femenina, brillante), Miles (US masculina, resonante), Trevor (US masculina), Edwin (UK masculina) y Hugh (UK masculina).
- Ejecucion on-device en navegador via WebAssembly, sin GPU ni servidor.
- Inferencia en CPU con SIMD128 y SIMD relajado; streaming de primer audio en 1,3-3,0 ms.
- Fonemizacion integrada con manejo de OOV sin eSpeak NG.
- Ejecucion nativa mediante ONNX o el motor `pdn`.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso (es un modelo TTS puro).
- Capacidad multilingue limitada a ingles (variantes US y UK).

## Casos de uso

- Lectura por voz en navegador: integrar el motor WASM en una pagina web para leer articulos, correos o documentos sin enviar texto a un servidor, aprovechando que el texto nunca sale del dispositivo y que el primer audio llega en milisegundos.
- Asistentes de accesibilidad: convertir contenido dinamico en audio para usuarios con discapacidad visual en aplicaciones web, con huella de 0,74-1,62 MB que no penaliza el tiempo de carga.
- Aplicaciones educativas offline: narracion de lecciones o capitulos en PWA instalables, donde las voces Phonon (5,3-6,5 MB) ofrecen calidad cercana al profesor con UTMOS 4,45-4,46.
- Kioscos y terminales sin GPU: despliegue nativo con ONNX o `pdn` en dispositivos de bajo consumo (incluido iPhone 13 Pro a ~50x tiempo real con Heart v2) para avisos y menus hablados.
- Prototipado rapido de interfaces de voz: generar muestras con las diez voces desde la herramienta web mesmer.tools para evaluar timbre y naturalidad antes de integrar.
- Sistemas de lectura de notificaciones en tiempo real: la latencia de 1,3-3,0 ms al primer audio permite anunciar eventos o alertas sin percepcion de retardo.
- Demos y pruebas en CI: paquetes de menos de 2 MB que caben en artefactos de build y permiten tests de audio automatizados en entornos sin GPU.

## Benchmarks y rendimiento

| Metrica | Heart v2 | Heart v3 / v4 | Voces Phonon |
|---|---|---|---|
| Tamano ONNX/pdn | 2,3-3,4 MB | 0,74-1,62 MB (app web en frio) | 5,3-6,5 MB ONNX (5,8-6,9 MB pdn) |
| Velocidad nativa | 234x-292x tiempo real | No disponible | 82x-106x tiempo real |
| Velocidad en navegador | 149x-201x tiempo real | 547x-1.326x (SIMD relajado); 326x-865x (SIMD128) | 55x-80x tiempo real |
| Primer audio (streaming) | No disponible | 1,3-3,0 ms | No disponible |
| Heap WASM | No disponible | 4,7-10,7 MB | No disponible |
| UTMOS | 4,45-4,46 | No disponible | No disponible |
| WER (TEST-200) | 5,5-5,6% | No disponible | Estadisticamente empatado con el profesor en WER con tope |
| iPhone 13 Pro | ~50x tiempo real | No disponible | ~33x tiempo real |

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia es exclusivamente en CPU.
- GPU recomendadas: ninguna; el diseno es CPU-first (navegador o nativo).
- Cabe en cualquier CPU moderna de consumo; en iPhone 13 Pro rinde ~50x tiempo real (Heart v2) y ~33x (Phonon).
- Memoria: heap WASM de 4,7 a 10,7 MB en Heart v3; el resto de variantes no especifica heap.
- Opciones de despliegue: navegador via WebAssembly (`pdn`), ONNX Runtime en nativo, y la herramienta web mesmer.tools.
- Latencia y throughput: primer audio en 1,3-3,0 ms; 547x-1.326x tiempo real en un hilo de CPU con SIMD relajado (Heart v3); 82x-106x nativo y 55x-80x en navegador para Phonon.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto / idioma | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mesm-tts | 0,74-6,5 MB segun variante | Ingles (US/UK) | Hasta 1.326x tiempo real en navegador; UTMOS 4,45-4,46 (Heart v2) | Apache 2.0 | Hugging Face, WASM, ONNX |
| Kokoro-82M | 82M | Ingles y otros | Modelo base de referencia; no ejecuta en WASM puro | Apache 2.0 | Hugging Face |
| Phonon-31M-en | 31M | Ingles | Profesor de las voces Phonon; calidad equivalente segun WER | No disponible | Hugging Face (gradium) |
| Paradee-8M-v1.1 | 8M | Ingles | Modelo base pequeno; sin datos de velocidad en navegador | No disponible | Hugging Face |

## Limitaciones y advertencias

- Solo soporta ingles; no hay voces en castellano ni otros idiomas.
- Al ser un modelo TTS destilado y cuantizado, la naturalidad y prosodia pueden degradarse frente a modelos de mayor tamano en textos complejos o con puntuacion atipica.
- Las voces Heart v3/v4 priorizan tamano y velocidad sobre calidad; los datos de UTMOS y WER solo estan publicados para Heart v2.
- El fonemizador integrado es estadounidense; las voces UK pueden presentar discrepancias de pronunciacion en palabras poco frecuentes.
- Riesgo de errores de pronunciacion en OOV, siglas, nombres propios y numeros; el manejo de OOV esta integrado pero no garantiza correccion.
- No se han publicado datos de sesgos, robustez frente a texto adversarial ni evaluaciones subjetivas (MOS) por voz.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones de los modelos base (Kokoro, Phonon, Paradee) deben verificarse por separado si se redistribuyen derivados.
- El motor `pdn` es propio de mesmertech; la portabilidad fuera de navegadores y ONNX Runtime depende de su soporte.

## Enlaces

- Hugging Face: https://huggingface.co/mesmertech/mesm-tts
- Generador TTS en navegador: https://mesmer.tools/free-tools/tts-generator
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Modelo base Phonon-31M-en: https://huggingface.co/gradium/phonon-31m-en
- Modelo base Paradee-8M-v1.1: https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.1
- Muestras de audio: https://huggingface.co/mesmertech/mesm-tts/resolve/main/samples/heart.mp3 (y resto de voces en la misma carpeta `samples/`)
