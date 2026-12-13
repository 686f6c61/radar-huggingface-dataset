# Jundot/Inkling-2-Mini-oQ2h-mtp

## Resumen

Inkling-2-Mini-oQ2h-mtp es una cuantización de precisión mixta en formato oQh trellis del modelo thinkingmachines/Inkling-2-Mini, un modelo multimodal de mezcla de expertos (MoE) con bucle de capas. Lo publica Jundot, autor de la herramienta de cuantización oQ, y está pensado para ejecutarse en oMLX 0.8.6rc2 o superior sobre hardware Apple. El checkpoint incluye el modelo de lenguaje, el codificador de visión y un borrador DSpark empaquetado en `mtp.safetensors` para decodificación especulativa.

El modelo base es un MoE multimodal con 26.400 millones de parámetros totales y 3.400 millones activos, donde las 12 capas centrales se ejecutan tres veces por token. Acepta entradas de texto e imagen con una ventana de contexto de hasta 1 millón de tokens. Esta versión cuantizada reduce el peso a 3,194 bits por peso de media, con un tamaño de almacenamiento de 10,663 GB (9,931 GiB) y un repositorio de 10,7 GB.

La relevancia de esta ficha reside en que permite ejecutar un modelo multimodal de 26B parámetros en equipos con memoria unificada modesta, manteniendo una divergencia KL respecto al modelo BF16 notablemente baja: 0,0543 en el conjunto Aya y 0,00511 en código para el nivel oQ2. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con bucle de capas (looped), transformer; 12 capas centrales ejecutadas tres veces por token |
| Parametros totales | 26.400 millones (26,707B lógicos en el checkpoint) |
| Parametros activos | 3.400 millones |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantizacion | oQh trellis de precisión mixta (2, 2,5 y 3 bits), afín 8 bits grupo 64, BF16 y FP32 en algunas capas; media efectiva de 3,194 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (oQh trellis v2), con `mtp.safetensors` para el borrador especulativo |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con un diseño de bucle: las 12 capas intermedias se reutilizan tres veces por cada token, lo que aumenta la profundidad efectiva sin incrementar el número de parámetros. Combina un modelo de lenguaje de 26,388B parámetros lógicos con un codificador de visión de 0,318B. El checkpoint incluye además un borrador DSpark que oMLX Lightning MTP emplea para decodificación especulativa, lo que acelera la generación al proponer tokens que el modelo principal verifica.

Esta versión concreta no reentrena el modelo, sino que aplica cuantización de precisión mixta con el planificador de oQ, que asigna bits por tensor. El formato oQh almacena la mayoría de los pesos como códigos trellis en lugar de niveles equiespaciados, lo que conserva más calidad por bit. La distribución resultante es: 26,714% de los pesos lógicos en trellis de 2 bits, 45,796% en 2,5 bits, 19,082% en 3 bits, 5,887% en afín de 8 bits, 2,387% en BF16 y 0,133% en FP32. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imágenes: el pipeline es image-text-to-text e incluye codificador de visión.
- Comprensión de contexto largo, hasta 1M tokens.
- Decodificación especulativa mediante el borrador DSpark incluido en `mtp.safetensors`, compatible con oMLX Lightning MTP.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento con etiquetas think: la model card no lo detalla para esta cuantización; el nombre del modelo base sugiere capacidades de razonamiento, pero no se confirma.

## Casos de uso

- Asistente multimodal local en Mac: el modelo acepta texto e imagen y cabe en memoria unificada de equipos Apple gracias a sus 9,931 GiB de pesos, lo que permite desplegar un asistente que describe imágenes y responde preguntas sobre ellas sin conexión.
- Análisis de documentos extensos: con 1M tokens de contexto, se pueden procesar informes, expedientes o bases de código completas en una sola pasada, manteniendo coherencia entre secciones.
- Generación y revisión de código: el checkpoint mantiene una divergencia KL de 0,00511 en el conjunto de 64 documentos Python, lo que indica que la cuantización preserva bien el comportamiento en código; útil para autocompletado y revisión en entornos locales.
- Prototipado de agentes con decodificación especulativa: el borrador DSpark integrado permite acelerar la generación en oMLX, adecuado para bucles de razonamiento multi-paso donde la latencia importa.
- Investigación sobre cuantización: sirve como caso de estudio para comparar oQe frente a oQh en términos de divergencia KL y tamaño, con datos publicados por nivel de cuantización.
- Despliegue en estaciones de trabajo con memoria unificada: al ser un formato MLX, se integra en flujos de trabajo de desarrollo en macOS sin necesidad de GPUs dedicadas.
- Evaluación de modelos MoE con bucle: permite estudiar el comportamiento de arquitecturas con capas reutilizadas en tareas multimodales y de contexto largo.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estándar como MMLU, HumanEval o GSM8K. Sí incluye métricas de fidelidad de la cuantización frente al modelo BF16, medidas como divergencia KL (menor es mejor):

| Nivel | Tamano oQe / oQh | KL Aya oQe -> oQh | KL Codigo oQe -> oQh |
|---|---|---|---|
| oQ2 | 9,46 GB / 9,39 GB | 0,24 -> 0,0543 (-77%) | 0,0201 -> 0,00511 (-75%) |
| oQ3 | 12,40 GB / 12,33 GB | 0,0413 -> 0,0158 (-62%) | 0,00415 -> 0,00172 (-59%) |
| oQ4 | 15,58 GB / 15,46 GB | 0,00486 -> 0,00371 (-24%) | 0,00065 -> 0,00058 (-11%) |

El conjunto Aya consta de 304 documentos en 7 idiomas y el de código de 64 documentos Python, ambos con el modo de razonamiento desactivado. Los tamaños excluyen el codificador de visión y el borrador DSpark. No se han publicado resultados de benchmarks de capacidad en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 10,7 GB para los pesos en disco; en ejecución se suma la caché KV, que con contexto de 1M tokens puede ser muy elevada.
- Hardware objetivo: equipos Apple Silicon con memoria unificada; el formato MLX no está pensado para GPUs NVIDIA.
- Cabe en equipos consumer con 16 GB de memoria unificada o superior, siempre que se limite la longitud de contexto para controlar la caché KV.
- Motor de despliegue: exclusivamente oMLX 0.8.6rc2 o superior; versiones anteriores no pueden cargar el formato oQh trellis v2.
- Latencia y throughput: la model card indica que la decodificación es unos pocos por ciento más lenta que el formato oQe; no se publican cifras absolutas de tokens por segundo.
- El borrador DSpark permite decodificación especulativa en oMLX Lightning MTP, lo que puede compensar parte de la sobrecarga del formato.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-oQ2h-mtp | 26,4B / 3,4B | 1M | Apache 2.0 | MLX oQh trellis | Cuantización de 3,194 bits/peso, requiere oMLX |
| thinkingmachines/Inkling-2-Mini (BF16) | 26,4B / 3,4B | 1M | Apache 2.0 | Safetensors BF16 | Modelo de referencia; mayor tamaño y calidad completa |
| Inkling-2-Mini en oQe (mismo autor) | 26,4B / 3,4B | 1M | Apache 2.0 | MLX estándar | Compatible con cualquier motor MLX; KL algo peor a igual tamaño |

No se dispone de datos de benchmarks de capacidad para comparar el rendimiento absoluto con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Dependencia estricta de oMLX 0.8.6rc2 o superior; no es cargable en otros motores MLX ni en llama.cpp, vLLM o TGI.
- La cuantización a 3,194 bits/peso introduce degradación respecto al BF16, cuantificada en la divergencia KL publicada; en tareas sensibles conviene evaluar el nivel oQ3 u oQ4.
- La decodificación es unos pocos por ciento más lenta que el formato oQe a igual nivel.
- La caché KV para contextos cercanos a 1M tokens puede superar con creces la memoria de muchos equipos, lo que limita el contexto práctico.
- No se detallan los idiomas soportados ni los sesgos conocidos del modelo base.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones específicas de fiabilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Jundot/Inkling-2-Mini-oQ2h-mtp)
- [Modelo base](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- [Repositorio oMLX](https://github.com/jundot/omlx)
- [Última release de oMLX](https://github.com/jundot/omlx/releases/latest)
- [Pull request del formato oQh trellis](https://github.com/jundot/omlx/pull/6211)
- [Licencia Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)
