# Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-5.0bpw

## Resumen

Este repositorio contiene una cuantización EXL3 de 5,0 bits por peso (bpw) del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, realizada por Honkware con la herramienta BlockQuant. El modelo base es un transformer de tipo `nemotron_h` con arquitectura MoE (Mixture of Experts), 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, orientado a razonamiento, programación agéntica y uso de herramientas (tool calling). La cuantización reduce el peso en disco a 21,0 GB y la VRAM estimada a 19,5 GiB, lo que permite ejecutarlo en GPUs de consumo de gama alta.

La relevancia de esta versión radica en que, según la model card, la degradación de perplejidad frente al modelo sin cuantizar es de solo +0,72 % (PPL 8,42 frente a 8,36 de referencia en `wiki2, 10x2048`), con una KL media de 0,0316. El formato EXL3 está pensado para inferencia rápida mediante ExLlamaV3 y servidores compatibles con OpenAI como TabbyAPI, lo que facilita su integración en pipelines locales.

El modelo se distribuye bajo licencia OpenMDW 1.1, heredada del modelo base, y no añade restricciones adicionales por la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`nemotron_h`), según metadatos del modelo base |
| Parametros totales | 30B (aproximado, según nombre del modelo); 10.484.350.016 parámetros en los pesos del repositorio cuantizado |
| Parametros activos | ~3B (según nombre del modelo, no confirmado en la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 5,0 bpw (codebook `mul1`, head bits 6, out-scales `auto`); la colección del autor ofrece también 2,0, 2,5, 3,0, 3,5, 4,0 y 6,0 bpw |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 (heredada del modelo base NVIDIA) |
| Formato de pesos | EXL3 sobre safetensors (librería `exllamav3`, `custom_code`) |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, un transformer con capas de mezcla de expertos (MoE) identificado con la arquitectura `nemotron_h`. Con 30B parámetros totales y alrededor de 3B activos por token, el diseño busca un equilibrio entre capacidad y coste computacional en inferencia. Los detalles concretos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO, innovaciones como decodificación especulativa o atención lineal) no están disponibles en la información proporcionada.

La cuantización EXL3 de 5,0 bpw se generó con BlockQuant y ExLlamaV3 1.7.4, usando 250 filas y 2048 columnas de calibración, codebook `mul1` y 6 bits para la cabeza. Según la model card, esta configuración produce una perplejidad de 8,42 frente a 8,36 del modelo sin cuantizar (+0,72 %), con KL mediana de 0,0146, KL media de 0,0316 y KL p95 de 0,1089. La cuantización no introduce restricciones adicionales respecto al modelo base.

## Capacidades

- Generación de texto conversacional y de propósito general (`pipeline_tag: text-generation`).
- Razonamiento explícito (etiqueta `reasoning` en los metadatos).
- Programación agéntica (`agentic-coding`): generación y edición de código en flujos multi-paso.
- Uso de herramientas / function calling (`tool-use`).
- Soporte de agentes y razonamiento multi-paso, implícito en las etiquetas `agentic-coding` y `tool-use`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Modo de pensamiento (thinking): no confirmado en la información disponible; la etiqueta `reasoning` sugiere soporte de razonamiento, pero no se detalla el mecanismo.

## Casos de uso

- Asistente de programación local: el modelo puede generar y revisar código en un entorno de desarrollo integrado mediante TabbyAPI como servidor compatible con OpenAI, aprovechando sus capacidades de `agentic-coding` y su tamaño de 21 GB, que cabe en GPUs de consumo de gama alta.
- Agentes autónomos con tool calling: las etiquetas `tool-use` y `agentic-coding` indican que el modelo está pensado para orquestar llamadas a funciones y APIs en cadenas multi-paso, por ejemplo en automatización de tareas de desarrollo o consulta a servicios externos.
- Razonamiento asistido en local: la etiqueta `reasoning` sugiere uso en tareas que requieren cadenas de pensamiento (análisis de problemas, depuración lógica), ejecutables en una estación de trabajo con una RTX 4090 o similar.
- Chat conversacional con contexto largo: siempre que la longitud de contexto del modelo base sea suficiente (dato no disponible), puede emplearse en atención al cliente o asistentes internos desplegados con text-generation-webui.
- Evaluación de cuantizaciones en investigación: el repositorio incluye métricas KL y PPL por bpw, útil para estudiar el compromiso entre tamaño y calidad en modelos MoE de 30B.
- Integración en pipelines Python: mediante la API directa de ExLlamaV3, el modelo puede embeberse en scripts de generación por lotes o en servicios internos sin depender de servidores HTTP.
- Prototipado de agentes de código en entornos con VRAM limitada: la versión de 5,0 bpw ocupa 19,5 GiB, lo que permite probar flujos agénticos en una única GPU consumer de 24 GB.

## Benchmarks y rendimiento

La model card solo publica métricas de cuantización (KL y perplejidad) frente al modelo sin cuantizar, evaluadas en `wiki2, 10x2048`:

| Metrica | Valor |
|---|---|
| Perplejidad (5,0 bpw) | 8,42 |
| Perplejidad referencia (sin cuantizar) | 8,36 |
| Delta PPL | +0,72 % |
| KL mediana | 0,0146 |
| KL media | 0,0316 |
| KL p95 | 0,1089 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 19,5 GiB según la model card (peso en disco de 21,0 GB).
- GPU recomendadas: no especificadas por el autor; por el tamaño, encaja en GPUs con 24 GB o más de VRAM (RTX 4090, RTX 3090, A6000, L40S, A100 40/80 GB, H100).
- ¿Cabe en GPU de consumo? Sí, en tarjetas de 24 GB (RTX 3090, RTX 4090) con margen ajustado para el contexto; en tarjetas de 16 GB no cabe a 5,0 bpw, pero la colección ofrece versiones de 3,0 bpw (12,1 GiB) y 2,5 bpw (10,2 GiB) que sí podrían caber.
- Opciones de despliegue: TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui (loader ExLlamaV3) y la API Python de ExLlamaV3. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento en benchmarks de tareas para comparar directamente con alternativas. A continuación se compara únicamente en términos de formato, tamaño y licencia con otras cuantizaciones del mismo modelo base ofrecidas por el mismo autor:

| Version | BPW | Tamano | VRAM | PPL | Delta PPL | Licencia |
|---|---|---|---|---|---|---|
| 2,5 bpw | 2,5 | 10,9 GB | 10,2 GiB | 8,88 | +6,20 % | OpenMDW 1.1 |
| 3,0 bpw | 3,0 | 13,0 GB | 12,1 GiB | 8,59 | +2,78 % | OpenMDW 1.1 |
| 4,0 bpw | 4,0 | 17,0 GB | 15,8 GiB | 8,46 | +1,21 % | OpenMDW 1.1 |
| 5,0 bpw (este) | 5,0 | 21,0 GB | 19,5 GiB | 8,42 | +0,72 % | OpenMDW 1.1 |
| 6,0 bpw | 6,0 | 25,0 GB | 23,2 GiB | 8,33 | -0,40 % | OpenMDW 1.1 |

Comparación con modelos de otros autores: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; deben consultarse en el repositorio del modelo base NVIDIA.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se publican evaluaciones de fidelidad en esta ficha.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada, por lo que no pueden verificarse.
- Restricciones de licencia: la licencia OpenMDW 1.1 se hereda del modelo base; la cuantización no añade restricciones, pero deben revisarse los términos del repositorio NVIDIA para uso comercial.
- Caveats para producción: el repositorio declara `inference: false` en los metadatos, aunque la model card describe instrucciones de inferencia con ExLlamaV3; el formato EXL3 requiere ExLlamaV3 1.7.4 o compatible y no es portable a otros motores (no hay GGUF ni safetensors estándar). Con 19,5 GiB de VRAM, el margen en GPUs de 24 GB es ajustado y depende de la longitud de contexto y del tamaño del lote.
- Repositorio con muy poca tracción (24 descargas, 0 likes en el momento de la consulta): conviene validar la calidad de la cuantización en el caso de uso concreto antes de adoptarla en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-5.0bpw
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Colección de cuantizaciones EXL3: https://huggingface.co/collections/Honkware/nemotron-labs-cascade-3-30b-a3b-exl3-6b26d2fbb00bd45ef861e713
- Colección SC EXL3: https://huggingface.co/collections/Honkware/nemotron-labs-cascade-3-30b-a3b-exl3-sc-6b26d2fb240dc30859631da2
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- BlockQuant: https://github.com/Honkware/blockquant
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
