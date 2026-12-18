# dekthedev/Qwen3-VL-2B-Instruct-RK3588

## Resumen

Qwen3-VL-2B-Instruct-RK3588 es una conversion cuantizada del modelo vision-lenguaje Qwen3-VL-2B-Instruct de Qwen (Alibaba) para ejecutarse sobre la NPU del SoC Rockchip RK3588, presente en placas como Orange Pi 5 o Rock 5. El autor, dekthedev, distribuye dos artefactos: un modelo de lenguaje en formato RKLLM con cuantizacion w8a8 (2,38 GB) y un codificador de vision en RKNN fp16 con entrada de 448 x 448 (0,85 GB).

El modelo resuelve el problema de llevar un VLM capaz de responder preguntas sobre imagenes a hardware de borde sin GPU, con latencias interactivas: en una Orange Pi 5 con relojes bloqueados, el primer fonema de la respuesta llega a los 3,76 s de mediana tras terminar la pregunta, con 13,8 tokens/s de decodificacion y 5,1 GB de RAM pico. La relevancia actual esta en que demuestra que un VLM de 2B parametros puede sostener un pipeline completo de voz, vision y sintesis en un SoC de bajo consumo, con benchmarks propios publicados (ViVQA-RK3588-Bench) y comparativa frente a otros builds de la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (modelo base Qwen3-VL-2B-Instruct); codificador de vision RKNN fp16 + LLM RKLLM w8a8 |
| Parametros totales | 2B (segun el modelo base Qwen3-VL-2B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | w8a8 para el modelo de lenguaje; fp16 para el codificador de vision |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | RKLLM (.rkllm) y RKNN (.rknn) |

## Arquitectura y entrenamiento

El repositorio no contiene un entrenamiento propio: es una conversion del modelo Qwen/Qwen3-VL-2B-Instruct a los formatos de ejecucion de Rockchip. El pipeline divide el modelo en dos piezas: un codificador de vision en fp16 compilado con RKNN-Toolkit2 2.5.0 (entrada 448 x 448, salida de 196 tokens visuales) y un modelo de lenguaje cuantizado a w8a8 para el runtime RKLLM 1.3.1. No se detalla en la informacion disponible la composicion del dataset de entrenamiento del modelo base ni si hubo fases de RLHF o DPO.

La innovacion tecnica practica esta en la orquestacion: el autor documenta que lanzar el codificador de vision en cuanto se toma la foto (mientras aun se pronuncia la pregunta) y asignar cuatro nucleos Cortex-A76 a RKLLM reduce el tiempo hasta el primer sonido de 3,76 s a 2,16 s de mediana, con respuestas identicas en 100 de 100 preguntas. Tambien se recomienda bloquear frecuencias con el script fix_freq_rk3588.sh de Rockchip, ya que sin bloqueo se pierde aproximadamente un 30% de velocidad de decodificacion.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text): descripcion de fotos y respuesta a preguntas visuales.
- Razonamiento visual basico y respuesta en vietnamita e ingles.
- Integracion en pipelines de voz: el ejemplo inference.py acepta una foto y una pregunta y emite la respuesta en streaming.
- Compatibilidad con OCR en el dispositivo: el pipeline documentado anade texto OCR vietnamita (PP-OCRv5) a la pregunta antes del prefill.
- Ejecucion en NPU RK3588 con runtime RKLLM 1.3.1 y RKNN runtime 2.3.2 o superior.
- No se documenta soporte de tool calling ni de function calling en la informacion disponible.
- No se documenta modo de razonamiento explicito ni etiquetas think en la informacion disponible.

## Casos de uso

- Asistencia visual para personas con discapacidad visual: el modelo forma parte de una aplicacion asistiva que captura una foto, transcribe una pregunta hablada, consulta el VLM en la NPU y sintetiza la respuesta con Piper TTS; el primer fonema llega en 1,91 s de mediana en el pipeline completo.
- Lectura de documentos y carteles en vietnamita: combinando el codificador de vision con OCR vietnamita en el dispositivo, el modelo responde preguntas sobre texto visible en la foto sin salir del dispositivo.
- Kioscos y terminales de informacion en borde: un Orange Pi 5 con 8 GB de RAM puede atender consultas visuales interactivas con un presupuesto de 7 s por pregunta (0 de 100 superaron ese limite en el benchmark).
- Robots moviles de bajo consumo: al ejecutarse integramente en la NPU del RK3588, el modelo permite navegacion asistida por descripcion de escena sin depender de conectividad.
- Prototipado de aplicaciones VLM en hardware embebido: el repositorio incluye inference.py y instrucciones de instalacion de los runtimes, lo que permite validar un caso de uso visual en placa antes de escalar a hardware mayor.
- Clasificacion y verificacion de imagenes en campo: el modelo puede responder si una foto es legible o no; en el benchmark indico correctamente que 9 fotos no eran legibles en 7 de los casos.
- Evaluacion comparativa de builds para RK3588: el autor publica el benchmark ViVQA-RK3588-Bench para comparar este build con alternativas de la misma familia en la misma placa.

## Benchmarks y rendimiento

Resultados del autor en ViVQA-RK3588-Bench (100 fotos con preguntas habladas en vietnamita, correccion a ciegas; puntuacion sobre 91 fotos respondibles, correcto = 1, parcial = 0,5):

| Modelo | Build | Puntuacion | Correcto / parcial / fallo | Primer sonido (mediana) | Decodificacion | RAM pico |
|---|---|---|---|---|---|---|
| Qwen3.5-2B | dekthedev | 64,8% | 41 / 36 / 14 | 5,67 s | 13,4 tok/s | 5,0 GB |
| Qwen3.5-4B | dekthedev | 63,7% | 42 / 32 / 17 | 11,07 s | 5,3 tok/s | 7,5 GB |
| Qwen3-VL-2B-Instruct (este repo) | dekthedev | 60,4% | 38 / 34 / 19 | 3,76 s | 13,8 tok/s | 5,1 GB |
| Qwen3-VL-4B-Instruct | HanzoHuang | 60,4% | 36 / 38 / 17 | 6,47 s | 6,3 tok/s | 7,6 GB |
| Qwen3-VL-2B-Instruct | HanzoHuang | 58,8% | 36 / 35 / no disponible | no disponible | no disponible | no disponible |

Desglose de latencias en Orange Pi 5 (RK3588, 8 GB, relojes bloqueados, decodificacion greedy):

| Medida | Mediana |
|---|---|
| Codificador de vision (448 x 448 a 196 tokens) | 1,63 s |
| Prefill (~210 tokens, incluida la imagen) | 0,85 s |
| Decodificacion | 13,8 tokens/s |
| Fin de pregunta a primer fonema | 3,76 s (p90 4,55 s; 0 de 100 por encima de 7 s) |
| RAM pico del proceso completo | 5,1 GB |

En el pipeline de dispositivo con OCR y prefill adelantado de la imagen: 1,91 s de mediana hasta el primer fonema (p90 2,51 s, maximo 3,85 s), 0,19 s de prefill tras la pregunta, 11,6 tokens/s de decodificacion (el SoC alcanza 80 °C en 100 preguntas consecutivas) y 5,7 GB de RAM pico. En ese pipeline el build obtuvo 65,4% (45 / 29 / 17), frente al 65,3% de la version destilada en un conjunto de 300 preguntas en GPU con bf16.

## Requisitos de hardware

- Hardware objetivo: SoC Rockchip RK3588 (Orange Pi 5, Rock 5 y placas similares) con NPU; el repositorio no esta pensado para GPU.
- Memoria: 5,1 GB de RAM pico en el pipeline base y 5,7 GB en el pipeline con OCR; se recomienda una placa de 8 GB.
- Almacenamiento: repositorio de 3,2 GB (2,38 GB el .rkllm y 0,85 GB el .rknn).
- Runtime: RKLLM runtime 1.3.1 exacto para el modelo de lenguaje y RKNN runtime 2.3.2 o superior para el codificador de vision; librknnrt.so debe ubicarse en /usr/lib/.
- Software: Linux aarch64, Python 3.10 o superior, numpy, pillow, huggingface_hub y rknn-toolkit-lite2 2.3.2.
- Rendimiento: 13,8 tokens/s de decodificacion con relojes bloqueados (NPU 1 GHz, DDR 2112 MHz); sin bloqueo se pierde aproximadamente un 30%.
- No cabe en GPU de consumo convencional porque los pesos estan en formatos propietarios RKLLM y RKNN; no se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Puntuacion ViVQA-RK3588-Bench | Primer sonido | Decodificacion | RAM pico | Licencia |
|---|---|---|---|---|---|---|
| Qwen3-VL-2B-Instruct-RK3588 (este repo) | 2B | 60,4% | 3,76 s | 13,8 tok/s | 5,1 GB | Apache 2.0 |
| Qwen3-VL-2B-Instruct (HanzoHuang) | 2B | 58,8% | no disponible | no disponible | no disponible | no disponible |
| Qwen3-VL-4B-Instruct (HanzoHuang) | 4B | 60,4% | 6,47 s | 6,3 tok/s | 7,6 GB | no disponible |
| Qwen3.5-2B (dekthedev) | 2B | 64,8% | 5,67 s | 13,4 tok/s | 5,0 GB | no disponible |
| Qwen3.5-4B (dekthedev) | 4B | 63,7% | 11,07 s | 5,3 tok/s | 7,5 GB | no disponible |

El build de este repositorio es el mas rapido hasta el primer sonido de la comparativa y empata en puntuacion con el build de 4B de HanzoHuang usando la mitad de memoria. Existe tambien Qwen3-VL-2B-Instruct-Vi-Distill-RK3588, del mismo autor, con ajuste fino en vietnamita que obtiene 69,8% frente a 65,4% en el pipeline de dispositivo y 72,5% frente a 65,3% en un conjunto de 300 preguntas en GPU.

## Limitaciones y advertencias

- Idiomas limitados a vietnamita e ingles; no se documenta soporte de castellano.
- Riesgo de alucinacion en imagenes no legibles: en el benchmark invento una respuesta en 2 de 9 fotos ilegibles (la version destilada lo hace en 7 de 62).
- La puntuacion de 60,4% implica que aproximadamente un 40% de las respuestas son parciales o incorrectas en el benchmark del autor.
- Requiere versiones exactas de runtime (RKLLM 1.3.1 y RKNN 2.3.2 o superior); una version distinta puede impedir la carga.
- Sin bloqueo de frecuencias se pierde cerca de un 30% de velocidad de decodificacion, y el bloqueo se deshace al reiniciar.
- En carga sostenida (100 preguntas seguidas) el SoC alcanza 80 °C, lo que reduce la decodificacion a 11,6 tokens/s.
- Los pesos en formato RKLLM/RKNN atan el modelo a la NPU RK3588; no son portables a GPU ni a CPU.
- La licencia Apache 2.0 del repositorio debe verificarse frente a la licencia del modelo base Qwen/Qwen3-VL-2B-Instruct antes de uso comercial.
- Los benchmarks proceden del propio autor del repositorio y no de una evaluacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dekthedev/Qwen3-VL-2B-Instruct-RK3588
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Version destilada en vietnamita: https://huggingface.co/dekthedev/Qwen3-VL-2B-Instruct-Vi-Distill-RK3588
- Benchmark ViVQA-RK3588-Bench: https://huggingface.co/datasets/dekthedev/ViVQA-RK3588-Bench
- Benchmark ViOCR-RK3588-Bench: https://huggingface.co/datasets/dekthedev/ViOCR-RK3588-Bench
- Reconocedor OCR vietnamita: https://huggingface.co/dekthedev/PP-OCRv5-mobile-rec-vi-synth-RK3588
- Perfil del autor en Hugging Face: https://huggingface.co/dekthedev
- GitHub del autor: https://github.com/hoanghero125
- Runtime RKLLM (release-v1.3.1): https://github.com/airockchip/rknn-llm
- Script de bloqueo de frecuencias: https://github.com/airockchip/rknn-llm/blob/release-v1.3.1/scripts/fix_freq_rk3588.sh
- RKNN-Toolkit2 (v2.3.2): https://github.com/airockchip/rknn-toolkit2/tree/v2.3.2/rknn-toolkit-lite2/packages
