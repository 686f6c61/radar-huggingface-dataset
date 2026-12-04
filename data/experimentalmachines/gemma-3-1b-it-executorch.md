# experimentalmachines/gemma-3-1b-it-ExecuTorch

## Resumen

`experimentalmachines/gemma-3-1b-it-ExecuTorch` es una coleccion de exportaciones en formato ExecuTorch (`.pte`) del modelo `google/gemma-3-1b-it` de Google, preparadas especificamente para ejecutarse en las NPU de telefonos moviles de gama alta. No se trata de un modelo nuevo, sino de un empaquetado optimizado del Gemma 3 de 1B parametros en su variante instruction-tuned, orientado a inferencia on-device en hardware movil con aceleracion neuronal dedicada.

El repositorio lo mantiene el usuario `experimentalmachines` y proporciona binarios para tres plataformas de NPU: Qualcomm QNN (HTP) sobre el SoC SM8750 (Snapdragon 8 Elite), y MediaTek NeuroPilot sobre los SoC MT6989 (Dimensity 9300) y MT6991 (Dimensity 9400). Cada fichero incorpora una ventana de contexto fija (desde 512 hasta 32.768 tokens) porque el runtime reserva la totalidad de la cache KV al cargar el modelo, por lo que la eleccion del fichero depende de la memoria disponible en el dispositivo.

La relevancia de esta publicacion radica en que facilita el despliegue de un LLM de 1B parametros directamente en la NPU de telefonos comerciales, sin necesidad de infraestructura cloud, con tamanos de fichero que van desde los 0,18 GB de los fragmentos MediaTek hasta los 1,21 GB de la variante Qualcomm con ventana de 32k. El repositorio ocupa 19,5 GB en total y acumula 734 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), exportado a ExecuTorch |
| Parametros totales | 1B (modelo base Gemma 3 1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Variable por fichero: 512, 2.048, 4.096, 8.192, 16.384 y 32.768 tokens |
| Tipos de cuantizacion | Mixta segun backend: QNN hybrid (Qualcomm); a16w4kv8 con GPTQ (MT6989); a16w8 (MT6991) |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | ExecuTorch `.pte` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-3-1b-it` (revision `dcc83ea841ab`), un transformer decoder-only de 1.000 millones de parametros en su variante ajustada con instrucciones. Sobre esa base, el autor ha generado exportaciones ExecuTorch especificas para NPU moviles. La exportacion para Qualcomm QNN emplea un esquema "hybrid" (parte de las capas en la HTP de la NPU y parte en CPU, segun la convencion habitual de QNN), mientras que las variantes MediaTek NeuroPilot usan cuantizacion a16w4kv8 con GPTQ para el MT6989 y a16w8 para el MT6991. Los ficheros MediaTek estan divididos en dos fragmentos (`chunk1of2` y `chunk2of2`) para facilitar su carga.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento original de Gemma 3 1B, el numero de tokens, ni sobre si hubo RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio pipeline de exportacion a ExecuTorch y de la fijacion de la ventana de contexto en tiempo de compilacion.

## Capacidades

- Generacion de texto en modo chat/instrucciones, heredadas de `gemma-3-1b-it`.
- Razonamiento basico y respuesta a preguntas de dominio general, limitado por el tamano de 1B parametros.
- Generacion de codigo sencillo y tareas de transformacion de texto.
- Ejecucion on-device en la NPU del telefono, sin conexion a red.
- Ventanas de contexto configurables por fichero (hasta 32.768 tokens en las variantes Qualcomm SM8750 y MediaTek MT6991).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Asistentes de texto integrados en aplicaciones Android: el modelo puede ejecutarse en la NPU del Snapdragon 8 Elite o del Dimensity 9400 para ofrecer resumenes, reescritura y respuestas conversacionales sin enviar datos a la nube, gracias a los ficheros de 1,15-1,21 GB con ventanas de 2k a 32k.
- Procesamiento de notas y correos en local: con una ventana de 8k o 16k tokens en el MT6991 o el SM8750, el modelo puede resumir hilos de correo o documentos de varias paginas manteniendo la privacidad del contenido.
- Clasificacion y extraccion de entidades en el dispositivo: usar la variante de 512 tokens del MT6991 (0,38 + 0,69 GB) para tareas de etiquetado o extraccion sobre fragmentos cortos en tiempo real.
- Autocompletado y sugerencias en teclados o editores moviles: la baja latencia esperada al ejecutar en NPU y el tamano reducido de los fragmentos MediaTek permiten generar sugerencias cortas de forma interactiva.
- Traduccion o parafrasis offline: en escenarios sin conectividad, el modelo puede realizar transformaciones de texto en el propio telefono, siempre que el idioma este cubierto por Gemma 3 1B.
- Prototipado de pipelines ExecuTorch: el repositorio sirve como referencia para desarrolladores que quieran validar la exportacion y ejecucion de modelos Gemma en NPU Qualcomm o MediaTek antes de integrarlos en una aplicacion.
- Filtrado y moderacion local de contenido: con una ventana de 2k tokens, el modelo puede clasificar mensajes entrantes en el dispositivo antes de reenviarlos a un servicio remoto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo exclusivamente movil: NPU Qualcomm QNN (HTP) en SM8750 (Snapdragon 8 Elite), MediaTek NeuroPilot en MT6989 (Dimensity 9300) y MT6991 (Dimensity 9400).
- No es un modelo para GPU de escritorio ni para servidores; los ficheros `.pte` requieren el runner especifico de cada plataforma, no un runtime ExecuTorch generico.
- VRAM/RAM: el runtime reserva la cache KV completa al cargar, por lo que la ventana debe elegirse segun la memoria del dispositivo. El autor incluye un campo `fits_phone_budget` en cada `config.json` como estimacion frente a un presupuesto de 5 GB.
- Tamanos de fichero: Qualcomm SM8750 entre 1,15 GB (2k) y 1,21 GB (32k); MediaTek MT6989 entre 0,18 + 0,33 GB (2k/4k); MediaTek MT6991 entre 0,38 + 0,69 GB (512 a 32k).
- Despliegue: ExecuTorch con los runners QNN o NeuroPilot correspondientes. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que los ficheros solo han sido verificados estructuralmente ("structure checked"), sin ejecucion en NPU real durante la validacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| experimentalmachines/gemma-3-1b-it-ExecuTorch | 1B | 512-32.768 (segun fichero) | ExecuTorch `.pte` para NPU movil | gemma | Hugging Face, 734 descargas |
| google/gemma-3-1b-it | 1B | no disponible en esta ficha | safetensors (modelo original) | gemma | Hugging Face (modelo base) |
| Gemma 3 1B en formato GGUF (comunidad) | 1B | segun cuantizacion | GGUF para llama.cpp/CPU | gemma | Multiples repos comunitarios |
| Gemma 3 1B en MLX / Core ML (comunidad) | 1B | segun implementacion | Formatos Apple | gemma | Repos comunitarios |

La comparativa se limita al mismo modelo base en distintos formatos, ya que no se dispone de datos de rendimiento para comparar con alternativas de otros autores en el mismo nicho de NPU movil.

## Limitaciones y advertencias

- Solo funciona en el hardware objetivo indicado; no es portable a GPU de escritorio ni a otros SoC sin reexportacion.
- Los ficheros solo han pasado una comprobacion estructural; no consta validacion funcional en NPU real en la informacion proporcionada.
- La ventana de contexto es fija por fichero y el runtime reserva toda la cache KV al cargar, lo que puede provocar fallos de memoria si se elige una ventana demasiado grande para el dispositivo.
- Al derivar de Gemma 3 1B, hereda las limitaciones de un modelo de 1.000 millones de parametros: menor calidad de razonamiento, mayor riesgo de alucinacion y menor cobertura idiomatica que modelos mayores.
- Sesgos conocidos del modelo base: no documentados en la informacion disponible.
- Licencia Gemma: el uso comercial esta sujeto a los Terminos de Uso de Gemma de Google, que imponen restricciones y obligaciones de atribucion; conviene revisarlos antes de integrar el modelo en un producto.
- No se documentan capacidades de tool calling, agentes, vision ni audio; no deben asumirse.
- El repositorio lo mantiene un tercero (`experimentalmachines`), no Google; la calidad y el mantenimiento de las exportaciones dependen de ese autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/experimentalmachines/gemma-3-1b-it-ExecuTorch
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- ExecuTorch (documentacion oficial): https://pytorch.org/executorch/
- Qualcomm AI Hub / QNN: https://aihub.qualcomm.com/
- MediaTek NeuroPilot: https://www.mediatek.com/innovations/mediatek-neuropilot
