# abacusai/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por el equipo Qwen, con 35.000 millones de parametros totales de los cuales solo 3.000 millones estan activos por token. A esto anade una tabla de embeddings n-gram de 20.000 millones de parametros, capacidad de lectura de imagenes y una ventana de contexto nativa de 1 millon de tokens. La ficha que nos ocupa, `abacusai/Qwen4-35B-A3B-GGUF`, es una recuantizacion en formato GGUF realizada por Abacus.AI para su uso en llama.cpp, Ollama y LM Studio.

El repositorio ofrece siete tamanos de cuantizacion (desde IQ3_M hasta Q8_0), el proyector de vision y la cabeza de prediccion multi-token (MTP) como dos ficheros draft que aceleran la decodificacion hasta 1,6 veces en llama.cpp. La innovacion practica mas relevante es que la tabla n-gram, que ocupa aproximadamente dos quintas partes de cada fichero, permanece en disco: llama.cpp lee solo las filas que necesita cada token, de modo que la GPU aloja mucha menos memoria de la que sugiere el tamano del fichero.

Es relevante ahora porque permite ejecutar un modelo MoE multimodal de contexto millonario en hardware de consumo: el fichero Q4_K_M de 36,0 GB corre en 21,8 GiB de VRAM con contexto de 32K. La licencia Apache 2.0 y la compatibilidad con endpoints lo hacen apto para despliegues comerciales sin friccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con tabla de embeddings n-gram, vision y cabeza MTP |
| Parametros totales | 55.518.065.792 (35B del modelo base + 20B de la tabla n-gram) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.000.000 tokens (nativo) |
| Tipos de cuantizacion | IQ3_M, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (siete tamanos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos originales en BF16 |
| Tamano del repo | 279,6 GB |
| Proyector de vision | Incluido como fichero separado |
| Cabeza MTP | Incluida como dos ficheros draft |
| Herramienta de conversion | llama.cpp b12969 (74e7f44) |
| Imatrix | Incluida (`imatrix.gguf`, calibrada con `calibration_datav3` de bartowski) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts: de sus 35.000 millones de parametros solo se activan 3.000 millones por token, lo que reduce el coste computacional de la inferencia manteniendo la capacidad del modelo completo. Ademas del tronco MoE incorpora una tabla de embeddings n-gram de 20.000 millones de parametros que anade capacidad de memorizacion y recuperacion de secuencias. Dispone de un proyector de vision para entrada image-text-to-text y una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa.

La recuantizacion de Abacus.AI se genero a partir de los pesos BF16 de Qwen con llama.cpp b12969, la version que introdujo soporte para Qwen4, aplicando una importance matrix derivada del corpus de calibracion `calibration_datav3` de bartowski. Cada fichero fue validado en llama-server con cuatro peticiones: modo thinking activado, modo thinking desactivado, una imagen y una llamada a herramienta. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de RLHF o DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1 millon de tokens.
- Razonamiento con modo thinking activable y desactivable (etiquetas think).
- Comprension de imagenes mediante el proyector de vision incluido (pipeline image-text-to-text).
- Tool calling y function calling, verificado en las pruebas de validacion del autor.
- Decodificacion especulativa mediante la cabeza MTP, con hasta 1,6 veces mas velocidad en llama.cpp.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Atencion al cliente automatizada: la ventana de 1 millon de tokens permite mantener historiales completos de conversacion y documentacion de producto en contexto sin truncar, con el modo thinking desactivado para respuestas de baja latencia.
- Analisis de documentos extensos con imagenes: contratos, informes o papers que combinan texto y figuras pueden procesarse en una sola pasada gracias al contexto nativo de 1M tokens y al proyector de vision.
- Generacion de codigo en produccion: el soporte de tool calling permite integrar el modelo en pipelines de CI/CD para revision de parches, generacion de tests y llamadas a herramientas del repositorio.
- Asistentes agenticos multi-paso: la cabeza MTP acelera la decodificacion en bucles de razonamiento largos, y el tool calling habilita la orquestacion de acciones externas.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantizacion IQ3_M (16,5 GiB de VRAM) permite ejecutar el modelo en GPUs de 20 GB como la RTX 4090, con la tabla n-gram permaneciendo en disco.
- Procesamiento por lotes en servidores sin GPU de gama alta: el fichero Q4_K_M corre en 21,8 GiB con contexto de 32K, lo que lo hace viable en una sola A100 de 40 GB o en configuraciones multi-GPU de consumo.
- Analisis de imagenes en local con Ollama o LM Studio: el proyector de vision incluido permite flujos de image-text-to-text sin depender de APIs externas.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros). Si incluye metricas de calidad de cuantizacion frente a los pesos BF16:

| Cuantizacion | Tamano | VRAM GPU | KLD medio | KLD 99% | Mismo token top-1 |
|---|---|---|---|---|---|
| IQ3_M | 27,7 GB | 16,5 GiB | 0,1616 | 1,582 | 83,9% |
| Q3_K_M | 29,0 GB | 17,7 GiB | 0,1572 | 1,524 | 84,7% |
| IQ4_XS | 31,0 GB | no disponible | no disponible | no disponible | no disponible |
| Q4_K_M | 36,0 GB | 21,8 GiB (contexto 32K) | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks de capacidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16,5 GiB para IQ3_M, 17,7 GiB para Q3_K_M y 21,8 GiB para Q4_K_M con contexto de 32K. La tabla n-gram se lee desde disco, por lo que la VRAM necesaria es muy inferior al tamano del fichero.
- GPU recomendadas: RTX 4090 (24 GB) para IQ3_M y Q3_K_M; A100 40 GB o H100 para Q4_K_M y superiores con contextos amplios.
- Cabe en GPU de consumo: si, al menos las cuantizaciones IQ3_M y Q3_K_M en GPUs de 20-24 GB.
- Opciones de despliegue: llama.cpp (llama-server), Ollama y LM Studio; el tag `endpoints_compatible` sugiere integracion con endpoints gestionados.
- Aceleracion: la cabeza MTP incluida como ficheros draft permite decodificacion especulativa con hasta 1,6 veces mas velocidad en llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (esta ficha, GGUF) | 55,5B / 3B | 1M | Si | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (BF16 original) | 55,5B / 3B | 1M | Si | Apache 2.0 | safetensors |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La tabla n-gram representa cerca de dos quintas partes de cada fichero; el rendimiento depende de la velocidad de disco al leer las filas necesarias por token, por lo que un almacenamiento lento puede penalizar la latencia.
- Las cuantizaciones bajas (IQ3_M, Q3_K_M) presentan una divergencia medible frente a BF16: KLD medio en torno a 0,16 y coincidencia del token top-1 de aproximadamente el 84%, lo que puede afectar a tareas sensibles a la precision.
- No se han publicado datos sobre sesgos, tasas de alucinacion ni cobertura idiomatica; deben evaluarse empiricamente antes de un despliegue en produccion.
- El contexto nativo de 1M tokens no implica que la calidad se mantenga en toda la ventana; no hay datos publicados de rendimiento en contextos largos.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen4-35B-A3B antes de un uso comercial.
- El modelo requiere llama.cpp b12969 o posterior para el soporte de Qwen4; versiones anteriores no cargaran los pesos correctamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/abacusai/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pagina de Abacus.AI: https://abacus.ai
- Perfil de Abacus.AI en Hugging Face: https://huggingface.co/abacusai
