# gerlanss/MiniCPM5-15B-A2.5B-ExpertsFirst-GGUF

## Resumen

MiniCPM5-15B-A2.5B-ExpertsFirst-GGUF es una cuantizacion experimental en formato GGUF del modelo MiniCPM5-15B-A2.5B desarrollado por OpenBMB. La publica el usuario gerlanss como una distribucion derivada, no oficial, orientada a reducir el peso del modelo de los aproximadamente 30 GB en BF16 a unos 4,64 GiB mediante una receta de precision mixta agresiva. El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de 15.002.556.640 parametros totales, de los cuales unos 2.500 millones se activan por token, segun indica el propio nombre del modelo.

La innovacion principal de esta publicacion no es el modelo en si, sino el empaquetado: los tensores de expertos se colocan primero ("ExpertsFirst") para favorecer el cacheado de expertos en memoria, y se aplica una receta de cuantizacion mixta (IQ2_XS en las puertas y proyecciones up de los expertos, IQ2_S en las proyecciones down y Q5_K en embeddings y capa de salida) que el cuantizador reporta como 2,6513 bits por peso. El resultado es un modelo de unos 5 GB que puede ejecutarse en GPU de consumo, a costa de una perdida de calidad no cuantificada formalmente.

Es relevante ahora porque demuestra que un MoE de 15B puede comprimirse hasta caber en tarjetas de 12 GB como la RTX 3060 manteniendo velocidades de generacion de entre 70 y 125 tokens por segundo en las pruebas locales del autor, aunque se trata de una publicacion de descargas y likes nulos, sin validacion comunitaria y con soporte de runtime aun experimental. El modelo es solo de texto y soporta ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parametros totales | 15.002.556.640 |
| Parametros activos | Aproximadamente 2.500 millones (segun el nombre del modelo base; no confirmado en la informacion disponible) |
| Longitud de contexto | 122.880 tokens asignados en la prueba local; el modelo base anuncia un contexto nativo mayor, no validado en esta publicacion |
| Tipos de cuantizacion | GGUF de precision mixta: IQ2_XS (puertas y up de expertos), IQ2_S (down de expertos), Q5_K (embeddings y salida); 2,6513 bits por peso reportados |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 (la del modelo base; se aplican sus terminos) |
| Formato de pesos | GGUF, dos shards que suman 4.977.162.752 bytes (4,64 GiB) |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-15B-A2.5B es un transformer con mezcla de expertos de OpenBMB. Esta publicacion no entrena ni ajusta el modelo: parte del GGUF oficial en BF16 (SHA-256 `46fafffe4cfa5349e07837399509bcf513628f97df231a13f6815ed9ffceb018`) y aplica una cuantizacion de precision mixta a partir de la receta Q4_K_M. La matriz de importancia (imatrix) proviene de la cuantizacion de bartowski (SHA-256 `2028773b15ab6750ecae6d08be7c8ec1cf7d714b833db027c99093b2b41387b5`), cuya calibracion no fue realizada por este autor.

La unica modificacion estructural respecto al original es el reordenamiento de tensores "ExpertsFirst", que coloca los tensores de expertos al principio del archivo para adaptarse mejor a estrategias de cacheado de expertos. No cambia la arquitectura del modelo. No hay informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre fases de RLHF o DPO del modelo base; esos datos corresponderian a la documentacion de OpenBMB, no incluida aqui. El perfil exacto de cuantizacion se incluye en el repositorio.

## Capacidades

- Generacion de texto conversacional en ingles y chino, con soporte de plantilla de chat via `--jinja` en llama.cpp.
- Razonamiento multi-turno gracias a la ventana de contexto amplia (hasta 122.880 tokens asignados en la prueba local).
- Ejecucion como servidor con API compatible con OpenAI (en RustingStrata) o con llama-server.
- Capacidad de mezcla de expertos con enrutamiento disperso: aproximadamente 2.500 millones de parametros activos por token sobre 15.000 millones totales.
- No se documentan capacidades de vision, audio, tool calling ni function calling en esta publicacion; tratandose de un modelo solo de texto, no deben asumirse.
- No se documenta un modo "thinking" explicito; si el modelo base lo tuviera, no se menciona en la model card de esta cuantizacion.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de consumo: con 4,64 GiB de pesos y una RTX 3060 de 12 GiB, el modelo cabe holgadamente y deja espacio para cache KV en Q8, como demuestra la prueba local del autor.
- Prototipado rapido de asistentes conversacionales en ingles y chino: la API compatible con OpenAI permite sustituir un endpoint en desarrollo sin cambiar el codigo cliente.
- Procesamiento de documentos largos en chino o ingles: la ventana de 122.880 tokens permite resumir o extraer informacion de contratos, articulos o transcripciones extensas en una sola pasada.
- Inferencia local con requisitos de privacidad: al ejecutarse integramente en una maquina de escritorio, es adecuado para escenarios donde los datos no pueden salir del entorno del usuario.
- Experimentacion con tecnicas de cuantizacion extrema y cacheado de expertos: sirve como banco de pruebas para evaluar el equilibrio entre compresion (2,65 bits por peso) y calidad en arquitecturas MoE.
- Servicio de bajo volumen con CPU y GPU mixtas: la opcion `--host-share` de RustingStrata permite descargar parte de los expertos a RAM del sistema, util en equipos con 32 GiB de RAM como el del autor.
- Evaluacion comparativa de runtimes: permite contrastar el rendimiento de llama.cpp frente a RustingStrata con el mismo archivo GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor indica explicitamente que no se ha completado ninguna comparacion formal de calidad frente al modelo en BF16.

Las unicas mediciones disponibles son de velocidad de inferencia, en un equipo Windows con i7-9700F, 32 GiB de RAM y RTX 3060 12 GiB, con 4 hilos, limite del 60% de CPU, contexto de 122.880 tokens, cache KV en Q8, chunk de 4.096, un slot y MTP desactivado, generando 128 tokens:

| Tokens de prompt | Procesamiento de prompt (tokens/s) | Generacion (tokens/s) |
|---:|---:|---:|
| 512 | 2.125,2 | 125,6 |
| 8.192 | 2.297,1 | 108,1 |
| 32.768 | 1.372,5 | 71,7 |

El autor advierte que son mediciones locales pequenas, no una garantia general, y que los 4.320 expertos estaban residentes en GPU, sin ejercitar el intercambio con host.

## Requisitos de hardware

- VRAM estimada para los pesos: 4,64 GiB (los dos shards completos).
- VRAM adicional para cache KV: depende del contexto y de la cuantizacion del cache; con Q8 y 122.880 tokens de capacidad el consumo es considerable, aunque el autor no lo cuantifica.
- GPU probada: RTX 3060 de 12 GiB, con todos los expertos en GPU y contexto de 122.880 tokens.
- Cabe en GPU de consumo de 12 GB o mas; en tarjetas de 8 GB requeriria reducir contexto o descargar expertos a RAM del sistema.
- Despliegue con llama.cpp: se recomienda una build compatible con MiniCPM5 (OpenBMB documenta soporte desde b12847; el autor probo b12973) usando `llama-server -ngl 99 -c 65536 -t 4 -fa on -ctk q8_0 -ctv q8_0 --jinja --min-p 0`.
- Despliegue con RustingStrata: requiere una build personalizada con soporte de MiniCPM5 (la version 1.7.0 estandar no lo incluye; hay una contribucion upstream en preparacion). Ejemplo con `--gpu --backend cuda --ctx 122880 --threads 4 --arena --host-share 2 --kv q8 --chunk 4096 --parallel 1 --mtp 0`.
- Throughput observado: 71,7 a 125,6 tokens/s de generacion y 1.372 a 2.297 tokens/s de procesamiento de prompt, segun la longitud del prompt.
- RAM del sistema: 32 GiB en el equipo de prueba; la opcion `--host-share` permite descargar expertos a RAM si falta VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-ExpertsFirst-GGUF (esta publicacion) | 15B totales, ~2,5B activos | 122.880 asignados en prueba local | GGUF mixta, 2,65 bits/peso, 4,64 GiB | Apache 2.0 | Hugging Face, 0 descargas |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B totales, ~2,5B activos | Contexto nativo mayor segun OpenBMB, no detallado aqui | BF16 | Apache 2.0 | Hugging Face (oficial) |
| openbmb/MiniCPM5-15B-A2.5B-GGUF (oficial) | 15B totales, ~2,5B activos | No disponible | GGUF oficial en BF16 y otras | Apache 2.0 | Hugging Face (oficial) |
| bartowski/MiniCPM5-15B-A2.5B-GGUF | 15B totales, ~2,5B activos | No disponible | GGUF con imatrix propia | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar la calidad de estas variantes entre si. La diferencia principal entre esta publicacion y las alternativas es el nivel de compresion (2,65 bits por peso frente a BF16) y el ordenamiento ExpertsFirst, a cambio de una perdida de calidad no medida.

## Limitaciones y advertencias

- Cuantizacion agresiva y experimental: 2,65 bits por peso es un nivel muy bajo; es esperable una degradacion de calidad frente a BF16, aunque el autor no la ha cuantificado.
- Sin validacion comunitaria: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia externa de funcionamiento correcto.
- Soporte de runtime incompleto: RustingStrata 1.7.0 estandar no soporta MiniCPM5; se necesita una build personalizada. En llama.cpp se requiere una version reciente (b12847 o superior).
- La imatrix utilizada no fue calibrada por este autor, sino tomada de la cuantizacion de bartowski; su idoneidad para esta receta mixta no esta verificada.
- Riesgo de alucinacion: no evaluado en esta publicacion; debe asumirse el comportamiento del modelo base, no documentado aqui.
- Sesgos: no documentados en la model card; dependen del dataset de entrenamiento del modelo base, no descrito en esta informacion.
- Idiomas limitados a ingles y chino; no se garantiza un rendimiento adecuado en castellano.
- Modelo solo de texto: no soporta vision, audio ni, segun la documentacion disponible, tool calling.
- Las mediciones de velocidad son de un unico equipo y una unica configuracion; no son extrapolables.
- Los dos shards deben mantenerse juntos y cargarse desde el primero; separarlos impide la carga.
- Verificar la integridad con `SHA256SUMS` antes de usar; la licencia Apache 2.0 y los terminos del modelo base siguen aplicandose.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/gerlanss/MiniCPM5-15B-A2.5B-ExpertsFirst-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- GGUF oficial del modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GGUF/tree/9f0e57b2c67d789c4d746ea10090653fa37886c9
- Cuantizacion de bartowski (origen de la imatrix): https://huggingface.co/bartowski/MiniCPM5-15B-A2.5B-GGUF/tree/8af4eab0f09d09d81cfcaaa5b6e6b85be3ee128a
- Guia oficial de despliegue con llama.cpp de OpenBMB: https://github.com/OpenBMB/MiniCPM/blob/main/docs/deployment/minicpm5-15b-a2.5b/llama_cpp.md
