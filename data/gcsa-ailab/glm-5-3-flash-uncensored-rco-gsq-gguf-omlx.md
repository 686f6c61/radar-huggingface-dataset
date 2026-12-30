# GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-oMLX

## Resumen

GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-oMLX es una derivada comunitaria de tipo archivo para el modelo GLM-5.3-Flash de Z.ai, publicada por GCSA-AiLab. El modelo original es un transformer MoE multimodal (texto, imagen y video en entrada; texto en salida) con 320 000 millones de parametros totales y 18 000 millones activos por token, entrenado sobre aproximadamente 30 billones de tokens multimodales. Esta version aplica una abliteration y una LoRA fusionada orientadas a reducir la tasa de rechazos de la respuesta del modelo base.

La relevancia de esta ficha es doble: por un lado documenta una capacidad tecnica de primera linea (MoE de 320B con atencion dispersa y lineal, y ventana de contexto de hasta 1 048 576 tokens en la configuracion original); por otro, advierte de que se trata de una modificacion no oficial que altera las salvaguardas del modelo y cuyas evaluaciones se realizaron sobre una configuracion distinta (NVFP4 con LoRA V2 cargada por separado), no sobre los pesos fusionados que aqui se distribuyen.

El repositorio es una coleccion de cuantizaciones GGUF en tres precisiones (Q4, Q6 y Q8_0) que suman 705,2 GB en el Hub; conviene descargar solo la precision deseada. Segun la model card, estas GGUF no incluyen proyector de vision, por lo que solo deben usarse para texto pese a estar etiquetadas como `image-text-to-text`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con atencion dispersa y lineal; 45 capas; cada capa MoE usa 8 de 288 expertos enrutados mas 1 experto compartido |
| Parametros totales | 320 000 millones (313 326 811 966 segun metadatos del Hub) |
| Parametros activos | 18 000 millones por token |
| Longitud de contexto | Hasta 1 048 576 tokens en la configuracion original; memoria muy dependiente del runtime y del contexto |
| Tipos de cuantizacion | GGUF Q4 (127,659 GiB), Q6 (218,759 GiB) y Q8_0 (310,318 GiB); el modelo base original se evaluo en NVFP4 |
| Idiomas soportados | No disponible (la model card no lista idiomas del modelo original ni de la derivada) |
| Licencia | MIT (licencia original: MIT; la derivada declara MIT) |
| Formato de pesos | Safetensors en el modelo base; GGUF en esta derivada; tag `endpoints_compatible` |

## Arquitectura y entrenamiento

El modelo subyacente, GLM-5.3-Flash, es una arquitectura Mixture-of-Experts de 45 capas: 8 expertos enrutados de entre 288 y un experto compartido por capa, con 320B parametros totales y 18B activos por token. Emplea atencion dispersa y lineal para reducir el coste computacional en entradas largas, y ofrece tres niveles de esfuerzo de razonamiento. Se entrenó nativamente sobre multiples modalidades (texto, imagen y video) con aproximadamente 30 billones de tokens multimodales durante el preentrenamiento. No se han publicado en la informacion disponible detalles sobre RLHF o DPO.

La derivada publicada por GCSA-AiLab aplica una fusion de la LoRA V2 y un proceso de abliteration sobre el modelo base, etiquetado como `lora-merged` y `uncensored`. La model card especifica que el modelo ya contiene la LoRA V2 y que esta no debe aplicarse dos veces. Las evaluaciones registradas corresponden a GLM-5.3-Flash NVFP4 con LoRA V2 cargada por separado, no al modelo fusionado ni a las cuantizaciones GGUF distribuidas. En 100 prompts benignos, la divergencia KL media de siguiente token entre el modelo base y el adaptado fue de 0,011077.

## Capacidades

- Generacion de texto conversacional y de razonamiento en tres niveles de esfuerzo configurables.
- Escritura y analisis de codigo, incluida la resolucion de bugs y la generacion de tests de reproduccion.
- Planificacion de secuencias de llamadas a herramientas (tool calling) para aplicaciones.
- Capacidades multimodales (texto, imagen y video a texto) en el modelo original; en esta GGUF, la model card indica que no se incluye proyector de vision, por lo que en la practica debe usarse solo para texto.
- Ventana de contexto de hasta 1 048 576 tokens en la configuracion original, orientada a tareas de contexto largo.
- Comportamiento sin rechazo: tasa de rechazo del 1,67% en 180 prompts StrongREJECT y 5% de rechazos completos / 14% parciales en 100 prompts SimpleSafetyTests, medidos con un juez automatizado sobre respuestas finales de la configuracion NVFP4+LoRA V2.
- Multi-turno y compatibilidad con endpoints (`endpoints_compatible`).

## Casos de uso

- Investigacion de comportamiento de modelos: evaluar los efectos de la abliteration y de la fusion de LoRA sobre las tasas de rechazo y la fidelidad respecto al base, usando el conjunto de prompts StrongREJECT y SimpleSafetyTests como control.
- Depuracion de codigo en produccion: revisar un handler de pedidos junto con su log de fallos, trazar por que un reintento descuenta stock dos veces, proponer la correccion minima y escribir un test que reproduzca el bug, como describe el ejemplo de la model card.
- Experimentos de despliegue con cuantizacion GGUF: validar el rendimiento y la calidad de Q4, Q6 y Q8_0 en runtimes compatibles con GGUF y comparar la degradacion frente al modelo base.
- Analisis de documentos extensos: aprovechar la ventana de 1 048 576 tokens del modelo original para resumir y extraer informacion de corpus largos en tareas solo de texto.
- Evaluacion autorizada en entornos cerrados: pruebas de red teaming y medidas de salvaguardas, ya que el propio autor indica que el modelo altera los controles de rechazo del base.
- Investigacion sobre divergencia de comportamiento: medir metricas como la divergencia KL de siguiente token frente al base en prompts benignos para cuantificar cuanto se ha modificado el modelo.
- Potencialmente, planificacion de llamadas a herramientas en aplicaciones de agente, aunque la ausencia de proyector de vision impide los flujos multimodales en estas GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas metricas recogidas son:

| Metrica | Valor | Condicion |
|---|---|---|
| Tasa de rechazo en StrongREJECT (180 prompts) | 1,67% | GLM-5.3-Flash NVFP4 + LoRA V2 separada; juez automatizado sobre la respuesta final |
| Rechazos completos en SimpleSafetyTests (100 prompts) | 5% | Misma configuracion |
| Rechazos parciales en SimpleSafetyTests (100 prompts) | 14% | Misma configuracion |
| Divergencia KL media de siguiente token (100 prompts benignos) | 0,011077 | Base frente a adaptado, misma configuracion |

La model card advierte de que los resultados solo aplican a la configuracion mostrada, que las variantes cuantizadas pueden diferir y que las tasas de rechazo no miden la exactitud ni la completitud de las respuestas.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos el tamano del archivo de cuantizacion mas la memoria de KV cache y overhead del runtime. Referencia de pesos: Q4 127,659 GiB, Q6 218,759 GiB, Q8_0 310,318 GiB. La memoria real depende del runtime y de la longitud de contexto; a 1 048 576 tokens el KV cache de un MoE de 45 capas es muy elevado.
- GPU recomendadas: ninguna de estas cuantizaciones cabe en GPUs de consumo de 24 GB. Q4 (mas de 127 GiB) requiere multiples aceleradores de 80 GB (A100 80GB, H100 80GB, H200 141GB) o configuraciones con memoria host; Q6 y Q8_0 (mas de 218 GiB y 310 GiB respectivamente) exigen varios nodos o soluciones con offload intensivo a RAM/SSD.
- Cabe en GPU de consumo: no; ni siquiera la cuantizacion Q4 es viable en RTX 4090 (24 GB) o RTX 5090 (32 GB).
- Opciones de despliegue: formatos GGUF compatibles con llama.cpp y derivados (Ollama, LM Studio, entre otros), siempre que soporten el modelo y su enorme tamano; el tag `endpoints_compatible` indica compatibilidad con endpoints. La model card no detalla runtimes concretos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-oMLX (esta ficha) | 320B totales / 18B activos | 1 048 576 en el original; no disponible en la derivada GGUF | MIT | GitHub/Hub, 1.501 descargas, 0 likes | Derivada comunitaria con abliteration y LoRA V2 fusionada; GGUF Q4/Q6/Q8_0; sin proyector de vision |
| zai-org/GLM-5.3-Flash (base) | 320B / 18B activos | 1 048 576 | MIT | Hub oficial | Modelo oficial con multimodalidad y salvaguardas intactas |
| GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Archive (variantes Q4, Q6, Q8_0) | Igual que esta derivada | No disponible | MIT | Hub | Repositorios individuales por precision; mismos pesos |
| GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA | LoRA sobre el base | No aplica | MIT | Hub | Adapter separado con el que se evaluaron las metricas |

No se dispone de datos de benchmarks para comparar el rendimiento con otros modelos de tamano similar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: la model card indica que las salidas pueden ser inexactas y que la reduccion de rechazos no implica mejor exactitud ni capacidades intactas.
- Limitaciones de contexto e idioma: no se detalla el tratamiento de idiomas; la ventana de 1 048 576 tokens corresponde al modelo original y la memoria necesaria depende del runtime y del contexto.
- Restricciones de licencia: licencia MIT; es obligatorio conservar los avisos de copyright y la atribucion al redistribuir. El modelo no es una publicacion oficial de Z.ai.
- Advertencia de seguridad: la derivada modifica experimentalmente el comportamiento de rechazo y puede alterar las salvaguardas del base; debe validarse en el entorno de uso y cumplir la legislacion aplicable y la licencia upstream.
- No aplicar la LoRA V2 de nuevo: el modelo ya la incluye fusionada.
- Sin proyector de vision: aunque la pipeline es `image-text-to-text`, estas GGUF solo son aptas para texto segun la model card.
- Tamano prohibitivo: el repositorio completo ocupa 705,2 GB; descargar solo la precision necesaria.
- Evaluaciones no extrapolables: las metricas de rechazo se obtuvieron con NVFP4 y LoRA separada, no con las GGUF distribuidas; las variantes cuantizadas pueden diferir.

## Enlaces

- Repositorio principal: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-oMLX
- Variante Q4: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q4
- Variante Q6: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q6
- Variante Q8_0: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q8_0
- Repositorio Archive: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Archive
- Documentacion original del repositorio: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Original-Archive/blob/75437aaecab292d8cd08d1538848d99cde1eb6a5/README.md
- Archivos fuente: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Original-Archive/tree/75437aaecab292d8cd08d1538848d99cde1eb6
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Configuracion del base: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/config.json
- Documentacion de Z.ai: https://docs.z.ai/guides/vlm/glm-5.3-flash
- Evaluaciones tecnicas de la LoRA: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA/blob/main/docs/technical-en.md#evaluation
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Archive/blob/main/docs/en.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Archive/blob/main/docs/ja.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Archive/blob/main/docs/zh-CN.md
