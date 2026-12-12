# Animateus/gemma-4-E2B-tr-en-GGUF

## Resumen

`Animateus/gemma-4-E2B-tr-en-GGUF` es una distribucion GGUF derivada del checkpoint base `google/gemma-4-E2B` de Google, publicada por el usuario Animateus para su uso con llama.cpp. No es un lanzamiento oficial de Google: se trata de una conversion y modificacion del vocabulario original orientada a un producto concreto, TypeSeer, que realiza sugerencias de texto en dispositivo. El modelo conserva la arquitectura y los pesos de Gemma 4 E2B, con 2.783.486.499 parametros totales, pero reduce el vocabulario de 262.144 tokens a 84.556, eliminando las filas de embedding asociadas a tokens poco frecuentes en turco e ingles estadounidense.

El problema que resuelve es el tamano del fichero: al recortar las tablas de embeddings, que representan aproximadamente la mitad de los parametros del modelo, el GGUF pasa de 3,85 GB a 2,31 GB en cuantizacion Q6_K. Esto lo hace mas adecuado para inferencia local en dispositivos con recursos limitados, que es el escenario de uso declarado por el autor. La contrapartida es una degradacion medible en idiomas distintos del turco y el ingles, documentada por el propio autor.

Es relevante ahora porque ejemplifica una tecnica de optimizacion poco habitual en la distribucion de modelos: el recorte de vocabulario guiado por frecuencia en corpus reales (FineWeb y FineWeb-2), con renumeracion de ids de token y remapeo de tokens especiales. La ficha describe el modelo tal como se publica, sin datos adicionales sobre arquitectura interna o entrenamiento que no aparezcan en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B); detalles internos no disponibles |
| Parametros totales | 2.783.486.499 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (importance-weighted, con imatrix) |
| Idiomas soportados | Turco e ingles estadounidense (optimizado); otros idiomas funcionan con degradacion |
| Licencia | Apache 2.0, con terminos adicionales de Gemma (Terms of Use, Prohibited Use Policy, Intended Use Statement) |
| Formato de pesos | GGUF (llama.cpp) |
| Vocabulario | 84.556 tokens (recortado desde 262.144) |
| Tamano del fichero | 2,31 GB |
| Encoders de vision y audio | no incluidos |
| Build de conversion | llama.cpp `convert_hf_to_gguf.py`, build b11115 |

## Arquitectura y entrenamiento

El modelo es una conversion del checkpoint base `google/gemma-4-E2B` a formato GGUF, realizada en bf16 con la herramienta `convert_hf_to_gguf.py` de llama.cpp (build b11115), seguida de un recorte de vocabulario y una cuantizacion a Q6_K con la misma importance matrix que la version completa del mismo autor. No se ha realizado ningun ajuste fino ni entrenamiento adicional: las capas y los pesos son identicos a los del checkpoint original, salvo por la eliminacion de filas en `token_embd` y `per_layer_token_embd` y la reordenacion de ids.

La innovacion tecnica principal es el recorte de vocabulario. Se conservaron los tokens que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para las merges del tokenizador y todos los tokens de control, byte y ASCII imprimible. El resto se elimino, junto con sus entradas y merges del tokenizador, y los ids se renumeraron con remapeo de tokens especiales. Los scripts de recorte son propios de TypeSeer. No se dispone de informacion sobre el numero de tokens de entrenamiento original, composicion del dataset ni si hubo RLHF o DPO en el checkpoint base.

## Capacidades

- Generacion de texto por continuacion, en modo base: el modelo no esta ajustado para instrucciones y debe alimentarse con texto en bruto, no con formato de chat.
- Sugerencia de texto en dispositivo (text continuation), que es el caso de uso declarado por el autor.
- Soporte de turco e ingles estadounidense con calidad practicamente identica a la version completa, segun las mediciones del autor.
- Uso funcional en otros idiomas mediante tokens mas cortos o bytes, con degradacion notable del rendimiento.
- No incluye capacidades de vision ni de audio: los encoders correspondientes fueron excluidos de la conversion.
- Soporte de tool calling, function calling y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al turco y al ingles; el resto de idiomas no esta optimizado.

## Casos de uso

- Sugerencias de texto en teclados moviles y editores: el modelo esta disenado para continuacion de texto en dispositivo, con baja latencia y huella de memoria reducida (252 MB de pico en la prueba del autor), lo que encaja en aplicaciones de autocompletado.
- Autocompletado en entornos de escritorio con CPU: con 0,5 s de CPU para 120 pulsaciones en la medicion del autor, es viable en equipos sin GPU dedicada.
- Prototipado de funciones de escritura asistida en turco: el recorte preserva el 97,6% de segmentaciones identicas y el 87,5% de sugerencias identicas respecto al modelo completo en turco.
- Aplicaciones de escritura asistida en ingles estadounidense: mantiene el 97,6% de segmentaciones identicas y el 72,0% de sugerencias identicas, con 2,38 caracteres ahorrados por posicion.
- Despliegue en dispositivos con almacenamiento limitado: el fichero de 2,31 GB frente a 3,85 GB del modelo completo reduce los requisitos de disco y de memoria en produccion.
- Experimentacion con tecnicas de recorte de vocabulario: sirve como referencia para estudiar el impacto del recorte guiado por frecuencia en la calidad de continuacion de texto.
- Integracion en pipelines de llama.cpp: la etiqueta `endpoints_compatible` y el formato GGUF permiten servirlo con las herramientas estandar del ecosistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor proporciona mediciones propias de su prueba de continuacion de texto:

| Idioma | Recortado para el | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| Turco (tr) | Si | 97,6% | 87,5% | 1,00 → 1,01 | 30,9% → 31,1% |
| Ingles (en) | Si | 97,6% | 72,0% | 2,36 → 2,38 | 56,0% → 55,9% |
| Polaco (pl) | No | 0,0% | 13,4% | 1,75 → 0,35 | 40,4% → 13,8% |

Mediciones de rendimiento en la prueba de 120 pulsaciones: modelo completo 2,3 s, 0,9 s de CPU y 373 MB de pico de memoria; modelo recortado 1,8 s, 0,5 s de CPU y 252 MB de pico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero Q6_K ocupa 2,31 GB, por lo que la memoria necesaria sera del orden de esa cifra mas el espacio de trabajo del contexto.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: el tamano del fichero sugiere que cabe en GPUs de consumo con al menos 4 GB de memoria, aunque el autor no lo confirma.
- Despliegue: llama.cpp (probado con `llama-cli`); tambien compatible con endpoints segun la etiqueta del repositorio. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: el autor reporta 1,8 s para 120 pulsaciones con 0,5 s de CPU y 252 MB de pico en su prueba concreta; no hay datos de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| Animateus/gemma-4-E2B-tr-en-GGUF | 2.783.486.499 | no disponible | 84.556 | GGUF Q6_K | Apache 2.0 + terminos Gemma | Recorte de vocabulario para tr/en; 2,31 GB |
| Animateus/gemma-4-E2B-GGUF | 2.783.486.499 | no disponible | 262.144 | GGUF | Apache 2.0 + terminos Gemma | Version completa; 3,85 GB en Q6_K |
| google/gemma-4-E2B | 2.783.486.499 | no disponible | 262.144 | safetensors (presumiblemente) | Apache 2.0 + terminos Gemma | Checkpoint base original de Google |

No se dispone de datos de rendimiento comparativo con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario degrada gravemente el rendimiento en idiomas no contemplados: en polaco la primera palabra correcta cae del 40,4% al 13,8% y los caracteres ahorrados pasan de 1,75 a 0,35.
- Es un checkpoint base, no ajustado a instrucciones: no debe usarse con formato de chat ni esperar respuestas a ordenes directas.
- No incluye vision ni audio, pese a que el modelo original podria disponer de esos encoders.
- La licencia Apache 2.0 no anula los terminos adicionales de Gemma (Terms of Use, Prohibited Use Policy, Intended Use Statement), que siguen aplicandose a los pesos.
- No es un lanzamiento oficial de Google; "Gemma" es marca de Google LLC y el repositorio no esta afiliado ni respaldado por la compania.
- Riesgo de alucinacion: no evaluado en la informacion disponible, pero es inherente a un modelo base de generacion de texto.
- Sesgos conocidos: no documentados en la model card.
- No hay datos publicados sobre longitud de contexto, por lo que no puede garantizarse el comportamiento en ventanas largas.
- El modelo esta pensado para continuacion de texto; su uso en otras tareas (codigo, matematicas, razonamiento) no esta validado por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E2B-tr-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Version completa del mismo autor: https://huggingface.co/Animateus/gemma-4-E2B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Gemma Intended Use Statement: https://ai.google.dev/gemma/intended_use_statement
