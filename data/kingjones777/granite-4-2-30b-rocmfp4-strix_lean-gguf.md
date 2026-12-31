# kingjones777/Granite-4.2-30B-ROCmFP4-STRIX_LEAN-GGUF

## Resumen

Granite-4.2-30B-ROCmFP4-STRIX_LEAN-GGUF es una cuantización de 4 bits del modelo base ibm-granite/granite-4.2-30b, publicada por el usuario kingjones777. No es un modelo nuevo, sino un empaquetado GGUF optimizado para GPUs AMD Strix Halo (gfx1151, Ryzen AI MAX+ 395) mediante el formato propietario ROCmFP4 y el runtime ROCmFPX, un fork de llama.cpp. El archivo resultante ocupa 14,68 GiB con una media de 4,31 bits por peso y mantiene la ventana de contexto de 131.072 tokens del modelo original.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 29.276.770.304 parámetros en hardware de consumo con memoria unificada, algo inviable con cuantizaciones de 8 bits o en punto flotante. El compromiso es claro: el archivo solo carga en el fork ROCmFPX de llama.cpp, no en llama.cpp estándar, y no se han publicado benchmarks, mediciones de perplejidad ni barridos de contexto. El autor sí reporta 13,99 tokens por segundo con descarga completa en GPU en una Ryzen AI MAX+ 395.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granite (transformer, segun metadatos del GGUF) |
| Parametros totales | 29.276.770.304 |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | ROCmFP4 (4,25 y 4,5 bits/peso), Q6_K en la cabeza de salida, Q5_K en el embedding de entrada, FP32 en normas y escalas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ftype 106, Q4_0_ROCMFP4_STRIX_LEAN), 579 tensores |

Detalles adicionales del archivo: 15.758.521.024 bytes (14,68 GiB), 4,31 bits por peso de media, sha256 `7655ed029c1eeeee0624a49413d648020cedec8277e64be235a36a50486b9573`. Histograma de tipos: Q4_0_ROCMFP4_FAST x320, F32 x129, Q4_0_ROCMFP4 x128, Q6_K x1, Q5_K x1. El modelo base tiene `tie_word_embeddings: false`, por lo que `output.weight` es un tensor independiente.

## Arquitectura y entrenamiento

La arquitectura del modelo base es granite, segun el campo `architecture` del GGUF. No se dispone de información sobre el número de capas, dimensión de atención, tipo de atención ni si emplea mezcla de expertos; todos esos datos figuran como no disponibles en la información proporcionada. Tampoco hay datos sobre el corpus de entrenamiento, el número de tokens vistos, la composición del dataset ni si se aplicaron técnicas de alineamiento como RLHF o DPO.

El proceso de cuantización sí está documentado con detalle. El autor descargó y verificó byte a byte los 24 archivos del repositorio base (11 shards safetensors, 58.553.607.904 bytes), convirtió a GGUF en bf16 con `convert_hf_to_gguf.py` (579 tensores, 58.558.182.080 bytes) y cuantizó con un estimador previo de 15.025,08 MiB que el archivo final igualó con una desviación de unos 3,4 MiB. La receta STRIX_LEAN aplica ROCmFP4 con el ajuste de calidad de K/V de atención para Strix Halo, rebaja el embedding de entrada a Q5_K y protege la cabeza LM en Q6_K mediante `--output-tensor-type q6_K`, verificada por lectura exacta del nombre del tensor. ROCmFP4 emplea una escala por cada 32 pesos (4,25 bits/peso) o dos escalas por cada 32 pesos (4,5 bits/peso).

## Capacidades

- Generación de texto conversacional, segun el tag `conversational` y el pipeline `text-generation`.
- Ventana de contexto de 131.072 tokens, adecuada para documentos largos y conversaciones multi-turno extensas.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere integración con APIs de inferencia compatibles con el formato GGUF.
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes o multimodalidad: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles; el campo de idiomas del repositorio no está informado.

## Casos de uso

- Asistente conversacional local en estación de trabajo con Ryzen AI MAX+ 395: el modelo cabe completo en memoria unificada con descarga total en GPU (`-ngl 999`), lo que permite mantener conversaciones multi-turno con hasta 131.072 tokens de contexto sin recurrir a la nube.
- Procesamiento de documentos extensos en local: la ventana de 131.072 tokens permite analizar contratos, informes técnicos o expedientes completos en una sola pasada, útil en entornos con requisitos de privacidad donde no se puede enviar el texto a un servicio externo.
- Servidor de inferencia autoalojado en hardware AMD: con `llama-server` del fork ROCmFPX y atención flash activada (`-fa on`), se puede exponer un endpoint compatible con clientes OpenAI para integrar el modelo en aplicaciones internas.
- Prototipado de pipelines de generación de texto en entornos de desarrollo con GPU AMD: el tamaño de 14,68 GiB deja margen en los 128 GB de memoria unificada de Strix Halo para cargar otros procesos o modelos auxiliares.
- Evaluación comparativa de cuantizaciones: el autor publica cuatro variantes (STRIX_LEAN, COHERENT, Q8_0 y Q8_0-AGENT) del mismo modelo base, lo que permite medir el impacto de la precisión en la calidad de salida sobre el mismo hardware.
- Despliegue en entornos con requisitos de licencia permisiva: al heredar Apache 2.0 del modelo base, los pesos cuantizados pueden usarse comercialmente sin restricciones adicionales, siempre que se respete la licencia del runtime ROCmFPX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no ha realizado barridos de benchmarks, barridos de contexto ni mediciones de perplejidad.

El único dato de rendimiento publicado es la velocidad de generación con descarga completa en GPU, medida en una Ryzen AI MAX+ 395 (Strix Halo, gfx1151, ROCm 7.2.4) con generación greedy de 128 tokens:

| Build | Tamano | Tokens/s (descarga completa en GPU) |
|---|---:|---:|
| STRIX_LEAN (este) | 14,68 GiB | 13,99 |
| COHERENT | 15,54 GiB | 13,03 |
| Q8_0 | 28,12 GiB | 7,10 |
| Q8_0-AGENT | 28,60 GiB | 6,92 |

No hay cifras de latencia, throughput en lote ni rendimiento con descarga parcial; el autor declara que no publica números de descarga parcial porque medirían streaming de pesos desde CPU y no la ruta ROCm.

## Requisitos de hardware

- VRAM o memoria unificada: 14,68 GiB para el archivo de pesos; con descarga completa en GPU (`-ngl 999 --no-mmap`) se necesita ese espacio más la caché KV para el contexto configurado. El autor menciona que su máquina de compilación sirve ocho instancias de llama-server simultáneas sobre la misma memoria unificada.
- GPU objetivo: AMD Strix Halo (gfx1151, Ryzen AI MAX+ 395) con ROCm 7.2.4. El formato ROCmFP4 está diseñado para GPUs AMD.
- GPU recomendadas: no disponibles para otras arquitecturas; el formato ROCmFP4 solo existe en el fork ROCmFPX de llama.cpp.
- Cabida en GPU de consumo: sí, en equipos con memoria unificada de al menos 16 GB, como Strix Halo; no hay datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: exclusivamente el fork ROCmFPX de llama.cpp (https://github.com/charlie12345/ROCmFPX). llama.cpp estándar no carga este archivo porque `Q4_0_ROCMFP4_STRIX_LEAN` es un tipo de tensor personalizado.
- Comando de ejemplo del autor: `llama-server -m granite-4.2-30b-Q4_0_ROCMFP4_STRIX_LEAN.gguf -dev ROCm0 -fa on -ngl 999 -c 8192`.
- Latencia y throughput: 13,99 tokens/s con descarga completa en GPU en Ryzen AI MAX+ 395, generación greedy de 128 tokens. No hay datos de latencia por token ni de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Runtime |
|---|---|---|---|---|---|
| Granite-4.2-30B-ROCmFP4-STRIX_LEAN (este) | 29.276.770.304 | 131.072 | 14,68 GiB | Apache 2.0 | ROCmFPX (fork de llama.cpp) |
| Granite-4.2-30B-ROCmFP4-COHERENT | 29.276.770.304 | 131.072 | 15,54 GiB | Apache 2.0 | ROCmFPX (fork de llama.cpp) |
| Granite-4.2-30B-ROCmFPX-Q8_0 | 29.276.770.304 | 131.072 | 28,12 GiB | Apache 2.0 | ROCmFPX (fork de llama.cpp) |
| Granite-4.2-30B-ROCmFPX-Q8_0-AGENT | 29.276.770.304 | 131.072 | 28,60 GiB | Apache 2.0 | ROCmFPX (fork de llama.cpp) |

Las cuatro variantes comparten el mismo modelo base y la misma ventana de contexto; difieren en el esquema de cuantización y en el conjunto de tensores ajustado para agentes en el caso de Q8_0-AGENT. No se dispone de datos de benchmarks que permitan comparar la calidad de salida entre ellas, ni de comparativas con modelos de otros autores de tamaño similar.

## Limitaciones y advertencias

- Incompatibilidad con llama.cpp estándar: el tipo de tensor `Q4_0_ROCMFP4_STRIX_LEAN` solo existe en el fork ROCmFPX. Cualquier intento de cargar el archivo con una versión oficial de llama.cpp fallará.
- Ausencia total de benchmarks: no hay mediciones de MMLU, HumanEval, GSM8K, perplejidad ni barridos de contexto. No es posible evaluar la degradación de calidad frente al modelo base sin realizar pruebas propias.
- Riesgo de alucinación: no disponible en la información proporcionada; no se han publicado evaluaciones de fidelidad factual.
- Sesgos conocidos: no disponibles; no hay documentación sobre sesgos del modelo base ni del proceso de cuantización.
- Limitaciones de idioma: el campo de idiomas del repositorio no está informado, por lo que no se puede confirmar el soporte multilingüe.
- Restricciones de licencia: los pesos se distribuyen bajo Apache 2.0, igual que el modelo base. El runtime ROCmFPX es un fork de terceros con sus propios términos, que aplican al software de ejecución y no a los pesos.
- Dependencia de hardware: el formato está optimizado para AMD Strix Halo (gfx1151); no hay garantías de funcionamiento ni de rendimiento en otras GPUs.
- Mantenimiento y soporte: el repositorio pertenece a un autor individual, con 329 descargas y 0 likes en el momento de la consulta; no hay garantía de actualizaciones ni de soporte.
- Sin mediciones de descarga parcial: el autor declara explícitamente que no publica números de descarga parcial porque no representan la ruta ROCm.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Granite-4.2-30B-ROCmFP4-STRIX_LEAN-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Variante COHERENT: https://huggingface.co/kingjones777/Granite-4.2-30B-ROCmFP4-COHERENT-GGUF
- Variante Q8_0: https://huggingface.co/kingjones777/Granite-4.2-30B-ROCmFPX-Q8_0-GGUF
- Variante Q8_0-AGENT: https://huggingface.co/kingjones777/Granite-4.2-30B-ROCmFPX-Q8_0-AGENT-GGUF
- Runtime ROCmFPX (fork de llama.cpp): https://github.com/charlie12345/ROCmFPX
