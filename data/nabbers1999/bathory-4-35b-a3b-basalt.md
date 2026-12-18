# Nabbers1999/Bathory-4-35B-A3B-Basalt

## Resumen

Bathory-4-35B-A3B-Basalt es una cuantizacion empaquetada en formato Basalt del modelo Bathory-4-35B-A3B, publicado por el usuario Nabbers1999. El modelo base es un derivado de Qwen 4 35B A3B, una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del identificador. La cuantizacion se distribuye en dos paquetes, NVFP4 y MXFP8, y se combina con el modelo RadixArk/Qwen4-35B-A3B-Dflash2, presumiblemente para habilitar decodificacion especulativa o aceleracion de inferencia.

La relevancia de esta ficha es acotada: se trata de una cuantizacion comunitaria con cero descargas y cero likes en el momento de la consulta, publicada en diciembre de 2026, sin model card tecnica detallada ni resultados de benchmarks. El autor afirma que Basalt es "la forma mas rapida actual de ejecutar Qwen 4 35B A3B y sus derivados", pero no aporta mediciones que respalden la afirmacion. La licencia declarada es Apache 2.0 y el unico idioma soportado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun la nomenclatura 35B-A3B del modelo base; detalles internos no disponibles |
| Parametros totales | 35.000 millones (segun identificador) |
| Parametros activos | 3.000 millones (segun identificador) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 y MXFP8 (dos paquetes Basalt) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (packs NVFP4 y MXFP8); no se indica si incluye safetensors o GGUF |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Bathory-4-35B-A3B ni de Qwen 4 35B A3B. El identificador sugiere una arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos por token, pero no se confirma en la model card. Tampoco se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion declarada por el autor es el formato Basalt, presentado como la via mas rapida para ejecutar Qwen 4 35B A3B y derivados. La cuantizacion se ofrece en dos variantes: NVFP4, que corresponde a un formato de coma flotante de 4 bits de NVIDIA, y MXFP8, un formato de coma flotante de 8 bits con escalado por bloque. Ademas, los paquetes se emparejan con RadixArk/Qwen4-35B-A3B-Dflash2, lo que sugiere el uso de un modelo auxiliar para decodificacion especulativa o draft, aunque la model card no lo explica.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base; no se documentan capacidades especificas.
- Razonamiento, codigo y matematicas: no disponible en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Aceleracion de inferencia mediante cuantizacion NVFP4/MXFP8 y posible decodificacion especulativa con Dflash2.

## Casos de uso

- Inferencia local acelerada en GPU NVIDIA: los paquetes NVFP4 estan pensados para aprovechar las unidades de coma flotante de 4 bits de las GPU Blackwell, reduciendo el ancho de banda de memoria frente a pesos en FP16 y aumentando el throughput en despliegues de un solo nodo.
- Servicio de generacion de texto en ingles con requisitos de latencia baja: al ser un MoE con 3.000 millones de parametros activos, el coste computacional por token es menor que el de un modelo denso de 35.000 millones, lo que lo hace adecuado para cargas interactivas.
- Evaluacion comparativa de formatos de cuantizacion: la disponibilidad de dos variantes (NVFP4 y MXFP8) permite medir el compromiso entre calidad y velocidad en un mismo modelo base.
- Prototipado de pipelines de decodificacion especulativa: el emparejamiento con Qwen4-35B-A3B-Dflash2 permite experimentar con modelos draft para reducir la latencia de generacion.
- Despliegue en entornos con VRAM limitada: la cuantizacion a 4 y 8 bits reduce el espacio de pesos respecto al modelo sin cuantizar, aunque no se publican cifras exactas de VRAM.
- Integracion en flujos de trabajo con ComfyUI: la model card incluye una imagen generada en ComfyUI, lo que sugiere uso en entornos creativos o de generacion visual asistida por texto, aunque no se detalla la integracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia teorica, 35.000 millones de parametros en NVFP4 (4 bits) ocuparian aproximadamente 17,5 GB solo en pesos, y en MXFP8 (8 bits) unos 35 GB, sin contar overhead de activaciones y KV cache.
- GPU recomendadas: no disponible. El formato NVFP4 requiere GPU con soporte nativo de FP4, como las de arquitectura Blackwell; MXFP8 requiere soporte de FP8.
- Cabe en GPU de consumo: no confirmado. En NVFP4, un modelo de 35.000 millones de parametros podria ajustarse en GPU de 24 GB solo con overhead minimo, pero no hay datos verificados.
- Opciones de despliegue: libreria Basalt (segun la etiqueta de la libreria). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El autor afirma que es la forma mas rapida de ejecutar el modelo, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bathory-4-35B-A3B-Basalt | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Bathory-4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | Hugging Face |
| Qwen 4 35B A3B | 35B totales / 3B activos | no disponible | no disponible | no disponible en la informacion |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa. La unica diferencia documentada es el formato de cuantizacion Basalt (NVFP4/MXFP8) frente al modelo base sin cuantizar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay evaluacion de sesgos en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; al ser una cuantizacion agresiva a 4 bits (NVFP4), es esperable cierta degradacion de calidad respecto al modelo original, pero no se aportan mediciones.
- Limitaciones de contexto o idioma: solo ingles; longitud de contexto no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo base Bathory-4-35B-A3B y de Qwen 4 35B A3B no se detalla, por lo que conviene verificarla antes de produccion.
- Caveats para produccion: modelo con cero descargas y cero likes, publicado por un autor comunitario sin documentacion tecnica; no hay benchmarks, ni ficha de arquitectura, ni garantias de soporte. El formato Basalt es una libreria especifica que puede limitar la portabilidad frente a GGUF o safetensors.
- La model card no incluye informacion sobre el pipeline, el tokenizador ni la plantilla de chat.

## Enlaces

- Hugging Face: https://huggingface.co/Nabbers1999/Bathory-4-35B-A3B-Basalt
- Modelo base: https://huggingface.co/Nabbers1999/Bathory-4-35B-A3B
- Modelo auxiliar Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
