# experimentalmachines/SmolLM2-135M-Instruct-ExecuTorch

## Resumen

SmolLM2-135M-Instruct-ExecuTorch es una exportación del modelo SmolLM2-135M-Instruct de Hugging Face para su ejecución en dispositivos móviles mediante el runtime ExecuTorch. El autor del repositorio es el usuario experimentalmachines, que publica los artefactos compilados en formato .pte listos para ser cargados por la aplicación Android openweights o por cualquier runtime compatible con ExecuTorch 1.5.1.

El modelo base, SmolLM2-135M-Instruct, es un transformer decoder-only de 135 millones de parámetros entrenado por Hugging Face, pensado para tareas de generación de texto con un coste computacional muy bajo. Esta exportación no modifica los pesos originales: los cuantiza y compila para distintos backends de hardware (CPU XNNPACK, GPU Vulkan, NPU Qualcomm QNN y NPU MediaTek NeuroPilot), de modo que el mismo modelo puede ejecutarse íntegramente en un teléfono sin conexión a la nube.

La relevancia de este repositorio radica en que demuestra un pipeline completo de despliegue on-device: ventanas de contexto fijas de 2k a 32k tokens, ficheros de entre 0,02 GB y 0,21 GB, y soporte para aceleradores NPU de gama alta como Snapdragon 8 Elite, Dimensity 9300 y Dimensity 9400. Es un recurso útil para desarrolladores que necesitan un modelo de lenguaje pequeño, con licencia Apache 2.0, para prototipos de inferencia local en Android.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base SmolLM2-135M-Instruct) |
| Parametros totales | 135 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048, 4.096, 8.192, 16.384 o 32.768 tokens segun el fichero exportado (ventana fija dentro de cada .pte) |
| Tipos de cuantizacion | 8da4w con GPTQ (XNNPACK y Vulkan); QNN hybrid (Qualcomm); a16w4kv8-GPTQ (MT6989); a16w8 (MT6991) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .pte (ExecuTorch); el modelo base esta en safetensors |
| Backends de ejecucion | XNNPACK (CPU arm64), Vulkan (GPU arm64), Qualcomm QNN HTP (SM8750), MediaTek NeuroPilot (MT6989, MT6991) |
| Version de runtime requerida | ExecuTorch 1.5.1 (CPU y GPU); runner especifico para NPU |
| Tamano de los ficheros | 0,02 GB a 0,21 GB segun backend y ventana |
| Tamano del repositorio | 5,7 GB |

## Arquitectura y entrenamiento

El modelo base SmolLM2-135M-Instruct es un transformer decoder-only de 135 millones de parámetros desarrollado por Hugging Face dentro de la familia SmolLM2. La model card del repositorio de exportación no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esa información corresponde al modelo original y no se reproduce aquí. La revisión concreta del modelo base utilizada es `12fd25f77366`.

La innovación de esta publicación no está en la arquitectura, sino en el pipeline de compilación y cuantización para ExecuTorch. Los ficheros XNNPACK y Vulkan emplean cuantización de pesos 8da4w con GPTQ, mientras que las variantes NPU usan esquemas híbridos (QNN hybrid para Qualcomm, a16w4kv8-GPTQ para MT6989 y a16w8 para MT6991). La ventana de contexto queda fijada dentro del fichero: el runtime reserva la totalidad de la caché KV al cargar, por lo que debe elegirse la ventana más grande que el dispositivo pueda mantener en memoria (el campo `fits_phone_budget` de cada `config.json` estima la viabilidad frente a un presupuesto de 5 GB). Los ficheros NPU de MediaTek se dividen en tres fragmentos (chunk1of3, chunk2of3, chunk3of3).

## Capacidades

- Generación de texto conversacional e instrucciones, heredadas del modelo base SmolLM2-135M-Instruct.
- Inferencia completamente local en dispositivos Android arm64, sin conexión a red.
- Ejecución en CPU (XNNPACK) y GPU (Vulkan) en cualquier dispositivo arm64 compatible con ExecuTorch 1.5.1.
- Aceleración por NPU en Qualcomm Snapdragon 8 Elite (SM8750) mediante QNN HTP.
- Aceleración por NPU en MediaTek Dimensity 9300 (MT6989) y Dimensity 9400 (MT6991) mediante NeuroPilot.
- Ventanas de contexto seleccionables entre 2k y 32k tokens según backend y dispositivo.
- Soporte de tool calling, agentes o modo de razonamiento extendido: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de texto offline en aplicaciones Android: el modelo puede responder instrucciones simples dentro de la app sin enviar datos a servidores externos, usando el fichero XNNPACK de 2k u 8k según la memoria disponible del terminal.
- Autocompletado y sugerencias en teclados móviles: con 135M parámetros y un fichero de 0,11 GB en CPU, la latencia y el consumo de memoria son compatibles con la generación de sugerencias breves en tiempo real.
- Clasificación y etiquetado de texto en el dispositivo: el modelo puede procesar notas, mensajes o formularios localmente para tareas de categorización, evitando el coste de una API en la nube.
- Prototipado de aplicaciones LLM on-device: sirve como banco de pruebas para validar el pipeline ExecuTorch, la integración con la app openweights y el rendimiento de distintos backends antes de migrar a modelos mayores.
- Procesamiento de documentos con contexto largo en GPU: la variante Vulkan de 32k tokens (0,17 GB) permite resumir o extraer información de textos extensos en dispositivos con GPU compatible.
- Demostración de aceleración NPU en smartphones de gama alta: los ficheros QNN y NeuroPilot permiten medir el rendimiento de inferencia en Snapdragon 8 Elite o Dimensity 9300/9400 para evaluar la viabilidad de modelos mayores en esos aceleradores.
- Filtrado y moderación de contenido local: un modelo pequeño puede ejecutarse en el propio dispositivo para marcar texto sensible antes de transmitirlo, reduciendo la exposición de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta pruebas de humo (smoke tests): los ficheros XNNPACK superaron la prueba generando "Paris", mientras que los ficheros Vulkan, QNN y MediaTek solo fueron verificados estructuralmente por falta de runtime NPU en el host de compilación. No se proporcionan cifras de latencia ni de throughput.

## Requisitos de hardware

- CPU (XNNPACK): cualquier dispositivo arm64 con ExecuTorch 1.5.1; ficheros de 0,11 a 0,12 GB de pesos, más la caché KV correspondiente a la ventana elegida (2k a 32k tokens).
- GPU (Vulkan): cualquier dispositivo arm64 con soporte Vulkan y ExecuTorch 1.5.1; ficheros de 0,13 a 0,17 GB.
- NPU Qualcomm: exclusivamente Snapdragon 8 Elite (SM8750) con el runner QNN indicado; ficheros de 0,20 a 0,21 GB y ventanas de 2k a 8k.
- NPU MediaTek MT6989 (Dimensity 9300): ficheros fragmentados en tres partes, 0,02 a 0,03 GB por fragmento, ventanas de 2k y 4k.
- NPU MediaTek MT6991 (Dimensity 9400): ficheros fragmentados, 0,04 GB por fragmento, ventanas de 2k a 16k.
- Presupuesto de memoria de referencia: la model card estima la viabilidad frente a un presupuesto de 5 GB por dispositivo (`fits_phone_budget`).
- Despliegue: runtime ExecuTorch 1.5.1 o la app Android openweights; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son compatibles con el formato .pte.
- VRAM en GPU de escritorio, latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia |
|---|---|---|---|---|
| SmolLM2-135M-Instruct-ExecuTorch (esta ficha) | 135M | 2k a 32k segun fichero | .pte para ExecuTorch en Android | Apache 2.0 |
| SmolLM2-135M-Instruct (modelo base) | 135M | no disponible en la informacion | safetensors, transformers | Apache 2.0 |
| Alternativas comparables de 100-200M para on-device | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada que permitan una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- El modelo base tiene solo 135M parámetros: su capacidad de razonamiento, conocimiento factual y coherencia en contextos largos es limitada en comparación con modelos de miles de millones de parámetros.
- Riesgo elevado de alucinación y de respuestas incorrectas en tareas que requieren conocimiento especializado; no debe usarse como fuente de verdad sin verificación.
- La ventana de contexto es fija por fichero: no puede ampliarse en tiempo de ejecución, y elegir una ventana grande incrementa la memoria reservada para la caché KV.
- Los ficheros Vulkan, QNN y MediaTek solo han pasado una verificación estructural, no una prueba funcional en dispositivo; su correcto funcionamiento no está confirmado por el autor.
- Los ficheros NPU están atados a chipsets concretos (SM8750, MT6989, MT6991); no son portables a otros SoC.
- Idiomas soportados y sesgos conocidos: no disponible en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial y modificación, pero debe conservarse el aviso de licencia y atribución correspondiente.
- El repositorio ocupa 5,7 GB debido a la multiplicidad de backends y ventanas; conviene descargar solo los ficheros necesarios.
- No se especifican requisitos de versión de Android, drivers Vulkan ni versiones de firmware NPU más allá del runtime ExecuTorch 1.5.1.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/experimentalmachines/SmolLM2-135M-Instruct-ExecuTorch
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Aplicación openweights: https://github.com/alpharomercoma/openweights
- ExecuTorch: no disponible en la información proporcionada
- Papers, blogs y demos adicionales: no disponible en la información proporcionada
