# litert-community/Inkling-2-Mini

## Resumen

Inkling-2-Mini es un modelo multimodal (texto e imagen) de arquitectura MoE desarrollado por Thinking Machines y distribuido en este repositorio como conversión cuantizada a LiteRT-LM, el runtime de Google AI Edge para ejecución local en dispositivos. El problema que resuelve es ofrecer razonamiento con modo de pensamiento y capacidad de visión en hardware de consumo, sin depender de servicios en la nube.

Esta conversión proporciona cuatro artefactos `.litertlm` con distintos compromisos de cuantización y longitud de contexto: dos variantes `w4b32` multimodales (4K y 64K tokens) para GPU de Mac, una variante `mixed_int4_moe_fused` para LiteRT-LM 0.21.0 y una variante `int8` para CPU. La model card reporta métricas medidas en un Apple M4 Max: 669,7 tokens/s de prefill y 43,8 tokens/s de decode con la variante de 4K, con un pico de memoria de 17,4 GB.

El modelo es relevante ahora porque combina tres tendencias simultáneas: arquitecturas MoE eficientes en parámetros activos, razonamiento explícito antes de responder y despliegue on-device con cuantización a 4 bits y encoder de visión integrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal, transformer con encoder de visión |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens (variante 4K) y 65.536 tokens (variante 64K) |
| Tipos de cuantizacion | w4b32 (4 bits, variantes multimodales), mixed int4 MoE fusionado (GPU), int8 (CPU) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`) |
| Pipeline | image-text-to-text |
| Biblioteca | litert-lm |
| Tamano del repositorio | 122,4 GB |
| Tamano de cada variante | 17,34 GB (4K), 17,35 GB (64K), 19,91 GB (mixed int4 GPU), 27,74 GB (int8 CPU) |
| Modelo base | thinkingmachines/Inkling-2-Mini |

## Arquitectura y entrenamiento

La model card indica que el modelo sigue una arquitectura MoE y que es multimodal: procesa texto e imágenes mediante un encoder de visión integrado. Las variantes cuantizadas emplean esquemas distintos según el destino de ejecución: `w4b32` para GPU de Mac, `mixed_int4` con fusión de capas MoE para la versión estable del runtime, e `int8` para CPU. No se han publicado en la información disponible los detalles del dataset de entrenamiento, el número de tokens, ni si se aplicaron técnicas de RLHF o DPO. El modelo base es `thinkingmachines/Inkling-2-Mini`, cuyas especificaciones completas no se detallan en esta ficha.

La innovación técnica destacable del modelo base es el modo de razonamiento: el modelo genera una cadena de pensamiento antes de la respuesta, delimitada por etiquetas think en la salida. La model card advierte que `--thinking false` acorta el razonamiento pero no lo elimina por completo, lo que indica que el modelo está entrenado para producir siempre algún grado de cadena de pensamiento. Además, soporta llamada a herramientas (tool calling) y es compatible con conversaciones multi-turno mediante la API de Python del runtime.

En el plano de la inferencia, el runtime LiteRT-LM permite separar el backend de texto del backend de visión, de modo que ambos pueden ejecutarse en GPU. El procesamiento de imágenes respeta la relación de aspecto original sin necesidad de relleno cuadrado, y cada imagen consume hasta 576 tokens del contexto; el runtime escala la imagen para ajustarse a ese presupuesto.

## Capacidades

- Generación de texto en modo conversacional multi-turno.
- Capacidad de visión: descripción y análisis de imágenes mediante entrada de tipo `image` junto con texto.
- Razonamiento con modo de pensamiento explícito antes de responder, con distintos niveles de esfuerzo configurable.
- Llamada a herramientas (tool calling).
- Razonamiento multi-paso orientado a tareas de agente.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Conversión directa a LiteRT-LM para ejecución local en dispositivos.

## Casos de uso

- Asistente de accesibilidad on-device: el modelo puede describir fotografías y documentos en local, sin enviar imágenes a un servidor, gracias al encoder de visión integrado y a la licencia Apache 2.0.
- Automatización de atención al cliente en kioscos o aplicaciones de escritorio: con la variante de 64K tokens puede mantener conversaciones multi-turno largas y consultar herramientas internas vía tool calling.
- Análisis de documentos legales o contractuales en local: la variante de 64K permite introducir textos del orden de 8.000 tokens, como demuestra el ejemplo de la model card con la licencia GPL 3.0, y resumirlos sin salida a Internet.
- Agente de escritorio con visión de pantalla: el modelo puede recibir capturas de pantalla como imágenes y ejecutar razonamiento multi-paso con llamada a herramientas para automatizar flujos de trabajo locales.
- Clasificación y extracción de información de facturas, tickets o formularios escaneados: el pipeline `image-text-to-text` admite entrada de imagen y texto en el mismo mensaje, adecuado para extracción estructurada.
- Prototipado de agentes de razonamiento en Python: la API `litert_lm.Engine` expone conversaciones con canales de pensamiento, permitiendo inspeccionar el razonamiento antes de la respuesta final para tareas de investigación.
- Procesamiento de imágenes en macOS con GPU Metal: la variante `w4b32` de 4K está validada en Apple M4 Max con 128 GB, útil para aplicaciones de escritorio que requieran baja latencia y privacidad.

## Benchmarks y rendimiento

La model card reporta mediciones de velocidad y memoria en Apple M4 Max (GPU Metal, macOS 27.0, 128 GB), con un prompt de 1.024 tokens y 256 tokens generados, con las cachés ya preparadas:

| Variante | Contexto (tokens) | Prefill | Primer token | Decode | Pico de memoria |
|---|---:|---:|---:|---:|---:|
| 4K | 4.096 | 669,7 tok/s | 1,55 s | 43,8 tok/s | 17,4 GB |
| 64K | 65.536 | 420,4 tok/s | 2,46 s | 39,6 tok/s | 23,7 GB |

Con una imagen, la variante 4K alcanzó un pico de 17,9 GB de memoria. La primera ejecución escribe cachés de 15,6 GB junto a cada archivo. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Memoria para la variante 4K en GPU: pico de 17,4 GB sin imagen y 17,9 GB con imagen, incluyendo pesos, cachés KV y buffers de trabajo.
- Memoria para la variante 64K en GPU: pico de 23,7 GB.
- Espacio en disco: aproximadamente el tamaño de cada archivo más 15,6 GB de cachés generadas en la primera ejecución (17,34 GB para el 4K, sumando unos 33 GB en total).
- Hardware validado: Apple M4 Max con 128 GB y GPU Metal. Un Mac con menos memoria no fue probado según la model card.
- CPU: la variante `int8` (27,74 GB) está pensada para ejecución en CPU de ordenador, aunque no se reportan métricas de rendimiento para ese backend.
- Runtime: `litert-lm-nightly` 0.22.0.dev20261221, que requiere Python 3.11 o superior, para las variantes 4K y 64K. Para la variante `mixed_int4_moe_fused_gpu` se usa LiteRT-LM 0.21.0.
- Opciones de despliegue: LiteRT-LM (CLI `litert-lm run` o API Python `litert_lm.Engine`) con backends GPU o CPU y backend de visión independiente. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Aviso conocido: en stderr puede aparecer `AGX: exceeded compiled variants footprint limit`; las ejecuciones afectadas siguieron respondiendo y salieron con código 0. Además, en la nightly, si se pasa un nombre de archivo sin ruta (`./` o ruta completa), no se reutilizan las cachés GPU y se reconstruyen los programas y pesos en cada arranque.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. Como referencia, el propio repositorio compara sus cuatro variantes cuantizadas entre sí:

| Variante | Backend | Tamano | Contexto | Runtime |
|---|---|---:|---:|---|
| w4b32 multimodal 4K | GPU de Mac | 17,34 GB | 4.096 | litert-lm-nightly 0.22.0.dev20261221 |
| w4b32 multimodal 64K | GPU de Mac | 17,35 GB | 65.536 | litert-lm-nightly 0.22.0.dev20261221 |
| mixed_int4 MoE fusionado | GPU de Mac | 19,91 GB | no disponible | LiteRT-LM 0.21.0 |
| int8 | CPU | 27,74 GB | no disponible | LiteRT-LM (versión no especificada) |

La model card advierte que la variante de 64K es más lenta que la de 4K incluso con prompts cortos, por lo que la elección entre ambas depende de si el caso de uso necesita más de 4.096 tokens para prompt, imágenes, pensamiento y respuesta combinados.

## Limitaciones y advertencias

- El modo de pensamiento no se puede desactivar por completo: según la model card, el nivel más bajo de esfuerzo de pensamiento no elimina el razonamiento del todo y siempre aparece un bloque de pensamiento en la salida.
- La variante de 64K presenta mayor latencia incluso con prompts cortos (420,4 tok/s de prefill frente a 669,7 tok/s en la variante 4K).
- La validación de hardware se limita a Apple M4 Max con 128 GB; no se ha probado en Mac con menos memoria.
- Las métricas de rendimiento solo cubren el backend GPU Metal de macOS; no hay métricas publicadas para CPU ni para otros sistemas.
- El runtime está en estado nightly y puede presentar avisos en stderr como `AGX: exceeded compiled variants footprint limit`, además de reconstruir cachés GPU si la ruta del archivo no es precisa.
- Cada imagen consume hasta 576 tokens de contexto, lo que reduce drásticamente la ventana útil en la variante de 4K cuando se adjuntan varias imágenes.
- No se han publicado datos sobre sesgos, idiomas soportados ni riesgo de alucinación específicos de este modelo.
- La licencia es Apache 2.0, por lo que el uso comercial está permitido; no obstante, conviene revisar la licencia del modelo base `thinkingmachines/Inkling-2-Mini` y las condiciones de las dependencias del runtime.
- El repositorio ocupa 122,4 GB en total; descargar todas las variantes requiere espacio considerable en disco.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/Inkling-2-Mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Archivo w4b32 4K: https://huggingface.co/litert-community/Inkling-2-Mini/blob/main/Inkling-2-Mini_w4b32_multimodal_4k.litertlm
- Archivo w4b32 64K: https://huggingface.co/litert-community/Inkling-2-Mini/blob/main/Inkling-2-Mini_w4b32_multimodal_64k.litertlm
- Archivo mixed int4 GPU: https://huggingface.co/litert-community/Inkling-2-Mini/blob/main/Inkling-2-Mini_mixed_int4_moe_fused_gpu.litertlm
- Archivo int8 CPU: https://huggingface.co/litert-community/Inkling-2-Mini/blob/main/Inkling-2-Mini_int8.litertlm
- Imagen de ejemplo usada en la model card: https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/pipeline-cat-chonk.jpeg
