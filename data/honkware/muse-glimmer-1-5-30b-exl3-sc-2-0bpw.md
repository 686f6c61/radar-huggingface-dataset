# Honkware/Muse-Glimmer-1.5-30B-exl3-SC-2.0bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-SC-2.0bpw es una cuantización de 2,0 bits por peso (formato EXL3, variante SC de calibración automática) del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por Honkware. El modelo original es de tipo image-text-to-text (visión y lenguaje), con 30.000 millones de parámetros nominales según el nombre del modelo base, aunque los metadatos del Hub registran 5.683.296.640 parámetros en los pesos almacenados, lo que refleja la compresión agresiva a 2,0 bpw.

La ficha corresponde a un artefacto de cuantización, no a un modelo entrenado desde cero: el pipeline es image-text-to-text y la librería de inferencia es exllamav3. Su relevancia práctica radica en que reduce el peso del repositorio a 11,4 GB (6,7 GiB de VRAM según la model card), lo que permite ejecutar un modelo de 30B con visión en GPUs de consumo de gama alta, a costa de una degradación medible de perplejidad del +18,47 % frente a la referencia BF16.

La cuantización se ha calibrado con pack-llama sobre las propias salidas del modelo (self-calibrated) con asignación de bits sensible a la sensibilidad de cada capa. El modelo base se distribuye bajo licencia Apache 2.0, y la cuantización conserva esa misma licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; arquitectura interna no especificada en la información proporcionada) |
| Parámetros totales | 30B nominales según el nombre del modelo base; 5.683.296.640 parámetros registrados en los pesos del Hub |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | EXL3-SC a 2,0 bpw (H4); la colección del autor incluye 2,5, 3,0, 3,5, 4,0, 5,0 y 6,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EXL3, librería exllamav3) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B ni sobre su proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí documenta la model card es el proceso de cuantización: se ha aplicado ExLlamaV3 en su variante EXL3-SC (self-calibrated), con calibración realizada sobre las propias salidas del modelo mediante la herramienta pack-llama y asignación de bits sensible a la sensibilidad de cada capa. El nivel de compresión es de 2,0 bits por peso con configuración H4.

La cuantización está pensada para emparejarse con drafters especulativos DFlash-2 del mismo autor (modelos assistant de 1,3 a 1,6 GB en 2,8, 3,0 y 4,0 bpw), que se cargan como `draft_model` en ExLlamaV3 >= 1.7.5 o en TabbyAPI. Según la model card, estos drafters alcanzan factores de aceptación (tau) de 4,11 a 4,13 en modo greedy, equivalentes al 99,9-100,3 % del rendimiento BF16, y de 3,74 a 3,79 con temperatura 0,6.

## Capacidades

- Generación de texto conversacional en formato image-text-to-text, según el pipeline declarado en el Hub.
- Procesamiento de imágenes combinadas con texto (visión), al tratarse de una cuantización de un modelo multimodal.
- Razonamiento y generación de código y matemáticas: no confirmado explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas del Hub está vacío).
- Decodificación especulativa mediante drafters DFlash-2 compatibles con ExLlamaV3 y TabbyAPI.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Asistente visual en local para GPUs de consumo: con 11,4 GB de peso y 6,7 GiB de VRAM estimados, el modelo puede cargarse en tarjetas de 12-16 GB y atender consultas sobre imágenes en un entorno sin conexión, algo inviable con el modelo base en BF16.
- Análisis de capturas y documentos escaneados en flujos internos: el pipeline image-text-to-text permite describir, resumir o extraer información de imágenes dentro de aplicaciones de escritorio o servidores locales con ExLlamaV3.
- Prototipado rápido de aplicaciones multimodales: al ser un artefacto de 11,4 GB, permite iterar sobre prompts y evaluar el comportamiento del modelo base antes de decidir si se necesita una cuantización de mayor precisión (3,0-4,0 bpw) o el modelo completo.
- Despliegue en estaciones de trabajo con una sola GPU: combinado con los drafters DFlash-2 de 1,3-1,6 GB, se obtiene decodificación especulativa con factores de aceptación cercanos al 100 % del BF16, útil para reducir latencia en entornos de un solo usuario.
- Evaluación comparativa de cuantizaciones: la tabla de calidad del autor (KL y perplejidad en wiki2 y self-gen para 2,0-6,0 bpw) permite elegir el punto de equilibrio entre VRAM y fidelidad; el 2,0 bpw es el extremo de mínimo consumo y máxima degradación (+18,47 % de PPL en wiki2).
- Servicio de chat multimodal con TabbyAPI: al ser compatible con ExLlamaV3 >= 1.7.5 y TabbyAPI, puede exponerse como API compatible con OpenAI para aplicaciones de chat con entrada de imagen, siempre que el caso de uso tolere la pérdida de calidad de una cuantización a 2 bits.

## Benchmarks y rendimiento

La model card publica métricas de calidad de la cuantización (no benchmarks de tareas como MMLU o HumanEval) evaluadas con ExLlamaV3 `qbench` frente a la referencia BF16 (PPL wiki2 de 6,56 y PPL self-gen de 1,55):

| Build | Huella | KL wiki2 | PPL wiki2 (Δ) | KL self-gen | PPL self-gen (Δ) |
|---|---|---|---|---|---|
| SC 2,0 bpw (H4, esta) | 11,4 GB / 6,7 GiB VRAM | 0,2161 | 7,78 (+18,47 %) | 0,1855 | 1,86 (+20,00 %) |
| SC 2,5 bpw (H5) | 13,1 GB / 8,3 GiB VRAM | 0,1019 | 7,08 (+7,90 %) | 0,0874 | 1,68 (+8,73 %) |
| SC 3,0 bpw (H5) | 14,6 GB / 9,7 GiB VRAM | 0,0518 | 6,81 (+3,74 %) | 0,0442 | 1,61 (+4,34 %) |
| SC 3,5 bpw (H6) | 16,2 GB / 11,2 GiB VRAM | 0,0263 | 6,68 (+1,82 %) | 0,0230 | 1,58 (+2,15 %) |
| SC 4,0 bpw (H6) | 17,8 GB / 12,7 GiB VRAM | 0,0151 | 6,63 (+0,97 %) | 0,0127 | 1,56 (+1,12 %) |
| SC 5,0 bpw (H6) | 20,9 GB / 15,6 GiB VRAM | 0,0049 | 6,59 (+0,40 %) | 0,0045 | 1,55 (+0,44 %) |
| SC 6,0 bpw (H6) | 24,1 GB / 18,5 GiB VRAM | 0,0013 | 6,58 (+0,20 %) | 0,0013 | 1,55 (+0,10 %) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 6,7 GiB según la model card (peso de 11,4 GB en disco); debe añadirse el espacio de la caché KV, cuyo tamaño depende del contexto y no está documentado.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; por el tamaño de VRAM, encaja en GPUs de consumo de 12-16 GB (por ejemplo, RTX 4070 Ti Super, RTX 4080, RTX 4090) y en GPUs de datacenter como A100, H100 o L40S con holgura.
- Cabe en GPU de consumo: sí, con 6,7 GiB de peso más caché KV; tarjetas de 8 GB quedarían muy justas y las de 12 GB o más son el objetivo razonable.
- Opciones de despliegue: ExLlamaV3 (librería nativa del formato) y TabbyAPI; los drafters DFlash-2 requieren ExLlamaV3 >= 1.7.5. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo aporta los factores de aceptación (tau) de los drafters especulativos: 4,11-4,13 en greedy y 3,74-3,79 con temperatura 0,6.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad frente a BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-exl3-SC-2.0bpw (esta) | 30B nominales (5,68B en pesos) | no disponible | PPL wiki2 +18,47 %; KL 0,2161 | Apache 2.0 | Hugging Face, 63 descargas |
| Muse-Glimmer-1.5-30B-exl3-SC-3.0bpw | 30B nominales | no disponible | PPL wiki2 +3,74 %; KL 0,0518 | Apache 2.0 | Hugging Face (misma colección) |
| Muse-Glimmer-1.5-30B-exl3-SC-4.0bpw | 30B nominales | no disponible | PPL wiki2 +0,97 %; KL 0,0151 | Apache 2.0 | Hugging Face (misma colección) |
| Muse-Glimmer-1.5-30B (BF16, base) | 30B nominales | no disponible | referencia (PPL wiki2 6,56) | Apache 2.0 | Hugging Face (meta-models) |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada. La comparación más útil es interna a la colección del mismo autor: cada escalón de 1 bpw adicional reduce drásticamente la divergencia KL (de 0,2161 a 0,0518 al pasar de 2,0 a 3,0 bpw) a cambio de 3,2 GB más de huella.

## Limitaciones y advertencias

- La degradación de calidad es significativa: +18,47 % de perplejidad en wiki2 y +20,00 % en self-gen frente a BF16, con KL de 0,2161. Para tareas sensibles a la precisión conviene subir a 3,0 bpw o más.
- Sesgos conocidos: no disponibles; no hay documentación sobre sesgos del modelo base ni de la cuantización.
- Riesgo de alucinación: no cuantificado en la información disponible; la pérdida de fidelidad de una cuantización a 2 bits es un factor adicional de riesgo.
- Limitaciones de contexto e idioma: no disponibles; el campo de idiomas del Hub está vacío y no se documenta la ventana de contexto.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero se recomienda verificar la licencia del modelo base meta-models/Muse-Glimmer-1.5-30B, ya que la cuantización hereda sus condiciones.
- Compatibilidad restringida: el formato EXL3 solo funciona con ExLlamaV3 y TabbyAPI; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, lo que limita su integración en infraestructuras estándar.
- Los drafters especulativos DFlash-2 son artefactos separados del mismo autor y añaden 1,3-1,6 GB de VRAM.
- El modelo es un artefacto de cuantización con 63 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.
- La model card no documenta el proceso de calibración con suficiente detalle para reproducirlo, más allá de indicar pack-llama y calibración self-gen.

## Enlaces

- Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-2.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Colección de variantes EXL3-SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Colección estándar EXL3: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- pack-llama: https://github.com/Honkware/pack-llama
- Variante 2,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-2.5bpw
- Variante 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-3.0bpw
- Variante 3,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-3.5bpw
- Variante 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-4.0bpw
- Variante 5,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-5.0bpw
- Variante 6,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-6.0bpw
- Drafter 2,8 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw
- Drafter 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Drafter 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
