# Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-3.5bpw

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-3.5bpw es una cuantización en formato EXL3 (ExLlamaV3) del modelo multimodal Muse-Glimmer-1.5-30B-Uncensored, publicada por Honkware. Se trata de un modelo de 30.000 millones de parámetros (aunque los metadatos del Hub informan de 8.103.950.720 parámetros en los pesos, una discrepancia que conviene verificar) orientado a tareas de imagen-a-texto, uso conversacional, tool calling y codificación agéntica, según las etiquetas del repositorio.

La relevancia de esta ficha radica en que comprime el modelo base hasta 3,5 bits por peso con un tamaño de repositorio de 16,2 GB y un requisito estimado de 11,4 GiB de VRAM, lo que permite ejecutar un modelo de 30B multimodal en GPU de consumo de gama alta (16-24 GB). El autor documenta métricas de degradación (KL y perplejidad) frente a la referencia sin cuantizar, lo que facilita la evaluación del compromiso calidad-tamaño.

La licencia declarada es Apache 2.0 y la librería de inferencia es exllamav3 (>= 1.7.5). No hay información disponible sobre idiomas soportados ni sobre el proceso de entrenamiento del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (transformer multimodal, inferido de las etiquetas "multimodal" e "image-text-to-text") |
| Parámetros totales | 30B (según el nombre); 8.103.950.720 según metadatos de pesos del Hub |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | EXL3 (3,5 bpw en este repo; el autor publica hermanos de 2,0, 2,5, 3,0, 4,0, 5,0 y 6,0 bpw) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3, librería exllamav3) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base en la información proporcionada. Las etiquetas del repositorio indican que es multimodal (image-text-to-text), con capacidades de codificación agéntica y tool use. La cuantización EXL3 emplea un codebook `mul1` con tasas semi-enteras, atención fusionada Q/K/V/G, y un suelo de atención completa NoPE de >= 4 bits, según la model card del cuantizador.

El proceso de cuantización se documenta en `quantization_config.json` (receta embebida). El autor publica una tabla de degradación frente a la referencia sin cuantizar (PPL 6,09 en `wiki2, 10x2048`): para este repo de 3,5 bpw, mediana KL 0,0101, media KL 0,0350, p95 KL 0,1347, PPL 6,20 y delta PPL +1,79%. No hay datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) disponibles.

## Capacidades

- Generación de texto y conversación multi-turno (etiqueta "conversational").
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Tool calling / function calling (etiqueta "tool-use").
- Codificación agéntica y razonamiento multi-paso (etiqueta "agentic-coding").
- Capacidades multimodales (etiqueta "multimodal").
- El modelo base se distribuye como "Uncensored", lo que implica un ajuste para reducir rechazos o censura en las respuestas.
- Decodificación especulativa mediante drafters DFlash-2 (assistant models publicados por el mismo autor).
- No hay información disponible sobre capacidades de visión detalladas, audio, thinking mode ni idiomas concretos.

## Casos de uso

- Asistente conversacional multimodal local: desplegado con TabbyAPI o text-generation-webui, el modelo puede mantener conversaciones multi-turno con entradas de imagen y texto, aprovechando los 11,4 GiB de VRAM estimados para caber en GPUs de 16 GB.
- Codificación agéntica en local: gracias a las etiquetas "agentic-coding" y "tool-use", puede integrarse en flujos de edición de código con llamadas a herramientas, ejecutando el modelo en una RTX 4090 o similar sin depender de APIs externas.
- Atención al cliente automatizada con entrada de imagen: el pipeline image-text-to-text permite gestionar consultas que incluyan capturas o documentos, con la ventaja de privacidad al ejecutarse en local.
- Generación de código en producción: el soporte de tool calling permite integrarlo en pipelines de CI/CD o asistentes de revisión de código, siempre que se valide la calidad tras la cuantización a 3,5 bpw.
- Prototipado de agentes multimodales: útil para investigadores que necesitan probar flujos de razonamiento multi-paso con imágenes en hardware de consumo antes de escalar a modelos mayores.
- Despliegue con decodificación especulativa: combinado con los drafters DFlash-2 del autor (1,4-3,0 GB), puede acelerar la inferencia en GPUs de 12-24 GB manteniendo la aceptación de tokens cercana a BF16.
- Evaluación de compromiso calidad-tamaño: la tabla de KL/PPL del autor permite comparar 3,5 bpw frente a 4,0 o 5,0 bpw para decidir el punto de operación en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo proporciona métricas de degradación de la cuantización frente a la referencia sin cuantizar:

| BPW | Tamaño | VRAM | med KL | mean KL | p95 KL | PPL | ΔPPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2,0 (SC) | 11,4 GB | 6,8 GiB | 0,1015 | 0,2701 | 1,0544 | 7,52 | +23,38% |
| 2,5 (SC) | 13,1 GB | 8,3 GiB | 0,0395 | 0,1217 | 0,4812 | 6,63 | +8,72% |
| 3,0 (SC) | 14,6 GB | 9,8 GiB | 0,0195 | 0,0626 | 0,2333 | 6,33 | +3,90% |
| **3,5 (SC)** | **16,2 GB** | **11,4 GiB** | **0,0101** | **0,0350** | **0,1347** | **6,20** | **+1,79%** |
| 4,0 (SC) | 17,8 GB | 12,7 GiB | 0,0057 | 0,0249 | 0,1017 | 6,12 | +0,49% |
| 5,0 (SC) | 20,9 GB | 15,7 GiB | 0,0018 | 0,0082 | 0,0316 | 6,12 | +0,34% |
| 6,0 (SC) | 24,1 GB | 18,6 GiB | 0,0005 | 0,0149 | 0,0342 | 6,03 | -1,00% |

Evaluado en `wiki2, 10x2048` frente a la referencia sin cuantizar (PPL 6,09).

## Requisitos de hardware

- VRAM estimada para inferencia: 11,4 GiB según el autor (pesos de 16,2 GB en disco). Hay que añadir el espacio para el contexto KV, que no está cuantificado en la cifra anterior.
- GPU recomendadas: el autor indica que el drafter de 3,0 bpw está pensado para GPUs de 12-16 GB, y el de 4,0 bpw para 16 GB; el modelo principal a 3,5 bpw encaja en GPUs de 16 GB (por ejemplo RTX 4080/4090) y con holgura en 24 GB (RTX 3090/4090). No se mencionan A100 ni H100 explícitamente.
- Cabe en GPU de consumo: sí, en GPUs de 16 GB o más, según las cifras del autor.
- Opciones de despliegue: TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui (loader ExLlamaV3), ExLlamaV3 Python API (>= 1.7.5). No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que el formato EXL3 no es compatible con ellos.
- Latencia y throughput: no disponibles; el autor indica que la decodificación especulativa con drafters DFlash-2 acelera la inferencia, pero no publica cifras.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con modelos de la misma categoría (30B multimodal). Se puede comparar con las otras cuantizaciones del mismo modelo publicadas por el autor:

| Modelo | BPW | Tamaño | VRAM | ΔPPL | Licencia |
|---|---:|---:|---:|---:|---|
| Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-2.0bpw | 2,0 | 11,4 GB | 6,8 GiB | +23,38% | apache-2.0 |
| Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-3.0bpw | 3,0 | 14,6 GB | 9,8 GiB | +3,90% | apache-2.0 |
| **Este repo (3,5 bpw)** | **3,5** | **16,2 GB** | **11,4 GiB** | **+1,79%** | **apache-2.0** |
| Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-4.0bpw | 4,0 | 17,8 GB | 12,7 GiB | +0,49% | apache-2.0 |
| Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-6.0bpw | 6,0 | 24,1 GB | 18,6 GiB | -1,00% | apache-2.0 |

Frente al modelo base sin cuantizar (`OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored`), este repo reduce el tamaño a 16,2 GB con un +1,79% de perplejidad. No hay comparativas con otros modelos de 30B multimodales en la información disponible.

## Limitaciones y advertencias

- La cuantización a 3,5 bpw introduce una degradación medible (+1,79% de PPL, mediana KL 0,0101) que puede afectar a tareas sensibles como razonamiento matemático o generación de código; conviene validar en el caso de uso concreto.
- El modelo base es "Uncensored", lo que implica que puede producir contenido no filtrado; es responsabilidad del despliegue aplicar las salvaguardas adecuadas.
- No hay información sobre sesgos, idiomas soportados ni longitud de contexto; no se puede garantizar el comportamiento multilingüe.
- Riesgo de alucinación no cuantificado en la información disponible.
- La discrepancia entre el nombre (30B) y los parámetros de pesos del Hub (8,1B) debe verificarse antes de asumir el tamaño real del modelo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base "Uncensored" puede tener condiciones adicionales no documentadas aquí.
- El formato EXL3 solo es compatible con ExLlamaV3, TabbyAPI y text-generation-webui; no es portable a vLLM, llama.cpp ni Ollama.
- El repositorio tiene solo 5 descargas y 1 like, lo que indica una validación comunitaria muy limitada.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-3.5bpw
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Colección de cuantizaciones SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-uncensored-exl3-sc-6b273fa211a248fd09b9e3ba
- Colección Base SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- Drafter 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Drafter 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- Drafter 6,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw
- Drafter 8,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw
- Drafter BF16 de referencia: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
