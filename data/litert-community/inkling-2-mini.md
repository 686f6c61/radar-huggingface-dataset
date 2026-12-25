# litert-community/Inkling-2-Mini

## Resumen

Inkling-2-Mini es un modelo multimodal de tipo vision-language con arquitectura MoE (mixture of experts) desarrollado originalmente por Thinking Machines (`thinkingmachines/Inkling-2-Mini`) y distribuido en este repositorio como conversion cuantizada a LiteRT-LM por la comunidad `litert-community`. LiteRT-LM es el runtime de Google orientado a ejecucion de modelos de lenguaje en dispositivo propio (on-device), de modo que esta publicacion convierte al modelo base en artefactos ejecutables sobre GPU y CPU locales, sin depender de servidores remotos.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE multimodal de forma local en hardware de consumo o estaciones de trabajo. Se ofrecen archivos especificos para GPU (cuantizacion mixta int4, con y sin fusion de operadores MoE) y para CPU (int8), con tamanos que van de 19,91 GB a 27,74 GB. En un Apple M4 Max con 128 GB el modelo alcanza 43,40 tok/s de decodificacion en GPU usando el archivo con operadores MoE fusionados y la version nightly del runtime.

El modelo esta etiquetado como `image-text-to-text`, soporta entrada de texto e imagen, y se publica bajo licencia Apache 2.0. No se dispone de datos sobre numero de parametros, longitud de contexto detallada ni composicion de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), multimodal vision-language |
| Parametros totales | No disponible |
| Parametros activos | No disponible (es MoE, pero no se detalla cuantos expertos se activan ni su tamano) |
| Longitud de contexto | No disponible (el benchmark documentado usa prompt de 1.024 tokens y 256 tokens generados) |
| Tipos de cuantizacion | int4 mixto (GPU, con y sin fusion de operadores MoE), int8 (CPU) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM). Tamanos de archivo: 19,91 GB (int4 mixto GPU fusionado y no fusionado), 20,17 GB (int4 mixto GPU antiguo), 27,74 GB (int8 CPU) |

## Arquitectura y entrenamiento

El modelo base es `thinkingmachines/Inkling-2-Mini`, un modelo que combina arquitectura MoE con capacidad multimodal de vision-lenguaje segun las etiquetas del repositorio (`moe`, `multimodal`, `vision-language`). No se proporciona informacion sobre el numero total de parametros, la composicion del dataset de entrenamiento, los tokens procesados ni si se aplicaron tecnicas de RLHF, DPO o similares. Tampoco se detalla el mecanismo de atencion ni si existe alguna innovacion concreta como atencion lineal o decodificacion especulativa.

La contribucion de este repositorio no es el entrenamiento sino la conversion y cuantizacion a LiteRT-LM, pensada para ejecucion en dispositivo. Se generan cuatro variantes de peso: dos archivos GPU con int4 mixto y fusion de operadores MoE (identicos en tamano, 19,91 GB), un archivo GPU int4 mixto antiguo de 20,17 GB y un archivo CPU int8 de 27,74 GB. La fusion de operadores MoE reduce el tiempo de decodificacion: segun el autor, la variante fusionada alcanzo 43,40 tok/s frente a los 8,81 tok/s del archivo GPU antiguo con la version nightly del runtime.

## Capacidades

- Generacion de texto e inferencia sobre imagenes (pipeline `image-text-to-text`).
- Descripcion de imagenes: el ejemplo de la model card muestra una descripcion detallada de una fotografia con identificacion de sujeto, postura y entorno.
- Capacidad multimodal con procesamiento conjunto de imagen y texto como entrada.
- Arquitectura MoE, que en teoria permite mayor eficiencia computacional por token al activar solo un subconjunto de expertos, aunque no se detalla el ratio de activacion.
- Ejecucion local en GPU y CPU mediante LiteRT-LM, con backend especifico de vision (`--vision-backend gpu` o `cpu`).
- Modo de pensamiento interno visible: en el ejemplo con `litert-lm` 0.21.0 la salida incluye una seccion entre etiquetas think antes de la respuesta final.
- Soporte de imagenes adjuntas mediante el parametro `--attachment` del CLI.
- No se documenta soporte explicito de tool calling, function calling, agentes o capacidades de audio en la informacion disponible.

## Casos de uso

- Descripcion y etiquetado de imagenes en local: el modelo procesa imagenes con un prompt de texto y genera descripciones detalladas sin enviar datos a un servidor, lo que resulta adecuado para entornos con requisitos de privacidad.
- Asistentes de accesibilidad sobre dispositivo: al ejecutarse en hardware local (GPU de Apple Silicon o CPU de escritorio), puede integrarse en aplicaciones que describan contenido visual a usuarios con discapacidad visual sin conexion a red.
- Analisis de imagen en estaciones de trabajo con GPU: con 19,91 GB de pesos en int4 mixto y un rendimiento documentado de 43,40 tok/s en una M4 Max, es viable para tareas interactivas de vision-lenguaje sobre hardware de gama alta para consumo.
- Procesamiento por lotes de imagenes en CPU con el archivo int8: aunque mas lento, el archivo de 27,74 GB permite ejecucion sin GPU para tareas donde no se requiere baja latencia.
- Prototipado de aplicaciones edge/multimodales: LiteRT-LM esta orientado a despliegue en dispositivo, por lo que sirve para desarrollar prototipos de aplicaciones moviles o integrados antes de portar a otra runtime.
- Investigacion sobre cuantizacion MoE: las cuatro variantes con distintos esquemas (int4 fusionado, int4 no fusionado, int4 antiguo, int8) permiten comparar la degradacion de calidad y el rendimiento entre esquemas de cuantizacion.
- Evaluacion de modelos multimodales en entornos offline: util en escenarios de campo o laboratorio sin acceso a internet donde se requiere analisis visual con un modelo generativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, benchmarks multimodales) en la informacion disponible. La model card solo reporta mediciones de velocidad de inferencia:

| Metrica | Valor | Contexto |
|---|---|---|
| Decodificacion en GPU | 43,40 tok/s | Apple M4 Max 128 GB, macOS 27.0, prompt de 1.024 tokens, 256 generados, archivo fused MoE-op, `litert-lm-nightly` 0.21.0.dev20261213 |
| Decodificacion en GPU | 36,75 tok/s | Mismas condiciones, archivo fused MoE-op, `litert-lm` 0.21.0 |
| Decodificacion en GPU | 8,81 tok/s | Mismas condiciones, archivo GPU antiguo, nightly del 2026-12-15 |
| Uso de disco con caches | 36,8-36,9 GB | Archivos MoE-op GPU y sus caches |
| Uso de disco con caches | 34,46 GB | Archivo GPU antiguo y sus caches |
| Uso de disco con caches | 54,77 GB | Archivo int8 CPU y sus caches |

No se proporcionan datos de calidad (tasas de acierto, perplexity) ni comparativa con otros modelos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 20 GB para las variantes GPU int4 mixto y unos 28 GB para la variante CPU int8, mas el espacio de trabajo y las caches.
- GPU recomendadas: Apple Silicon (M4 Max con 128 GB verificado en la model card). No se documentan GPUs NVIDIA ni AMD, ya que el runtime LiteRT-LM en este caso usa backend GPU de Apple (aparece el mensaje `AGX: exceeded compiled variants footprint limit` en stderr con la version nightly).
- Cabe en GPU de consumo de gama alta: si, en equipos Apple Silicon de gama alta con memoria unificada suficiente (necesario al menos ~20 GB para pesos mas margen). No hay datos sobre RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: LiteRT-LM (`litert-lm` 0.21.0 o `litert-lm-nightly` 0.21.0.dev20261213, Python 3.11+ para GPU; `litert-lm` 0.19.2 para el archivo int8 CPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 43,40 tok/s (optimo, nightly, archivo fusionado), 36,75 tok/s (estable 0.21.0) y 8,81 tok/s (archivo antiguo) en Apple M4 Max.
- Advertencia de compatibilidad: con `litert-lm` 0.20.1 el archivo MoE-op GPU responde solo con caracteres `!`, segun la model card.
- Espacio en disco: los pesos mas caches requieren entre ~34 y ~55 GB segun el archivo.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. No se documentan parametros, contexto ni calidad de otros modelos de la misma categoria, por lo que la comparativa no esta disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini (LiteRT-LM) | No disponible | No disponible | 43,40 tok/s GPU (M4 Max) | Apache 2.0 | Hugging Face (litert-community) |
| Modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; cabe esperar los habituales de modelos generativos entrenados sobre datos web, pero no hay datos especificos.
- Riesgo de alucinacion: no se cuantifica. En el ejemplo de la model card el modelo describe la imagen dentro de la imagen y elude los bordes negros de la imagen con relleno cuadrado, lo que muestra cierta sensibilidad al formato de entrada.
- Limitaciones de contexto o idioma: no se especifican lenguajes soportados ni la longitud maxima de contexto; los unicos datos de rendimiento son con prompts de 1.024 tokens.
- Compatibilidad de versiones del runtime: con `litert-lm` 0.20.1 el archivo GPU fusionado falla devolviendo solo caracteres `!`. Es necesario usar 0.21.0 o superior (o la nightly) para los archivos MoE-op.
- Mensajes de error en stderr: la version nightly imprime `AGX: exceeded compiled variants footprint limit` en stderr aunque la ejecucion termine con codigo 0; conviene no tratar cualquier salida en stderr como fallo.
- Consumo de disco: los archivos con caches ocupan entre 34,46 GB y 54,77 GB, considerable para equipos con almacenamiento limitado.
- Restricciones de licencia: el modelo se publica bajo Apache 2.0, que permite uso comercial; sin embargo, no se aclaran condiciones adicionales del modelo base original `thinkingmachines/Inkling-2-Mini` en esta ficha.
- No se documenta soporte de tool calling ni de agentes, por lo que no conviene asumir estas capacidades en produccion sin verificacion previa.
- La informacion de parametros y arquitectura es incompleta; cualquier decision de despliegue deberia contrastarse con la model card del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/Inkling-2-Mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Archivo GPU int4 fusionado: https://huggingface.co/litert-community/Inkling-2-Mini/blob/main/Inkling-2-Mini_mixed_int4_moe_fused_gpu.litertlm
- Archivo GPU int4 MoE-op: https://huggingface.co/litert-community/Inkling-2-Mini/blob/main/Inkling-2-Mini_mixed_int4_moe_gpu.litertlm
- Archivo GPU int4 antiguo: https://huggingface.co/litert-community/Inkling-2-Mini/blob/main/Inkling-2-Mini_mixed_int4_gpu.litertlm
- Archivo CPU int8: https://huggingface.co/litert-community/Inkling-2-Mini/blob/main/Inkling-2-Mini_int8.litertlm
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
