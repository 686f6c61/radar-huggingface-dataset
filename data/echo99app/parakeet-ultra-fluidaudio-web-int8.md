# echo99app/parakeet-ultra-fluidaudio-web-int8

## Resumen

Parakeet Ultra INT8 for FluidAudio Web es una conversión cuantizada a INT8 de Moondream Parakeet Ultra, un modelo de reconocimiento automático del habla (ASR) orientado a la transcripción local en navegador. El modelo original de Moondream se basa en NVIDIA Parakeet TDT 0.6B v3, una arquitectura TDT (Token-and-Duration Transducer) de aproximadamente 0,6 mil millones de parámetros. Esta conversión, realizada de forma independiente por el usuario echo99app, reempaqueta los pesos para que puedan ejecutarse en el motor `ParakeetV3Engine` de FluidAudio Web 0.2.0 mediante WebGPU (encoder) y WebAssembly (decoder).

La relevancia de esta ficha radica en que permite ejecutar ASR de calidad razonable íntegramente en el cliente, sin enviar audio a servidores externos, lo que resulta útil para aplicaciones de privacidad, subtitulado en vivo o dictado en el navegador. El repositorio ocupa 0,7 GB y contiene cinco ficheros de runtime con un total de 684.385.250 bytes. La licencia es CC BY 4.0 y no se declaran idiomas soportados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), heredada de NVIDIA Parakeet TDT 0.6B v3 |
| Parametros totales | ~0,6 B (modelo base); no se detalla el desglose tras la conversion |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz mono; no se especifica duracion maxima) |
| Tipos de cuantizacion | INT8 en el encoder (pesos almacenados); decoder en FP32 |
| Idiomas soportados | no disponible en metadatos; la model card solo menciona una prueba en una reunion en ingles |
| Licencia | CC BY 4.0 (con aviso MIT de FluidInference para el layout) |
| Formato de pesos | `.bin` propietario de FluidAudio Web + manifiestos JSON + `vocab.txt` |

## Arquitectura y entrenamiento

El modelo subyacente es NVIDIA Parakeet TDT 0.6B v3, un transductor Token-and-Duration que combina un encoder convolucional/recurrente con un decoder de prediccion y un joint network que emite simultaneamente tokens y duraciones. Moondream publico Parakeet Ultra como variante sobre esa base, y echo99app ha realizado una conversion independiente para FluidAudio Web.

La conversion incluye reorganizacion de layouts de tensores, plegado de batch normalization en los filtros convolucionales, cuantizacion INT8 de las matrices del encoder, reordenacion de las puertas del decoder, almacenamiento del decoder en FP32 y exportacion del vocabulario desde el tokenizer original. Se omiten la cabeza VAD y los contadores de entrenamiento. El runtime expande las matrices INT8 para su ejecucion en GPU. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla con prediccion de palabras y marcas de tiempo.
- Transcripcion local en navegador mediante WebGPU (encoder con `shader-f16`) y WebAssembly (decoder).
- Entrada de audio a 16 kHz mono.
- No etiqueta hablantes (sin diarizacion).
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso ni vision.
- Capacidades multilingues: no disponibles en la informacion proporcionada; solo se menciona una prueba en ingles.

## Casos de uso

- Subtitulado en vivo en el navegador: el modelo emite palabras con timestamps, lo que permite generar subtitulos sincronizados en aplicaciones web sin backend, siempre que se revise el texto en pausas y solapamientos.
- Dictado por voz en herramientas web: integracion en editores o formularios para convertir voz a texto localmente, evitando enviar audio a servidores.
- Transcripcion de reuniones con privacidad: procesamiento en el cliente de audio de 16 kHz mono para entornos donde no se permite salida de datos.
- Accesibilidad en paginas web: conversion de audio de videos o reproductores a texto en tiempo real para usuarios con discapacidad auditiva.
- Indexacion y busqueda de audio: generacion de transcripciones con timestamps para construir indices buscables en aplicaciones de archivo o notas.
- Prototipado de pipelines ASR en el edge: validacion de flujos FluidAudio Web antes de migrar a despliegues con modelos mayores o servidores dedicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que la conversion se probo en una reunion en ingles, sin metricas cuantitativas (WER, latencia o throughput).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo pesa 0,7 GB y el encoder esta en INT8, por lo que el consumo en GPU sera del orden de cientos de MB, pero no se confirma.
- GPU recomendadas: no disponibles; el requisito es un navegador con WebGPU y soporte de `shader-f16`.
- Cabe en GPU consumer: si el navegador expone WebGPU con `shader-f16`; no se especifican modelos concretos.
- Opciones de despliegue: FluidAudio Web 0.2.0 con el loader raw de Parakeet y un adaptador de assets; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parakeet Ultra INT8 (esta conversion) | ~0,6 B (base) | no disponible | sin benchmarks publicados | CC BY 4.0 | Hugging Face, runtime FluidAudio Web |
| NVIDIA Parakeet TDT 0.6B v3 | 0,6 B | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (nvidia/parakeet-tdt-0.6b-v3) |
| Moondream Parakeet Ultra | no disponible | no disponible | no disponible | no disponible en esta ficha | Hugging Face (moondream/parakeet-ultra) |

No se dispone de datos suficientes para comparar metricas de rendimiento entre estas variantes.

## Limitaciones y advertencias

- La conversion se probo en una unica reunion en ingles; no hay evidencia de precision en otros idiomas ni dispositivos.
- No etiqueta hablantes; no sirve para diarizacion.
- Puede fallar en pausas, solapamientos de voz y limites de subtitulos; se recomienda revision humana en contenido importante.
- Se omiten la cabeza VAD y los contadores de entrenamiento respecto al modelo original.
- Requiere WebGPU con `shader-f16`; navegadores o GPUs sin soporte no podran ejecutar el encoder.
- La licencia CC BY 4.0 exige atribucion; el layout de FluidInference tiene aviso MIT adicional que debe respetarse.
- Riesgo de alucinacion en audio ruidoso o fuera de dominio: no hay datos publicados sobre tasas de error.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una conversion reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/echo99app/parakeet-ultra-fluidaudio-web-int8
- Modelo base Moondream Parakeet Ultra: https://huggingface.co/moondream/parakeet-ultra/tree/73175eb7aeb0d82f1e2a6b53b3aabc10a90bcd0b
- NVIDIA Parakeet TDT 0.6B v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- FluidAudio Web (GitHub): https://github.com/FluidInference/fluidaudio-web
- Layout de Parakeet de FluidInference: https://huggingface.co/FluidInference/fluidaudio-web/tree/cac7d8b34faac10d0915302ea9afba671a4b72c4/parakeet
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
