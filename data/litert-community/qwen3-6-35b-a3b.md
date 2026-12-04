# litert-community/Qwen3.6-35B-A3B

## Resumen

Qwen3.6-35B-A3B es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado por el equipo Qwen de Alibaba. Con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, el modelo esta disenado para ofrecer un equilibrio entre capacidad de razonamiento y eficiencia computacional. Esta ficha concreta documenta la conversion del modelo original al formato LiteRT-LM, realizada por la comunidad litert-community, orientada a la inferencia en dispositivos con aceleracion GPU via WebGPU y Metal, asi como en CPU.

La conversion a LiteRT-LM es relevante porque permite ejecutar un modelo de 35B parametros en hardware de consumo y estaciones de trabajo sin necesidad de infraestructura de servidor dedicada. Los archivos publicados emplean cuantizacion int8 en los expertos y capas lineales, con el router y el experto compartido en fp32, lo que reduce el peso a unos 36-43 GB segun la variante. El modelo soporta entrada de texto y, en las variantes VL, tambien imagenes, con una ventana de contexto de 4096 tokens.

La relevancia actual de esta ficha radica en que demuestra la viabilidad de desplegar modelos MoE de gran tamano en entornos locales con aceleracion grafica, un paso hacia la inferencia privada y de baja latencia fuera de la nube. No obstante, la informacion disponible sobre el modelo base (datos de entrenamiento, benchmarks, capacidades detalladas) es limitada en esta conversion, por lo que muchos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts (MoE) |
| Parametros totales | 35 mil millones (35B) |
| Parametros activos | aproximadamente 3 mil millones (3B) |
| Longitud de contexto | 4096 tokens (en los archivos LiteRT-LM) |
| Tipos de cuantizacion | int8 por canal en expertos y capas lineales; router, gate del experto compartido y tabla de tokens en fp32; variantes mixed int8 con expertos int8 y resto fp32; vision encoder fp16 con adaptador int8 |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | litertlm (LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura Transformer con Mixture of Experts, en la que cada token activa aproximadamente 3 mil millones de parametros de un total de 35 mil millones. Esta diseno reduce el coste computacional por token en comparacion con un modelo denso del mismo tamano, manteniendo una capacidad de representacion elevada. La conversion a LiteRT-LM preserva esta estructura MoE y aplica cuantizacion selectiva: los expertos y las capas lineales se cuantizan a int8 por canal, mientras que el router, la compuerta del experto compartido y la tabla de tokens permanecen en fp32 para preservar la precision en el enrutamiento.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La model card de la conversion se centra en los aspectos de despliegue y rendimiento, no en el entrenamiento. La innovacion tecnica destacable de esta ficha es la propia conversion a LiteRT-LM, que incluye variantes para GPU (WebGPU y Metal) y CPU, con soporte para decodificacion de texto e imagen. Se menciona que los pesos de normalizacion q/k de los archivos int8 para GPU coinciden con los del modelo fuente tras aplicar una permutacion de rotary parcial.

## Capacidades

- Generacion de texto y razonamiento: el modelo produce respuestas y muestra su proceso de pensamiento entre etiquetas think, segun se describe en la model card.
- Aritmetica basica: la model card demuestra la resolucion de sumas simples (17 + 25 = 42).
- Procesamiento de imagenes: las variantes VL aceptan una imagen de 512 x 512, que consume 256 de los 4096 tokens de contexto, y pueden responder preguntas sobre el contenido visual.
- Soporte multilingue: limitado al ingles segun la model card; no se documentan otros idiomas.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de pensamiento (thinking): si, el modelo imprime su pensamiento entre etiquetas think antes de la respuesta final.
- Capacidades de audio: no disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo: el modelo puede ejecutarse en un Apple M4 Max con 128 GB mediante LiteRT-LM y WebGPU, con 81.574 tok/s de decodificacion y 1.493 tok/s de prefill, adecuado para prototipado y desarrollo sin dependencia de la nube.
- Asistente de razonamiento con visualizacion del pensamiento: gracias a la salida de etiquetas think, es util en entornos educativos o de depuracion donde se quiere inspeccionar el razonamiento del modelo antes de la respuesta final.
- Procesamiento de imagenes en local: las variantes VL permiten clasificar o describir imagenes de 512 x 512 en el dispositivo, util para aplicaciones de privacidad donde la imagen no debe salir del equipo.
- Despliegue en CPU para entornos sin GPU: la variante mixed int8 para CPU permite ejecutar el modelo con 12 hilos de CPU, adecuado para servidores sin aceleracion grafica o para pruebas de integracion.
- Experimentacion con modelos MoE en hardware de consumo: investigadores pueden estudiar el comportamiento de un MoE de 35B en un equipo de sobremesa, con contextos de 4096 tokens, para tareas de analisis y evaluacion.
- Desarrollo de aplicaciones de texto con contexto medio: la ventana de 4096 tokens es suficiente para conversaciones multi-turno breves, resumenes de documentos cortos o generacion de respuestas en ingles.
- Pruebas de cuantizacion y rendimiento: los archivos publicados permiten comparar el rendimiento de distintas estrategias de cuantizacion (int8 completo frente a mixed int8) en GPU y CPU, util para ingenieros que evaluan compromisos entre precision y velocidad.

## Benchmarks y rendimiento

La model card proporciona datos de rendimiento medidos en un Apple M4 Max con 128 GB y LiteRT-LM 0.20.0, el 24 de noviembre de 2026. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Archivo | Runtime | Prefill (tok/s) | Decode (tok/s) | Memoria pico |
|---|---|---:|---:|---|
| qwen36_35b_a3b_int8_gpu_ekv4096.litertlm | LiteRT-LM 0.20.0, GPU (WebGPU) | 1.493,784 | 81,574 | no disponible |

## Requisitos de hardware

- VRAM estimada: los archivos ocupan entre 36,43 GB y 43,01 GB en disco; se requiere al menos esa cantidad de memoria unificada o VRAM para cargarlos, mas el overhead del runtime.
- GPU recomendadas: Apple M4 Max con 128 GB (medido); no se han probado otras GPU en la informacion proporcionada.
- Cabe en GPU de consumo: no se ha verificado en GPU de consumo como RTX 4090; el tamano de los archivos (36-43 GB) supera la VRAM de muchas GPU de consumo, aunque podria caber en modelos con 48 GB o mas.
- Opciones de despliegue: LiteRT-LM 0.20.0 (Python 3.10 o superior), con backends GPU (WebGPU en macOS, Metal compilado desde fuente) y CPU.
- Latencia y throughput: en Apple M4 Max con WebGPU, 81,574 tok/s de decodificacion y 1.493,784 tok/s de prefill para el archivo int8 GPU.
- Notas: en Metal es necesario usar los archivos con sufijo afp32; el archivo int8 GPU solicita activaciones fp16 y en Metal puede agotar el limite de 2048 tokens en el pensamiento. No se probo en telefonos ni en Android GPU/CPU ni en iOS.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada para establecer una comparativa rigurosa. Se indica "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; como todo modelo generativo, existe riesgo inherente.
- Limitaciones de contexto: la ventana se limita a 4096 tokens en los archivos LiteRT-LM; una imagen de 512 x 512 consume 256 tokens.
- Limitaciones de idioma: la model card solo declara soporte de ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe consultar la licencia del modelo base Qwen3.6-35B-A3B para condiciones adicionales.
- Caveats de produccion: la conversion solo se midio en un escritorio Apple M4 Max; no se probo en telefonos, Android ni iOS. LiteRT-LM 0.19.1 y 0.19.2 fallan en la operacion moe por rechazar SiLU. En Metal, el archivo int8 GPU puede agotar el limite de tokens en el pensamiento. La cuantizacion int8 puede afectar a la precision en comparacion con el modelo original en fp32.
- El modelo base no esta documentado en esta ficha; se desconoce su comportamiento en tareas complejas de razonamiento, codigo o matematicas.

## Enlaces

- Repositorio Hugging Face de la conversion: https://huggingface.co/litert-community/Qwen3.6-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
- Detalles tecnicos de la conversion: https://huggingface.co/litert-community/Qwen3.6-35B-A3B/blob/main/DETAILS.md
- Seccion de archivos GPU: https://huggingface.co/litert-community/Qwen3.6-35B-A3B/blob/main/DETAILS.md#gpu-files
- Seccion de precision: https://huggingface.co/litert-community/Qwen3.6-35B-A3B/blob/main/DETAILS.md#accuracy
- Seccion de compilacion del runtime: https://huggingface.co/litert-community/Qwen3.6-35B-A3B/blob/main/DETAILS.md#build-the-runtime
