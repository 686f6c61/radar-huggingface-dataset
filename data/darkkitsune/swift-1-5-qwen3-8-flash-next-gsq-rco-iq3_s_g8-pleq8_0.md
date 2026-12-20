# DarkKitsune/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S_G8-PLEQ8_0

## Resumen

Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S_G8-PLEQ8_0 es una cuantizacion GGUF de un modelo derivado de la familia Qwen3.8, publicada por el usuario DarkKitsune sobre el modelo base `ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF`. El modelo emplea una arquitectura Mixture-of-Experts (MoE) con 176.943.899.520 parametros totales segun los metadatos del Hub, y esta orientado a generacion de texto con capacidades de razonamiento y "thinking eficiente".

La aportacion concreta de esta variante es una mejora de precision sobre la cuantizacion IQ3_S estandar del modelo GSQ-RCO: se sustituye el shard IQ4_NL por uno Q8_0 (de ahi el sufijo PLEQ8_0) manteniendo el resto intacto, con el objetivo de mejorar tareas de contexto largo sin penalizar apenas el rendimiento aunque la tabla PLE se descargue a RAM o SSD. Se distribuye en formato GGUF para llama.cpp y tambien como paquete `.basalt` para Basalt/Basalt-Ada.

El modelo acumula unas 16.000 descargas en el Hub, esta etiquetado para ingles (`en`), y su relevancia actual radica en que permite ejecutar un MoE de gran tamano en entornos con VRAM limitada mediante cuantizacion agresiva y offloading selectivo de la tabla PLE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), segun etiquetas del modelo; detalles de capas no disponibles |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S_G8 con shard PLE en Q8_0 (IQ3_S_G8-PLEQ8_0) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) y paquete .basalt (Basalt/Basalt-Ada) |

## Arquitectura y entrenamiento

El modelo es un Mixture-of-Experts (MoE) de la familia Qwen3.8, segun las etiquetas `qwen3_8` y `moe` de la model card. No se dispone de informacion sobre el numero de expertos, la dimension de las capas, el numero de capas ni los parametros activos por token. Tampoco se documenta el proceso de entrenamiento del modelo base: no hay datos sobre tokens de entrenamiento, composicion del dataset, ni si se aplico RLHF, DPO u otras tecnicas de post-entrenamiento (la etiqueta `post-training` aparece, pero sin detalle).

La innovacion tecnica documentada en esta ficha concreta es la cuantizacion: se parte del quant IQ3_S_G8 de GSQ-RCO y se sustituye in-place el shard IQ4_NL por uno Q8_0, elevando la precision de la tabla PLE (tabla de embeddings posicionales o de proyeccion, segun la nomenclatura del autor) con impacto minimo en rendimiento cuando dicha tabla se descarga a RAM o SSD moderno. Esto esta pensado para favorecer tareas de contexto largo. Ademas, se incluye una version `.basalt` equivalente a los ficheros GGUF, sin NVFP4, para el runtime Basalt/Basalt-Ada.

## Capacidades

- Generacion de texto conversacional en ingles (`conversational`, `text-generation`).
- Razonamiento con modo "thinking eficiente" (`reasoning`, `efficient-thinking`, `token-efficient`), orientado a reducir el numero de tokens de razonamiento.
- Capacidades de post-entrenamiento declaradas por el autor (`post-training`).
- Compatibilidad con endpoints (`endpoints_compatible`) y con llama.cpp.
- Soporte de contexto largo como objetivo de diseno de la cuantizacion (sin cifra concreta publicada).
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Razonamiento en local con VRAM limitada: el formato IQ3_S_G8-PLEQ8_0 permite cargar un MoE de ~177.000 millones de parametros totales en equipos donde un quant de mayor precision no cabria, descargando la tabla PLE a RAM o SSD.
- Tareas de contexto largo: el autor disena la mejora de precision del shard PLE especificamente para escenarios de ventana extensa, como resumen de documentos largos o analisis de repositorios.
- Despliegue en llama.cpp: al ser un GGUF estandar, se integra directamente en servidores llama.cpp y en herramientas compatibles (Ollama, LM Studio, etc.) sin conversion adicional.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir el efecto de subir el shard PLE de IQ4_NL a Q8_0 frente al quant IQ3_S original.
- Uso en Basalt/Basalt-Ada: el paquete `.basalt` incluido permite ejecutar el modelo en ese runtime alternativo con comportamiento equivalente al GGUF.
- Generacion de texto conversacional en ingles: pipeline `text-generation` con etiqueta `conversational`, adecuado para asistentes textuales en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repo ocupa 224,0 GB en total (incluyendo todas las variantes), y un quant IQ3_S de un modelo de ~177.000 millones de parametros suele requerir del orden de 70-90 GB si se carga completo en GPU, aunque el diseno del quant permite descargar la tabla PLE a RAM o SSD para reducir la VRAM necesaria.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, encaja en A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- GPU de consumo: no cabe completo en una RTX 4090 (24 GB); requeriria offloading parcial a RAM/SSD.
- Opciones de despliegue: llama.cpp (libreria declarada), Basalt/Basalt-Ada (paquete `.basalt`), y herramientas compatibles con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S_G8-PLEQ8_0 | 176.943.899.520 | no disponible | no disponible | GGUF, .basalt | Shard PLE en Q8_0 |
| ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF (base) | no disponible | no disponible | no disponible | GGUF | Quant IQ3_S_G8 original con shard IQ4_NL |
| Otros modelos Qwen3.8 MoE | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados |

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no hay soporte multilingue documentado.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene consultar la licencia del modelo base antes de usarlo en produccion.
- La cuantizacion IQ3_S introduce perdida de precision frente al modelo en punto flotante; aunque el shard PLE se mejora a Q8_0, el resto de pesos sigue en 3 bits.
- No se han publicado benchmarks, por lo que el rendimiento real frente al modelo original no esta verificado.
- El modelo base es a su vez un derivado de Qwen3.8 con post-entrenamiento propio del autor `ukisai`; no hay documentacion sobre sesgos, datos de entrenamiento ni riesgo de alucinacion.
- El repo ocupa 224,0 GB, lo que exige almacenamiento considerable si se descargan todas las variantes.
- La fecha de creacion (2026-12-16) y actualizacion (2026-12-18) son muy recientes; el modelo tiene 0 likes y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/DarkKitsune/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S_G8-PLEQ8_0
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF
