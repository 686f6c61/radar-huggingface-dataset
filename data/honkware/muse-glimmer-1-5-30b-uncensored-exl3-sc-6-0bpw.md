# Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-6.0bpw

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-6.0bpw es una cuantizacion en formato EXL3 (ExLlamaV3) del modelo multimodal OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicada por el usuario Honkware. Se trata de un checkpoint de 6,0 bits por peso (bpw) en la variante SC, con un tamano de repositorio de 24,1 GB y un requisito estimado de 18,6 GiB de VRAM para inferencia. El pipeline declarado es image-text-to-text, por lo que el modelo base es multimodal (entrada de imagen y texto, salida de texto).

El modelo base tiene aproximadamente 12.018.850.176 parametros segun los metadatos del Hub (etiquetado como "30B" en el nombre, pero el conteo real de pesos es de unos 12B). Esta orientado a tareas de codigo agentico, tool use y conversacion multimodal, segun las etiquetas del repositorio. La licencia declarada es Apache 2.0.

La relevancia de esta ficha radica en que documenta una cuantizacion de alta fidelidad (6,0 bpw) que, segun la model card, mantiene una perplejidad practicamente identica a la del modelo sin cuantizar (PPL 6,03 frente a 6,09 de referencia, con un delta de -1,00%), lo que la hace adecuada para despliegue en GPUs de gama alta con VRAM limitada respecto al BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; detalles de arquitectura no especificados) |
| Parametros totales | 12.018.850.176 (segun metadatos del Hub; el nombre comercial indica "30B") |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (ExLlamaV3), 6,0 bpw variante SC, codebook mul1, con tasas semi-enteras, fusion Q/K/V/G attention tying y suelo de atencion completa NoPE de >= 4 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base ni sobre su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card de esta cuantizacion no incluye esos datos; unicamente indica que se trata de una conversion a EXL3 del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored mediante ExLlamaV3 version 1.7.5.

La innovacion tecnica destacable de esta ficha es el propio proceso de cuantizacion: el formato EXL3 con codebook mul1, tasas semi-enteras, fusion de atencion Q/K/V/G y un suelo de atencion completa NoPE de al menos 4 bits. Segun la model card, esta receta de 6,0 bpw produce una perplejidad de 6,03 frente a 6,09 del modelo sin cuantizar, con un KL medio de 0,0149 y un KL p95 de 0,0342, lo que indica una degradacion minima. Ademas, el repositorio incluye soporte para decodificacion especulativa mediante drafters DFlash-2 (modelos assistant en distintos bpw) compatibles con exllamav3 >= 1.7.5 y TabbyAPI.

## Capacidades

- Generacion de texto conversacional multimodal (image-text-to-text): acepta imagenes y texto como entrada.
- Codigo agentico (agentic-coding) y uso de herramientas (tool-use / function calling), segun las etiquetas del repositorio.
- Razonamiento multi-paso y flujos de agente, por las etiquetas agentic-coding y tool-use.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.
- Soporte de decodificacion especulativa mediante drafters DFlash-2 compatibles con ExLlamaV3.
- Capacidad de vision: si, por el pipeline image-text-to-text.

## Casos de uso

- Asistente de codigo agentico en local: el modelo puede integrarse en flujos de edicion de codigo con tool calling, ejecutando llamadas a herramientas y razonamiento multi-paso gracias a sus etiquetas agentic-coding y tool-use, desplegado sobre ExLlamaV3 o TabbyAPI con API compatible con OpenAI.
- Analisis de imagenes con texto asociado: al ser un modelo image-text-to-text, puede describir, resumir o extraer informacion de imagenes en aplicaciones de documentacion tecnica o soporte visual, siempre que se confirme el rendimiento real en tareas de vision (no hay benchmarks publicados).
- Servidor de inferencia compatible con OpenAI: mediante TabbyAPI, el modelo puede sustituir directamente a clientes OpenAI en pipelines existentes sin cambios de codigo, aprovechando la licencia Apache 2.0 para uso comercial.
- Despliegue en GPU de 24 GB: con 18,6 GiB de VRAM estimada, el modelo cabe en tarjetas como RTX 4090 o A6000, permitiendo inferencia local de un modelo multimodal de ~12B parametros con cuantizacion de alta fidelidad.
- Aceleracion con decodificacion especulativa: emparejando el modelo con un drafter DFlash-2 (por ejemplo, el assistant de 6,0 bpw de 2,4 GB), se puede reducir la latencia en generacion de codigo y conversacion, segun la model card.
- Chat local con interfaz grafica: mediante text-generation-webui con el loader ExLlamaV3, el modelo puede usarse como chatbot local multimodal para pruebas y desarrollo.
- Evaluacion de cuantizaciones: el repositorio sirve como referencia para comparar el impacto de distintos bpw (de 2,0 a 6,0) sobre perplejidad y KL, util para investigadores que estudian tecnicas de cuantizacion.

## Benchmarks y rendimiento

La model card proporciona datos de perplejidad y divergencia KL de la cuantizacion frente al modelo sin cuantizar, evaluados sobre wiki2 con 10x2048 tokens:

| Metrica | Valor (6.0 SC bpw) | Referencia sin cuantizar |
|---|---|---|
| Perplejidad (PPL) | 6,03 | 6,09 |
| Delta PPL | -1,00% | - |
| KL mediana | 0,0005 | - |
| KL media | 0,0149 | - |
| KL p95 | 0,0342 | - |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 18,6 GiB para la cuantizacion de 6,0 bpw (segun la model card).
- GPU recomendadas: tarjetas con al menos 24 GB de VRAM, como RTX 4090, RTX A6000, A100 o H100, para disponer de margen sobre los 18,6 GiB.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) y potencialmente en GPUs de 20-24 GB; no cabe en GPUs de 16 GB o menos con esta cuantizacion (para 16 GB existen variantes de 3,5-4,0 bpw en la coleccion del autor).
- Opciones de despliegue: TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui (loader ExLlamaV3), ExLlamaV3 API directa en Python (>= 1.7.5).
- Latencia y throughput estimados: no disponible. La model card menciona que la decodificacion especulativa con drafters DFlash-2 puede acelerar la inferencia, pero no proporciona cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / bpw | VRAM | Licencia | Rendimiento |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-6.0bpw (este) | 12.018.850.176 | no disponible | EXL3 6,0 bpw | 18,6 GiB | Apache 2.0 | PPL 6,03 (wiki2) |
| Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-4.0bpw | 12.018.850.176 | no disponible | EXL3 4,0 bpw | 12,7 GiB | Apache 2.0 | PPL 6,12 (+0,49%) |
| Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-3.0bpw | 12.018.850.176 | no disponible | EXL3 3,0 bpw | 9,8 GiB | Apache 2.0 | PPL 6,33 (+3,90%) |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (base sin cuantizar) | 12.018.850.176 | no disponible | safetensors (BF16) | no disponible | Apache 2.0 | PPL 6,09 |

No se dispone de comparativas con modelos de otras familias (mismo tamano o misma tarea) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base esta etiquetado como "Uncensored", lo que implica que los filtros de seguridad pueden ser reducidos o ausentes; debe evaluarse con cuidado antes de exponerlo a usuarios finales.
- Riesgo de alucinacion: no hay datos especificos, pero al ser un modelo de lenguaje generativo es aplicable el riesgo habitual; no se han publicado evaluaciones de fidelidad.
- Longitud de contexto: no disponible, lo que impide planificar tareas de contexto largo con garantias.
- Idiomas soportados: no disponibles; no se puede asumir un buen rendimiento multilingue sin evaluacion previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base podria tener condiciones adicionales no reflejadas en esta ficha; conviene revisar la licencia del modelo base.
- La cuantizacion EXL3 requiere ExLlamaV3 >= 1.7.5; no es compatible con otros motores como llama.cpp, vLLM o Ollama sin conversion previa.
- El conteo de parametros real (12.018.850.176) no coincide con la denominacion comercial "30B"; verificar el rendimiento real frente a expectativas basadas en el nombre.
- La model card no documenta el proceso de entrenamiento ni los datos utilizados, lo que limita la evaluacion de sesgos y procedencia de datos.
- El repositorio tiene muy pocas descargas (7) y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria extensa.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-6.0bpw
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Coleccion de cuantizaciones SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-uncensored-exl3-sc-6b273fa211a248fd09b9e3ba
- Coleccion Base SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf904b
- ExLlamaV3 (repositorio): https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- Variante 2,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-2.0bpw
- Variante 2,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-2.5bpw
- Variante 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-3.0bpw
- Variante 3,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-3.5bpw
- Variante 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-4.0bpw
- Variante 5,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-5.0bpw
- Drafter assistant 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Drafter assistant 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- Drafter assistant 6,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw
- Drafter assistant 8,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw
- Drafter assistant BF16 (referencia): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
