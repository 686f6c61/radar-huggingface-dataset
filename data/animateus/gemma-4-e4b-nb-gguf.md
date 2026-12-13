# Animateus/gemma-4-E4B-nb-GGUF

## Resumen

`Animateus/gemma-4-E4B-nb-GGUF` es una distribucion en formato GGUF del checkpoint base `google/gemma-4-E4B`, publicada por el usuario Animateus (responsable tambien de la conversion completa de referencia, `Animateus/gemma-4-E4B-GGUF`). No es una version oficial de Google: se trata de una adaptacion orientada a un caso de uso muy concreto, la generacion de sugerencias de texto en dispositivo para la aplicacion TypeSeer.

El cambio principal respecto al modelo original es una reduccion drastica del vocabulario. El checkpoint de Google dispone de 262.144 tokens; esta version conserva 45.829, eliminando las filas correspondientes de las tablas de embeddings (`token_embd` y `per_layer_token_embd`) y reindexando los ids. El resultado es un fichero Q6_K de 3,84 GB frente a los 6,22 GB de la conversion completa, con el objetivo de reducir el uso de memoria y el coste de computo en CPU.

El modelo conserva 4.638.484.010 parametros y esta pensado exclusivamente para continuacion de texto en noruego bokmal (nb), aunque mantiene un funcionamiento degradado en otros idiomas. Es relevante como ejemplo de tecnica de compresion de vocabulario aplicada a un modelo de lenguaje pequeno para despliegue local, no como sustituto generalista del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de `google/gemma-4-E4B`); detalles de atencion no disponibles |
| Parametros totales | 4.638.484.010 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (importance-weighted, con importance matrix); el repo solo publica ese fichero |
| Idiomas soportados | Noruego bokmal (objetivo); otros idiomas funcionan con vocabulario truncado y calidad degradada |
| Licencia | Apache 2.0, con las restricciones de uso de la familia Gemma que siguen aplicando |
| Formato de pesos | GGUF (un unico fichero `gemma-4-E4B-nb.Q6_K.gguf`, 3,84 GB) |

## Arquitectura y entrenamiento

El modelo es una conversion del checkpoint base `google/gemma-4-E4B` realizada con `convert_hf_to_gguf.py` de llama.cpp (build b11115), convertido a bf16, posteriormente recortado en vocabulario y finalmente cuantizado a Q6_K usando la misma importance matrix que la conversion completa de Animateus. No hay reentrenamiento ni ajuste fino: las capas y los pesos son identicos a los del modelo original; solo cambian las dimensiones de las tablas de embeddings y el tokenizador.

El recorte del vocabulario se realizo conservando todo token que aparece al menos 3 veces en aproximadamente 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para construirlos, y todos los tokens de control, de byte y ASCII imprimibles. Se eliminaron las filas restantes de `token_embd` y `per_layer_token_embd`, junto con las entradas y merges correspondientes del tokenizador, y se renumeraron los ids (incluidos los de tokens especiales). Los codificadores de audio y vision no estan incluidos en el fichero. No se dispone de informacion sobre el numero de tokens de entrenamiento original ni sobre el proceso de alineacion (RLHF/DPO) del modelo base.

## Capacidades

- Generacion y continuacion de texto en modo base (no instruction-tuned): se debe alimentar con texto sin formato de chat.
- Sugerencias de continuacion de texto en noruego bokmal, con un 100 % de coincidencia de tokenizacion respecto al modelo completo en las pruebas del autor.
- Tokenizacion eficiente en noruego bokmal: 1,67 caracteres ahorrados por posicion, identico al modelo completo.
- Funcionamiento degradado en otros idiomas: en ingles la coincidencia de tokenizacion cae al 37,3 % y la tasa de sugerencia acertada al 54,5 % (frente a 56,6 % del modelo completo).
- No incluye tool calling, function calling, capacidades de agente, modo thinking, vision ni audio en este fichero.
- Compatible con endpoints de inferencia (tag `endpoints_compatible`) y con el ecosistema llama.cpp.

## Casos de uso

- Sugerencias de texto en dispositivo para teclados y apps de escritura: es el proposito declarado del modelo; su tamano de 3,84 GB y su consumo medido (390 MB de pico de memoria, 0,6 s de CPU para 120 pulsaciones) lo hacen viable en portatiles y equipos sin GPU dedicada.
- Autocompletado en noruego bokmal en entornos con recursos limitados: el recorte de vocabulario reduce el peso del fichero un 38 % respecto a la conversion completa sin perdida medible en ese idioma.
- Prototipado rapido de continuacion de texto con llama.cpp: el comando `llama-cli -hf Animateus/gemma-4-E4B-nb-GGUF:Q6_K` permite probar el modelo sin descargar la conversion completa.
- Investigacion sobre compresion de vocabulario: sirve como caso de estudio reproducible de como el recorte de embeddings afecta a la calidad por idioma, con mediciones publicadas de tokens coincidentes y caracteres ahorrados.
- Generacion de texto base para tareas de completado en noruego en pipelines de procesamiento por lotes en CPU, donde el ahorro de memoria frente a la version de 6,22 GB es determinante.
- Evaluacion comparativa de cuantizaciones Q6_K con importance matrix frente a otras conversiones del mismo checkpoint base para tareas de continuacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor publica unicamente mediciones internas de su prueba de continuacion de texto:

| Metrica | Modelo completo | Version recortada (nb) |
|---|---|---|
| Tokens coincidentes, nb | 100,0 % | 100,0 % |
| Sugerencia coincidente, nb | 77,6 % | 77,6 % |
| Caracteres ahorrados por posicion, nb | 1,67 | 1,67 |
| Primera palabra correcta, nb | 43,3 % | 43,2 % |
| Tokens coincidentes, en | 100,0 % | 37,3 % |
| Sugerencia coincidente, en | 54,5 % | 54,5 % |
| Caracteres ahorrados por posicion, en | 2,36 | 2,29 |
| Primera palabra correcta, en | 56,6 % | 54,5 % |

Mediciones de ejecucion (120 pulsaciones): modelo completo 3,4 s de pared, 1,0 s de CPU y 535 MB de pico; version recortada 4,1 s de pared, 0,6 s de CPU y 390 MB de pico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero Q6_K ocupa 3,84 GB, por lo que se necesita al menos esa cantidad de memoria (RAM o VRAM) mas overhead del runtime.
- GPU recomendadas: no especificadas por el autor; por tamano, cabe en GPUs de consumo con 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU de consumo: si, siempre que se disponga de al menos 6-8 GB de memoria libre; tambien funciona en CPU pura, que es el escenario medido por el autor.
- Opciones de despliegue: llama.cpp (probado con build b11115), Ollama y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere soporte en endpoints de inferencia.
- Latencia y throughput: en la prueba del autor, 120 pulsaciones en 4,1 s de pared con 0,6 s de CPU y 390 MB de pico en CPU. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `Animateus/gemma-4-E4B-nb-GGUF` (este) | 4,64 B | no disponible | GGUF Q6_K | Apache 2.0 + restricciones Gemma | Vocabulario recortado a 45.829 tokens, solo texto, sin vision ni audio |
| `Animateus/gemma-4-E4B-GGUF` | 4,64 B | no disponible | GGUF | Apache 2.0 + restricciones Gemma | Conversion completa, 6,22 GB en Q6_K, vocabulario de 262.144 tokens |
| `google/gemma-4-E4B` | 4,64 B | no disponible | safetensors | Apache 2.0 + restricciones Gemma | Checkpoint base original, incluye codificadores de vision y audio |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint base, no instruction-tuned: no debe usarse con plantillas de chat ni para seguir instrucciones.
- El recorte de vocabulario degrada notablemente el rendimiento fuera del noruego bokmal: en ingles la tokenizacion coincide solo en el 37,3 % de los casos y la primera palabra acertada baja del 56,6 % al 54,5 %.
- No incluye los codificadores de vision ni de audio del modelo original; solo procesa texto.
- Riesgo de alucinacion propio de un modelo base de 4,64 B sin alineacion; no apto para generacion de hechos sin verificacion.
- Aunque la licencia del repositorio es Apache 2.0, siguen aplicando los terminos de uso de Gemma, la politica de uso prohibido y la declaracion de uso previsto de Google; el uso comercial esta sujeto a esas restricciones.
- No es una publicacion oficial de Google; "Gemma" es marca registrada de Google LLC y este repositorio no esta afiliado ni respaldado por la compania.
- No hay informacion sobre la longitud de contexto soportada, los sesgos del modelo base ni el proceso de alineacion original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E4B-nb-GGUF
- Conversion completa de referencia: https://huggingface.co/Animateus/gemma-4-E4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaracion de uso previsto de Gemma: https://ai.google.dev/gemma/intended_use_statement
