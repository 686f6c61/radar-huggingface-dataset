# Animateus/gemma-4-E2B-it-GGUF

## Resumen

`Animateus/gemma-4-E2B-it-GGUF` es una distribucion en formato GGUF de un checkpoint base de Google, `google/gemma-4-E2B`, preparada por el usuario Animateus para su uso con llama.cpp. A pesar del sufijo `-it` en el nombre del repositorio, la propia model card aclara que se trata de un checkpoint base sin ajuste por instrucciones: debe alimentarse con texto plano para continuar, no con formatos de chat. El modelo cuenta con 2.390.085.923 parametros totales y un vocabulario original de 262.144 tokens, del que aproximadamente la mitad de los parametros corresponden a tablas de embeddings.

La particularidad de esta distribucion es que el vocabulario ha sido recortado de 262.144 a 47.075 tokens, conservando unicamente aquellos que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los necesarios para las fusiones del tokenizador y todos los tokens de control, byte y ASCII imprimibles. El resultado es un fichero de 1,98 GB frente a los 3,85 GB de la version completa, con identificadores de token renumerados y tokens especiales remapeados. El recorte se realizo con scripts propios de TypeSeer, la empresa para la que se preparo el modelo, orientado a sugerencias de texto en dispositivo.

El modelo es relevante como ejemplo de optimizacion agresiva de vocabulario para despliegue en dispositivo: reduce el peso del fichero casi a la mitad y mejora los tiempos de inferencia en CPU, a costa de un deterioro medible en idiomas distintos del italiano. No incluye los codificadores de audio ni de vision del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4); detalles de capas y atencion no disponibles |
| Parametros totales | 2.390.085.923 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con importance matrix (unico fichero publicado) |
| Idiomas soportados | Italiano (optimizado); otros idiomas funcionan con peor rendimiento; lista oficial no disponible |
| Licencia | Apache 2.0, sujeta ademas a Gemma Terms of Use, Gemma Prohibited Use Policy y Gemma Intended Use Statement |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El checkpoint subyacente es `google/gemma-4-E2B`, un transformer de la familia Gemma 4 con 2.390.085.923 parametros. La model card no detalla el numero de capas, la configuracion de atencion ni el volumen o composicion de los datos de entrenamiento originales, por lo que esos datos se consideran no disponibles. Un rasgo estructural relevante es que aproximadamente la mitad de los parametros corresponden a tablas de embeddings con una fila por token (`token_embd` y `per_layer_token_embd`), lo que hace que el vocabulario tenga un peso desproporcionado en el tamano total del modelo.

La intervencion de esta distribucion es exclusivamente de vocabulario: se convirtio el checkpoint a bf16 con `convert_hf_to_gguf.py` de llama.cpp (build b11115), se recorto el vocabulario, se renumera los identificadores de token y se remapean los tokens especiales, y finalmente se cuantizo a Q6_K usando la misma importance matrix que `Animateus/gemma-4-E2B-GGUF`. Las capas y los pesos restantes son identicos al original. No se incluyen los codificadores de audio ni de vision. No hay informacion sobre RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto por continuacion: el modelo es un checkpoint base, por lo que la interfaz natural es completar texto plano, no seguir instrucciones en formato chat.
- Sugerencia de texto en dispositivo: caso para el que fue preparado, integrado en TypeSeer.
- Razonamiento y codigo: capacidades heredadas del checkpoint Gemma 4 base; no se documentan resultados especificos en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Multilingue: funciona en otros idiomas distintos del italiano, pero con peor prediccion porque las palabras ausentes del vocabulario se deletrean con tokens mas cortos o bytes.
- Vision y audio: no incluidos en este fichero GGUF.
- Modo thinking: no disponible.

## Casos de uso

- Sugerencia de texto en dispositivo en italiano: el modelo esta optimizado para continuar texto en italiano con un vocabulario recortado, lo que permite integrarlo en teclados o editores con requisitos de memoria reducidos (236 MB de pico en la prueba de 120 pulsaciones).
- Autocompletado en aplicaciones de escritorio: con 1,98 GB de fichero y ejecucion via llama.cpp en CPU, es viable en equipos sin GPU dedicada; la model card reporta 1,9 s y 0,4 s de CPU para 120 pulsaciones en su banco de pruebas.
- Prototipado de continuacion de texto: util para experimentar con la familia Gemma 4 en entornos con poca VRAM o RAM, aceptando la perdida de calidad fuera del italiano.
- Generacion de texto en italiano en entornos con restricciones de almacenamiento: el recorte de vocabulario reduce el fichero de 3,85 GB a 1,98 GB, lo que facilita su distribucion en aplicaciones moviles o embebidas.
- Filtrado y clasificacion por continuacion: al ser un modelo base, puede usarse para puntuar continuaciones de texto (por ejemplo, comparar probabilidades de frases candidatas) en lugar de para dialogar.
- Evaluacion comparativa de vocabularios: sirve como referencia para medir el impacto del recorte de vocabulario en calidad y velocidad frente a la version completa `Animateus/gemma-4-E2B-GGUF`.

## Benchmarks y rendimiento

La model card incluye mediciones internas de TypeSeer sobre continuacion de texto (longitud media, temperatura 0), comparando el modelo recortado con la version completa:

| Idioma | Recortado para el | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| it | si | 100,0% | 91,9% | 2,21 → 2,22 | 49,3% → 47,9% |
| en | no | 21,7% | 52,0% | 2,36 → 2,28 | 56,0% → 53,8% |

Rendimiento medido con 120 pulsaciones: version completa 2,3 s, 0,9 s de CPU y 373 MB de pico; version recortada 1,9 s, 0,4 s de CPU y 236 MB de pico. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero Q6_K ocupa 1,98 GB; la model card reporta un pico de 236 MB de memoria durante la prueba de 120 pulsaciones, lo que sugiere un consumo efectivo bajo en ese escenario.
- GPU recomendadas: no disponibles; el modelo esta pensado para ejecucion en CPU con llama.cpp.
- Compatibilidad con GPU de consumo: el tamano del fichero permite cargarlo en GPUs de consumo con 4 GB o mas de VRAM, aunque no se documentan pruebas.
- Opciones de despliegue: llama.cpp (herramienta de referencia, con `llama-cli` y `llama-server`); compatibilidad declarada con endpoints (`endpoints_compatible` en los tags).
- Latencia y throughput: 1,9 s para 120 pulsaciones en la prueba de TypeSeer, con 0,4 s de CPU; no se publican tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Animateus/gemma-4-E2B-it-GGUF (este) | 2,39 B | no disponible | GGUF Q6_K, vocabulario recortado a 47.075 tokens | Apache 2.0 + restricciones Gemma | 1,98 GB; optimizado para italiano |
| Animateus/gemma-4-E2B-GGUF | 2,39 B | no disponible | GGUF, vocabulario completo de 262.144 tokens | Apache 2.0 + restricciones Gemma | 3,85 GB; referencia completa del mismo autor |
| google/gemma-4-E2B | 2,39 B | no disponible | safetensors (checkpoint base) | Apache 2.0 + restricciones Gemma | Checkpoint original de Google, incluye codificadores de audio y vision |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El nombre del repositorio incluye `-it`, pero la model card confirma que es un checkpoint base sin ajuste por instrucciones; no debe usarse con formato de chat esperando obediencia a instrucciones.
- El recorte de vocabulario degrada notablemente el rendimiento fuera del italiano: solo el 21,7% de las lineas de prueba en ingles se tokenizan igual y la tasa de sugerencia correcta cae al 52,0%.
- Los identificadores de token estan renumerados y los tokens especiales remapeados, lo que rompe la compatibilidad con tokenizadores y herramientas que asuman el vocabulario original de Gemma 4.
- No incluye los codificadores de vision ni de audio del modelo original.
- Riesgo de alucinacion inherente a un modelo base de 2,39 B parametros; no se documentan evaluaciones de sesgo.
- La licencia Apache 2.0 convive con las restricciones de uso de Google para la familia Gemma (Terms of Use, Prohibited Use Policy, Intended Use Statement), que siguen aplicando a estos pesos.
- Es una distribucion no oficial: no esta afiliada, respaldada ni patrocinada por Google, y "Gemma" es una marca de Google LLC.
- No se dispone de informacion sobre longitud de contexto, composicion de datos de entrenamiento ni evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E2B-it-GGUF
- Version completa del mismo autor: https://huggingface.co/Animateus/gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Gemma Intended Use Statement: https://ai.google.dev/gemma/intended_use_statement
