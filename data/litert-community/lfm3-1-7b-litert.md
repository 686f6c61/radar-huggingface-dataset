# litert-community/LFM3-1.7B-LiteRT

## Resumen

LFM3-1.7B-LiteRT es una conversión del modelo de texto LFM3-1.7B de Liquid AI al formato LiteRT-LM (`.litertlm`), realizada por la comunidad litert-community mediante las herramientas litert-torch y litert-lm-builder 0.18.1. El objetivo es ejecutar un modelo conversacional de 1.730 millones de parámetros directamente en dispositivos móviles y de borde (smartphones, portátiles, NPU integradas), sin depender de servidores ni de aceleradores de sobremesa.

El modelo original es un transformer híbrido de 24 capas que combina 13 convoluciones cortas con compuerta, 5 capas de atención de ventana deslizante y 6 capas de atención global, con un vocabulario de 128.000 tokens y soporte para 16 idiomas. Por defecto razona en un bloque de etiquetas think antes de responder y emite las llamadas a herramientas en formato XML. Liquid AI no lo recomienda para programación agéntica ni para razonamiento multi-paso complejo.

La relevancia de esta conversión radica en el empaquetado: los ficheros pesan entre 1,44 GB (int4 mixto) y 1,80 GB (int8), incluyen firmas de prefill de 1 a 1.024 tokens y alcanzan 32,42 tokens/s de decodificación en la GPU de un Galaxy S26 tras un prefill de 1.024 tokens. Es una opción práctica para inferencia local en Android y en hardware con aceleración LiteRT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 24 capas (13 convoluciones cortas con compuerta, 5 de atención de ventana deslizante, 6 de atención global) |
| Parametros totales | 1,73 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | KV cache de 2.048 o 4.096 tokens según fichero; vocabulario de 128.000 tokens |
| Tipos de cuantizacion | int4 mixto (MLP gate y up en int4 por bloques de 32 pesos; resto en int8 por canal) e int8 por canal |
| Idiomas soportados | 16: en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | `.litertlm` (LiteRT-LM); el modelo base también se publica en GGUF, MLX, ONNX, FP8 y NVFP4 |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido de 24 capas que alterna convoluciones cortas con compuerta y dos variantes de atención: ventana deslizante y global. Este diseño reduce el coste de atención en secuencias largas y hace viable la inferencia en dispositivos con memoria limitada. El vocabulario es de 128.000 tokens y el modelo base se distribuye en float32, con variantes GGUF, MLX de 4 bits, ONNX, FP8 y NVFP4.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card de la conversión tampoco describe innovaciones de decodificación especulativa. Sí se documenta la configuración de muestreo empaquetada: top-k 50 con temperatura 0,1, siguiendo el ajuste "General" del modelo original pero sin su penalización por repetición. Los ficheros no declaran tipo de activación, por lo que en GPU LiteRT-LM los ejecuta con activaciones fp16.

## Capacidades

- Generación de texto conversacional multi-turno en 16 idiomas.
- Modo de razonamiento previo a la respuesta mediante etiquetas think, desactivable con `--thinking false`.
- Llamada a herramientas y funciones: el modelo escribe la llamada como texto en un formato XML propio que la aplicación interpreta y devuelve como mensaje `tool`.
- Soporte de agentes locales sencillos, con reservas: la model card del modelo fuente no lo recomienda para programación agéntica ni razonamiento multi-paso complejo.
- Ejecución en GPU y CPU del dispositivo mediante los backends de LiteRT-LM, además de paquetes AOT precompilados para NPU de Google Tensor G6 y Qualcomm SM8850.
- Firmas de prefill de 1.024, 256, 64, 16, 4 y 1 tokens, útiles para ajustar el coste de arranque en cada turno.

## Casos de uso

- Asistentes conversacionales integrados en aplicaciones Android: el fichero int4 mixto de 1,44 GB cabe en el almacenamiento de un teléfono y decodifica a más de 30 tokens/s en la GPU de un Galaxy S26, lo que permite respuestas interactivas sin conexión.
- Traducción y atención al cliente multilingüe: los 16 idiomas soportados cubren los mercados principales de Europa, Asia y Oriente Medio, y la ventana de 4.096 tokens permite conversaciones con historial amplio.
- Automatización de tareas locales con tool calling: el modelo emite llamadas XML que la app traduce a funciones del sistema (calendario, clima, ajustes del dispositivo), útil en asistentes de sistema operativo.
- Procesamiento de texto en el borde para privacidad: resumen y clasificación de documentos que no pueden salir del dispositivo, aprovechando la ejecución íntegramente local en CPU o NPU.
- Prototipado de agentes embebidos: con el modo think activado se pueden construir flujos de razonamiento corto para tareas de extracción de datos o respuestas condicionales, aceptando la latencia adicional del bloque de pensamiento.
- Evaluación de hardware y despliegue en NPU: los paquetes AOT para Tensor G6 y SM8850 permiten medir el rendimiento de modelos generativos en aceleradores móviles dentro de pipelines de validación de dispositivos.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval, GSM8K ni similares. Sí incluye métricas de inferencia medidas por el autor de la conversión:

| Metrica | Valor |
|---|---|
| Decodificacion en GPU de Galaxy S26 (int4 mixto, KV 2.048, prefill 1.024) | 32,42 tokens/s |
| Decodificacion en GPU de Galaxy S26 (int8, KV 2.048) | 28,86 tokens/s |
| Decodificacion en CPU de Galaxy S26 (int4 mixto) | 35,53 tokens/s |
| Decodificacion en CPU de Galaxy S26 (int8, KV 2.048) | 31,06 tokens/s |
| Decodificacion en GPU de Pixel 8a (int4 mixto, KV 4.096) | 15,13 tokens/s |
| Decodificacion en GPU de Pixel 8a (int4 mixto, KV 2.048) | 12,77 tokens/s |
| Coincidencia del token superior con el modelo fuente en fp32, GPU de Mac (int8) | 95,7 % de 2.682 posiciones |
| Coincidencia del token superior con el modelo fuente en fp32, GPU de Mac (int4 mixto) | 79,9 % de 2.682 posiciones |
| Coincidencia del token superior con el modelo fuente en fp32, CPU de Mac (int8) | 88,7 % |
| Coincidencia del token superior con el modelo fuente en fp32, CPU de Mac (int4 mixto) | 77,9 % |

## Requisitos de hardware

- VRAM o memoria unificada: 1,44 GB para los ficheros int4 mixtos y 1,80 GB para los int8, más el coste de activaciones fp16 en GPU.
- GPU de escritorio: cualquier GPU con al menos 2-3 GB de memoria libre puede ejecutar los ficheros; no se documentan pruebas en A100, H100 ni RTX 4090.
- GPU móviles verificadas: Galaxy S26 y Pixel 8a mediante el backend GPU de LiteRT-LM.
- CPU: los ficheros int4 mixtos decodifican más rápido que los int8 en el Galaxy S26 y respondieron correctamente a las 8 preguntas de control en todas las CPU probadas, mientras que los int8 fallaron en la rima.
- NPU: paquetes AOT precompilados para Google Tensor G6 y Qualcomm SM8850.
- Despliegue: herramienta de línea de comandos `litert-lm` (versión 0.18.1) o la API de Python `litert_lm`, con selección de backend GPU o CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: ver la tabla de benchmarks; el rendimiento depende del fichero, del backend y de la longitud de la caché KV elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-LiteRT | 1,73 mil millones | KV 2.048 o 4.096 | `.litertlm` | lfm1.0 | Conversión comunitaria para LiteRT-LM, con paquetes NPU AOT |
| LiquidAI/LFM3-1.7B | 1,73 mil millones | No disponible en la información proporcionada | Pesos originales | lfm1.0 | Modelo fuente en float32 |
| LiquidAI/LFM3-1.7B-GGUF | 1,73 mil millones | No disponible | GGUF | lfm1.0 | Variante para llama.cpp y ecosistema GGUF |
| LiquidAI/LFM3-1.7B-MLX-4bit | 1,73 mil millones | No disponible | MLX | lfm1.0 | Cuantización de 4 bits para Apple Silicon |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo fuente no está recomendado para programación agéntica ni para razonamiento multi-paso complejo; conviene limitar su uso a tareas conversacionales y de herramienta sencilla.
- La cuantización int4 mixta reduce la fidelidad frente al modelo original: la coincidencia del token superior baja al 79,9 % en GPU y al 77,9 % en CPU, frente al 95,7 % y 88,7 % de los ficheros int8.
- Los ficheros int8 en CPU mostraron peor calidad en las pruebas de control (fallo en la rima) y menor coincidencia con el modelo fuente que en GPU.
- La ventana de contexto efectiva está limitada por la caché KV empaquetada (2.048 o 4.096 tokens), muy por debajo de los 128.000 tokens del vocabulario; las secuencias más largas requieren elegir el fichero de 4.096 tokens.
- La licencia lfm1.0 está etiquetada como "other" en Hugging Face; es necesario revisar sus términos antes de un uso comercial, ya que la información disponible no detalla las restricciones.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad en la información disponible.
- El formato `.litertlm` está atado a LiteRT-LM 0.18.1; versiones distintas del runtime pueden no ser compatibles con los ficheros empaquetados.
- La gestión de conversaciones requiere una instancia de `Engine` por conversación, según las notas de limitaciones del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM3-1.7B-LiteRT
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- GGUF del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- MLX 4 bits del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-MLX-4bit
- ONNX del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-ONNX
- FP8 del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-FP8
- NVFP4 del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-NVFP4
- Licencia: https://huggingface.co/litert-community/LFM3-1.7B-LiteRT/blob/main/LICENSE
