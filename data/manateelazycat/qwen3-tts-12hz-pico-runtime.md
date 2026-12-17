# manateelazycat/Qwen3-TTS-12Hz-Pico-Runtime

## Resumen

Qwen3-TTS-12Hz-Pico-Runtime es un repositorio de artefactos de despliegue, no un modelo en sentido estricto. Lo publica el usuario manateelazycat y contiene archivos Docker ARM64 precompilados (`FROM scratch`) para ejecutar el sistema Qwen3-TTS en placas NVIDIA Jetson, concretamente AGX Thor y AGX Orin, en el contexto del LazyCat AI Pod (LPK v0.3.0). El repositorio da soporte a dos despliegues de Qwen3-TTS: la variante `0.6B-Base` y la variante `1.7B-CustomVoice`.

El paquete incluye tres archivos de runtime diferenciados por plataforma y version de JetPack/CUDA, ademas de un codificador de hablante `speaker_encoder.safetensors` de 2048 dimensiones basado en ECAPA-TDNN, necesario para la clonacion de voz en vivo con la variante CustomVoice. Los pesos del modelo no se incluyen en el repositorio: se descargan por separado y se montan en solo lectura, verificandose mediante `checksums.json`.

Su relevancia es practica: facilita el despliegue de un sistema TTS de Qwen3 en hardware embebido NVIDIA (Jetson) sin necesidad de compilar el entorno desde cero, algo poco comun en el ecosistema de modelos de voz. El repositorio ocupa 1,4 GB y tiene licencia `other`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (runtime Docker para Qwen3-TTS; el codificador de hablante es ECAPA-TDNN de 2048 dimensiones) |
| Parametros totales | No disponible (variantes soportadas: 0.6B-Base y 1.7B-CustomVoice) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (solo el speaker encoder incluido; los pesos del modelo se descargan aparte) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado por el autor, sino artefactos de empaquetado. Los runtimes son imagenes Docker `FROM scratch` para arquitectura ARM64, diferenciadas por GPU objetivo y version de CUDA/JetPack: `runtime-thor-0.3.0.tar.gz` para AGX Thor (`sm_110a`, CUDA 13.2, JetPack 7.2), `runtime-orin-jp7-0.3.0.tar.gz` para AGX Orin (`sm_87`, CUDA 13.2, JetPack 7.2) y `runtime-orin-jp6-0.3.0.tar.gz` para AGX Orin (`sm_87`, CUDA 12.6, JetPack 6.2.1).

El unico componente de red neuronal incluido es `speaker_encoder.safetensors`, un codificador ECAPA-TDNN de 2048 dimensiones empleado por `Qwen3-TTS-12Hz-1.7B-CustomVoice` para clonacion de voz en vivo. No se proporciona informacion sobre datos de entrenamiento, numero de tokens, proceso de alineacion o tecnicas de RLHF/DPO del sistema Qwen3-TTS subyacente. La nomenclatura "12Hz" hace referencia a la frecuencia de tokens de audio del sistema TTS, pero no se detalla su mecanica en la informacion disponible.

## Capacidades

- Sintesis de voz (texto a voz) mediante el sistema Qwen3-TTS, en las variantes 0.6B-Base y 1.7B-CustomVoice.
- Clonacion de voz en vivo en la variante CustomVoice, gracias al codificador de hablante ECAPA-TDNN de 2048 dimensiones incluido.
- Despliegue en hardware NVIDIA Jetson AGX Thor y AGX Orin mediante imagenes Docker ARM64 precompiladas.
- Verificacion de integridad de los runtimes mediante SHA256 contra `checksums.json`.
- Montaje de pesos en solo lectura, separado del runtime.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso, al tratarse de un paquete de despliegue TTS.

## Casos de uso

- Asistentes de voz en dispositivos embebidos: desplegar Qwen3-TTS en una placa Jetson AGX Orin o Thor dentro de un robot o terminal domestico, usando el runtime correspondiente a la version de JetPack instalada y montando los pesos descargados aparte.
- Clonacion de voz personalizada en local: emplear la variante 1.7B-CustomVoice junto con `speaker_encoder.safetensors` para generar locuciones con la voz de un hablante concreto sin enviar audio a servicios en la nube.
- Integracion en el LazyCat AI Pod: instalar el LPK v0.3.0 en el pod y seleccionar el runtime segun la GPU disponible (Thor u Orin), reduciendo el tiempo de puesta en marcha al evitar compilaciones.
- Sistemas de anuncios y avisos en entornos industriales: sintetizar mensajes de voz en un dispositivo Jetson conectado a altavoces, con pesos en solo lectura para garantizar reproducibilidad.
- Prototipado de interfaces conversacionales offline: combinar el TTS con un LLM local en la misma placa Jetson para construir un asistente de voz completamente local.
- Validacion de despliegues reproducibles: usar `checksums.json` en pipelines de aprovisionamiento para verificar que los runtimes y pesos montados coinciden con las versiones esperadas antes de arrancar el servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU objetivo: NVIDIA Jetson AGX Thor (`sm_110a`) o AGX Orin (`sm_87`). No se soportan otras GPU segun la informacion disponible.
- Versiones de software: JetPack 7.2 con CUDA 13.2 (Thor y Orin) o JetPack 6.2.1 con CUDA 12.6 (Orin).
- VRAM estimada: no disponible. Los tamanos de modelo soportados son 0.6B y 1.7B parametros, pero no se indica el consumo de memoria en inferencia.
- No cabe en GPU de consumo convencional (RTX 4090, etc.) porque los runtimes son imagenes Docker ARM64 especificas para Jetson.
- Despliegue: Docker con imagenes `FROM scratch` ARM64; los pesos se descargan por separado y se montan en solo lectura.
- Latencia y throughput: no disponibles.
- Tamano del repositorio: 1,4 GB (incluye los tres runtimes y el speaker encoder, no los pesos del modelo).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento de Qwen3-TTS frente a otras alternativas TTS.

## Limitaciones y advertencias

- El repositorio no contiene los pesos del modelo TTS: es imprescindible descargarlos por separado y montarlos en solo lectura.
- Los runtimes estan restringidos a arquitectura ARM64 y a GPU Jetson AGX Thor u Orin con las versiones de JetPack/CUDA indicadas; no son portables a x86 ni a GPU de escritorio.
- La licencia es `other`: no se detallan los terminos exactos, por lo que el uso comercial requiere revisar la licencia del proyecto Qwen3-TTS subyacente y del propio repositorio.
- No se especifican idiomas soportados ni longitud de contexto, datos relevantes para evaluar su idoneidad en produccion.
- Al tratarse de un empaquetado de terceros (autor manateelazycat), no hay garantia de soporte ni de actualizaciones; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.
- La clonacion de voz conlleva riesgos de uso indebido (suplantacion, deepfakes de audio); conviene aplicar controles de consentimiento y trazabilidad en cualquier despliegue.
- No se publican benchmarks ni mediciones de latencia, por lo que el rendimiento real en Jetson debe validarse en el hardware objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/manateelazycat/Qwen3-TTS-12Hz-Pico-Runtime
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
