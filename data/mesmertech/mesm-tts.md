# mesmertech/mesm-tts

## Resumen
mesm-tts es un conjunto de diez voces de síntesis de voz (text-to-speech) en inglés, distribuidas como modelos ONNX ultraligeros pensados para ejecutarse en el navegador o en CPU sin GPU. Lo desarrolla mesmertech y se construye por destilación a partir de tres modelos base: Kokoro-82M (para la voz Heart), Phonon-31m-en (para las voces restantes tipo Phonon) y Paradee-8M-v1.1. El objetivo es llevar TTS de calidad aceptable a entornos con recursos mínimos: cada voz ocupa entre 2,3 y 6,9 MB, frente a los 325 MB de Kokoro-82M o los 55-103 MB de Phonon-31m-en.

La propuesta técnica clave es un motor WebAssembly de 40 kB que sustituye a onnxruntime-web en el navegador, reduciendo el pico de memoria de 770-849 MB a 100-117 MB y permitiendo síntesis a 149x-201x tiempo real en un solo núcleo de CPU en navegador. En nativo, la voz Heart alcanza 234x-292x tiempo real y las voces Phonon 82x-106x. En un iPhone 13 Pro se mantiene en torno a 50x (Heart) y 33x (Phonon).

La relevancia actual reside en la posibilidad de ofrecer lectura por voz totalmente en el dispositivo, sin servidor ni fuga de texto, con latencia de primera muestra de 10-55 ms y licencia Apache 2.0. La calidad se mantiene cerca del profesor: Heart logra UTMOS 4.46 y WER 5,6% frente a 4.52 y 5,7% de Kokoro-82M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelos destilados de Kokoro-82M, Phonon-31m-en y Paradee-8M-v1.1; empaquetados en ONNX) |
| Parametros totales | No disponible (tamaño por voz: 2,3 a 6,9 MB en disco) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS; no se especifica límite de texto de entrada) |
| Tipos de cuantizacion | No disponible (pesos ya compactados por destilación; el repo distribuye ONNX) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, con motor WebAssembly de 40 kB para navegador |

## Arquitectura y entrenamiento
No se detalla la arquitectura interna en la información disponible. El modelo se presenta como un conjunto de voces destiladas: Heart deriva de Kokoro-82M y las voces Phonon de gradium/phonon-31m-en, con Paradee-8M-v1.1 también listado como modelo base. La destilación reduce el tamaño de 325 MB (Kokoro-82M) a 2,3-6,9 MB por voz y de 55-103 MB (Phonon-31m-en) a un rango similar, manteniendo métricas de calidad próximas al profesor (Heart: UTMOS 4.46, WER 5,6% frente a 4.52 y 5,7% de Kokoro; las voces Phonon quedan estadísticamente empatadas en WER con su profesor).

La innovación destacable es el motor WebAssembly propio de 40 kB que ejecuta los modelos ONNX en el navegador sin onnxruntime, con un pico de memoria de 100-117 MB para el proceso completo (frente a 770-849 MB con onnxruntime-web) y primera muestra de audio en 10-55 ms. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades
- Síntesis de voz en inglés con diez voces: Heart, Wren, Everly, Hadley (femeninas US), Bryony y Maeve (femeninas UK), Miles y Trevor (masculinas US), Edwin y Hugh (masculinas UK).
- Ejecución en el dispositivo: nativo en CPU y en navegador mediante WebAssembly, sin GPU ni servidor.
- Baja latencia: primera muestra de audio en 10-55 ms en navegador; streaming adecuado para lectura en tiempo real.
- Rendimiento en un solo núcleo de CPU: 234x-292x tiempo real en nativo (Heart) y 149x-201x en navegador.
- Huella de memoria reducida: 100-117 MB de pico (Heart) y motor de 40 kB.
- Calidad cercana al profesor en métricas objetivas (UTMOS y WER).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento; es un modelo exclusivamente TTS.

## Casos de uso
- Lectura de artículos y documentos en el navegador: el modelo puede convertir texto a voz localmente con latencia de 10-55 ms y sin enviar el contenido a un servidor, lo que encaja en extensiones o lectores web que priorizan privacidad.
- Accesibilidad en aplicaciones web: integración de narración para usuarios con discapacidad visual o dificultades de lectura, con un motor de 40 kB y pico de memoria de 100-117 MB que no compromete el rendimiento de la pestaña.
- Asistentes de voz embebidos en dispositivos de bajo consumo: al ejecutarse en un solo núcleo de CPU a 82x-292x tiempo real, es viable en routers, Raspberry Pi o electrónica de consumo sin GPU.
- Audiolibros y podcasting automatizado: las diez voces permiten narrar capítulos largos con velocidad muy superior al tiempo real, generando audio por lotes en CPU sin coste de GPU.
- Aplicaciones móviles offline: en un iPhone 13 Pro rinde a unas 50x tiempo real (Heart) y 33x (Phonon), suficiente para lectura de notificaciones, menús o contenido dinámico sin conexión.
- Prototipado y demos en navegador: el motor WebAssembly y los pesos de 2,3-6,9 MB permiten incluir TTS en una página estática sin backend, ideal para demos interactivas y pruebas de concepto.
- Privacidad en sectores regulados: al no salir el texto del dispositivo, encaja en entornos sanitarios, legales o financieros donde el contenido no puede enviarse a servicios en la nube.

## Benchmarks y rendimiento

| Metrica | mesm-tts Heart | Kokoro-82M | mesm-tts Phonon | Phonon-31m-en |
|---|---|---|---|---|
| UTMOS | 4,46 | 4,52 | No disponible | No disponible |
| WER | 5,6% | 5,7% | Empatado estadísticamente con su profesor | Referencia |
| Tamaño por voz | 2,3-6,9 MB | 325 MB | 2,3-6,9 MB | 55-103 MB |
| Velocidad nativa (1 núcleo CPU) | 234x-292x tiempo real | ~1,3x-1,6x (implícito) | 82x-106x | ~2,7x-3,5x (implícito) |
| Velocidad navegador (1 núcleo CPU) | 149x-201x | No disponible | 55x-80x | No disponible |
| Primera muestra de audio (navegador) | 10-55 ms | No disponible | 10-55 ms | No disponible |
| Memoria pico (navegador) | 100-117 MB | No disponible | No disponible | No disponible |
| iPhone 13 Pro | ~50x tiempo real | No disponible | ~33x tiempo real | No disponible |

## Requisitos de hardware
- VRAM: no aplica; el modelo está diseñado para CPU y no requiere GPU.
- GPU recomendadas: no necesarias. Cualquier CPU moderna sirve; el rendimiento escala con un solo núcleo.
- Consumer GPU: irrelevante para el diseño del modelo; no se documenta soporte CUDA.
- Despliegue: ONNX en nativo, motor WebAssembly propio de 40 kB para navegador. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a TTS de este tipo).
- Memoria: 100-117 MB de pico en navegador (Heart); el motor ocupa 40 kB.
- Latencia y throughput: 10-55 ms hasta la primera muestra en navegador; 149x-201x tiempo real en navegador y 234x-292x en nativo (Heart) con un solo núcleo; ~50x en iPhone 13 Pro.

## Comparativa con modelos similares

| Modelo | Parametros / tamaño | Idioma | Velocidad | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mesm-tts (Heart) | 2,3-6,9 MB por voz | Inglés | 234x-292x RT nativo; 149x-201x navegador | UTMOS 4,46; WER 5,6% | Apache 2.0 | Hugging Face, ONNX + WASM |
| Kokoro-82M | 82M (325 MB) | Inglés (y otros según variante) | ~150x-180x más lento que mesm-tts Heart | UTMOS 4,52; WER 5,7% | Apache 2.0 | Hugging Face |
| Phonon-31m-en | 31M (55-103 MB) | Inglés | ~30x más lento que las voces Phonon de mesm-tts | Referencia de las voces Phonon | No disponible en la información | Hugging Face |
| Paradee-8M-v1.1 | 8M | No disponible | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias
- Solo soporta inglés; no se documentan otros idiomas.
- No se especifican sesgos conocidos, pero al ser un modelo destilado de voces inglesas puede heredar sesgos prosódicos o de pronunciación de sus profesores.
- Riesgo de alucinación no aplica en el sentido de texto generado, pero sí puede haber errores de pronunciación, omisiones o artefactos en palabras poco frecuentes o nombres propios.
- No se documenta límite de longitud de texto de entrada; para pasajes largos conviene trocear y gestionar la prosodia entre fragmentos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los modelos base (Kokoro-82M, Phonon-31m-en, Paradee-8M-v1.1) por si imponen condiciones adicionales.
- El motor WebAssembly es propio y específico del proyecto; la integración en producción requiere adoptar ese runtime en lugar de onnxruntime-web.
- No hay datos publicados sobre robustez ante ruido, emociones o estilos; las voces se describen con etiquetas cualitativas (suave, cálida, brillante) sin métricas de control emocional.
- El repo es pequeño (0,1 GB) y el modelo tiene pocas descargas (211) y ningún like en el momento de la consulta; la comunidad y el soporte son limitados.

## Enlaces
- Hugging Face: https://huggingface.co/mesmertech/mesm-tts
- Demo TTS Generator: https://mesmer.tools/free-tools/tts-generator
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Modelo base Phonon-31m-en: https://huggingface.co/gradium/phonon-31m-en
- Modelo base Paradee-8M-v1.1: https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.1
