# akshayjoshi999/hom-extract-4b-kimi2-fp8

## Resumen

hom-extract-4b-kimi2-fp8 es un modelo de extraccion estructurada de JSON a partir de entradas de texto, imagen y audio, obtenido mediante fine-tuning con LoRA sobre Qwen/Qwen3.5-4B (licencia Apache-2.0) y publicado por el usuario akshayjoshi999. El objetivo concreto es convertir contenido multimodal en JSON que respete un esquema proporcionado en el prompt, con salida formateada de forma determinista (indentacion de dos espacios, orden de claves del esquema, numeros enteros sin decimales). Es un candidato de investigacion, no un modelo de proposito general.

El checkpoint de este repositorio es el resultado del entrenamiento (update 57 de 57, LoRA de rango 16 fusionado en los pesos base) cuantizado a FP8 con llm-compressor 0.15.0. Conserva los tensores de prediccion multi-token (mtp.*) del modelo base, lo que permite decodificacion especulativa MTP-3. El modelo tiene 4.659.865.088 parametros y ocupa 5,8 GB en el repositorio.

La relevancia practica esta en el nicho: extraccion de campos con validacion estricta de esquema en pipelines documentales. Las metricas publicadas corresponden al checkpoint de 16 bits, no a esta build FP8, que segun el autor no habia sido servida ni evaluada en el momento de escribir la model card. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-4B) con torre visual y capas de prediccion multi-token (MTP); fine-tuning LoRA fusionado |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8_DYNAMIC (pesos FP8 por canal, activaciones FP8 dinamicas por token); `lm_head`, torre visual y capas MTP sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compatible con compressed-tensors y transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal con torre visual (`visual`) y capas de prediccion multi-token (`mtp.*`) que se mantienen intactas tras el fine-tuning. El ajuste se realizo con LoRA de rango 16, alpha 32 y tasa de aprendizaje 3e-5 durante una epoca (57 actualizaciones de 16 registros), y los adaptadores se fusionaron en los pesos base. Los objetivos de entrenamiento se renderizan como la salida nativa del modelo base: JSON con indentacion de dos espacios, Unicode, orden de claves del esquema y enteros sin parte decimal.

El dataset consta de 909 registros de flujo (609 sinteticos distintos mas 100 repetidos tres veces). De ellos, 562 los genero Kimi-K3.1-Pro (Moonshot AI, via Nebius Token Factory) y 47 Kimi-K3 (via Baseten); cada registro se conservo solo si una comprobacion de consenso exacto contra un segundo modelo (GLM-5.4, usado unicamente como verificador) y las comprobaciones de grounding coincidian. Se anadieron 100 ejemplos del conjunto de practica del organizador (split de entrenamiento) repetidos tres veces; el holdout de 30 ejemplos no solapa con el entrenamiento. No se usaron datos del benchmark SOB ni salidas de modelos de Anthropic o Google. La cuantizacion a FP8 se aplico con llm-compressor 0.15.0 sin datos de calibracion.

## Capacidades

- Extraccion estructurada de JSON a partir de texto, imagen y audio, con el esquema proporcionado en el prompt.
- Decodificacion restringida por esquema (`json_schema`), con tasa de parseo de 1,0 en los cuatro conjuntos evaluados del checkpoint de 16 bits.
- Formato de salida determinista: indentacion de dos espacios, orden de claves segun el esquema, numeros enteros como enteros.
- Abstenerse con `null` en hojas sin dato (recall de abstencion reportado en los conjuntos de evaluacion).
- Modo thinking desactivado por defecto; el chat template se ha parcheado para que deba activarse explicitamente.
- Decodificacion especulativa MTP-3 opcional mediante `--speculative-config` en vLLM.
- Soporte de conversacion multi-turno (tag `conversational`).
- No se documentan capacidades de tool calling, agentes ni razonamiento general; el modelo esta orientado a extraccion.

## Casos de uso

- Digitalizacion de facturas y albaranes: enviar la imagen del documento junto con un esquema JSON de campos (fecha, NIF, importes, lineas) y obtener una salida validable contra el esquema, lo que reduce el postprocesado en el pipeline de contabilidad.
- Extraccion de datos de formularios escaneados: el modelo procesa la imagen y devuelve los campos en el orden del esquema, adecuado para ingestas batch donde se necesita un formato estable.
- Transcripcion estructurada de audio: a partir de una grabacion (por ejemplo, una llamada de soporte) se extraen campos como motivo, producto y resolucion en JSON, gracias al soporte de entrada de audio.
- Enriquecimiento de tickets de soporte: dado un texto libre, se extraen categoria, prioridad y entidades segun un esquema fijo, con abstencion `null` cuando el dato no aparece.
- Normalizacion de datos heterogeneos: convertir correos o notas no estructuradas en registros JSON con tipos correctos (enteros sin decimales) para cargarlos en una base de datos.
- Validacion en pipelines de CI: usar la decodificacion restringida por esquema para garantizar que la salida siempre parsea, con una latencia observada inferior a 5,1 s por peticion en modo serial en el checkpoint de 16 bits.

## Benchmarks y rendimiento

Resultados del checkpoint de 16 bits (no de esta build FP8), con decodificacion restringida y 60 registros de guardia; exact-match de valores hoja en puntos porcentuales con IC del 95 % por bootstrap emparejado (10.000 remuestreos):

| Conjunto | Base | Este modelo | Delta [IC] |
|---|---|---|---|
| llmsb2_core (n=60) | 94,03 | 96,57 | +2,54 [+0,65, +5,71] |
| liquid_test (n=60) | 95,85 | 96,57 | +0,72 [-0,31, +1,72] |
| liquid_test_unseen (n=60) | 96,85 | 96,48 | -0,37 [-1,10, +0,25] |
| practice holdout30 (n=30) | 51,49 | 63,44 | +11,95 [+8,91, +15,03] |

Desglose del practice holdout30 por modalidad: texto (n=7) de 72,62 a 82,14; imagen (n=16) de 53,32 a 69,19; audio (n=7) de 26,16 a 31,58. Tasa de parseo de 1,0 en los cuatro conjuntos y latencia maxima de 5,1 s por peticion en serie. No se han publicado resultados de benchmarks para esta build FP8.

## Requisitos de hardware

- VRAM estimada: los pesos FP8 de 4,66 mil millones de parametros ocupan aproximadamente 4,7 GB; con cache KV y overhead de runtime, se estima un minimo practico de 8-12 GB para contexto corto (estimacion, no publicada por el autor).
- GPU recomendadas: L40S, A100 o H100 para despliegue en produccion; RTX 4090 (24 GB) para desarrollo y pruebas.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM en FP8, aunque la torre visual y las capas MTP sin cuantizar anaden memoria.
- Despliegue: vLLM (detecta la configuracion de cuantizacion via compressed-tensors sin flag `--quantization`); decodificacion especulativa MTP-3 solo con `--speculative-config`. Compatible con transformers; no se documenta soporte de llama.cpp u Ollama para FP8.
- Latencia y throughput: no disponible para esta build; en el checkpoint de 16 bits, ninguna peticion supero los 5,1 s en modo serial con una peticion en vuelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hom-extract-4b-kimi2-fp8 | 4,66 B | no disponible | Extraccion JSON multimodal (texto, imagen, audio) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4 B | no disponible | Modelo multimodal de proposito general | Apache-2.0 | Hugging Face |
| Modelos especializados en extraccion JSON de 3-8 B | no disponible | no disponible | Extraccion de texto | no disponible | no disponible |

La comparacion con alternativas especializadas no esta disponible en la informacion proporcionada; el unico contraste documentado es contra el modelo base, con las deltas de la tabla de benchmarks.

## Limitaciones y advertencias

- Las metricas publicadas corresponden al checkpoint de 16 bits; esta build FP8 no habia sido servida ni evaluada al escribir la model card.
- Muestras pequenas: el autor advierte que las deltas inferiores a un punto deben tratarse como ruido.
- El recall de elementos de arrays en liquid_test baja de 0,878 a 0,793 (25 arrays de referencia).
- El recall de abstencion `null` en llmsb2_core baja de 1,000 a 0,989 (88 hojas nulas de referencia).
- El rendimiento en audio es bajo en terminos absolutos (31,58 en practice holdout30), muy por debajo de texto e imagen.
- Riesgo de alucinacion en campos no presentes en la entrada; la abstencion no es perfecta.
- Modelo de investigacion: el autor no garantiza comportamiento en produccion ni documenta sesgos conocidos.
- Requiere decodificacion restringida por esquema para obtener la tasa de parseo reportada; sin ella el formato puede degradarse.
- El modo thinking debe activarse explicitamente; por defecto esta desactivado.
- Licencia Apache-2.0 para el modelo, pero las salidas de Kimi-K3.1-Pro usadas como datos de entrenamiento estan sujetas a la Kimi K3.1-Pro License (Copyright (c) 2026 Moonshot AI), que segun el autor no restringe el uso de salidas para entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akshayjoshi999/hom-extract-4b-kimi2-fp8
- Checkpoint de 16 bits del que se cuantizo: https://huggingface.co/akshayjoshi999/hom-extract-4b-kimi2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
