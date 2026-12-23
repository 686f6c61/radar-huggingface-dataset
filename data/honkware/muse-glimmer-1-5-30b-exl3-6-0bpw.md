# Honkware/Muse-Glimmer-1.5-30B-exl3-6.0bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-6.0bpw es una cuantizacion en formato EXL3 (ExLlamaV3) a 6,0 bits por peso del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por Honkware. El modelo base es un modelo de vision-lenguaje (pipeline image-text-to-text) de 30.000 millones de parametros nominales, del que este repositorio contiene 12.019.063.168 parametros de pesos en safetensors con un tamano total de 24,1 GB.

La ficha resulta relevante porque permite ejecutar un modelo multimodal de 30B en GPUs de consumo y de gama profesional con 18,5 GiB de VRAM, manteniendo una degradacion minima respecto a la referencia BF16: el PPL medido con qbench sobre wiki2 (32x2048) es 6,57 frente a 6,56 del BF16 (+0,09%) y la divergencia KL media es 0,0011. El repositorio incluye recetas de cuantizacion para diferentes presupuestos de VRAM (desde 2,5 bpw y 8,3 GiB hasta 6,0 bpw y 18,5 GiB) y borradores de decodificacion especulativa DFlash-2.

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones de atribucion mas alla de las habituales de dicha licencia. El repositorio se publico el 18 de diciembre de 2026 y se actualizo el 22 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; cuantizacion EXL3 de ExLlamaV3) |
| Parametros totales | 12.019.063.168 parametros de pesos en el repositorio cuantizado; el modelo base se denomina 30B (30.000 millones nominales) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 6,0 bits por peso (codebook mul1, head bits 6, vision tower 6 bits, out-scales auto); la coleccion del autor incluye variantes de 2,5, 3,0, 3,25, 3,5, 4,0, 4,5, 5,0 y 6,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3 / ExLlamaV3) |
| Tamano del repositorio | 24,1 GB |
| VRAM estimada | 18,5 GiB |
| Calibracion | 250 filas x 2048 columnas |
| Version de ExLlamaV3 | 1.7.4 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. Los metadatos indican que se trata de un modelo multimodal con pipeline image-text-to-text, con torre de vision (cuantizada tambien a 6 bits en este repositorio) y capacidad conversacional. El nombre del modelo base (Muse-Glimmer-1.5-30B) sugiere un modelo de 30.000 millones de parametros, aunque el repositorio cuantizado contiene 12.019.063.168 parametros de pesos, lo que probablemente refleje pesos empaquetados o compartidos en el formato EXL3.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable de este repositorio es la cuantizacion EXL3 con codebook mul1 y la compatibilidad con decodificacion especulativa DFlash-2 mediante borradores assistant de 1,4 a 3,0 GB, lo que permite acelerar la generacion en GPUs con margen de VRAM.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline conversational).
- Comprension de imagenes y texto combinados (image-text-to-text), con torre de vision cuantizada a 6 bits.
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible, aunque es habitual en modelos de este tipo; no hay datos especificos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (los idiomas no estan listados).
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.
- Decodificacion especulativa con borradores DFlash-2 (assistant) para acelerar la inferencia.

## Casos de uso

- Asistente conversacional multimodal local: el modelo puede mantener conversaciones multi-turno con entrada de imagenes y texto, ejecutandose en una GPU con 18,5 GiB de VRAM, lo que lo hace adecuado para prototipos de asistente con vision sin depender de APIs externas.
- Analisis de documentos con imagenes: descripcion de capturas, diagramas o documentos escaneados combinados con preguntas en texto, aprovechando la torre de vision cuantizada.
- Despliegue como servidor compatible con OpenAI: mediante TabbyAPI se puede exponer el modelo como endpoint HTTP compatible con clientes OpenAI, util para integrarlo en aplicaciones existentes sin reescribir el cliente.
- Chat local en interfaz web: con text-generation-webui (loader ExLlamaV3) se puede usar como chatbot local con soporte de imagenes para uso personal o de equipo.
- Integracion en pipelines Python: la API directa de ExLlamaV3 permite embeber el modelo en scripts de procesamiento por lotes de imagenes y texto, por ejemplo para etiquetado o generacion de descripciones.
- Aceleracion de inferencia en produccion: combinado con los borradores assistant DFlash-2 (1,4 a 3,0 GB), se puede reducir la latencia de generacion en GPUs de 16 a 32 GB, manteniendo la tasa de aceptacion cercana a BF16 con el borrador de 6,0 bpw.
- Evaluacion comparativa de cuantizaciones: la coleccion de variantes de 2,5 a 6,0 bpw permite elegir el punto de equilibrio entre VRAM y calidad (PPL de 6,89 a 6,57 frente a 6,56 en BF16).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son las metricas de cuantizacion medidas con qbench sobre wiki2 (32x2048) frente a la referencia BF16 (PPL 6,56):

| BPW | Tamano | VRAM | med KL | mean KL | PPL | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|
| 2,5 | 13,1 GB | 8,3 GiB | 0,0208 | 0,0655 | 6,89 | +5,01% |
| 3,0 | 14,6 GB | 9,7 GiB | 0,0103 | 0,0331 | 6,72 | +2,35% |
| 3,25 | 15,4 GB | 10,5 GiB | 0,0091 | 0,0297 | 6,71 | +2,18% |
| 3,5 | 16,5 GB | 11,5 GiB | 0,0058 | 0,0187 | 6,65 | +1,30% |
| 4,0 | 18,1 GB | 13,0 GiB | 0,0032 | 0,0103 | 6,61 | +0,68% |
| 4,5 | 19,3 GB | 14,1 GiB | 0,0026 | 0,0080 | 6,59 | +0,47% |
| 5,0 | 20,9 GB | 15,6 GiB | 0,0013 | 0,0042 | 6,58 | +0,22% |
| 6,0 | 24,1 GB | 18,5 GiB | 3,24e-04 | 0,0011 | 6,57 | +0,09% |

## Requisitos de hardware

- VRAM estimada para inferencia: 18,5 GiB para este repositorio de 6,0 bpw; la coleccion del autor ofrece variantes desde 8,3 GiB (2,5 bpw) hasta 18,5 GiB (6,0 bpw).
- GPU recomendadas: GPUs con 24 GB o mas de VRAM (RTX 3090, RTX 4090, A6000, A100, H100) para el repositorio de 6,0 bpw con margen para el contexto y el borrador especulativo; GPUs de 16 GB pueden usar cuantizaciones de 3,5 a 4,5 bpw.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con holgura para el modelo y el contexto; en GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) con cuantizaciones de 3,5 a 4,5 bpw; en GPUs de 12 GB con 2,5 a 3,0 bpw.
- Opciones de despliegue: TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui (loader ExLlamaV3), API Python directa de ExLlamaV3 (version >= 1.7.4 para el modelo, >= 1.7.5 para decodificacion especulativa DFlash-2).
- Decodificacion especulativa: borradores assistant DFlash-2 de 1,4 GB (3,0 bpw), 1,7 GB (4,0 bpw), 2,4 GB (6,0 bpw, recomendado por defecto) y 3,0 GB (8,0 bpw); el borrador de 6,0 bpw iguala la aceptacion de BF16 con menos de la mitad de VRAM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa con cifras. La unica comparativa disponible es interna, entre las distintas cuantizaciones del mismo modelo base listadas en la tabla de benchmarks y rendimiento (2,5 a 6,0 bpw), donde se observa que a partir de 4,5 bpw la degradacion de PPL es inferior al 0,5% y a 6,0 bpw es del 0,09%.

## Limitaciones y advertencias

- No hay informacion sobre sesgos conocidos del modelo base en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; los modelos de lenguaje multimodal de este tamano son propensos a alucinaciones en tareas de descripcion de imagenes y razonamiento, por lo que se recomienda validacion humana en produccion.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada, lo que impide garantizar un rendimiento multilingue o de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con las obligaciones habituales de atribucion y aviso de licencia; no se identifican restricciones adicionales en la informacion disponible.
- La cuantizacion a 6,0 bpw introduce una degradacion medida de +0,09% en PPL y un KL medio de 0,0011; para tareas sensibles a la precision (codigo, matematicas) conviene validar frente a la referencia BF16.
- El formato EXL3 solo es compatible con el ecosistema ExLlamaV3 (TabbyAPI, text-generation-webui con loader ExLlamaV3, API Python); no se puede cargar directamente en vLLM, llama.cpp, Ollama ni TGI.
- La torre de vision esta cuantizada a 6 bits, lo que puede afectar tareas de vision de alta precision; no hay metricas especificas de vision en la informacion disponible.
- El repositorio tiene un uso muy bajo (167 descargas, 1 like), por lo que la validacion comunitaria es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-6.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion de cuantizaciones: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- Borrador assistant 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Borrador assistant 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- Borrador assistant 6,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw
- Borrador assistant 8,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw
- Borrador assistant BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Variante 2,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-2.5bpw
- Variante 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-3.0bpw
- Variante 3,25 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-3.25bpw
- Variante 3,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-3.5bpw
- Variante 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-4.0bpw
- Variante 4,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-4.5bpw
- Variante 5,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-5.0bpw
