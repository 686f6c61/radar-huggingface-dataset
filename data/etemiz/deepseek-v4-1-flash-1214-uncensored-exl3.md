# etemiz/DeepSeek-V4.1-Flash-1214-uncensored-EXL3

## Resumen

DeepSeek-V4.1-Flash-1214-uncensored-EXL3 es una cuantizacion EXL3 de 3,5 bits por peso (bpw) del modelo benthecarman/DeepSeek-V4.1-Flash-1214-uncensored, una variante "uncensored/abliterated" del DeepSeek-V4.1-Flash-1214. La ficha la publica el usuario etemiz y esta pensada para su uso con ExLlamaV3 y servidores compatibles como TabbyAPI. El pipeline declarado es image-text-to-text, por lo que el modelo base es multimodal (entrada de imagen y texto), con soporte de conversacion y de los idiomas ingles y chino.

El modelo base es un Mixture-of-Experts (MoE) de la familia DeepSeek-V4.1, con aproximadamente 126.118.300.498 parametros totales segun los metadatos del Hub. Se distribuye bajo licencia MIT. La cuantizacion reduce el backbone a 3,5 bpw en 41 shards (252,3 GB) e incluye una tabla Engram/PLE fija en FP8 de 202,8 GB, lo que eleva el repositorio a unos 455 GB.

Su relevancia practica es acotada: es un artefacto de cuantizacion reciente (creado en diciembre de 2026), sin descargas ni likes en el momento de la consulta, y requiere hardware de gama muy alta para cargar el backbone y la tabla Engram. Es util para quien necesite ejecutar un MoE multimodal grande con ExLlamaV3 en lugar de FP8 nativo, pero no es un modelo recomendable para entornos con VRAM limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (pipeline image-text-to-text); tipo exacto no disponible |
| Parametros totales | 126.118.300.498 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 3,5 bpw (codebook `mul1`, output scales `auto`, `-hb 6 -mb 4 -vb 6`); tabla Engram/PLE fija en FP8; existen GGUF UD-Q4_K_XL, UD-Q2_K_XL, UD-IQ2_XXS y UD-IQ1_M en un repo hermano |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, 41 shards de 8 GiB objetivo) + `ngram_embedding.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de la familia DeepSeek-V4.1, tal como indican las tags (`moe`, `deepseek`, `deepseek-v4.1`) y la arquitectura `deepseek_v41` que requiere ExLlamaV3. Se trata de una variante "uncensored" y "abliterated", es decir, con las capas de rechazo suprimidas mediante tecnicas de abliteration sobre el checkpoint original. El pipeline es image-text-to-text, lo que implica un componente de vision ademas del backbone de lenguaje, aunque no se detalla la arquitectura exacta de ese componente.

La cuantizacion se realizo con ExLlamaV3 1.7.4 directamente desde el checkpoint nativo (mezcla de FP8 y MXFP4 con escalado por bloques), usando `convert_model` con `-b 3.5 -hb 6 -mb 4 -vb 6 -cb mul1 --out_scales auto -cr 250 -cc 2048 -ss 8192`. El proceso genero 41 shards con 193.412 tensores indexados, calibracion de 250 filas por 2048 columnas y una tabla Engram/PLE completa en FP8 embebida en `ngram_embedding.safetensors` (202,8 GB). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversational).
- Procesamiento de imagen y texto combinados (image-text-to-text).
- Razonamiento y matematicas: no confirmado en la informacion disponible.
- Generacion de codigo: no confirmado en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a ingles y chino.
- Variante "uncensored/abliterated": genera contenido sin las capas de rechazo del modelo original, lo que amplia el rango de respuestas pero aumenta el riesgo de contenido inapropiado.
- Tabla Engram/PLE (probablemente un mecanismo de memoria o embedding extendido) integrada en el checkpoint.

## Casos de uso

- Inferencia local de un MoE multimodal grande con ExLlamaV3: cargar el directorio con `Model.from_config` o TabbyAPI para experimentar con un modelo de 126.000 millones de parametros cuantizado a 3,5 bpw, siempre que se disponga de suficiente VRAM y memoria de sistema.
- Investigacion sobre abliteration y seguridad: comparar las respuestas del modelo uncensored frente al DeepSeek-V4.1-Flash original para estudiar el efecto de la supresion de capas de rechazo.
- Analisis de imagen y texto en ingles o chino: usar el pipeline image-text-to-text para tareas de descripcion, extraccion de informacion o respuesta a preguntas sobre imagenes, dentro de las capacidades del componente de vision (no detalladas).
- Evaluacion de cuantizaciones EXL3 frente a GGUF: el repo hermano ofrece variantes UD-Q4_K_XL, UD-Q2_K_XL, UD-IQ2_XXS y UD-IQ1_M, lo que permite comparar calidad y velocidad entre formatos en el mismo modelo base.
- Prototipado de asistentes conversacionales sin filtros: para entornos de investigacion donde se requiera un modelo que no aplique rechazos por defecto, con la advertencia de que la licencia MIT no exime de responsabilidad sobre el contenido generado.
- Despliegue en servidores con TabbyAPI: el formato EXL3 es compatible con TabbyAPI, lo que facilita exponer el modelo como API compatible con OpenAI en infraestructura propia de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone EXL3 3,5 bpw ocupa 252,3 GB y la tabla Engram/PLE en FP8 ocupa 202,8 GB; el total del repositorio es de unos 455 GB, por lo que se requiere un sistema con al menos ~450 GB de memoria combinada (VRAM y RAM del sistema) para cargar el modelo completo.
- GPU recomendadas: no disponibles en la informacion; por el volumen de pesos, se necesitan configuraciones multi-GPU de gama alta (varias A100/H100 de 80 GB o equivalentes) o descarga parcial a memoria del sistema.
- Cabe en GPU de consumo: no; un unico RTX 4090 (24 GB) o similar es insuficiente para cargar el modelo completo.
- Opciones de despliegue: ExLlamaV3 (`Model.from_config`, `examples/chat.py`), TabbyAPI; para las variantes GGUF del repo hermano, llama.cpp, Ollama o servidores compatibles con GGUF.
- Latencia y throughput estimados: no disponibles.
- Nota: el modelo requiere una build de ExLlamaV3 con soporte para `deepseek_v41`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| etemiz/DeepSeek-V4.1-Flash-1214-uncensored-EXL3 | 126.118.300.498 | no disponible | EXL3 3,5 bpw (safetensors) | MIT | Hugging Face, 0 descargas |
| benthecarman/DeepSeek-V4.1-Flash-1214-uncensored | no disponible | no disponible | checkpoint nativo (FP8/MXFP4) | MIT | Hugging Face (modelo base) |
| etemiz/DeepSeek-V4.1-Flash-1214-uncensored-GGUF | no disponible | no disponible | GGUF UD-Q4_K_XL, UD-Q2_K_XL, UD-IQ2_XXS, UD-IQ1_M | MIT | Hugging Face (repo hermano) |

No se dispone de datos de rendimiento ni de contexto para comparar con alternativas de la misma categoria; las unicas alternativas documentadas son el modelo base y las cuantizaciones GGUF del mismo autor.

## Limitaciones y advertencias

- Modelo "uncensored/abliterated": las capas de rechazo han sido suprimidas, por lo que puede generar contenido inapropiado, danino o inexacto sin advertencias; no es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones; al ser una cuantizacion de 3,5 bpw, es previsible cierta perdida de calidad frente al checkpoint nativo, aunque no cuantificada.
- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano.
- Longitud de contexto no disponible; no se puede garantizar el manejo de conversaciones largas.
- Restricciones de licencia: MIT permite uso comercial, pero el autor no ofrece garantias y la responsabilidad sobre el contenido generado recae en el usuario.
- Requisitos de hardware muy elevados (~455 GB de repositorio); inviable en estaciones de trabajo convencionales.
- Artefacto reciente y sin traccion (0 descargas, 0 likes en el momento de la consulta); no hay validacion comunitaria del funcionamiento.
- Requiere una build especifica de ExLlamaV3 con soporte `deepseek_v41`; versiones antiguas no cargaran el modelo.
- La tabla Engram/PLE en FP8 (202,8 GB) domina el consumo de memoria y no se cuantiza a 3,5 bpw, lo que limita la reduccion real de requisitos.

## Enlaces

- Hugging Face (modelo EXL3): https://huggingface.co/etemiz/DeepSeek-V4.1-Flash-1214-uncensored-EXL3
- Modelo base: https://huggingface.co/benthecarman/DeepSeek-V4.1-Flash-1214-uncensored
- Cuantizaciones GGUF del mismo autor: https://huggingface.co/etemiz/DeepSeek-V4.1-Flash-1214-uncensored-GGUF
- Libreria ExLlamaV3: no disponible en la informacion proporcionada
