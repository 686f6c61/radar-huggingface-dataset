# eigensmith/Qwen3-8B-Base-NanoQuant-1bit-mixed-calib

## Resumen

Qwen3-8B-Base-NanoQuant-1bit-mixed-calib es una version cuantizada a 1 bit del modelo base Qwen/Qwen3-8B-Base, publicada por el usuario eigensmith en Hugging Face. La compresion se ha realizado con NanoQuant, la herramienta de cuantizacion de bajo bit de SamsungLabs (licencia Apache-2.0), en su ajuste de 1 bit, que produce una media de 0,99 bits por peso del decoder. Las capas de embeddings y la cabeza de salida se mantienen en 16 bits.

El modelo conserva la arquitectura original de Qwen3-8B-Base (transformador denso de aproximadamente 8.000 millones de parametros) pero reduce el peso en disco a 3,35 GB calculados a partir del numero de bits, lo que permite desplegarlo en hardware mucho mas modesto que el modelo sin cuantizar. La calibracion se hizo con una mezcla de GSM8K y WikiText (128 muestras de 2048 tokens, semilla 0).

Su relevancia radica en explorar los limites de la cuantizacion extrema a 1 bit sobre un modelo de 8B: los resultados publicados (GSM8K estricto 53,0 %, PIQA 62,5 %, perplejidad WikiText-2 de 15,96) muestran que la degradacion es notable pero el modelo sigue siendo funcional para tareas de razonamiento aritmetico y sentido comun basico. Es un experimento de investigacion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador denso (Qwen3-8B-Base), pesos del decoder cuantizados a 1 bit con NanoQuant |
| Parametros totales | Aproximadamente 8.000 millones (modelo base Qwen3-8B-Base); no disponible el recuento exacto tras cuantizar |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-8B-Base) |
| Tipos de cuantizacion | 1 bit en pesos del decoder (0,99 bits por peso de media); embeddings y cabeza de salida en 16 bits |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (carga mediante script load_nanoquant.py, no compatible con AutoModelForCausalLM) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint Qwen/Qwen3-8B-Base. No se ha entrenado desde cero ni se ha aplicado ajuste fino adicional: la transformacion consiste en comprimir los pesos del decoder con NanoQuant en su configuracion de 1 bit, manteniendo embeddings y cabeza de salida en 16 bits. El resultado son 3,35 GB de pesos calculados a partir de los recuentos de bits.

La calibracion de NanoQuant utilizo 128 muestras de 2048 tokens, mitad procedentes de GSM8K y mitad de WikiText, con semilla 0. Segun la model card, NanoQuant entrena sobre el split de entrenamiento de GSM8K en el formato de las preguntas de test, lo que puede introducir fuga de informacion en la evaluacion de GSM8K. El autor no documenta datos de entrenamiento adicionales, RLHF ni DPO.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen3-8B-Base.
- Razonamiento aritmetico de varios pasos: 53,0 % en GSM8K estricto y 53,1 % en flexible.
- Sentido comun y conocimiento basico: ARC-easy 41,7 %, ARC-challenge 26,3 %, PIQA 62,5 %.
- Modelado de lenguaje con perplejidad de 15,96 en WikiText-2 (ventanas de 2048 tokens).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre cuantizacion extrema: reproducir el experimento de NanoQuant a 1 bit sobre Qwen3-8B-Base para medir el compromiso entre tamano (3,35 GB) y calidad, comparando con las cifras publicadas (GSM8K 53,0 %, PIQA 62,5 %).
- Evaluacion de robustez de pipelines de cuantizacion: usar el modelo como caso de prueba para validar scripts de carga personalizados (load_nanoquant.py) y verificar que el flujo de inferencia funciona con pesos que no cargan via AutoModelForCausalLM.
- Razonamiento aritmetico de baja huella: dado que retiene un 53 % en GSM8K, puede servir para prototipos de resolucion de problemas matematicos escolares en entornos con VRAM muy limitada, asumiendo errores frecuentes.
- Generacion de texto en ingles para pruebas de concepto: con una perplejidad de 15,96 en WikiText-2, es viable para demos de generacion de texto en maquinas sin GPU de gama alta.
- Estudio de fuga de datos en calibracion: el uso de GSM8K como texto de calibracion permite analizar como afecta al rendimiento medido en ese mismo benchmark, util para disenar metodologias de evaluacion mas limpias.
- Referencia para comparativas de cuantizacion: sirve como punto de comparacion frente a cuantizaciones de 2, 4 u 8 bits del mismo Qwen3-8B-Base para decidir el nivel de compresion adecuado en un proyecto.

## Benchmarks y rendimiento

Evaluados con lm_eval 0.4.13: GSM8K con 5 ejemplos; ARC y PIQA sin ejemplos; exactitud normalizada sobre opciones. Perplejidad sobre el split de test de WikiText-2 en ventanas de 2048 tokens.

| Medida | Valor |
|---|---|
| GSM8K, estricto | 53,0 % |
| GSM8K, flexible | 53,1 % |
| ARC-easy | 41,7 % |
| ARC-challenge | 26,3 % |
| PIQA | 62,5 % |
| Perplejidad WikiText-2 (menor es mejor) | 15,96 |
| Tamano en GB (calculado por bits) | 3,35 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos ocupan 3,35 GB segun los recuentos de bits, a lo que hay que sumar el estado de la cache KV y los embeddings/cabeza en 16 bits.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado por el autor; por tamano de pesos (3,35 GB) seria compatible con GPUs de consumo con 8 GB o mas de VRAM, pero no hay datos de prueba oficiales.
- Opciones de despliegue: carga mediante el script load_nanoquant.py del repositorio y la libreria NanoQuant instalada desde GitHub (commit a9e0a43); requiere torch, transformers==4.51.3, safetensors y huggingface_hub. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-Base-NanoQuant-1bit-mixed-calib | ~8B (decoder a 0,99 bits/peso) | No disponible | GSM8K 53,0 %, PIQA 62,5 %, ppl WikiText-2 15,96 | Apache 2.0 | Hugging Face (eigensmith) |
| Qwen/Qwen3-8B-Base (original sin cuantizar) | ~8B | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3-8B-Base (4 u 8 bits) | ~8B | No disponible | No disponible en esta informacion | Apache 2.0 | No disponible en esta informacion |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que la comparativa de rendimiento queda limitada al modelo cuantizado.

## Limitaciones y advertencias

- Alta varianza entre semillas: repetir una configuracion con otra semilla movio GSM8K hasta 4,8 puntos y la media zero-shot hasta 5,7 puntos.
- Fuga de evaluacion: la calibracion con GSM8K (y el entrenamiento de NanoQuant sobre el) usa el split de entrenamiento de GSM8K en el formato de las preguntas de test, lo que puede inflar la puntuacion de GSM8K.
- No se guardaron las respuestas por pregunta; verificar una puntuacion exige repetir la evaluacion completa.
- Carga no estandar: AutoModelForCausalLM.from_pretrained no funciona; es obligatorio instalar NanoQuant desde GitHub y usar load_nanoquant.py.
- Solo ingles segun la model card.
- Degradacion esperable por la cuantizacion a 1 bit: ARC-challenge 26,3 % y perplejidad 15,96 indican una perdida notable de calidad frente al modelo sin cuantizar.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el codigo de NanoQuant debe instalarse desde el commit a9e0a43 de SamsungLabs, tambien Apache 2.0.
- Caveat de produccion: es un experimento con una unica semilla (`Seed 0`) y codigo de experimento en publicacion; no se recomienda su uso en sistemas productivos sin evaluacion propia.
- No se documentan capacidades de tool calling, agentes ni contexto largo verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eigensmith/Qwen3-8B-Base-NanoQuant-1bit-mixed-calib
- Repositorio NanoQuant (SamsungLabs): https://github.com/SamsungLabs/NanoQuant (commit a9e0a43)
- Codigo del experimento: https://github.com/eigensmith/bits-vs-brains (en publicacion; el enlace puede no estar activo todavia)
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Dataset de calibracion/evaluacion: https://huggingface.co/datasets/openai/gsm8k
