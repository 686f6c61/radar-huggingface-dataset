# AtomicChat/NemoChonk-Nano-95B-A7B-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-GGUF es una cuantizacion en formato GGUF del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por AtomicChat. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 95.192.439.439 parametros totales y aproximadamente 7.000 millones de parametros activos por token, disenado para entrada multimodal de imagen y texto (pipeline image-text-to-text). La cuantizacion permite ejecutar el modelo en hardware de consumo y estaciones de trabajo con VRAM limitada, ofreciendo variantes desde 23,91 GB (IQ1_S) hasta 59,05 GB (Q4_K_M).

La relevancia de esta ficha radica en que el modelo combina un tamano efectivo de 7B activos con una ventana de expertos de 95B, lo que reduce el coste computacional por token frente a un modelo denso equivalente. AtomicChat distribuye las cuantizaciones con checksums SHA-256, torrents y un imatrix de calibracion propio, facilitando la verificacion de integridad y la reproducibilidad de la descarga. El modelo esta publicado bajo la licencia mistral-5-ecosystem-open-weight-license.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer con proyecciones SSM e indexer (segun la model card) |
| Parametros totales | 95.192.439.439 |
| Parametros activos | ~7B (denominacion A7B; valor exacto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ2_XXS, IQ2_S, IQ2_M, Q3_K_M, MXFP4_MOE, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (con safetensors en el repo); proyector de vision BF16 separado (3,38 GB) |

## Arquitectura y entrenamiento

El modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview, una arquitectura MoE de Mistral con 95.192.439.439 parametros totales y unos 7B activos por token. La model card de la cuantizacion menciona componentes de tipo SSM (proyecciones alpha y beta) y un modulo indexer, lo que sugiere una arquitectura hibrida que combina atencion clasica con mecanismos de estado recurrente o lineal. No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La cuantizacion de AtomicChat utiliza un importance matrix (imatrix) recolectado sobre el checkpoint original con el corpus de calibracion AtomicChat (192 secuencias de 512 tokens). De los 14.336 pares capa-experto, 14.303 recibieron tokens (99,77%); los 33 restantes no tuvieron datos de calibracion especificos. Las variantes IQ2 mantienen el indexer y las proyecciones alpha y beta del SSM en Q8_0 cuando la forma lo permite. La variante MXFP4_MOE conserva los pesos de expertos empaquetados originales y aplica Q8_0 al resto de matrices elegibles; Q4_K_M recuantiza los expertos MXFP4 a Q4_K y Q6_K, lo que aumenta el tamano del archivo. La variante IQ1_S es experimental y usa 50 tensores de experto enrutados en IQ1_S, con proyecciones down en Q2_K (bloques 3 y 4) e IQ2_XXS (bloques 5, 7, 36 y 37).

## Capacidades

- Generacion de texto y conversacion multi-turno (tag conversational).
- Entrada multimodal de imagen y texto: requiere descargar el proyector de vision BF16 (3,38 GB) y cargarlo con `--mmproj`.
- Razonamiento y generacion de codigo: capacidades inferidas del pipeline y del modelo base, sin datos especificos en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no lista idiomas.
- Decodificacion especulativa: compatible con el drafter opcional TensorFold DFlash2 (1,84 GB) para runtimes compatibles.

## Casos de uso

- Asistente multimodal local con privacidad: cargando el proyector de vision BF16 junto con los pesos GGUF, el modelo puede procesar imagenes y texto sin salir del equipo, adecuado para entornos donde no se permite enviar datos a APIs externas.
- Analisis de documentos con imagenes: extraccion de informacion de capturas, diagramas o formularios combinando la entrada visual con instrucciones en texto, usando una variante Q4_K_M (59,05 GB) para mayor fidelidad.
- Despliegue en estaciones de trabajo con una sola GPU: la variante IQ2_M (34,71 GB) o Q3_K_M (47,57 GB) permite ejecutar un MoE de 95B en GPUs de 48 GB o 80 GB con cuantizacion agresiva.
- Generacion de codigo asistida en IDE: el modelo puede integrarse como backend local mediante runtimes GGUF compatibles, aprovechando los ~7B parametros activos para reducir latencia por token.
- Experimentacion en investigacion de cuantizacion: las variantes IQ1_S a Q4_K_M permiten comparar el impacto de la precision en un MoE grande con el mismo checkpoint base y el mismo imatrix.
- Chat conversacional con contexto moderado: la prueba documentada con `-c 2048` en una NVIDIA A10 sugiere uso viable para conversaciones de hasta 2048 tokens en hardware de gama media.
- Evaluacion de decodificacion especulativa: combinando el modelo con el drafter TensorFold DFlash2 (1,84 GB) en runtimes compatibles para medir ganancias de throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion documentada es una prueba cualitativa de la variante IQ1_S: 8 respuestas exactas sobre 10 prompts cortos, tanto con limite de generacion de 256 como de 768 tokens. Con 768 tokens no dio respuesta final a la capital de Italia y tradujo "good morning" al espanol de forma incorrecta. La model card advierte explicitamente que estas pruebas no miden la precision general.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin cache de contexto ni buffers de computo): 23,91 GB (IQ1_S), 28,79-28,95 GB (IQ2_S/IQ2_XXS), 34,71 GB (IQ2_M), 47,57 GB (Q3_K_M), 53,38 GB (MXFP4_MOE), 59,05 GB (Q4_K_M). La memoria en tiempo de ejecucion incluye ademas la cache de contexto y los buffers de computo.
- Proyector de vision adicional: 3,38 GB en BF16 si se usa entrada de imagen.
- Drafter opcional TensorFold DFlash2: 1,84 GB.
- GPU recomendadas: no disponible de forma explicita. La model card documenta una prueba en una NVIDIA A10 con `-ngl 99 -c 2048 -np 1 -b 128 -ub 128` para la variante IQ1_S en modo solo texto.
- Cabe en GPU de consumo: las variantes IQ1_S e IQ2 requieren al menos ~24-35 GB de VRAM, por lo que no caben en GPUs de consumo de 16-24 GB salvo con offload parcial a RAM; no hay datos de rendimiento con offload.
- Opciones de despliegue: runtimes GGUF compatibles con `--mmproj` para vision y `-ngl` para offload de capas; la model card no lista runtimes concretos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-GGUF | 95B totales / ~7B activos | no disponible | mistral-5-ecosystem-open-weight-license | GGUF | Cuantizaciones de 23,91 a 59,05 GB con imatrix propio |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / ~7B activos | no disponible | mistral-5-ecosystem-open-weight-license | safetensors | Checkpoint base sin cuantizar del que deriva esta ficha |
| Alternativas de otros MoE de ~100B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La variante IQ1_S es experimental: la propia model card documenta fallos en prompts simples (capital de Italia sin respuesta final, traduccion incorrecta de "good morning" al espanol) y advierte que las pruebas realizadas no miden la precision general.
- Las cuantizaciones de baja precision (IQ1_S, IQ2_XXS, IQ2_S) sacrifican precision por memoria; los archivos mas pequenos no deben usarse sin evaluacion previa en la tarea objetivo.
- 33 de los 14.336 pares capa-experto no recibieron datos de calibracion en el imatrix, lo que puede afectar a esos expertos.
- La licencia mistral-5-ecosystem-open-weight-license es una licencia "other" con terminos especificos; es necesario revisar LICENSE.md antes de uso comercial.
- No hay informacion sobre sesgos conocidos, riesgo de alucinacion ni idiomas soportados en la documentacion disponible.
- La longitud de contexto no esta documentada; la prueba en A10 uso `-c 2048`, pero no debe asumirse como limite maximo del modelo.
- La memoria en tiempo de ejecucion excede el tamano del archivo GGUF por la cache de contexto y los buffers de computo; los tamanos de archivo son en GB decimales.
- El soporte de tool calling, agentes y razonamiento multi-paso no esta confirmado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Proyector de vision BF16: https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-GGUF/resolve/main/mmproj-NemoChonk-Nano-95B-A7B-Preview-BF16.gguf
- Corpus de calibracion AtomicChat: https://huggingface.co/datasets/AtomicChat/calib-corpora/tree/7c6e80da63170ebabb3110800b377309240f79de/builds/mistral-small-4-moe
- Licencia: https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-GGUF/blob/main/LICENSE.md
