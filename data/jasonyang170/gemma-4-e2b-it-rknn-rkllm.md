# JasonYANG170/Gemma-4-E2B-it-RKNN-RKLLM

## Resumen

Gemma-4-E2B-it-RKNN-RKLLM es un paquete de conversion del modelo multimodal Gemma 4 E2B-it de Google, preparado por el usuario JasonYANG170 para ejecutarse en placas Linux ARM64 con NPU Rockchip (RK3588 y RK3576). Incluye el codigo y los pesos convertidos a los formatos propietarios RKNN (codificador de vision y, opcionalmente, audio) y RKLLM (modelo de lenguaje), junto con un programa de ejecucion en Python (`run_rk.py`) que permite inferencia local sin GPU.

El modelo resuelve el problema de desplegar un modelo imagen-texto sobre hardware de bajo consumo sin CUDA, aprovechando la aceleracion NPU de los SoC Rockchip. Es relevante para desarrolladores de sistemas embebidos que necesitan capacidades multimodales en placas de menos de 20 W, como cajas de IA, robots o terminales industriales, donde no es viable usar un LLM en la nube ni un servidor con GPU.

La arquitectura subyacente es la del Gemma 4 E2B-it de Google (no se detalla en la informacion proporcionada si es denso o MoE), con una ventana de contexto maxima configurada en 2048 tokens y soporte de imagenes y audio. El paquete ocupa 15,4 GB en el repositorio, pero los archivos necesarios por chip suman 7,71 GB (RK3576) o 7,64 GB (RK3588).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: google/gemma-4-E2B-it) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 2048 tokens (maximo configurado en el runner) |
| Tipos de cuantizacion | W4A16_G128 (RK3576), W4A8 (RK3588); cuantizacion del codificador de vision no disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (segun la model card del autor; el modelo base Gemma tiene su propia licencia que debe verificarse) |
| Formato de pesos | RKLLM (LM), RKNN (vision y audio), safetensors en el modelo base |

## Arquitectura y entrenamiento

La ficha describe un paquete de despliegue, no un entrenamiento. El modelo base es `google/gemma-4-E2B-it`, del que no se aportan en la informacion disponible detalles sobre arquitectura (transformer denso, MoE o hibrida), numero de parametros ni datos de entrenamiento. El paquete sirve los pesos del LLM en formato RKLLM cuantizado a 4 bits de peso (W4A16_G128 para RK3576 con 128 de granularidad; W4A8 para RK3588) y un codificador de vision separado en formato RKNN, lo que indica un diseno modular vision-language donde la informacion visual se codifica en la NPU y se inyecta al LLM.

La conversion se realizo con RKLLM-Toolkit 2.0.0 y RKNN-Toolkit2 2.5.0, y el runtime proviene de `airockchip/rknn-llm` (commit fb810a5e). El preprocesado escala las imagenes manteniendo la relacion de aspecto con relleno hasta 480 x 480. Se incluye un `audio.rknn` opcional que acepta clips WAV PCM16 mono a 16 kHz de hasta 7,56 segundos via `--audio`. Los archivos convertidos existen, pero no se han ejecutado inferencias end-to-end en placa fisica real.

## Capacidades

- Generacion de texto y conversacion multiturno (modo solo texto si se omite la imagen).
- Descripcion y comprension de imagenes (pipeline `image-text-to-text`), con entrada de una imagen a la vez.
- Entrada de audio de hasta 7,56 s (WAV PCM16 mono, 16 kHz) mediante el codificador `audio.rknn` y el parametro `--audio`.
- Instrucciones personalizadas con `--prompt`.
- Generacion controlada: por defecto hasta 256 tokens y un maximo de 2048 tokens de contexto.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Terminal de describcion visual en fábrica: una placa RK3588 con camara envia una imagen al codificador RKNN y una pregunta con `--prompt` para verificar piezas o leer etiquetas; se ejecuta localmente en NPU sin conexion a internet.
- Caja de atencion al usuario en vehiculo o quiosco: permite conversacion manual (solo texto) o consulta de una imagen del entorno y la responde con un LLM de 4 bits en NPU, acotada a 2048 tokens por sesion.
- Robot o dron de bajo consumo: el flujo imagen mas prompt cabe en las NPU de RK3576 o RK3588 con 7,6-7,7 GB de pesos en disco y permite clasificar escenas o responder preguntas de navegacion en el borde.
- Clasificacion y anotacion de imagenes en entornos industriales: el preprocesado a 480 x 480 y la generacion corta (256 tokens por defecto) son adecuados para salidas estructuradas o etiquetas de activos en lotes offline.
- Asistente de accesibilidad en placa: descripcion de objetos, billetes o textos de la via publica usando imagen y audio corto (hasta 7,56 s), todo sin nube.
- Prompting de audio para monitorizacion acustica: deteccion descrita en lenguaje natural de eventos cortos en audio de 16 kHz monofonico, combinable con imagen para confirmar la escena.
- Validacion y prototipado de pipelines multimodales en embebido: el repositorio aporta el runner y la libreria ARM64 que permiten montar el flujo antes de migrar a un producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Placas objetivo: RK3588 (3 nucleos NPU, cuantizacion W4A8, 7,64 GB de archivos) y RK3576 (2 nucleos NPU, cuantizacion W4A16_G128, 7,71 GB de archivos).
- Memoria: el autor advierte que los tamanos de archivo no equivalen a la memoria en uso; hay que sumar sistema operativo, cache KV y librerias. No se da una cifra exacta de RAM o de memoria NPU requerida.
- No cabe en GPU de consumo: el runtime y los formatos son especificos de NPU Rockchip (RKNN/RKLLM) para Linux ARM64, no de CUDA.
- Dependencias en placa: Python con Pillow >= 9.1 y NumPy, libstdc++6 y libgomp1, y libreria puente ARM64 incluida en el repositorio (con su codigo fuente).
- Despliegue: runner propio `run_rk.py` (`python3 run_rk.py --platform rk3588 input.png --prompt "..."`). No se ofrece compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que no se ha realizado inferencia end-to-end en placa fisica.
- Descarga: descargar solo el directorio de la chip objetivo, los archivos de la raiz y `runtime`; no mezclar archivos entre RK3588 y RK3576.

## Comparativa con modelos similares

| Modelo | Entorno | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Gemma-4-E2B-it-RKNN-RKLLM (este) | NPU Rockchip RK3588/RK3576 | 2048 tokens | Apache 2.0 (segun el autor) | Convertido, sin prueba en placa |
| google/gemma-4-E2B-it | GPU/CPU (modelo base) | No disponible | Licencia Gemma 4 | Publicado por Google |
| Otras conversiones RKLLM de Gemma/LLM (p. ej. del repositorio airockchip/rknn-llm) | NPU Rockchip | Variable segun modelo | Segun modelo base | Disponibles pero no detalladas en la informacion |

El modelo base y las conversiones de Rockchip del repositorio `rknn-llm` son los unicos terminos de comparacion encontrados; no hay datos de otros armados equivalentes de Gemma 4 E2B-it para RKNPU en la informacion disponible.

## Limitaciones y advertencias

- No se ha validado la inferencia end-to-end en placa fisica; el propio autor lo indica. Apto solo como punto de partida.
- No se ofrecen datos de parametros, arquitectura, idiomas ni benchmarks, lo que dificulta evaluar calidad.
- Los archivos convertidos son especificos de cada chip (RK3576 y RK3588); mezclarlos produce errores o fallos, y no hay version para otras NPU.
- Contexto maximo de 2048 tokens y generacion por defecto de 256, lo que limita conversaciones largas y respuestas extensas.
- Entrada de una sola imagen por consulta, reescalada a 480 x 480; audio limitado a 7,56 s.
- Licencia Apache 2.0 declarada por el autor, pero el modelo base Gemma tiene su propia licencia; debe comprobarse el cumplimiento de la licencia de Gemma antes de uso comercial.
- Riesgo de alucinacion y sesgos del modelo base no cuantificado en la informacion disponible.
- El repositorio (15,4 GB) incluye archivos para ambos chips; se debe descargar selectivamente para no cargar la placa con datos innecesarios.
- La conversion usa versiones concretas (RKLLM-Toolkit 2.0.0, RKNN-Toolkit2 2.5.0); cambiar de version puede romper la compatibilidad binaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JasonYANG170/Gemma-4-E2B-it-RKNN-RKLLM
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Runtime Rockchip rknn-llm (commit fb810a5, en el que se basa el paquete): https://github.com/airockchip/rknn-llm/tree/fb810a5e1233222602a9e54611b9897cfb98de5b
