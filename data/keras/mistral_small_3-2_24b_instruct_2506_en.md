# keras/mistral_small_3.2_24b_instruct_2506_en

## Resumen

Mistral Small 3.2 24B Instruct (2506) es un modelo multimodal de tipo decoder-only publicado originalmente por Mistral AI y redistribuido por el equipo de Keras bajo el identificador `keras/mistral_small_3.2_24b_instruct_2506_en`. Combina un decodificador de texto Mistral de 24 010 millones de parametros y 40 capas con un codificador de vision de estilo Pixtral, de modo que acepta entradas de texto e imagen y genera texto. La ventana de contexto alcanza los 128 000 tokens y emplea el tokenizador Tekken con un vocabulario de 131 000 entradas.

Esta version es una actualizacion menor de Mistral Small 3.1 centrada en mejorar el seguimiento de instrucciones, reducir las generaciones repetitivas y ofrecer una plantilla de function calling mas robusta. El checkpoint esta ajustado por instrucciones y esta pensado para agentes conversacionales, llamadas a funciones, salida en JSON, comprension de documentos largos, programacion, razonamiento matematico y comprension visual.

La relevancia de esta ficha radica en que se trata de la implementacion en KerasHub del modelo de Mistral AI, lo que permite cargarlo, afinarlo y desplegarlo con Keras sobre los backends de JAX, TensorFlow o PyTorch. Los pesos se distribuyen bajo licencia Apache 2.0 y el codigo Keras tambien. El repositorio ocupa 48,9 GB y acumula un uso muy reducido (44 descargas, 0 likes) en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Mistral texto + codificador de vision Pixtral) |
| Parametros totales | 24,01 mil millones (24.01B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 000 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (la model card recomienda cargar en `bfloat16`) |
| Idiomas soportados | Docenas de idiomas, incluidos ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso, chino, arabe e hindi |
| Licencia | Apache 2.0 (pesos y codigo Keras) |
| Formato de pesos | Pesos Keras/KerasHub (preset); no se detalla safetensors ni GGUF en la informacion disponible |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura decoder-only con 40 capas y 24 010 millones de parametros en el decodificador de texto, acoplada a un codificador de vision de estilo Pixtral que procesa imagenes como entrada. Las imagenes se insertan en el prompt mediante marcadores `[IMG]` (uno por imagen) y se expanden a varios cientos de tokens, por lo que conviene reservar una `max_length` amplia. El tokenizador es Tekken, con vocabulario de 131 000 entradas, y el formato de instrucciones es el de Mistral: el turno del usuario se envuelve entre `[INST]` y `[/INST]`.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO. Si se indica que la version 3.2 es una actualizacion menor de 3.1 con mejor seguimiento de instrucciones, menos repeticiones y una plantilla de function calling mas robusta. La implementacion en KerasHub permite cargar el preset en `bfloat16`, compilar `generate()` con muestreadores personalizados (greedy, top-k con temperatura) y ejecutar `fit()` sobre lotes para ajuste fino.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 128 000 tokens.
- Comprension visual: acepta imagenes junto al texto mediante marcadores `[IMG]` y genera descripciones o respuestas fundamentadas en la imagen.
- Razonamiento matematico y de programacion, segun los casos de uso declarados por el autor.
- Function calling y salida estructurada en JSON, con plantilla reforzada en la version 3.2.
- Comprension de documentos largos gracias a la ventana de 128k tokens.
- Capacidades multilingues en docenas de idiomas, incluidos espanol, frances, aleman, portugues, italiano, japones, coreano, ruso, chino, arabe e hindi.
- Soporte de generacion por lotes (batched prompts) y muestreadores configurables.
- Ajuste fino sobre lotes mediante `fit()` en Keras.
- No se mencionan modo thinking, audio ni otras capacidades especiales en la informacion disponible.

## Casos de uso

- Agentes conversacionales de atencion al cliente: el modelo gestiona dialogos multi-turno con contexto largo (128k tokens), lo que permite mantener el historial completo de una conversacion sin truncar y responder con coherencia.
- Function calling en produccion: la plantilla de function calling reforzada de la version 3.2 permite integrar el modelo en pipelines que invocan APIs externas y devuelven JSON estructurado de forma fiable.
- Comprension de documentos largos: informes, contratos o manuales de decenas de miles de tokens pueden procesarse en una sola pasada para extraer resumenes, responder preguntas o clasificar contenido.
- Analisis de imagenes con texto: descripcion de capturas, extraccion de informacion de graficos o soporte a tareas de documentacion tecnica que combinan imagen y texto.
- Asistencia a programacion: generacion y explicacion de codigo, con soporte de razonamiento de programacion segun los casos de uso declarados por el autor.
- Razonamiento matematico: resolucion de problemas paso a paso y verificacion de calculos en entornos educativos o de analisis.
- Traduccion y atencion multilingue: cobertura de docenas de idiomas, util para soporte global o localizacion de contenido.
- Ajuste fino especifico de dominio: al cargarse en KerasHub, permite `fit()` sobre lotes propios para adaptar el modelo a tareas concretas con los backends de JAX, TensorFlow o PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card oficial de Mistral AI para consultar benchmarks, fuentes de datos y casos de uso previstos, pero no incluye cifras concretas (MMLU, HumanEval, GSM8K, etc.) en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: con 24,01B parametros, en `bfloat16` se requieren aproximadamente 48 GB solo para los pesos, mas memoria para el codificador de vision, el cache KV y el contexto. La model card recomienda explicitamente cargar en `bfloat16`.
- GPU recomendadas: para `bfloat16` completo, GPUs de 80 GB como A100 o H100; para GPUs de 40 GB seria necesario cuantizar o usar paralelismo.
- GPU de consumo: no cabe en GPUs consumer de 24 GB (RTX 4090) en `bfloat16`; requeriria cuantizacion, de la que no se detallan opciones en la informacion disponible.
- Opciones de despliegue: KerasHub con backends JAX, TensorFlow o PyTorch; la model card no menciona vLLM, llama.cpp, Ollama ni TGI para este checkpoint concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral Small 3.2 24B Instruct (este) | 24,01B | 128k | Texto + imagen | Apache 2.0 | KerasHub / HF (`keras/...`) |
| Mistral Small 3.1 24B Instruct (2503) | 24,01B | 128k | Texto + imagen | Apache 2.0 | KerasHub / HF (`mistralai/...`) |
| Mistral Small 3.1 24B Base (2503) | 24,01B | 128k | Texto + imagen | Apache 2.0 | KerasHub / HF |

La alternativa mas directa es el checkpoint 3.1 Instruct, del que 3.2 es una actualizacion menor con mejor seguimiento de instrucciones, menos repeticiones y function calling mas robusto. El checkpoint base 3.1 comparte arquitectura y tamano pero esta pensado para ajuste fino e investigacion en lugar de uso conversacional directo. No se dispone de datos de benchmarks para comparar el rendimiento numerico entre estas variantes.

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos; al ser un modelo entrenado con datos web a gran escala, es previsible que herede sesgos sociales y culturales, aunque no se cuantifican.
- Riesgo de alucinacion inherente a los modelos generativos; la version 3.2 reduce repeticiones pero no elimina la generacion de contenido incorrecto.
- El uso de imagenes expande el prompt a varios cientos de tokens por imagen, lo que consume contexto y memoria; hay que dimensionar `max_length` en consecuencia.
- Aunque cubre docenas de idiomas, la calidad puede variar entre ellos y no se ofrecen metricas por idioma.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de la model card oficial de Mistral AI para los pesos originales.
- El checkpoint tiene un uso muy bajo en Hugging Face (44 descargas, 0 likes) y fue creado en noviembre de 2026; no hay evidencia de comunidad ni de validacion externa.
- No se detallan opciones de cuantizacion ni formatos GGUF, lo que limita el despliegue en hardware de gama consumer.
- El formato de instrucciones requiere `[INST]...[/INST]` y marcadores `[IMG]`; un uso incorrecto de la plantilla degrada la calidad de las respuestas.

## Enlaces

- Hugging Face: https://huggingface.co/keras/mistral_small_3.2_24b_instruct_2506_en
- Model card oficial de Mistral AI (referencia): https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503
- Documentacion de la API de KerasHub para Mistral3: https://keras.io/keras_hub/api/models/mistral3/
- Guia de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guia de publicacion de modelos de KerasHub: https://keras.io/guides/keras_hub/upload/
- Pagina de inicio de Keras: https://keras.io/getting_started/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia del codigo KerasHub: https://github.com/keras-team/keras-hub/blob/master/LICENSE
- Mistral AI: https://mistral.ai/
- Notebook de inicio rapido de Mistral 3: proximamente (segun la model card)
