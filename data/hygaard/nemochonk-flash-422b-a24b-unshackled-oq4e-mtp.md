# Hygaard/NemoChonk-Flash-422B-A24B-Unshackled-oQ4e-mtp

## Resumen

NemoChonk Flash 422B A24B Unshackled en formato oQ4e es una cuantizacion de 4,46 bits por peso del checkpoint Derisked de Blackfrost Research, publicada por Hygaard el 24 de diciembre de 2026. El modelo original es un transformer MoE multimodal (entrada de imagen y texto, salida de texto) asociado a la familia Mistral 5, con 422.000 millones de parametros totales y 24.000 millones activos por token, orientado a inferencia local en Apple Silicon.

El problema que resuelve esta version concreta es la huella de memoria: partiendo de un backbone BF16 con expertos enrutados en MXFP4, la conversion reduce los 66 ficheros de pesos a 226,20 GiB, lo que permite cargar el modelo completo, incluido el codificador visual, el proyector y los pesos MTP, en un Mac de 256 GB de memoria unificada con todos los expertos en memoria. El autor reporta 57,8 tokens/s en decodificacion con un prompt de 128K en un M5 Ultra.

Su relevancia es practica: demuestra que un MoE de 422B activando 24B puede ejecutarse en hardware de consumo de gama alta (Apple Silicon con 256 GB) con precision efectiva de 4,46 BPW y sin sacrificar apenas fidelidad en las ediciones del modelo base (98,84% de coincidencia en top-1 frente a las ediciones en BF16). La licencia es la Mistral 5 Ecosystem Open Weight License, por lo que conviene revisar sus terminos antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (familia mistral_large5) con pesos MTP para decodificacion especulativa |
| Parametros totales | 422B (recuento no verificado por la plataforma) |
| Parametros activos | 24B |
| Longitud de contexto | No indicada en la model card; se han medido prompts de hasta 128K |
| Tipos de cuantizacion | oQ4e a 4,46 BPW: expertos enrutados en MXFP4 con sus escalas originales; cuantizacion afin de 8 bits con grupo de 64 para embeddings, output head, expertos compartidos, capas densas y proyecciones seleccionadas de atencion y MTP |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `license: other`) |
| Formato de pesos | safetensors (MLX), 66 ficheros, 226,20 GiB en total |

Datos adicionales del repositorio: tamano del repo 242,9 GB, libreria `mlx`, pipeline `image-text-to-text`, modelo base `Blackfrost-Research/NemoChonk-Flash-422B-A24B-Derisked`, etiquetas `oq4e`, `omlx`, `apple-silicon`, `mxfp4`, `moe`, `mtp`, `dwm`.

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con 422B parametros totales y 24B activos, integrado en la familia mistral_large5. Incluye un codificador visual y un proyector para entrada de imagen y texto, ademas de cabezas MTP (Multi-Token Prediction) que habilitan decodificacion especulativa. El checkpoint base de Blackfrost Research se construye sobre un backbone en BF16 con los expertos enrutados ya en MXFP4.

La modificacion distintiva del modelo base es la Domain Weight Modification (DWM) de Blackfrost, que edita 80 matrices con ponderacion por curvatura. Hygaard mantiene esas 80 matrices cuantizadas a INT8 (un ahorro de 1,65 GiB) y verifica la fidelidad: sobre 8.192 posiciones de prediccion de siguiente token en cuatro categorias (prosa general, matematicas y ciencia, software, documentacion tecnica), la coincidencia top-1 es del 98,84% con una divergencia KL media de 0,001713 nats respecto a las ediciones en BF16. La negativa log-verosimilitud media pasa de 1,14902 nats/token (ediciones BF16) a 1,14818 (ediciones INT8). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en modo image-text-to-text: acepta imagenes y texto como entrada y devuelve texto.
- Razonamiento y procesamiento de documentos extensos, con prompts medidos de hasta 128K tokens.
- Decodificacion especulativa mediante cabezas MTP: el runtime oMLX crea una copia INT4 de la output head en memoria para el borrador y verifica con la cabeza INT8.
- Procesamiento de software y datos estructurados: la prueba de rendimiento consiste en transformar registros de trabajos simulados en JSON Lines.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling, function calling y uso como agente: no se documenta de forma explicita en la model card.
- Modo de razonamiento con etiquetas think: no se menciona en la informacion disponible.

## Casos de uso

- Analisis de documentos largos en local: con un prompt de 128K tokens el modelo mantiene 57,8 tokens/s de decodificacion en un M5 Ultra con un solo slot, lo que permite resumir o extraer datos de contratos, informes o expedientes sin salir del equipo.
- Procesamiento de imagenes y texto combinados: al ser un modelo image-text-to-text con codificador visual incluido en los pesos, puede describir capturas, extraer informacion de documentos escaneados o responder preguntas sobre imagenes en un flujo conversacional.
- Conversion de registros a JSON Lines: el benchmark del autor demuestra el uso para transformar logs de trabajos en datos estructurados, un caso tipico de ETL semiautomatizada con validacion posterior.
- Asistencia tecnica offline con datos sensibles: la ejecucion integra en memoria unificada, sin envio a la nube, encaja en entornos con requisitos de confidencialidad donde no se admite salida de datos.
- Tareas de software y documentacion tecnica: las pruebas de fidelidad cubren categorias de software y documentacion tecnica con coincidencia top-1 del 98,97% y 99,02%, lo que respalda su uso en generacion y revision de codigo o textos tecnicos en local.
- Razonamiento matematico y cientifico: la categoria de matematicas y ciencia muestra la mayor fidelidad tras la cuantizacion (99,17% top-1, KL 0,001421 nats), adecuada para asistencia en calculo y analisis tecnico.
- Servicio con dos solicitudes concurrentes: con dos slots a 16K se obtienen 91,5 tokens/s combinados de decodificacion, util para servir a dos usuarios o dos flujos internos en un mismo equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si hay metricas de rendimiento de inferencia y de fidelidad de cuantizacion, medidas por el autor en un M5 Ultra de 256 GB con oMLX 0.8.9, prompts sin cache y 2.048 tokens de salida por solicitud:

| Contexto | Flujos | Prefill por solicitud (tok/s) | Prefill combinado (tok/s) | Decode por solicitud (tok/s) | Decode combinado (tok/s) |
|---|---:|---:|---:|---:|---:|
| 4K | 1 | 1.636 | 1.636 | 63,4 | 63,4 |
| 4K | 2 | 1.055 | 1.222 | 37,4 | 76,7 |
| 8K | 1 | 1.772 | 1.772 | 63,2 | 63,2 |
| 8K | 2 | 1.145 | 1.381 | 35,4 | 73,4 |
| 16K | 1 | 1.755 | 1.755 | 64,3 | 64,3 |
| 16K | 2 | 1.157 | 1.310 | 42,0 | 91,5 |
| 32K | 1 | 1.712 | 1.712 | 70,4 | 70,4 |
| 32K | 2 | 1.168 | 1.337 | 33,3 | 71,9 |
| 64K | 1 | 1.622 | 1.622 | 66,0 | 66,0 |
| 64K | 2 | 1.120 | 1.276 | 34,8 | 78,8 |
| 128K | 1 | 1.441 | 1.441 | 57,8 | 57,8 |
| 128K | 2 | 1.009 | 1.176 | 27,9 | 62,1 |

La tasa maxima de un solo flujo fue de 70,4 tokens/s a 32K. En el caso de dos solicitudes a 128K, la primera empezo a devolver tokens a los 92 segundos y la segunda a los 223 segundos; la decodificacion combinada fue de 62,1 tokens/s durante los 14 segundos de solapamiento, pero de 22,7 tokens/s sobre toda la ventana de salida. Fidelidad de las 80 matrices editadas con INT8 frente a BF16:

| Texto | Posiciones | Coincidencia top-1 | KL media (nats) |
|---|---:|---:|---:|
| Prosa general | 2.048 | 98,19% | 0,000947 |
| Matematicas y ciencia | 2.048 | 99,17% | 0,001421 |
| Software | 2.048 | 98,97% | 0,001810 |
| Documentacion tecnica | 2.048 | 99,02% | 0,002672 |
| Total | 8.192 | 98,84% | 0,001713 |

## Requisitos de hardware

- Memoria: 226,20 GiB de pesos en 66 ficheros safetensors; el autor lo ejecuta en un Mac con 256 GB de memoria unificada, cargando todos los expertos en memoria.
- GPU recomendadas: Apple Silicon de gama alta con 256 GB, en concreto un M5 Ultra segun las mediciones del autor. No hay datos de ejecucion en GPU NVIDIA.
- Cabe en GPU de consumo: no en tarjetas de 24-48 GB; solo en equipos Apple Silicon con 256 GB de memoria unificada, segun la informacion disponible.
- Opciones de despliegue: oMLX 0.8.9 (libreria MLX) con el parche del autor para la cabeza de borrador INT4; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 1.636 tok/s a 4K con un flujo, 1.441 tok/s a 128K; decodificacion entre 57,8 y 70,4 tok/s con un flujo segun contexto; hasta 91,5 tok/s combinados con dos flujos a 16K.
- Almacenamiento: el repositorio ocupa 242,9 GB.

## Comparativa con modelos similares

No hay datos en la informacion disponible sobre modelos comparables de la misma categoria (MoE de aproximadamente 400B con 24B activos en cuantizacion 4 bits para Apple Silicon). Los unicos puntos de referencia disponibles son el checkpoint base del que deriva:

| Modelo | Parametros | Contexto | Formato | Cuantizacion | Licencia |
|---|---|---|---|---|---|
| Hygaard/NemoChonk-Flash-422B-A24B-Unshackled-oQ4e-mtp | 422B totales / 24B activos | Prompts medidos hasta 128K | MLX safetensors, 226,20 GiB | oQ4e, 4,46 BPW | mistral-5-ecosystem-open-weight-license |
| Blackfrost-Research/NemoChonk-Flash-422B-A24B-Derisked | 422B totales / 24B activos | no disponible | BF16 con expertos enrutados MXFP4 | BF16/MXFP4 | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- El recuento de parametros de la plataforma no esta verificado; el tamano de 422B procede del nombre del modelo y de la model card.
- Las metricas de rendimiento se midieron con un caso de prueba concreto (conversion de logs a JSON Lines) y prompts sin cache; el propio autor advierte de que no debe esperarse la misma tasa en prosa libre.
- El rendimiento con dos solicitudes concurrentes degrada la decodificacion por solicitud (de 57,8 a 27,9 tokens/s a 128K) y la latencia hasta el primer token crece (92 y 223 segundos en la prueba a 128K); para uso interactivo el autor recomienda un solo slot.
- La cuantizacion introduce una divergencia medible frente a las ediciones en BF16 (KL media de 0,001713 nats, coincidencia top-1 del 98,84%); el analisis cubre las 80 matrices editadas y no es una comparacion del modelo completo frente al checkpoint de origen.
- Solo se documenta ejecucion en Apple Silicon con MLX y oMLX, y la decodificacion especulativa requiere un parche especifico del runtime; no hay informacion sobre despliegue en NVIDIA, vLLM, llama.cpp u Ollama.
- La licencia es la Mistral 5 Ecosystem Open Weight License, con la etiqueta `license: other`; no se detallan en la informacion disponible las restricciones de uso comercial, por lo que hay que consultar el fichero LICENSE.md del repositorio.
- No se documentan idiomas soportados, sesgos conocidos, tasas de alucinacion, soporte de tool calling ni comportamiento en modo agente; conviene evaluarlos en el caso de uso concreto antes de produccion.
- El modelo base se describe como "Unshackled" y "Derisked" con ediciones DWM sobre 80 matrices; el efecto de esas ediciones en seguridad, alineacion o dominio no se cuantifica en la informacion disponible.
- Descargas muy bajas (79 descargas, 0 likes en la fecha de consulta) y publicacion reciente (24 de diciembre de 2026): existe poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Hygaard/NemoChonk-Flash-422B-A24B-Unshackled-oQ4e-mtp
- Modelo base: https://huggingface.co/Blackfrost-Research/NemoChonk-Flash-422B-A24B-Derisked/tree/8ab2dd9468352d043f3291d3dead4c53643c9bbc
- Runtime oMLX: https://github.com/jundot/omlx
- Parche de cabeza de borrador INT4 para Flash: https://github.com/jundot/omlx/pull/6993
- Graficas de rendimiento: https://huggingface.co/Hygaard/NemoChonk-Flash-422B-A24B-Unshackled-oQ4e-mtp-256GB/resolve/main/charts/lines.png y https://huggingface.co/Hygaard/NemoChonk-Flash-422B-A24B-Unshackled-oQ4e-mtp-256GB/resolve/main/charts/bars.png
- Resultados completos en CSV: https://huggingface.co/Hygaard/NemoChonk-Flash-422B-A24B-Unshackled-oQ4e-mtp-256GB/resolve/main/performance.csv
- Licencia (en el repositorio): LICENSE.md
