# boxock/Kokoro-82M-v1.0-ONNX

## Resumen

Kokoro-82M-v1.0-ONNX es una conversión a formato ONNX del modelo de síntesis de voz Kokoro-82M, desarrollado originalmente por hexgrad. El repositorio, mantenido por boxock, es una copia del paquete ONNX publicado por onnx-community, orientada a su uso con la librería `transformers.js` y con `onnxruntime`. El modelo realiza conversión de texto a voz (text-to-speech) en inglés a partir de fonemas previamente generados.

Con 82 millones de parámetros, Kokoro está diseñado para ofrecer una calidad de voz competitiva con una huella de cómputo muy reducida, lo que permite ejecutar síntesis de voz en entornos con recursos limitados, incluidos navegadores web y dispositivos de consumo. El modelo tiene una longitud de contexto de 512 tokens, que limita cada pasada de síntesis a segmentos de texto cortos (máximo 510 tokens de fonemas, dejando hueco para los tokens de relleno).

Este repositorio es relevante ahora por su empaquetado en ONNX y su compatibilidad con `transformers.js`, con cuantizaciones de 32 bits a 4 bits, lo que facilita el despliegue en aplicaciones web y en sistemas sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada |
| Parametros totales | 82 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | fp32, fp16, q8, q4, q4f16, uint8, uint8f16, q8f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (variantes model.onnx, model_fp16.onnx, model_quantized.onnx, model_q8f16.onnx, model_uint8.onnx, model_uint8f16.onnx, model_q4.onnx, model_q4f16.onnx) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo (tipo de decoder, componentes de generacion de audio ni duracion de salida). Si se especifica que la entrada esperada son identificadores de fonemas, que se mapean a tokens mediante una tabla en `config.json`, junto con un vector de estilo de 256 dimensiones por cada longitud de secuencia de entrada (los ficheros `voices/*.bin`) y un parametro de velocidad. La salida es audio muestreado a 24 kHz, tal y como se indica en el ejemplo de guardado en WAV con `wavfile.write('audio.wav', 24000, audio[0])`.

Tampoco se ofrecen datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. El proceso de conversion a ONNX proviene del paquete de onnx-community, y este repositorio se limita a mantener una copia del mismo, segun la propia model card.

## Capacidades

- Sintesis de voz en ingles a partir de texto, con conversion previa de texto a fonemas mediante `misaki` (Python) o mediante la pipeline de `kokoro-js` en JavaScript.
- Soporte de 54 voces (`voices/samples`), aunque la model card muestra la tabla parcial; se listan las descritas como estadounidenses femeninas (`af_heart`, `af_alloy`, `af_aoede`, `af_bella`, `af_jessica`, `af_kore`, `af_nicole`, `af_nova`, `af_river`, `af_sarah`, `af_sky`) y masculinas (`am_adam`, `am_echo`, `am_eric`, y otras no disponibles en el texto).
- Control de velocidad mediante el parametro `speed`.
- Generacion de audio a 24 kHz.
- Compatibilidad con `transformers.js` (JavaScript/NPM) y con `onnxruntime` en Python mediante `InferenceSession`.
- No se describe soporte de tool calling, razonamiento multi-paso ni capacidades de vision o audio de entrada.

## Casos de uso

- Lectura de noticias en aplicaciones web: con `kokoro-js` y la cuantizacion `q8` o `q4`, el modelo puede integrarse en un navegador para leer articulos en ingles sin enviar texto a servidores externos, gracias a que los pesos ocupan un espacio reducido.
- Asistentes de voz embebidos en dispositivos de consumo: el modelo ONNX cuantizado puede ejecutarse en Raspberry Pi o en CPUs sin GPU, sintetizando respuestas de pocos segundos a partir de segmentos de menos de 510 fonemas.
- Sistemas de accesibilidad (lectura de pantalla en ingles): la generacion de audio a 24 kHz permite producir avisos y descripciones breves con una latencia baja en entornos de escritorio.
- Generacion de narraciones para videos y podcasting automatizado: el control de velocidad y las multiples voces permiten ajustar el ritmo y el timbre para guiones en ingles.
- Pruebas de sintesis en pipelines de CI: al disponer de variantes fp32, fp16, q8 y q4, es posible comparar la calidad subjetiva de cada cuantizacion sin salir del entorno de integracion.
- Aplicaciones de aprendizaje de ingles: el modelo puede reproducir frases de practica con distintas voces para trabajar la comprension auditiva.
- Prototipado de interfaces conversacionales: la API de `kokoro-js` permite generar respuestas habladas en un frontend sin necesidad de infraestructura de servidor dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 82 millones de parametros y variantes cuantizadas q4/q8, la huella de pesos es reducida (el repositorio completo ocupa 1,4 GB, sumando todas las variantes y las voces). La model card no cita cifras concretas de memoria.
- GPU recomendadas: no disponibles en la informacion proporcionada. El modelo esta pensado para ejecutarse en CPU mediante `onnxruntime` y en el navegador mediante `transformers.js`.
- Compatibilidad con GPU de consumo: no se detalla, aunque el tamano del modelo (82 M de parametros) sugiere que es viable en GPUs de gama media-baja; no se confirma en la documentacion.
- Opciones de despliegue: `transformers.js` (NPM, paquete `kokoro-js`), `onnxruntime` en Python, y las variantes ONNX (`model.onnx`, `model_fp16.onnx`, `model_quantized.onnx`, `model_q8f16.onnx`, `model_uint8.onnx`, `model_uint8f16.onnx`, `model_q4.onnx`, `model_q4f16.onnx`). No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de sintesis de voz.

## Limitaciones y advertencias

- El modelo solo soporta ingles; cualquier texto en otro idioma no esta cubierto.
- La ventana de contexto es de 512 tokens (510 de fonemas utiles), por lo que los textos largos deben dividirse en segmentos y ensamblarse despues, con el riesgo de discontinuidades prosodicas en las concatenaciones.
- La generacion de audio depende de una conversion previa de texto a fonemas (por ejemplo, con `misaki`); una fonemizacion incorrecta degrado la calidad del audio de salida.
- No se proporcionan datos de sesgos, riesgo de alucinacion de pronunciacion ni evaluaciones de calidad subjetiva en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el repositorio se presenta como una copia de mantenimiento del paquete de onnx-community, y la model card atribuye la autoria y la licencia a sus creadores originales.
- El repositorio registra 0 descargas y 0 likes, por lo que puede no estar ampliamente validado por la comunidad.
- No se detallan restricciones de seguridad adicionales ni recomendaciones de uso responsable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/boxock/Kokoro-82M-v1.0-ONNX
- Repositorio original de onnx-community: https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Paquete NPM `kokoro-js`: https://npmjs.com/package/kokoro-js
- Repositorio de conversion de texto a fonemas `misaki`: https://github.com/hexgrad/misaki
- Sitio del mantenedor: https://boxock.com
