# Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-5.0bpw

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-5.0bpw es una cuantización en formato EXL3 a 5,0 bits por peso del modelo multimodal OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicada por Honkware el 20 de diciembre de 2026. El modelo base pertenece a la familia Muse-Glimmer 1.5 de 30B de parámetros, una variante "uncensored" derivada de los pesos de Muse-Glimmer 1.5 de Meta, orientada a tareas de codificación agéntica, uso de herramientas y conversación con entrada de imagen y texto.

La relevancia de esta ficha reside en que permite ejecutar un modelo de 30B con capacidad multimodal en GPUs de consumo de 16 GB en adelante, con una pérdida de calidad mínima: el repositorio reporta un incremento de perplejidad del +0,34 % respecto a los pesos sin cuantizar (PPL 6,12 frente a 6,09 en wiki2), y ofrece recetas hermanas desde 2,0 bpw hasta 6,0 bpw. Incluye además soporte de decodificación especulativa mediante drafter DFlash-2 específicamente cuantizado para Muse-Glimmer 1.5 30B.

El modelo base cuenta con 10.446.117.248 parámetros según los metadatos del Hub (etiqueta comercial de 30B) y un tamaño de repositorio de 20,9 GB para esta cuantización. La licencia declarada es Apache 2.0 y la librería de inferencia es exllamav3.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parámetros totales | 10.446.117.248 según metadatos del Hub (denominación comercial 30B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | EXL3 a 5,0 bpw (SC); familia completa: 2,0 / 2,5 / 3,0 / 3,5 / 4,0 / 5,0 / 6,0 bpw |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, formato EXL3 (librería exllamav3) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada. Los metadatos indican una arquitectura tipo `muse_glimmer` con pipeline `image-text-to-text`, lo que confirma capacidad multimodal de entrada de imagen y texto con salida textual. La cuantización EXL3 emplea un codebook `mul1` con tasas semi-enteras, enlace de atención fusionado Q/K/V/G y un mínimo de 4 bits en las capas de atención completa NoPE.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La receta de cuantización se documenta en `quantization_config.json` y fue evaluada en `wiki2, 10x2048` frente a la referencia sin cuantizar (PPL 6,09). A 5,0 bpw se obtienen KL mediana 0,0018, KL media 0,0082 y KL p95 0,0316, con PPL 6,12 (+0,34 %). La cuantización admite decodificación especulativa mediante drafters DFlash-2 en exllamav3 >= 1.7.6 o TabbyAPI.

## Capacidades

- Generación de texto conversacional multi-turno.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Codificación agéntica (etiqueta `agentic-coding`).
- Uso de herramientas y function calling (etiqueta `tool-use`).
- Razonamiento multi-paso orientado a agentes.
- Comportamiento "uncensored": el modelo base ha sido modificado para reducir rechazos en contenido sensible.
- Soporte de decodificación especulativa con drafters DFlash-2 para acelerar la inferencia.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de programación local: el modelo puede integrarse en un IDE o CLI de agente que ejecute llamadas a herramientas (lectura de ficheros, ejecución de tests) gracias a su soporte de tool use y agentic-coding, desplegado en una GPU de 24 GB con TabbyAPI como servidor compatible con OpenAI.
- Atención al cliente automatizada: conversaciones multi-turno con entrada de imagen (capturas, documentos) para diagnóstico de incidencias, servido mediante TabbyAPI en una RTX 4090 o A6000.
- Análisis de documentos escaneados: extracción de información de capturas y páginas de documento combinando entrada visual y generación de texto estructurado, con el modelo cargado en exllamav3 desde Python.
- Pipelines de revisión de código en CI/CD: el modelo puede actuar como revisor automático de pull requests usando function calling para consultar el diff y publicar comentarios, aprovechando la decodificación especulativa DFlash-2 para reducir latencia.
- Investigación sobre alineación y censura: al ser una variante "uncensored", es útil para estudios comparativos de comportamiento de modelos con y sin filtros de seguridad, ejecutando pares de prompts controlados en local.
- Evaluación de cuantizaciones: el repositorio sirve como referencia práctica para medir el impacto de EXL3 a 5,0 bpw frente a 4,0 y 6,0 bpw en tareas de código y herramientas, con métricas KL y PPL ya publicadas.
- Despliegue en estaciones de trabajo con GPU de 16 GB: combinado con los drafters de 1,4-2,4 GB, permite servir el modelo en GPUs de gama alta de consumo con VRAM ajustada.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización (no benchmarks de tareas como MMLU o HumanEval):

| BPW | Tamaño | VRAM | med KL | mean KL | p95 KL | PPL | ΔPPL |
|---|---|---|---|---|---|---|---|
| 2,0 (SC) | 11,4 GB | 6,8 GiB | 0,1015 | 0,2701 | 1,0544 | 7,52 | +23,38 % |
| 2,5 (SC) | 13,1 GB | 8,3 GiB | 0,0395 | 0,1217 | 0,4812 | 6,63 | +8,72 % |
| 3,0 (SC) | 14,6 GB | 9,8 GiB | 0,0195 | 0,0626 | 0,2333 | 6,33 | +3,90 % |
| 3,5 (SC) | 16,2 GB | 11,4 GiB | 0,0101 | 0,0350 | 0,1347 | 6,20 | +1,79 % |
| 4,0 (SC) | 17,8 GB | 12,7 GiB | 0,0057 | 0,0249 | 0,1017 | 6,12 | +0,49 % |
| 5,0 (SC) | 20,9 GB | 15,7 GiB | 0,0018 | 0,0082 | 0,0316 | 6,12 | +0,34 % |
| 6,0 (SC) | 24,1 GB | 18,6 GiB | 0,0005 | 0,0149 | 0,0342 | 6,03 | -1,00 % |

Evaluado en `wiki2, 10x2048` frente a la referencia sin cuantizar (PPL 6,09).

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para esta cuantización: 15,7 GiB según la model card (repositorio de 20,9 GB); se recomienda dejar margen adicional para el contexto KV y el drafter en decodificación especulativa.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para el modelo a 5,0 bpw con contexto moderado; A6000, A100 u H100 para mayor contexto y concurrencia.
- Cabe en GPU de consumo: sí, en GPUs de 16 GB con los bpw más bajos (2,0-3,0 bpw); a 5,0 bpw encaja en 24 GB y ajustadamente en 16 GB solo con contextos cortos.
- Despliegue: ExLlamaV3 >= 1.7.6 (API Python directa), TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui con loader ExLlamaV3. No es compatible con llama.cpp, Ollama ni TGI, que no soportan el formato EXL3.
- Decodificación especulativa: drafters DFlash-2 de 1,4 GB (3,0 bpw), 1,7 GB (4,0 bpw), 2,4 GB (6,0 bpw) y 3,0 GB (8,0 bpw); el de 6,0 bpw es el recomendado por el autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | VRAM aprox. | Notas |
|---|---|---|---|---|---|---|
| Este modelo (Muse-Glimmer 1.5 30B Uncensored EXL3 5,0 bpw) | 10,44B (metadatos) | No disponible | EXL3 (5,0 bpw) | Apache 2.0 | 15,7 GiB | Multimodal, uncensored, tool use |
| Muse-Glimmer 1.5 30B Uncensored EXL3 4,0 bpw (mismo autor) | 10,44B | No disponible | EXL3 (4,0 bpw) | Apache 2.0 | 12,7 GiB | +0,49 % PPL, 17,8 GB |
| Muse-Glimmer 1.5 30B Uncensored EXL3 6,0 bpw (mismo autor) | 10,44B | No disponible | EXL3 (6,0 bpw) | Apache 2.0 | 18,6 GiB | -1,00 % PPL, 24,1 GB |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | No disponible | No disponible | BF16 (referencia) | Apache 2.0 | No disponible | Modelo base sin cuantizar |

Los números de partes por billón de otras cuantizaciones publicadas de la misma familia son consistentes entre sí; no se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Contenido sin censura: al tratarse de una variante "uncensored", el modelo puede generar contenido sensible, ofensivo o inapropiado que un modelo alineado rechazaría; requiere filtros o políticas de uso adicionales en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad factual; el comportamiento de un modelo uncensored puede aumentar la tendencia a responder con seguridad en temas donde no tiene información.
- Idiomas y contexto: no se dispone de datos sobre idiomas soportados ni longitud de contexto; no debe asumirse soporte multilingüe fino ni ventanas largas.
- Compatibilidad restringida: el formato EXL3 solo funciona con ExLlamaV3, TabbyAPI y text-generation-webui; no es desplegable en llama.cpp, Ollama ni TGI, lo que limita las opciones de producción.
- Calidad de la cuantización: a 5,0 bpw la pérdida es pequeña (+0,34 % PPL), pero las variantes de 2,0-2,5 bpw degradan notablemente (+23,38 % y +8,72 %); no usar las cuantizaciones más bajas para tareas de código o herramientas.
- Licencia: Apache 2.0 permite uso comercial, pero el comportamiento "uncensored" y los datos de entrenamiento del modelo base no están documentados, por lo que el cumplimiento regulatorio (por ejemplo, la ley de IA de la UE) debe evaluarse caso por caso.
- Los parámetros reales según metadatos (10,44B) no coinciden con la denominación comercial 30B; dimensionar hardware por el tamaño del repositorio (20,9 GB) y la VRAM indicada, no por el nombre.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-5.0bpw
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Colección de cuantizaciones SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-uncensored-exl3-sc-6b273fa211a248fd09b9e3ba
- Colección Base SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Cuantizaciones hermanas: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-2.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-2.5bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-3.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-3.5bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-4.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-6.0bpw
- Drafters DFlash-2: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw, https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
