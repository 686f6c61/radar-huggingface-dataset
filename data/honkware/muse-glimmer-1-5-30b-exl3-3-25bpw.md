# Honkware/Muse-Glimmer-1.5-30B-exl3-3.25bpw

## Resumen
Muse-Glimmer-1.5-30B-exl3-3.25bpw es una cuantizacion en formato EXL3 (ExLlamaV3) del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario Honkware. Se trata de un modelo de vision-lenguaje (pipeline image-text-to-text) pensado para inferencia local en GPU de consumo, ya que reduce el peso original a 15,4 GB con 3,25 bits por peso y un requisito estimado de 10,5 GiB de VRAM.

El modelo base tiene 7.694.047.616 parametros segun los metadatos del Hub, aunque el nombre comercial del repositorio indica "30B" (probablemente por el total del modelo original o por una nomenclatura comercial). La cuantizacion EXL3 permite ejecutar el modelo en tarjetas de 12-16 GB, algo inviable con los pesos BF16 originales.

Es relevante porque Honkware publica una coleccion completa de cuantizaciones a distintos bit-widths (2,5 a 6,0 bpw) con metricas de degradacion (KL y perplejidad frente a la referencia BF16), lo que permite elegir el compromiso entre tamano y calidad, y ademas ofrece drafters para decodificacion especulativa DFlash-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal vision-lenguaje, base Muse-Glimmer-1.5-30B) |
| Parametros totales | 7.694.047.616 (segun metadatos del Hub; el nombre indica 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (3,25 bpw en este repo; coleccion de 2,5 a 6,0 bpw) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento
No se dispone de informacion detallada sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B en la informacion proporcionada: no se especifica si es un transformer denso, MoE o hibrido, ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplico RLHF/DPO. El pipeline declarado es image-text-to-text, lo que confirma que el modelo acepta imagenes y texto como entrada y genera texto.

La informacion disponible se centra en el proceso de cuantizacion: formato EXL3 con codebook `mul1`, 6 bits para cabezas (head bits), torre de vision tambien a 6 bits, out-scales `yaqa`, calibracion con 250 filas y 2048 columnas, y ExLlamaV3 1.7.5. La cuantizacion a 3,25 bpw produce un modelo de 15,4 GB con 10,5 GiB de VRAM estimada, y una degradacion medida de 0,0091 KL mediana, 0,0297 KL media y perplejidad 6,71 frente a 6,56 en BF16 (+2,18%). Se documenta soporte de decodificacion especulativa mediante drafters DFlash-2 en exllamav3 >= 1.7.5 o TabbyAPI.

## Capacidades
- Generacion de texto conversacional (tag `conversational`).
- Comprension de imagenes y texto (pipeline image-text-to-text, tag `vision`).
- Razonamiento multimodal a partir de entradas imagen-texto.
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes o razonamiento multi-paso en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Decodificacion especulativa compatible con drafters DFlash-2 para acelerar la inferencia.

## Casos de uso
- Asistente visual local en GPU de consumo: el modelo cabe en 10,5 GiB de VRAM, por lo que puede ejecutarse en tarjetas de 12-16 GB para tareas de descripcion de imagenes, respuesta a preguntas sobre capturas o analisis de documentos escaneados sin depender de la nube.
- Chat multimodal en estacion de trabajo: integrado via TabbyAPI como servidor HTTP compatible con OpenAI, permite sustituir llamadas a APIs externas en prototipos de conversacion con imagenes.
- Analisis de capturas de pantalla en herramientas de soporte: el modelo puede recibir una imagen y texto para generar explicaciones o resumenes, util en flujos internos donde no se quiere enviar datos a terceros.
- Procesamiento por lotes de imagenes con texto asociado: usando la API Python de ExLlamaV3 se puede automatizar la generacion de descripciones o etiquetas para catalogos y archivos.
- Evaluacion comparativa de cuantizaciones: la coleccion de repos a 2,5-6,0 bpw permite medir el impacto de la cuantizacion en tareas reales antes de fijar una configuracion de produccion.
- Aceleracion con decodificacion especulativa: combinando el modelo con un drafter DFlash-2 (por ejemplo el de 6,0 bpw, 2,4 GB) se reduce la latencia en entornos con VRAM limitada, manteniendo la aceptacion cercana a BF16.
- Integracion en pipelines de investigacion: el formato EXL3 y la licencia Apache-2.0 facilitan experimentos reproducibles con modelos multimodales en laboratorios con recursos modestos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son las metricas de cuantizacion de `qbench` sobre `wiki2, 32x2048` frente a la referencia BF16 (PPL 6,56):

| BPW | Tamano | VRAM | med KL | mean KL | PPL | ΔPPL |
|---|---:|---:|---:|---:|---:|---:|
| 2,5 | 13,1 GB | 8,3 GiB | 0,0208 | 0,0655 | 6,89 | +5,01% |
| 3,0 | 14,6 GB | 9,7 GiB | 0,0103 | 0,0331 | 6,72 | +2,35% |
| **3,25** | **15,4 GB** | **10,5 GiB** | **0,0091** | **0,0297** | **6,71** | **+2,18%** |
| 3,5 | 16,5 GB | 11,5 GiB | 0,0058 | 0,0187 | 6,65 | +1,30% |
| 4,0 | 18,1 GB | 13,0 GiB | 0,0032 | 0,0103 | 6,61 | +0,68% |
| 4,5 | 19,3 GB | 14,1 GiB | 0,0026 | 0,0080 | 6,59 | +0,47% |
| 5,0 | 20,9 GB | 15,6 GiB | 0,0013 | 0,0042 | 6,58 | +0,22% |
| 6,0 | 24,1 GB | 18,5 GiB | 3,24e-04 | 0,0011 | 6,57 | +0,09% |

## Requisitos de hardware
- VRAM estimada para inferencia: 10,5 GiB segun el autor (repo de 15,4 GB en disco).
- GPU recomendadas: tarjetas de 12-16 GB (por ejemplo RTX 4070 Ti, RTX 4080, RTX 4090) con margen para contexto y KV cache; el autor menciona explicitamente GPUs de 12-16 GB para los drafters compactos y de 24-32 GB para el drafter de 8,0 bpw.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o superiores con la configuracion de 3,25 bpw; la variante de 2,5 bpw baja a 8,3 GiB.
- Opciones de despliegue: TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui (loader ExLlamaV3), API Python directa de ExLlamaV3, y decodificacion especulativa con drafters DFlash-2 en exllamav3 >= 1.7.5 o TabbyAPI (`draft_model`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia interna, las distintas cuantizaciones del mismo modelo base permiten comparar el compromiso tamano/calidad:

| Version | BPW | Tamano | VRAM | ΔPPL vs BF16 | Licencia |
|---|---:|---:|---:|---:|---|
| exl3-2.5bpw | 2,5 | 13,1 GB | 8,3 GiB | +5,01% | apache-2.0 |
| exl3-3.25bpw | 3,25 | 15,4 GB | 10,5 GiB | +2,18% | apache-2.0 |
| exl3-4.0bpw | 4,0 | 18,1 GB | 13,0 GiB | +0,68% | apache-2.0 |
| exl3-6.0bpw | 6,0 | 24,1 GB | 18,5 GiB | +0,09% | apache-2.0 |
| Base BF16 | - | no disponible | no disponible | 0% (referencia) | apache-2.0 |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a modelos generativos; no se aportan evaluaciones especificas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `meta-models/Muse-Glimmer-1.5-30B` y de los pesos originales.
- La cuantizacion a 3,25 bpw introduce una degradacion medible (+2,18% de perplejidad y KL media 0,0297 frente a BF16); para tareas sensibles a la precision puede requerirse 4,0 bpw o superior.
- El repositorio tiene muy pocas descargas (2) y 0 likes en el momento de la consulta, por lo que el soporte de la comunidad es minimo.
- Requiere ExLlamaV3 (formato EXL3), por lo que no es directamente usable con llama.cpp, Ollama o vLLM.
- El campo `inference: false` en la model card indica que el modelo no esta pensado para la Inference API de Hugging Face, sino para ejecucion local.
- La discrepancia entre el nombre "30B" y los 7.694.047.616 parametros reportados en los metadatos del Hub debe tenerse en cuenta al planificar recursos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-3.25bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion de cuantizaciones: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- Drafters DFlash-2: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw, https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Otras cuantizaciones: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-2.5bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-3.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-3.5bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-4.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-4.5bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-5.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-6.0bpw
