# Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-4.0bpw

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-4.0bpw es una cuantizacion en formato EXL3 realizada por Honkware sobre el modelo multimodal OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, una variante sin censura de la familia Muse-Glimmer 1.5 de 30B orientada a tareas de codigo agentico y uso de herramientas. El repositorio publica unicamente los pesos cuantizados a 4.0 bits por peso con receta SC (half-integer rates, codebook `mul1`), lo que reduce el tamano a 17.8 GB y el requisito de VRAM a 12.7 GiB.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 30B multimodal (image-text-to-text) en GPUs de consumo de 12-16 GB con una perdida de perplejidad de solo +0.49% respecto al modelo sin cuantizar (PPL 6.12 frente a 6.09 en wiki2, 10x2048). El modelo base esta etiquetado para agentic-coding y tool-use, y la cuantizacion viene acompanada de una coleccion de drafters para decodificacion especulativa DFlash-2, lo que mejora el throughput en entornos locales.

No se dispone de informacion sobre la longitud de contexto, el numero de parametros activos (no se indica que sea MoE) ni los idiomas soportados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 8.873.384.320 (segun metadatos del Hub; el nombre comercial indica 30B, discrepancia no aclarada en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2.0, 2.5, 3.0, 3.5, 4.0 (esta ficha), 5.0 y 6.0 bpw (receta SC) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato EXL3 (libreria exllamav3) |

## Arquitectura y entrenamiento

La informacion disponible describe unicamente la cuantizacion, no la arquitectura interna del modelo base. Se sabe que el modelo es multimodal (pipeline image-text-to-text), que el formato EXL3 emplea un codebook `mul1` con tasas half-integer, fusion de atencion Q/K/V/G y un suelo de atencion completa NoPE de >= 4 bits. La receta SC (probablemente "static codebook" o similar, no se detalla) se aplica de forma uniforme en todos los repositorios de la coleccion.

El modelo base es OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, una variante sin censura de la familia Muse-Glimmer 1.5. No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO. La unica innovacion tecnica documentada en esta ficha es la cuantizacion EXL3 con evaluacion de KL y perplejidad frente al modelo sin cuantizar, y el soporte de decodificacion especulativa DFlash-2 mediante drafters especificos.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversational).
- Procesamiento de imagen y texto combinados (image-text-to-text).
- Codigo agentico y uso de herramientas (tags agentic-coding y tool-use).
- Razonamiento multi-paso y soporte de function calling (segun los tags del modelo base).
- Capacidades multilingues: no disponible.
- Modo de pensamiento o etiquetas think: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente de programacion local con vision: el modelo puede recibir capturas de pantalla o diagramas junto con codigo y generar parches o explicaciones, gracias a su pipeline image-text-to-text y a los tags de agentic-coding.
- Agente de automatizacion de tareas con tool calling: integrado en un bucle de agente que invoca APIs o funciones del sistema, el modelo puede planificar y ejecutar pasos multi-turno; el tag tool-use sugiere entrenamiento especifico para ello.
- Atencion al cliente multimodal: gestion de conversaciones donde el usuario adjunta imagenes (capturas de error, productos) y el modelo responde con contexto; el formato EXL3 permite desplegarlo en una GPU de 16 GB.
- Generacion de codigo en pipelines de CI/CD: el modelo puede revisar diffs y sugerir correcciones en un servidor con GPU consumer, usando TabbyAPI como servidor compatible con OpenAI para integrarse con clientes existentes.
- Analisis de documentos con imagenes: extraccion de informacion de capturas, graficos o formularios combinando entrada visual y textual.
- Prototipado rapido de agentes en local: gracias a la decodificacion especulativa DFlash-2 con drafters de 1.4-3.0 GB, se puede reducir la latencia en entornos de desarrollo con GPUs de 12-16 GB.
- Evaluacion de modelos sin censura en investigacion: el modelo base esta orientado a eliminar filtros de contenido, lo que puede ser util en estudios de robustez o red-teaming (con las advertencias legales correspondientes).

## Benchmarks y rendimiento

La model card proporciona metricas de calidad de la cuantizacion frente al modelo sin cuantizar (PPL de referencia 6.09 en wiki2, 10x2048):

| BPW | Tamano | VRAM | med KL | mean KL | p95 KL | PPL | ΔPPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2.0 (SC) | 11.4 GB | 6.8 GiB | 0.1015 | 0.2701 | 1.0544 | 7.52 | +23.38% |
| 2.5 (SC) | 13.1 GB | 8.3 GiB | 0.0395 | 0.1217 | 0.4812 | 6.63 | +8.72% |
| 3.0 (SC) | 14.6 GB | 9.8 GiB | 0.0195 | 0.0626 | 0.2333 | 6.33 | +3.90% |
| 3.5 (SC) | 16.2 GB | 11.4 GiB | 0.0101 | 0.0350 | 0.1347 | 6.20 | +1.79% |
| **4.0 (SC)** | **17.8 GB** | **12.7 GiB** | **0.0057** | **0.0249** | **0.1017** | **6.12** | **+0.49%** |
| 5.0 (SC) | 20.9 GB | 15.7 GiB | 0.0018 | 0.0082 | 0.0316 | 6.12 | +0.34% |
| 6.0 (SC) | 24.1 GB | 18.6 GiB | 0.0005 | 0.0149 | 0.0342 | 6.03 | -1.00% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 12.7 GiB para los pesos a 4.0 bpw; hay que sumar el coste de la cache KV y del contexto, no cuantificado en la informacion disponible.
- GPU recomendadas: GPUs con al menos 16 GB de VRAM para margen (RTX 4080, RTX 4090, RTX 5080, A4000, A5000, L4, A10G). En GPUs de 12 GB (RTX 3060 12GB, RTX 4070) el modelo cabe justo pero el contexto disponible sera limitado.
- Cabe en GPU consumer: si, en RTX 4080/4090 y similares con 16-24 GB; en 12 GB con margen muy ajustado.
- Opciones de despliegue: TabbyAPI (servidor compatible con OpenAI), text-generation-webui con loader ExLlamaV3, y la API Python de ExLlamaV3 (>= 1.7.5). No es compatible con llama.cpp, Ollama ni TGI, ya que el formato EXL3 es especifico de ExLlamaV3.
- Latencia y throughput: no disponibles. Se menciona soporte de decodificacion especulativa DFlash-2 con drafters de 1.4-3.0 GB que pueden acelerar la generacion, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base en benchmarks estandar, por lo que la comparativa se limita a caracteristicas estructurales:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-4.0bpw | 8.87B (metadatos Hub) | no disponible | EXL3 4.0 bpw | Apache 2.0 | Hugging Face (6 descargas) |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | no disponible | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face (modelo base) |
| Muse-Glimmer-1.5-30B-assistant (drafter) | no disponible | no disponible | safetensors BF16 | no disponible | Hugging Face (5.5 GB) |

No se han identificado en la informacion proporcionada modelos comparables de la misma categoria con datos de rendimiento verificables.

## Limitaciones y advertencias

- El modelo base esta marcado como "Uncensored", lo que implica que se han eliminado o reducido los filtros de contenido; esto puede generar respuestas inapropiadas o potencialmente daninas y requiere supervision en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como cualquier modelo de lenguaje, puede inventar hechos.
- La discrepancia entre el nombre comercial (30B) y los parametros reportados por el Hub (8.87B) no se aclara en la informacion disponible; conviene verificar el modelo base antes de asumir capacidades.
- La longitud de contexto y los idiomas soportados no estan documentados, lo que impide garantizar un rendimiento multilingue o de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base podria tener condiciones adicionales no reflejadas en esta ficha; se recomienda revisar la licencia del modelo base.
- El formato EXL3 solo es compatible con ExLlamaV3 y TabbyAPI; no se puede cargar en llama.cpp, Ollama, vLLM ni TGI, lo que limita las opciones de despliegue.
- El repositorio tiene solo 6 descargas y 0 likes, lo que sugiere que no ha sido ampliamente validado por la comunidad.
- La cuantizacion a 4.0 bpw introduce una perdida de perplejidad de +0.49% frente al modelo sin cuantizar; para tareas sensibles a la precision puede ser preferible 5.0 o 6.0 bpw.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-4.0bpw
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Coleccion de cuantizaciones SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-uncensored-exl3-sc-6b273fa211a248fd09b9e3ba
- Coleccion Base SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf904b
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- Drafter 3.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Drafter 4.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- Drafter 6.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw
- Drafter 8.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw
- Drafter BF16 de referencia: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
