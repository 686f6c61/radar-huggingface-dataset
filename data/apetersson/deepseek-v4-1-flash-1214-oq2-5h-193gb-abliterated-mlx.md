# apetersson/DeepSeek-V4.1-Flash-1214-oQ2.5h-193GB-Abliterated-MLX

## Resumen

DeepSeek-V4.1-Flash-1214-oQ2.5h-193GB-Abliterated-MLX es una conversión cuantizada en precisión mixta del modelo DeepSeek V4.1 Flash 1214, publicada por el usuario apetersson para su ejecución local en Apple Silicon mediante MLX y el runtime oMLX. Se trata de un modelo multimodal de tipo mixture-of-experts (MoE) con 763.210 millones de parámetros lógicos totales, de los cuales unos 8.490 millones se activan por token en los expertos enrutados, y una ventana de contexto configurada de 1.048.576 tokens.

La conversión utiliza el formato propietario oQh v2 Trellis, con una media de 2,75 bits por peso en los códigos de expertos enrutados y 2,93 bits por parámetro en el conjunto del payload fuera de Engram. El nombre "193GB" hace referencia al tamaño de los pesos fuera de Engram (193,21 GiB repartidos en 47 ficheros), a los que se suman dos ficheros de tablas Engram de 189,13 GiB, para una descarga total de unos 410,53 GB. La versión incorpora además una edición de rechazo (abliterated) heredada de la release anterior de 177 GB.

Su relevancia radica en que permite ejecutar un modelo de 763.000 millones de parámetros con visión, razonamiento y predicción multi-token en un único equipo Apple Silicon con 256 GiB de memoria unificada, algo imposible con los pesos originales en FP8. Es, sin embargo, una preview de pre-cualificación: la generación extremo a extremo, la visión, DSpark, el pico de memoria y la calidad de respuesta no han sido verificados en oMLX 0.8.7 estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41) con tablas Engram, encoder de visión y borrador DSpark |
| Parametros totales | 763,21 B (748,49 B LM + 0,49 B visión/proyector + 14,23 B DSpark) |
| Parametros activos | ~8,49 B en expertos enrutados por token (excluye atención, expertos compartidos y otros cálculos) |
| Longitud de contexto | 1.048.576 tokens (precisión en contexto largo no verificada) |
| Tipos de cuantizacion | oQh v2 Trellis mixta: 2,75 bits/peso de media en expertos enrutados, 2,93 bits/parámetro fuera de Engram, expertos compartidos en 6-bit Trellis, Engram en FP8 original |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors MLX (48 shards originales; 47 ficheros fuera de Engram + 2 ficheros Engram) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek V4.1 Flash 1214 (revisión 8108c1f4), un transformer MoE de 40 capas con tamaño oculto de 5.120, 64 cabezas de atención y un vocabulario de 129.280 tokens. Cada capa contiene 384 expertos enrutados de los que se seleccionan 6 por token, más 1 experto compartido, con tamaño intermedio de 2.304. Incluye además un encoder de visión de 32 capas con proyector, tres etapas de predicción multi-token DSpark y dos tablas de lookup Engram en FP8 original en las capas 1 y 14, respaldadas en SSD.

La conversión de apetersson no modifica el entrenamiento del modelo base: parte de los pesos originales de 1214 y aplica una cuantización mixta mediante los kernels Trellis de oMLX 0.8.6rc2, con el entorno MLX LM 0.32.3.dev8, MLX VLM 0.8.1 y Transformers 5.25.1. Respecto a la release anterior de 177 GB (oQh v1, 2,49 bits/peso medio en expertos enrutados y expertos compartidos en MXFP8), la v2 sube a 2,75 bits/peso y pasa los expertos compartidos a 6-bit Trellis, con el objetivo de preservar mejor el comportamiento original manteniendo todos los expertos residentes en memoria unificada de 256 GiB. La edición de rechazo (abliterated) está integrada en los pesos, sin adaptadores ni fusiones adicionales. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso, con modo de razonamiento declarado en los tags del modelo.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text), con encoder de visión de 32 capas y proyector.
- Predicción multi-token mediante tres etapas DSpark, orientada a acelerar la decodificación.
- Soporte de contexto largo configurado de 1.048.576 tokens (precisión no verificada).
- Memoria de lookup Engram en capas 1 y 14 para recuperación de n-gramas, con offload a SSD.
- Eliminación de rechazos (abliterated): los pesos incorporan una edición que reduce las negativas del modelo base.
- No se documenta soporte de tool calling, function calling ni uso como agente en la información disponible.

## Casos de uso

- Conversación local multimodal en Apple Silicon: el modelo acepta texto e imagen y puede mantener diálogos multi-turno con contexto de hasta 1.048.576 tokens, lo que permite adjuntar documentos extensos o múltiples imágenes en una misma sesión sin recortar el historial.
- Análisis de documentos largos con imágenes intercaladas: informes técnicos, patentes o manuales con figuras pueden procesarse íntegros gracias a la ventana de contexto configurada, siempre que la precisión en contexto largo se valide en pruebas propias.
- I+D en cuantización de modelos MoE: la ficha compara oQh v1 (2,49 bits/peso) y oQh v2 Trellis (2,75 bits/peso), por lo que sirve como referencia para estudiar el compromiso entre tamaño en disco y calidad de respuesta en modelos de más de 700.000 millones de parámetros.
- Evaluación de decodificación especulativa con DSpark: las tres etapas de predicción multi-token permiten medir el impacto en throughput de la decodificación especulativa sobre un MoE de 384 expertos por capa.
- Experimentación con modelos sin rechazos: investigadores que necesitan estudiar el comportamiento de un modelo abliterated en tareas de seguridad o red-teaming pueden usar esta conversión como objeto de análisis, con las advertencias de licencia y sesgo correspondientes.
- Prototipado de asistentes privados sin conexión: al ejecutarse íntegramente en un equipo Apple Silicon con 256 GiB de memoria unificada, los datos no salen del dispositivo, lo que encaja en escenarios con requisitos de confidencialidad estrictos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la generación extremo a extremo, la visión, DSpark, el pico de memoria, la velocidad y la calidad de respuesta no han sido verificadas en oMLX 0.8.7 estable, y que la precisión en contexto largo está sin probar.

## Requisitos de hardware

- Memoria: la descarga completa ocupa unos 410,53 GB (382,33 GiB) en disco. Los pesos fuera de Engram son 193,21 GiB y los dos ficheros Engram suman 189,13 GiB. Son tamaños de fichero, no requisitos de RAM medidos.
- Equipo objetivo: Apple Silicon con 256 GiB de memoria unificada (el autor menciona un M5 Ultra) para la configuración prevista con todos los expertos residentes.
- Configuración recomendada: activar SSD N-gram Offload y desactivar MoE Expert Offload, de modo que Engram quede en SSD y los expertos en memoria. oMLX 0.8.7 soporta además streaming de expertos Trellis, pero esa configuración no se ha probado con este checkpoint.
- Almacenamiento: SSD rápido con al menos 411 GB libres más espacio para ficheros temporales.
- Runtime: oMLX 0.8.7 estable con MLX y MLX Metal 0.32.5; la cualificación está pendiente. No cabe en GPU de consumo convencionales ni en GPUs de centro de datos de 80 GB sin offload masivo.
- Latencia y throughput: no disponibles; no se han medido en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-oQ2.5h-193GB-Abliterated-MLX | 763,21 B totales, ~8,49 B activos | 1.048.576 | Safetensors MLX (oQh v2 Trellis, 2,75 bits/peso en expertos) | MIT | Preview no verificada, 410,53 GB |
| DeepSeek-V4.1-Flash-1214-oQ2h-177GB-Abliterated-MLX (v1) | 763,21 B totales (mismo base) | 1.048.576 | Safetensors MLX (oQh v1, 2,49 bits/peso en expertos, expertos compartidos MXFP8) | MIT | Release anterior, 393,05 GB |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | 763,21 B totales | 1.048.576 | Safetensors originales (FP8/FP4) | No disponible en la información | Repositorio original de DeepSeek |

La comparación con otros modelos de la misma categoría (MoE de más de 500.000 millones de parámetros con visión) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Preview de pre-cualificación: las 40 capas pasaron las comprobaciones de construcción y la auditoría de integridad, pero no se ha verificado la generación extremo a extremo, la visión, DSpark, el pico de memoria, la velocidad ni la calidad de respuesta en oMLX 0.8.7 estable.
- Precisión en contexto largo sin probar: aunque la ventana configurada es de 1.048.576 tokens, no hay evidencia de que el modelo mantenga calidad en ese rango.
- Cuantización agresiva: 2,75 bits/peso de media en expertos enrutados y 2,93 bits/parámetro fuera de Engram implican una pérdida de calidad frente a los pesos originales que el autor reconoce como cuestión abierta ("whether the extra 16,28 GiB improves answer quality remains open").
- Edición abliterated: la eliminación de rechazos puede aumentar la probabilidad de respuestas inapropiadas o inseguras; no es apta para despliegues de cara al público sin filtros adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; en un modelo cuantizado a baja precisión el riesgo es mayor que en el base.
- Idiomas soportados no disponibles: no se documenta cobertura multilingüe, por lo que no debe asumirse un rendimiento homogéneo fuera del inglés.
- Dependencia del runtime: requiere oMLX 0.8.7 y una versión concreta de MLX; el nombre de la carpeta local debe conservar "1214" para que el loader funcione, y los ficheros Engram deben mantenerse intactos.
- Restricciones de licencia: la licencia MIT de esta conversión cubre los pesos derivados, pero el modelo base puede tener condiciones propias que no se detallan en la información disponible; conviene revisar la licencia del repositorio original antes de uso comercial.
- Huella de almacenamiento: 410,53 GB de descarga y necesidad de SSD rápido con espacio temporal adicional hacen inviable el despliegue en equipos con menos de 256 GiB de memoria unificada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/apetersson/DeepSeek-V4.1-Flash-1214-oQ2.5h-193GB-Abliterated-MLX
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Configuración del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/blob/8108c1f477ea07125394e8be834696f6f9b13cfe/config.json
- Release anterior de 177 GB: https://huggingface.co/apetersson/DeepSeek-V4.1-Flash-1214-oQ2h-177GB-Abliterated-MLX/tree/d5be082cba66008e600fb2c8d6dd7c618287965d
- Runtime oMLX 0.8.7: https://github.com/jundot/omlx/releases/tag/v0.8.7
- Formato oQh v2 Trellis: https://github.com/jundot/omlx/blob/70b48f6a02321430db2276d0fd7d0454724db2a0/omlx/oqh/format.py#L27-L30
- Kernels Trellis de oMLX 0.8.6rc2: https://github.com/jundot/omlx/tree/640b13b8636de7cfcf0ec0ec9ab467dc4537f99f
- Streaming de expertos Trellis: https://github.com/jundot/omlx/blob/70b48f6a02321430db2276d0fd7d0454724db2a0/omlx/patches/deepseek_v41/moe_offload.py#L101-L152
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli#hf-download
