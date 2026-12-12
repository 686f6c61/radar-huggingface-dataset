# Animateus/gemma-4-E2B-sv-GGUF

## Resumen

`Animateus/gemma-4-E2B-sv-GGUF` es una redistribucion cuantizada y recortada del checkpoint base `google/gemma-4-E2B` de Google, publicada por el usuario Animateus para el motor llama.cpp. No es una version oficial de Google: se trata de una conversion a GGUF en cuantizacion Q6_K con un vocabulario reducido especificamente para sueco (sv), pensada para el motor de sugerencias de texto en dispositivo de TypeSeer. El modelo conserva la arquitectura y los pesos del checkpoint original, pero elimina las filas de las tablas de embedding correspondientes a tokens que no se usan en sueco.

El checkpoint original tiene 262.144 tokens de vocabulario y aproximadamente la mitad de sus parametros residen en tablas con una fila por token. Esta version conserva 43.088 tokens, lo que reduce el fichero de 3,85 GB (version completa de Animateus) a 1,95 GB. El modelo cuenta con 2.348.238.371 parametros totales segun los safetensors del modelo base, lo que lo situa en la categoria de modelos pequenos aptos para inferencia en CPU.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica poco habitual de reduccion de vocabulario con reindexado de token ids y remapeo de tokens especiales; por otro, advierte de que el resultado es un modelo base (no ajustado por instrucciones) especializado en continuacion de texto en sueco, con degradacion medible en otros idiomas. La licencia declarada es Apache 2.0, aunque persisten las restricciones de uso de la familia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, checkpoint base), sin encoders de audio ni vision en este fichero |
| Parametros totales | 2.348.238.371 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (importance-weighted, con importance matrix); un unico fichero publicado |
| Idiomas soportados | Sueco (optimizado); otros idiomas funcionan con peor calidad segun mediciones del autor |
| Licencia | Apache 2.0, con Terminos de Uso, Politica de Uso Prohibido y Declaracion de Uso Previsto de Gemma aplicables |
| Formato de pesos | GGUF (llama.cpp) |
| Vocabulario | 43.088 tokens (recortado desde 262.144) |
| Tamano del fichero | 1,95 GB |
| Modelo base | google/gemma-4-E2B |
| Version de llama.cpp usada en conversion | build b11115 |

## Arquitectura y entrenamiento

El modelo es un transformer de la familia Gemma 4 en su variante E2B, con 2.348 millones de parametros totales. El autor no documenta detalles de entrenamiento propios: no se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Al tratarse de un checkpoint base, no se ha aplicado ajuste por instrucciones. La unica intervencion sobre los pesos es el recorte de vocabulario, que afecta exclusivamente a las tablas `token_embd` y `per_layer_token_embd` y a las entradas y merges del tokenizer, con reindexado de los ids de token y remapeo de los ids especiales.

La innovacion tecnica destacable es el procedimiento de poda del vocabulario. Se conservaron todos los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para que los merges del tokenizer construyan esos tokens, y todos los tokens de control, de byte y ASCII imprimibles. El resto de filas se elimino. La conversion se hizo a bf16 con `convert_hf_to_gguf.py`, despues se recorto y finalmente se cuantizo a Q6_K con la misma importance matrix que la version completa. No se incluyen los encoders de audio ni de vision.

## Capacidades

- Generacion de texto por continuacion: es un modelo base, pensado para completar texto en bruto, no para seguir instrucciones en formato de chat.
- Sugerencia de texto en sueco: el caso de uso declarado, con mediciones propias de continuacion a temperatura 0.
- Prediccion de siguiente token y autocompletado de palabras en teclados y editores.
- Manejo de otros idiomas con calidad degradada: las palabras fuera del vocabulario se representan con tokens mas cortos o bytes.
- No soporta tool calling ni function calling de forma nativa (checkpoint base sin ajuste de instrucciones).
- No se documentan capacidades de agente ni de razonamiento multi-paso.
- No incluye vision ni audio en este fichero GGUF, pese a que el modelo base pueda tener esos modulos.
- Sin modo de razonamiento ni etiquetas think documentadas.

## Casos de uso

- Sugerencia de texto en dispositivo para sueco: el escenario disenado por TypeSeer, con inferencia en CPU y consumo de memoria contenido (227 MB de pico en la prueba de 120 pulsaciones), adecuado para teclados moviles o extensiones de escritorio.
- Autocompletado en editores de codigo o texto en sueco: el modelo puede continuar lineas de texto plano con latencia baja (2,0 s para 120 pulsaciones en la prueba del autor), suficiente para sugerencias no interactivas o semiautomaticas.
- Prototipado de modelos de lenguaje pequenos en local: al ser un GGUF de menos de 2 GB, sirve para experimentar con llama.cpp en portatiles sin GPU.
- Filtrado y generacion de texto masivo en sueco: al caber en memoria y ejecutarse en CPU, permite procesar lotes de texto en servidores sin acelerador.
- Investigacion sobre poda de vocabulario: el repositorio documenta el procedimiento y las mediciones, util para estudiar el impacto del recorte de tokens en la calidad por idioma.
- Educacion y demostraciones de cuantizacion Q6_K: permite comparar el comportamiento de un modelo recortado frente al completo con las metricas publicadas (tokens identicos, caracteres ahorrados, primera palabra correcta).
- Generacion de texto creativo corto en sueco: continuaciones de frases o parrafos con temperatura controlada, siempre con revision humana por la tasa de acierto limitada (44,2 % de primera palabra correcta).

## Benchmarks y rendimiento

El autor publica mediciones propias de continuacion de texto, no benchmarks estandar (MMLU, HumanEval, GSM8K no estan disponibles). La comparacion es entre la version completa (`Animateus/gemma-4-E2B-GGUF`) y la recortada:

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| sv | si | 100,0 % | 92,0 % | 1,64 → 1,66 | 44,1 % → 44,2 % |
| en | no | 54,2 % | 61,1 % | 2,36 → 2,32 | 56,0 % → 54,4 % |

Rendimiento en la prueba de 120 pulsaciones: version completa 2,2 s, 0,9 s de CPU y 373 MB de pico; version recortada 2,0 s, 0,4 s de CPU y 227 MB de pico.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el fichero Q6_K ocupa 1,95 GB en disco y el pico de memoria medido en la prueba de continuacion es de 227 MB, aunque la carga completa del modelo necesita espacio para los pesos (del orden de 2 GB en RAM).
- GPU recomendadas: no aplica para el caso de uso previsto (inferencia en CPU); cualquier GPU con al menos 4 GB de VRAM puede cargarlo con llama.cpp si se desea aceleracion.
- Cabe en GPU de consumo: si, en cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060), aunque el diseno apunta a CPU.
- Opciones de despliegue: llama.cpp (probado con build b11115), `llama-cli` con descarga directa desde Hugging Face (`llama-cli -hf Animateus/gemma-4-E2B-sv-GGUF:Q6_K`), y cualquier runtime compatible con GGUF. No se documenta soporte de vLLM ni TGI para este fichero.
- Latencia y throughput: en la prueba del autor, 2,0 s para 120 pulsaciones con 0,4 s de CPU, en continuacion de texto a temperatura 0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Animateus/gemma-4-E2B-sv-GGUF | 2.348 M | no disponible | Sueco optimizado | Apache 2.0 + restricciones Gemma | GGUF Q6_K | Vocabulario recortado a 43.088 tokens |
| Animateus/gemma-4-E2B-GGUF | 2.348 M | no disponible | Multilingue (vocabulario completo) | Apache 2.0 + restricciones Gemma | GGUF | Version completa, 3,85 GB, misma importance matrix |
| google/gemma-4-E2B | 2.348 M | no disponible | Multilingue | Apache 2.0 + restricciones Gemma | safetensors | Checkpoint base original de Google |

No se dispone de datos de benchmarks estandar para comparar con otros modelos de la misma categoria; las unicas metricas publicadas son las internas del autor frente a la version completa.

## Limitaciones y advertencias

- Es un modelo base, no ajustado por instrucciones: no debe usarse con formato de chat ni esperar respuestas a ordenes.
- La calidad en idiomas distintos del sueco se degrada de forma medible: en ingles solo el 54,2 % de las lineas se tokenizan igual y la primera palabra correcta baja del 56,0 % al 54,4 %.
- La tasa de acierto en la primera palabra es baja incluso en sueco (44,2 %), por lo que las sugerencias requieren revision o filtrado.
- Riesgo de alucinacion y de continuaciones incoherentes inherente a un modelo base de 2.300 millones de parametros.
- No incluye los encoders de vision ni de audio del modelo original.
- La licencia Apache 2.0 no exonera de las restricciones de uso de la familia Gemma (Terminos de Uso, Politica de Uso Prohibido y Declaracion de Uso Previsto), que siguen aplicando a estos pesos.
- No es una version oficial de Google; "Gemma" es una marca de Google LLC y el repositorio no esta afiliado ni patrocinado por Google.
- El recorte de vocabulario implica que las palabras fuera del vocabulario se representan con tokens mas cortos o bytes, lo que aumenta la longitud efectiva de la secuencia y puede empeorar la prediccion.
- No se documenta la longitud de contexto soportada, lo que impide planificar usos con ventanas largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E2B-sv-GGUF
- Version completa del mismo autor: https://huggingface.co/Animateus/gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de Uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de Uso Prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaracion de Uso Previsto de Gemma: https://ai.google.dev/gemma/intended_use_statement
