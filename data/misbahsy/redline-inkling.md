# misbahsy/redline-inkling

## Resumen

Redline es un adaptador LoRA de rango 16 entrenado sobre el modelo base thinkingmachines/Inkling-2-Mini para editar documentacion tecnica en ingles. Lo desarrolla el usuario misbahsy en el marco de la White Circle Halo Competition (categoria ft-inkling) y su objetivo es eliminar relleno y verbosidad de borradores generados por IA, convirtiendo frases como "In the event that" en "If" sin perder condiciones logicas del texto original.

El adaptador entrena 7.716.864 parametros sobre las capas de atencion del modelo base, con un unico epoch sobre el dataset misbahsy/redline-docs. El repo pesa 15,5 MB y se distribuye en formato safetensors compatible con PEFT. Su relevancia practica radica en que ofrece una tarea muy acotada (edicion y proofreading de prosa tecnica) con evaluacion cuantitativa publicada mediante la metrica SARI, lo que permite comparar su comportamiento frente al modelo base sin ajustar.

La ficha se basa exclusivamente en la informacion publicada en Hugging Face: no hay datos de benchmarks estandar (MMLU, HumanEval, GSM8K) ni especificaciones del modelo base mas alla de las referencias enlazadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16) sobre capas de atencion de Inkling-2-Mini |
| Parametros totales | 7.716.864 (solo el adaptador; el base no se especifica) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenamiento con packed length de 4.096 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

Redline no es un modelo completo sino un adaptador LoRA de rango 16 aplicado sobre las capas de atencion de thinkingmachines/Inkling-2-Mini. El adaptador entrena 7.716.864 parametros con un unico epoch, en precision bfloat16, semilla 42, learning rate 0,000065 y longitud empaquetada de 4.096 tokens, sobre una unica GPU H200. El dataset de entrenamiento es misbahsy/redline-docs, orientado a edicion de documentacion tecnica en ingles.

El flujo de inferencia se ejecuta a traves de Halo 1.3.0 (imagen Hopper) con el paquete redline.pyz y requiere el modelo base Inkling-2-Mini y su tokenizador en la revision 5703cc202c340ac1bfcaa761345d5fd4cfc1d21c, con el esfuerzo de razonamiento fijado a `none`. El adaptador se distribuye con SHA256 ea05c354850821380c8d43d68f72562815b41026be5e795d691434e51159d64e.

## Capacidades

- Edicion de prosa tecnica en ingles: reescritura para eliminar relleno y verbosidad manteniendo condiciones y valores del texto original.
- Modo `edit` para reescritura completa y modo `proof` para correcciones puntuales.
- Proteccion ante cambios peligrosos: el editor devuelve el texto original si detecta ciertas modificaciones en codigo o numeros.
- Generacion de texto condicionada a un parrafo de hasta 250 palabras como entrada.
- No soporta tool calling, agentes ni capacidades multimodales segun la informacion disponible.
- Capacidad multilingue limitada al ingles (unico idioma declarado).

## Casos de uso

- Limpieza de borradores generados por IA: pasar un parrafo de hasta 250 palabras por el modo `edit` para reducir verbosidad antes de publicar documentacion interna o externa, aprovechando que el adaptador fue entrenado especificamente para esa tarea.
- Revision de pull requests de documentacion: usar el modo `proof` sobre fragmentos de README o guias tecnicas para corregir estilo sin alterar bloques de codigo ni valores numericos, gracias a la salvaguarda que revierte cambios en codigo y numeros.
- Normalizacion de prosa en pipelines de documentacion: integrar el paquete redline.pyz en un flujo batch que procese parrafos de hasta 250 palabras y aplique ediciones consistentes en toda la base de documentacion.
- Comparacion y auditoria de ediciones: el Space misbahsy/redline expone 300 ediciones para revisar manualmente el comportamiento del adaptador antes de adoptarlo en produccion.
- Redaccion asistida de guias para desarrolladores: emplear el modo `edit` para condensar explicaciones largas en pasos concisos, manteniendo las condiciones logicas del texto fuente.
- Evaluacion de proveedores de modelos: usar las metricas SARI publicadas (64,86 frente a 53,46 del base en 150 pasajes) como referencia para comparar adaptadores de edicion de prosa tecnica en un proceso de seleccion interno.

## Benchmarks y rendimiento

| Evaluacion | Redline (SARI) | Inkling-2-Mini base (SARI) |
|---|---|---|
| 150 pasajes que Gemma hizo mas verbosos | 64,86 | 53,46 |
| 30 revisiones reales de Git | 39,03 | 41,61 |

Los resultados son la media de tres ejecuciones. SARI mide el solapamiento con las ediciones de referencia. No hubo lectores independientes que valorasen las ediciones. En las revisiones reales de Git el modelo base obtiene una puntuacion superior, por lo que la mejora del adaptador no es uniforme en todos los dominios.

## Requisitos de hardware

- El adaptador pesa 15,5 MB en disco; el requisito real de VRAM depende del modelo base Inkling-2-Mini, cuyas especificaciones no se detallan en la informacion disponible.
- El autor ejecuta la inferencia en una unica GPU H200 con la imagen Halo 1.3.0 Hopper.
- No se indica si el modelo base y el adaptador caben en GPU de consumo (RTX 4090 u otras); no disponible.
- Opciones de despliegue: paquete redline.pyz sobre Halo 1.3.0 con el modelo base en la revision 5703cc202c340ac1bfcaa761345d5fd4cfc1d21c y esfuerzo de razonamiento `none`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Redline (LoRA sobre Inkling-2-Mini) | 7.716.864 (adaptador) | no disponible | SARI 64,86 en 150 pasajes; 39,03 en 30 revisiones Git | apache-2.0 | Hugging Face (misbahsy/redline-inkling) |
| Inkling-2-Mini (base) | no disponible | no disponible | SARI 53,46 en 150 pasajes; 41,61 en 30 revisiones Git | no disponible | Hugging Face (thinkingmachines/Inkling-2-Mini) |

No se dispone de datos de otros adaptadores comparables de edicion de prosa tecnica en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo procesa ingles y parrafos de hasta 250 palabras por pasada.
- En las 30 revisiones reales de Git el modelo base supera al adaptador (41,61 frente a 39,03), por lo que la mejora no es generalizable a todos los dominios.
- Las ediciones no fueron valoradas por lectores independientes; la evaluacion se limita a SARI frente a referencias.
- El modelo puede inventar opciones de comando cuando se le pide redactar a partir de notas; el autor recomienda verificar condiciones y valores por defecto manualmente.
- La salvaguarda que devuelve el texto original ante ciertos cambios en codigo o numeros es heuristica; conviene revisar el resultado antes de publicar.
- Requiere fijar el esfuerzo de razonamiento a `none` y usar una revision concreta del modelo base y del tokenizador; otras combinaciones no estan validadas.
- La licencia Apache 2.0 del adaptador no exime de comprobar la licencia del modelo base Inkling-2-Mini, no disponible en la informacion proporcionada.
- El modelo tiene 24 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/misbahsy/redline-inkling
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/misbahsy/redline-docs
- Space de comparacion de ediciones: https://huggingface.co/spaces/misbahsy/redline
- Descarga del paquete redline.pyz: https://huggingface.co/spaces/misbahsy/redline/resolve/main/redline-skills.zip
