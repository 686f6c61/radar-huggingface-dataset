# Animateus/gemma-4-E2B-cs-en-GGUF

## Resumen

`Animateus/gemma-4-E2B-cs-en-GGUF` es una cuantizacion GGUF Q6_K del checkpoint base `google/gemma-4-E2B` de Google, publicada por el usuario Animateus para su uso con llama.cpp. No es una version oficial de Google: es una redistribucion derivada que modifica el vocabulario del modelo para reducir su tamano en disco, orientada a la generacion de sugerencias de texto en dispositivo (on-device) dentro del producto TypeSeer.

La modificacion principal consiste en recortar el vocabulario original de 262.144 tokens a 86.248, conservando los tokens que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2) para checo e ingles americano, ademas de los tokens necesarios para las fusiones del tokenizador y los de control, byte y ASCII imprimible. Como aproximadamente la mitad de los parametros del modelo son tablas de embeddings con una fila por token, el recorte reduce el fichero de 3,85 GB a 2,32 GB.

El modelo tiene 2.801.245.731 parametros totales y se distribuye bajo licencia Apache 2.0, con las restricciones de uso adicionales de la familia Gemma que Google mantiene. Es un checkpoint base, no ajustado por instrucciones, pensado para continuacion de texto con texto plano, no para formato de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), checkpoint base; sin encoders de audio ni vision |
| Parametros totales | 2.801.245.731 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con importance matrix (imatrix); un unico fichero |
| Idiomas soportados | Checo e ingles americano (vocabulario recortado para estos idiomas); otros idiomas funcionan con peor rendimiento |
| Licencia | Apache 2.0, con Gemma Terms of Use, Prohibited Use Policy e Intended Use Statement aplicables |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E2B`, un transformer de la familia Gemma 4 con 2.801 millones de parametros. La model card no detalla la composicion del dataset de entrenamiento original, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion de esta publicacion no esta en la arquitectura sino en la compresion del vocabulario. El autor convirtio el checkpoint a bf16 con `convert_hf_to_gguf.py` (build b11115 de llama.cpp), recorto las filas de `token_embd` y `per_layer_token_embd` correspondientes a tokens poco frecuentes, elimino las entradas y fusiones del tokenizador asociadas, renumeró los ids de token y remapeo los ids de tokens especiales, y finalmente cuantizo a Q6_K usando la misma importance matrix que `Animateus/gemma-4-E2B-GGUF`. Las capas y el resto de pesos quedan sin cambios respecto al modelo completo. El recorte se realizo con scripts propios de TypeSeer.

## Capacidades

- Generacion y continuacion de texto en checo e ingles americano, con calidad practicamente identica al modelo completo en estos dos idiomas.
- Prediccion de texto para autocompletado y sugerencias en dispositivo, que es el caso de uso declarado.
- Manejo de otros idiomas de forma degradada: las palabras fuera del vocabulario se representan con tokens mas cortos o bytes, con peor prediccion.
- No incluye capacidades de vision ni de audio: los encoders correspondientes fueron excluidos del fichero.
- No es un modelo ajustado por instrucciones: no se debe usar con formato de chat, sino con texto plano para continuar.
- Soporte de tool calling, function calling, agentes o modo de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Autocompletado de texto en dispositivo dentro de aplicaciones de escritorio o moviles: el modelo esta disenado para TypeSeer y funciona con llama.cpp en CPU con un consumo de memoria bajo (254 MB de pico en la prueba de 120 pulsaciones), lo que lo hace apto para equipos sin GPU.
- Sugerencias de escritura en checo: el vocabulario recortado conserva el 100 % de los tokens de las lineas de prueba en checo y mantiene el mismo numero de caracteres ahorrados por posicion (1,37) que el modelo completo.
- Sugerencias de escritura en ingles americano: conserva el 97,6 % de los tokens y practicamente el mismo ahorro de caracteres (2,36 frente a 2,37), con una tasa de sugerencia identica del 72,1 %.
- Asistentes de redaccion ligeros en entornos con recursos limitados: al ocupar 2,32 GB y no requerir GPU, se puede desplegar en portatiles y estaciones de trabajo modestas mediante llama.cpp.
- Prototipado rapido de continuacion de texto: el comando `llama-cli -hf Animateus/gemma-4-E2B-cs-en-GGUF:Q6_K` permite probar el modelo sin descargar el checkpoint completo.
- Filtrado o generacion de texto en pipelines de bajo coste donde el idioma este acotado a checo o ingles americano, aprovechando la reduccion de tamano y de CPU (0,5 s de CPU frente a 1,0 s del modelo completo en la prueba de 120 pulsaciones).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye mediciones propias de la prueba de continuacion de texto de TypeSeer (longitud media, temperatura 0):

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados, completo → recortado | Primera palabra correcta, completo → recortado |
|---|---|---|---|---|---|
| cs | si | 100,0 % | 89,7 % | 1,37 → 1,37 | 39,3 % → 39,4 % |
| en | si | 97,6 % | 72,1 % | 2,36 → 2,37 | 56,0 % → 55,9 % |
| pl | no | 0,0 % | 18,2 % | 1,75 → 0,52 | 40,4 % → 19,3 % |

Prueba de rendimiento con 120 pulsaciones: modelo completo 2,3 s, 1,0 s de CPU, 379 MB de pico; modelo recortado 2,0 s, 0,5 s de CPU, 254 MB de pico.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q6_K ocupa 2,32 GB; en CPU no requiere VRAM y en GPU necesita al menos unos 3 GB para cargar pesos y contexto.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabe en GPUs consumer con 4 GB o mas de VRAM.
- Cabe en GPU consumer: si, en modelos con 4 GB o mas de memoria.
- Opciones de despliegue: llama.cpp (probado con `llama-cli`); el repositorio incluye la etiqueta `endpoints_compatible`.
- Latencia y throughput: en la prueba del autor, 2,0 s para 120 pulsaciones con 0,5 s de CPU y 254 MB de pico en CPU; no se proporcionan datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Animateus/gemma-4-E2B-cs-en-GGUF | 2.801.245.731 | no disponible | checo e ingles americano | Apache 2.0 + restricciones Gemma | GGUF Q6_K |
| Animateus/gemma-4-E2B-GGUF (completo) | 2.801.245.731 | no disponible | multilingue (262.144 tokens) | Apache 2.0 + restricciones Gemma | GGUF |
| google/gemma-4-E2B (base) | 2.801.245.731 | no disponible | multilingue | Apache 2.0 + restricciones Gemma | safetensors |

Frente al GGUF completo, la version recortada ocupa 2,32 GB en lugar de 3,85 GB, mantiene el rendimiento en checo e ingles americano y lo degrada de forma notable en otros idiomas (en polaco, los caracteres ahorrados caen de 1,75 a 0,52 y la primera palabra correcta del 40,4 % al 19,3 %).

## Limitaciones y advertencias

- El vocabulario esta recortado: cualquier idioma distinto del checo y el ingles americano pierde calidad de forma medible, como muestra el caso del polaco.
- Es un checkpoint base, no ajustado por instrucciones; usarlo con formato de chat produce resultados deficientes.
- No incluye encoders de vision ni de audio, por lo que no admite entradas multimodales.
- No es una publicacion oficial de Google; "Gemma" es una marca de Google LLC y el repositorio no esta afiliado ni respaldado por Google.
- Aunque la licencia es Apache 2.0, siguen aplicandose los Gemma Terms of Use, la Prohibited Use Policy y el Intended Use Statement de Google, que no quedan anulados por la redistribucion.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion proporcionada; al ser un modelo base, no hay garantias de fidelidad factual.
- Longitud de contexto no documentada; conviene verificarla antes de usarlo en produccion con entradas largas.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Animateus/gemma-4-E2B-cs-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- GGUF completo de referencia: https://huggingface.co/Animateus/gemma-4-E2B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Gemma Intended Use Statement: https://ai.google.dev/gemma/intended_use_statement
