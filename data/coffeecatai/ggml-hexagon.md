# coffeecatai/ggml-hexagon

## Resumen

`coffeecatai/ggml-hexagon` no es un modelo de lenguaje, sino un repositorio de artefactos binarios precompilados para el backend Hexagon de ggml, orientado a transcripcion en dispositivo (on-device) sobre Android y la DSP/NPU Hexagon de Qualcomm. El autor, coffeecatai, publica los modulos necesarios para que una aplicacion Android pueda ejecutar inferencia de ggml (concretamente, un fork parcheado de `transcribe-cpp-sys 0.6.0` sobre ggml 1.1.0) aprovechando la aceleracion de la Hexagon Tensor Processor (HTP).

El repositorio contiene la libreria del backend Hexagon para CPU anfitriona (`libggml-hexagon.so`) y los "skels" para DSP de las generaciones Hexagon v73, v75, v79 y v81. Se compilo con NDK r29, Hexagon SDK 6.6.0.0 y Android API 26. Es relevante porque facilita la integracion de transcripcion local en Android sin recompilar el stack nativo, pero debe tratarse como una dependencia de build, no como una aplicacion ni como un modelo descargable.

El tamano del repositorio es de 0.0 GB, con 0 descargas y 0 likes en el momento de la consulta. No se proporcionan pesos, configuracion de modelo ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo; es un backend de ggml (libreria nativa) para Hexagon DSP/NPU |
| Parametros totales | No disponible (no es un modelo de parametros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (depende del modelo ggml que se ejecute con este backend) |
| Idiomas soportados | No disponibles |
| Licencia | other (ggml es MIT; los skels DSP se compilan con el Hexagon SDK de Qualcomm) |
| Formato de pesos | No disponible (el repo contiene `.so`: `libggml-hexagon.so` y `libggml-htp-v73.so` ... `v81.so`) |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: no hay arquitectura de red neuronal ni entrenamiento. El repositorio distribuye modulos compilados de ggml para el backend Hexagon. Segun la model card, el codigo fuente proviene de un `transcribe-cpp-sys 0.6.0` parcheado (ggml 1.1.0, arbol fuente `9a0f1881e96df82f0c3d7105ed301540b97c07f4`). La cadena de herramientas fue NDK r29, Hexagon SDK 6.6.0.0 y Android API 26, construida en una imagen fijada por digest.

Los artefactos se dividen en la libreria del backend Hexagon que se ejecuta en la CPU anfitriona (`libggml-hexagon.so`) y los skels que se ejecutan en la DSP para las versiones Hexagon v73, v75, v79 y v81 (`libggml-htp-v73.so` ... `v81.so`). El autor indica que cada consumidor debe verificar `SHA256SUMS` antes de empaquetar, y que se trata de entradas de build, no de una aplicacion.

## Capacidades

- Ejecucion de inferencia de ggml en Android aprovechando la Hexagon DSP/NPU (HTP) de Qualcomm.
- Soporte de las generaciones Hexagon v73, v75, v79 y v81 mediante skels especificos.
- Orientado a transcripcion en dispositivo (on-device transcription) a traves de `transcribe-cpp-sys`.
- No incluye capacidades de generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni multilingueismo por si mismo: esas capacidades dependerian del modelo ggml que se cargue con este backend.
- No es una aplicacion; es una dependencia de compilacion y empaquetado.

## Casos de uso

- Transcripcion de audio local en Android: integrar `libggml-hexagon.so` y el skel correspondiente a la generacion Hexagon del dispositivo para ejecutar un modelo de transcripcion ggml en la NPU, reduciendo el uso de CPU y la dependencia de la nube.
- Aplicaciones de notas de voz offline: desplegar transcripcion en dispositivo en escenarios sin conectividad, usando el backend Hexagon para acelerar la inferencia en dispositivos Qualcomm compatibles.
- Procesamiento de audio en tiempo real en movil: aprovechar la HTP para reducir la latencia de inferencia en pipelines de captura y transcripcion continua.
- Integracion en pipelines de build Android: empaquetar los `.so` como entradas de build en un proyecto Android, verificando `SHA256SUMS` antes de distribuir.
- Prototipado de inferencia ggml en dispositivos Qualcomm: usar los skels v73-v81 para validar el rendimiento del backend Hexagon en distintas generaciones de hardware.
- Distribucion de dependencias nativas en repositorios internos: servir los binarios precompilados para evitar que cada equipo recompile con NDK r29 y Hexagon SDK 6.6.0.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible (no es un modelo; depende del modelo ggml que se ejecute).
- GPU/NPU recomendadas: dispositivos Android con Qualcomm Hexagon v73, v75, v79 o v81 (HTP).
- No cabe en GPU consumer en el sentido habitual: el backend esta pensado para la DSP/NPU Hexagon de Qualcomm en Android.
- Opciones de despliegue: integracion como librerias nativas `.so` en una aplicacion Android; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican alternativas comparables en la informacion proporcionada, ya que se trata de un backend binario para ggml en Hexagon y no de un modelo.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no tiene pesos, parametros, contexto ni capacidades de generacion propias.
- Licencia "other": ggml es MIT, pero los skels DSP se compilan con el Hexagon SDK de Qualcomm, lo que puede imponer restricciones adicionales para uso comercial o redistribucion.
- El autor exige verificar `SHA256SUMS` antes de empaquetar; no hacerlo implica riesgo de integridad.
- Solo cubre generaciones Hexagon v73, v75, v79 y v81; dispositivos con otras generaciones no estan soportados por estos skels.
- Requiere Android API 26 o superior y una cadena de herramientas concreta (NDK r29, Hexagon SDK 6.6.0.0) para reconstruir.
- El repositorio tiene 0 descargas y 0 likes, y un tamano de 0.0 GB: no hay evidencia de adopcion ni de validacion por terceros.
- No se proporcionan datos de idiomas, cuantizacion ni rendimiento; cualquier evaluacion de calidad dependera del modelo ggml que se cargue.

## Enlaces

- Hugging Face: https://huggingface.co/coffeecatai/ggml-hexagon
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
