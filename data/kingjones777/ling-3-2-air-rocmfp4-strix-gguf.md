# kingjones777/Ling-3.2-air-ROCmFP4-STRIX-GGUF

## Resumen

Ling-3.2-air-ROCmFP4-STRIX-GGUF es una cuantizacion en formato GGUF del modelo Ling-3.2-air, un modelo de mezcla de expertos (MoE) de 124.000 millones de parametros totales con 5,5.000 millones activos por token, desarrollado originalmente por inclusionAI. La cuantizacion la publica el usuario kingjones777 y esta optimizada especificamente para el hardware AMD Strix Halo (Ryzen AI Max+ 395, arquitectura gfx1151 con iGPU Radeon 8060S), usando un formato ROCmFP4 con cabecera y embeddings en Q6_K.

El modelo base combina atencion lineal (capas KDA) y atencion multi-cabeza con latente (MLA) en una arquitectura denominada bailingmoe3, con 42 capas, 512 expertos (8 activos por token mas un experto compartido), una capa de prediccion multi-token y una ventana de contexto de 262.144 tokens. Ademas, incorpora entrada de vision mediante un proyector multimodal, lo que permite tareas image-text-to-text.

Es relevante porque demuestra que un modelo MoE de gran tamano puede ejecutarse en un equipo de escritorio con Ryzen AI Max+ 395 y 128 GB de memoria unificada, alcanzando velocidades de generacion de entre 30 y 45 tokens por segundo con cuantizacion de 4 bits, algo que hasta hace poco requeria GPUs de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailingmoe3 (MoE hibrida: capas KDA de atencion lineal + capas MLA de atencion multi-cabeza con latente) |
| Parametros totales | 127.486.405.600 (segun metadatos del Hub; 124B segun la model card) |
| Parametros activos | 5,5B por token |
| Longitud de contexto | 262.144 tokens (contexto de entrenamiento del modelo base); 32.768 configurados en el ejemplo de servicio |
| Tipos de cuantizacion | ROCmFP4 (Q4_0 ROCmFP4 STRIX) con cabecera y embeddings en Q6_K, bloque MTP en Q8_0, router y convoluciones en F32; compatible con cuantizaciones estandar como Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (modelo de 69,81 GB + proyector de vision mmproj de 0,88 GB) |

## Arquitectura y entrenamiento

La arquitectura bailingmoe3 organiza 42 capas en grupos de seis: cinco capas de atencion lineal KDA seguidas de una capa de atencion multi-cabeza con latente (MLA). Las dos primeras capas son densas y el resto son MoE con 512 expertos, de los cuales se activan 8 por token mas un experto compartido. El vocabulario tiene 157.184 tokens. El modelo incluye una capa de prediccion multi-token (MTP) que puede usarse para decodificacion especulativa.

Esta publicacion no es el modelo original sino una cuantizacion: se genero a partir del modelo en BF16 mediante la receta superroc-quant STRIX, usando una matriz de importancia publicada en bartowski/Ling-3.2-air-GGUF. Los pesos del router y las convoluciones se mantienen en F32, la cabecera de salida y los embeddings en Q6_K, y el bloque MTP en Q8_0. El repositorio incluye tambien un proyector de vision en BF16 (mmproj) para habilitar la entrada de imagenes. No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text) mediante el proyector de vision mmproj.
- Soporte de tool calling / function calling: la model card reporta 6/6 llamadas a herramienta correctas en pruebas con herramienta esperada.
- Soporte de llamadas a herramienta automaticas y requeridas en conversaciones servidas.
- Capacidad de decodificacion especulativa mediante la capa MTP integrada (aunque en las mediciones realizadas resulto mas lenta que la generacion sin ella en este hardware).
- Contexto largo: el modelo base soporta hasta 262.144 tokens; en las pruebas se sirvio con 32.768 tokens de contexto.
- Capacidades multilingues: no disponible (no se especifican idiomas en la informacion proporcionada).

## Casos de uso

- Asistente local con vision en estacion de trabajo AMD Strix Halo: el modelo puede procesar imagenes junto con texto (por ejemplo, capturas de pantalla o diagramas tecnicos) y mantener conversaciones de varios turnos, aprovechando los 128 GB de memoria unificada del Ryzen AI Max+ 395 para cargar el modelo cuantizado de 69,81 GB.
- Atencion al cliente automatizada: con una ventana de contexto configurable de hasta 32.768 tokens y soporte de tool calling, el modelo puede gestionar conversaciones multi-turno con historial extenso e invocar funciones para consultar sistemas internos.
- Analisis de documentos tecnicos largos: las pruebas de perplejidad muestran que el modelo lee documentos tecnicos de mas de 11.000 tokens en una sola pasada dentro de la plantilla de chat con resultados estables, lo que lo hace adecuado para resumen y extraccion de informacion de manuales o informes.
- Generacion de codigo asistida: la model card reporta 42,8 tokens por segundo de media en generacion de codigo, con soporte de tool calling, lo que permite integrarlo en entornos de desarrollo local o pipelines de revision.
- Agentes multi-paso: la combinacion de tool calling, contexto largo y razonamiento conversacional permite construir agentes que encadenen llamadas a herramientas y mantengan estado a lo largo de la tarea.
- Prototipado de aplicaciones multimodales en local: al ejecutarse con Super Roc en un equipo de escritorio, sirve para desarrollar y probar flujos de vision-lenguaje sin depender de APIs en la nube.
- Evaluacion de cuantizaciones: el repositorio incluye mediciones comparativas frente a la cuantizacion Q4_0 estandar, util para equipos que quieran medir el impacto de ROCmFP4 en calidad y velocidad en su propio hardware.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB, ROCm 7.2.4, Super Roc 0.25.0, una peticion a la vez, temperatura 0 y cache de prompt en frio:

| Medicion | ROCmFP4 STRIX | Q4_0 estandar |
|---|---:|---:|
| Procesamiento de prompt, 1.641 tokens | 597,3 tok/s | 612,5 tok/s |
| Procesamiento de prompt, 13.837 tokens | 534,5 tok/s | 563,1 tok/s |
| Procesamiento de prompt, 27.727 tokens | 463,3 tok/s | 483,8 tok/s |
| Generacion tras esos prompts (hasta 256 tokens) | 44,7 / 39,1 / 36,0 tok/s | 36,1 / 32,5 / 30,2 tok/s |
| Generacion de codigo, 6 prompts, media (rango) | 42,8 tok/s (42,8-42,9) | 34,8 tok/s (34,7-34,8) |
| Tool calls con herramienta esperada, correctas | 6/6 | 6/6 |

Calidad (perplejidad de un documento tecnico en ingles de 11.467 tokens leido en una pasada dentro de la plantilla de chat, con thinking desactivado): 5,8808 para el archivo ROCmFP4 y 5,8345 para el Q4_0 estandar. En texto plano sin plantilla de chat, ambos archivos pierden precision a partir de unos 7.000 tokens de una sola lectura (12,37 frente a 12,54 en ventanas independientes de 512 tokens).

## Requisitos de hardware

- VRAM/memoria estimada: el archivo del modelo ocupa 69,81 GB y el proyector de vision 0,88 GB; se necesita memoria unificada o VRAM suficiente para cargar ambos (en la practica, un equipo con 128 GB de memoria unificada como el Ryzen AI Max+ 395).
- GPU objetivo: AMD Ryzen AI Max+ 395 con iGPU Radeon 8060S (gfx1151), que es el hardware para el que se genero la cuantizacion ROCmFP4.
- Otras GPU: no se han probado otros runtimes ni GPUs con estos archivos segun la model card; no disponible.
- Cabe en GPU de consumo: si, en equipos con memoria unificada de 128 GB como el Ryzen AI Max+ 395; no cabe en GPUs de consumo con 24 GB o menos.
- Opciones de despliegue: Super Roc (runtime probado, a partir de la version 0.25.0); otros runtimes no fueron probados con estos archivos.
- Latencia y throughput: 597,3 tok/s de procesamiento de prompt con 1.641 tokens; 44,7 tok/s de generacion tras ese prompt; 42,8 tok/s en generacion de codigo (mediciones en Ryzen AI Max+ 395 con Super Roc 0.25.0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ling-3.2-air (inclusionAI) | 124B totales / 5,5B activos | 262.144 | MIT | Hugging Face | Modelo base en BF16 |
| Ling-3.2-air Q4_0 estandar (bartowski) | 124B / 5,5B | 262.144 | MIT | Hugging Face | Cuantizacion estandar; 34,8 tok/s en generacion de codigo frente a 42,8 del ROCmFP4 en el mismo hardware |
| Ling-3.0-flash | no disponible | no disponible | no disponible | no disponible | Misma familia bailingmoe3 segun la model card |

No se dispone de datos de otros modelos de la misma categoria (MoE de mas de 100B con vision) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion solo se ha probado con Super Roc 0.25.0 en AMD Strix Halo (gfx1151); no hay garantias de funcionamiento en otros runtimes o GPUs.
- El archivo ROCmFP4 tiene una perplejidad ligeramente superior (5,8808) que el Q4_0 estandar (5,8345) en el documento de prueba, aunque genera mas rapido.
- Sin plantilla de chat, ambos archivos pierden precision a partir de unos 7.000 tokens de una sola lectura; es necesario usar la plantilla de chat para entradas largas.
- El tool calling forzado (`tool_choice: "required"` o funcion nombrada) no esta aplicado todavia para esta familia: si el modelo responde sin llamada a herramienta, el servidor devuelve HTTP 502 con `tool_choice_unsatisfied`.
- La decodificacion especulativa con la capa MTP integrada resulto mas lenta en las mediciones (37,5 frente a 44,7 tok/s), por lo que no se recomienda en este hardware.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible.
- Licencia MIT: permite uso comercial, pero se recomienda revisar los terminos del modelo base inclusionAI/Ling-3.2-air y de los archivos fuente de bartowski.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Ling-3.2-air-ROCmFP4-STRIX-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Cuantizacion GGUF de referencia (bartowski): https://huggingface.co/bartowski/Ling-3.2-air-GGUF
- Runtime Super Roc: https://github.com/kingjones30/superroc
- Release de Super Roc 0.25.0: https://github.com/kingjones30/superroc/releases/tag/v0.25.0
- Documentacion del modelo en Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/models/ling-3.2-air/README.md
