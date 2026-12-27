# litert-community/WeVisOne-VL-2B

## Resumen

WeVisOne-VL-2B es un modelo vision-language (VLM) desarrollado por WeChat Vision (Tencent) y construido sobre Qwen3-VL, orientado a tareas de comprension visual estructurada: deteccion de objetos, referring expression comprehension, point grounding, conteo de objetos y OCR. Responde con texto estructurado en el que las cajas y los puntos se expresan mediante tokens de coordenadas `<0>` ... `<1000>`, que representan milesimas del ancho y del alto de la imagen.

Este repositorio, publicado por litert-community, no contiene los pesos originales, sino una conversion cuantizada de `tencent/WeVisOne-VL-2B` al formato LiteRT-LM para ejecucion on-device (movil, Mac y PC), generada con litert-torch 0.10.0 para LiteRT-LM 0.18.1. Los ficheros `.litertlm` empaquetan el codificador de vision, el adaptador de vision, el embedder de tokens y un decodificador de 28 capas, con 2.048 tokens de contexto para prompt y respuesta.

Su relevancia actual radica en que demuestra que un VLM de 2B con salida de coordenadas precisas puede ejecutarse en un telefono de gama alta: en una Galaxy S26, el fichero int8 genera el primer token de una pregunta sobre una imagen de 512 x 512 en 1,26 s y decodifica a 21,1 tokens por segundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model basado en Qwen3-VL (codificador de vision + adaptador + decodificador de 28 capas); formato LiteRT-LM tipo `fast_vlm` |
| Parametros totales | No disponible de forma explicita; el modelo base es de 2B (segun nomenclatura) y el repo pesa 23,2 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (prompt + respuesta) |
| Tipos de cuantizacion | int8 en decodificador y embedder de tokens, float16 en codificador de vision y adaptador; fichero alternativo completamente en float16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), cuatro variantes en el repo; no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

El repositorio es un artefacto de despliegue, no un entrenamiento nuevo. La arquitectura subyacente es la de Qwen3-VL adaptada por Tencent para comprension visual estructurada. Cada `.litertlm` contiene cuatro componentes: el codificador de vision, el adaptador de vision, el embedder de tokens y un decodificador de 28 capas. El codificador de vision y el adaptador son identicos en los cuatro ficheros (float16); el decodificador y el embedder estan cuantizados a int8 en los tres ficheros int8 y permanecen en float16 en el fichero f16.

Los ficheros declaran el tipo de modelo `fast_vlm` de LiteRT-LM y una ventana de 2.048 tokens. Ninguno declara tipo de activacion, por lo que LiteRT-LM ejecuta el decodificador con activaciones float16 por defecto en GPU y el codificador de vision con float32 por defecto. La variante `int8_mac_gpu_longtext_v0200` usa los mismos pesos que `int8` pero con un grafo del decodificador con menos pasos por token, y es la unica que conserva las posiciones correctas en conversacion sin imagen mas alla del token 271. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni metodo de alineacion (RLHF/DPO).

## Capacidades

- Generacion de texto a partir de imagen y texto (image-text-to-text) con salida estructurada.
- Deteccion de objetos con cajas delimitadoras codificadas como tokens de coordenadas `<0>` ... `<1000>`.
- Referring expression comprehension: localizar un objeto descrito en lenguaje natural.
- Point grounding: devolver puntos concretos sobre la imagen.
- Conteo de objetos.
- OCR (reconocimiento de texto en imagen).
- Procesamiento de una unica imagen por peticion (modelo `fast_vlm` de una sola imagen).
- Contexto de hasta 2.048 tokens para prompt y respuesta combinados.

## Casos de uso

- Escaneo de documentos en movil: el modelo transcribe texto de una imagen (OCR) directamente en el dispositivo, sin enviar la foto a un servidor, lo que resulta adecuado por su formato LiteRT-LM y su ventana de 2.048 tokens.
- Localizacion de objetos en aplicaciones de accesibilidad: el modelo devuelve cajas y puntos del objeto descrito por el usuario ("la taza roja"), utiles para generar descripciones de escena en tiempo real.
- Conteo automatico en inventario o retail: el modelo cuenta objetos en una foto y los devuelve como coordenadas, integrable en aplicaciones moviles de control de stock.
- Asistentes visuales conversacionales: con respuesta en texto estructurado y coordenadas, se puede construir un asistente que senale elementos en pantalla o en imagen en un telefono, gracias a la latencia de 1,26 s al primer token en Galaxy S26.
- Verificacion de calidad en linea de produccion: inspeccion de piezas o etiquetas mediante detecting/point grounding en un PC con GPU, usando el fichero `int8` como punto de partida.
- Prototipado de interfaces de anotacion: generar cajas y puntos previos para datasets de vision por computador antes de revision humana.
- Aplicaciones de privacidad: procesamiento de imagenes medicas o personales completamente on-device, sin salida a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de rendimiento en inferencia:

| Metrica | int8 (Galaxy S26, GPU) | f16 (Galaxy S26, GPU) |
|---|---|---|
| Tiempo al primer token (imagen 512 x 512) | 1,26 s | 1,54 s |
| Velocidad de decodificacion | 21,1 tokens/s | 12,9 tokens/s |
| Memoria pico del proceso | 2,70 GB | 6,86 - 6,90 GB |
| Precision en preguntas con respuesta conocida | Igual o superior al f16 | Referencia |

En Apple M5 Max (LiteRT-LM 0.21.0, solo texto, contexto 2.048), el fichero `int8_mac_gpu_v0200` escribe 1,31 veces mas rapido y lee un prompt de 1.024 tokens 1,12 veces mas rapido que `int8`; el fichero `int8_mac_gpu_longtext_v0200` escribe 1,18 veces mas rapido que el fichero Mac.

## Requisitos de hardware

- VRAM/memoria: el fichero `int8` pico 2,70 GB en Galaxy S26; el f16 pico 6,86 - 6,90 GB. Tamano en disco: 2,91 GB (`int8`), 2,86 GB (`mac_gpu_longtext`), 2,86 GB (`mac_gpu`), 4,90 GB (`f16`).
- GPU recomendadas: Apple M5 Max, Mac M4 Max (GPU o CPU), Galaxy S26 (Snapdragon SM8850) en GPU, Pixel 9 Pro en GPU (el fichero long-text Mac arranco y respondio correctamente). No hay pruebas publicadas en GPU de PC Windows o Linux.
- Consumer GPU: si; cabe en moviles de 8 GB como Pixel 8a (solo el int8 en CPU, el f16 no arranco) y en portatiles Mac.
- Opciones de despliegue: LiteRT-LM 0.18.1, 0.20 y 0.21 segun fichero; no hay soporte publicado de vLLM, llama.cpp ni Ollama para este formato.
- Latencia y throughput: 1,26 s al primer token y 21,1 tokens/s en Galaxy S26; 1,54 s y 12,9 tokens/s con f16. En Pixel 8a (CPU) no se proporciona velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeVisOne-VL-2B (este repo, LiteRT-LM) | 2B (base) | 2.048 | 21,1 tok/s en Galaxy S26 | Apache 2.0 | LiteRT-LM |
| tencent/WeVisOne-VL-2B (original) | 2B | No disponible | No disponible | Apache 2.0 | Hugging Face, formato original |
| Modelos VLM on-device comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos publicados de terceros en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoria; unicamente se puede comparar con el modelo base original, del que este repo es una conversion cuantizada y cuyo fichero f16 se indica que esta mas cerca de las respuestas del original.

## Limitaciones y advertencias

- No incluye la decodificacion de segmentacion ni matting: estas requieren el decodificador de pixeles de 9,5M de parametros del modelo original, ausente en los `.litertlm`.
- Procesa una sola imagen por peticion; la ventana de 2.048 tokens limita el tamano de prompt y respuesta combinados.
- Los ficheros `int8` no declaran tipo de activacion; en GPU las activaciones son float16 para el decodificador y float32 para el codificador de vision por defecto.
- Solo el fichero `int8_mac_gpu_longtext_v0200` conserva las posiciones correctas en conversacion sin imagen mas alla del token 271.
- Las variantes para Mac GPU requieren LiteRT-LM 0.20 o 0.21; con versiones posteriores debe medirse primero frente a `int8`.
- Riesgo de alucinacion y sesgos: no documentados en la tarjeta; se recomienda validar en dominio.
- No hay informacion sobre idiomas soportados ni sobre comportamiento en idiomas distintos del que se uso en entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que la cadena de licencias del modelo base (`tencent/WeVisOne-VL-2B`) y de Qwen3-VL es compatible.
- El repositorio pesa 23,2 GB por contener cuatro artefactos; descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/WeVisOne-VL-2B
- Modelo base: https://huggingface.co/tencent/WeVisOne-VL-2B
- Proyecto LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
