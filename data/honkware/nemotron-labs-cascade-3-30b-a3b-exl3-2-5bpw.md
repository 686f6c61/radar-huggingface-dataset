# Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-2.5bpw

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-exl3-2.5bpw es una cuantización en formato EXL3 (ExLlamaV3) del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario Honkware. Se trata de un modelo de generación de texto orientado a razonamiento, programación agéntica y uso de herramientas (tool use), etiquetado con la arquitectura nemotron_h y una nomenclatura MoE (30B-A3B) que sugiere 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos, aunque estos datos no aparecen confirmados en la información disponible.

La relevancia de esta publicación radica en su nivel de compresión: 2,5 bits por peso (bpw), lo que reduce el repositorio a 10,9 GB y la VRAM necesaria a unos 10,2 GiB. Según la model card, esta cuantización mantiene una perplejidad de 8,88 frente a 8,36 del modelo sin cuantizar (un incremento del 6,20%), un compromiso razonable para ejecutar un modelo de esta categoría en GPUs de consumo.

La ficha describe la cuantización y su ecosistema de inferencia (ExLlamaV3, TabbyAPI, text-generation-webui). Los datos sobre arquitectura interna, entrenamiento y capacidades del modelo base no están disponibles en la información proporcionada y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (MoE segun nomenclatura 30B-A3B; detalles internos no disponibles) |
| Parametros totales | 30.000 millones (segun nombre del modelo base; no confirmado en metadatos) |
| Parametros activos | ~3.000 millones (segun nomenclatura A3B; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2,5 bpw (codebook mul1, head bits 4, out-scales auto) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (hereda la del modelo base) |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura nemotron_h, identificada en los tags del Hub. La nomenclatura "Cascade-3-30B-A3B" indica un diseño de mezcla de expertos (Mixture of Experts) con 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, si bien la información proporcionada no detalla el número de expertos, la configuración de capas ni el mecanismo de enrutamiento. Tampoco se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La contribución específica de este repositorio es la cuantización EXL3 realizada con la herramienta BlockQuant sobre ExLlamaV3 1.7.4. El proceso usó 250 filas y 2048 columnas de calibración, un codebook mul1 y 4 bits para la cabeza de salida. Los metadatos del Hub reportan 5.458.854.464 parámetros en los pesos del repositorio, cifra coherente con la compresión a 2,5 bpw de un modelo de 30B. La model card incluye métricas de divergencia KL y perplejidad frente al modelo sin cuantizar (PPL 8,36) evaluadas sobre wiki2 con 10 secuencias de 2048 tokens.

## Capacidades

- Generación de texto conversacional (pipeline text-generation).
- Razonamiento, segun el tag reasoning.
- Programación agéntica (agentic-coding) y uso de herramientas (tool-use).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de pensamiento (etiquetas think): no confirmado en la información disponible.
- Visión, audio u otras modalidades: no disponibles.
- Soporte de function calling y agentes multi-paso: inferido de los tags tool-use y agentic-coding, sin detalles adicionales.

## Casos de uso

- Asistente de programación local: el modelo puede integrarse en un editor o IDE mediante TabbyAPI (servidor HTTP compatible con OpenAI) para autocompletado y generación de código, aprovechando que la cuantización de 2,5 bpw cabe en GPUs de consumo con 10,2 GiB de VRAM.
- Agentes de código autónomos: los tags agentic-coding y tool-use indican idoneidad para pipelines que invocan herramientas y ejecutan tareas multi-paso, con el modelo servido localmente para evitar costes de API.
- Chat local con interfaz web: mediante text-generation-webui con el loader ExLlamaV3, adecuado para prototipado y evaluación rápida en estaciones de trabajo con una sola GPU.
- Integración en pipelines Python: la API directa de ExLlamaV3 permite incrustar el modelo en scripts de procesamiento de texto, clasificación o generación por lotes sin servidor intermedio.
- Evaluación de cuantizaciones: el repositorio y sus hermanos (2,0 a 6,0 bpw) permiten comparar el compromiso calidad/V RAM en un mismo modelo, útil para investigar técnicas de cuantización.
- Despliegue en entornos con VRAM limitada: con 10,2 GiB de VRAM, el modelo puede ejecutarse en GPUs de gama media donde las versiones de 4-6 bpw no caben, manteniendo una pérdida de perplejidad del 6,20%.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de fidelidad de la cuantización frente al modelo sin cuantizar:

| Metrica | Valor (2,5 bpw) | Referencia sin cuantizar |
|---|---|---|
| Perplejidad (wiki2, 10x2048) | 8,88 | 8,36 |
| Delta PPL | +6,20% | - |
| KL mediana | 0,1040 | - |
| KL media | 0,1908 | - |
| KL p95 | 0,6545 | - |

## Requisitos de hardware

- VRAM estimada para inferencia: 10,2 GiB segun la model card (repositorio de 10,9 GB).
- GPU recomendadas: no especificadas en la información; por VRAM, cabría en GPUs con 12 GB o más (por ejemplo, RTX 3060 12GB, RTX 4070, RTX 4080, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en modelos con al menos 12 GB de VRAM.
- Opciones de despliegue: ExLlamaV3 (API Python), TabbyAPI (servidor compatible con OpenAI), text-generation-webui (loader ExLlamaV3). No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-exl3-2.5bpw | 30B (A3B, MoE) | no disponible | EXL3 2,5 bpw | openmdw-1.1 | Hugging Face (27 descargas) |
| Nemotron-Labs-Cascade-3-30B-A3B-exl3-3.0bpw | 30B (A3B, MoE) | no disponible | EXL3 3,0 bpw | openmdw-1.1 | Hugging Face (mismo autor) |
| Nemotron-Labs-Cascade-3-30B-A3B-exl3-4.0bpw | 30B (A3B, MoE) | no disponible | EXL3 4,0 bpw | openmdw-1.1 | Hugging Face (mismo autor) |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (base) | 30B (A3B, MoE) | no disponible | sin cuantizar | openmdw-1.1 | Hugging Face |

No se dispone de datos de benchmarks ni de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2,5 bpw introduce una degradación medible: +6,20% de perplejidad y KL media de 0,1908 frente al modelo sin cuantizar. Para tareas sensibles a la precisión puede ser preferible 3,0 bpw o superior.
- Los datos de arquitectura interna, contexto, idiomas y entrenamiento del modelo base no están disponibles en la información proporcionada; deben consultarse en el repositorio upstream.
- Sesgos conocidos y riesgo de alucinación: no documentados en la información disponible.
- La licencia openmdw-1.1 hereda las condiciones del modelo base; la cuantización no añade restricciones, pero deben revisarse los términos upstream para uso comercial.
- El repositorio tiene solo 27 descargas y 0 likes, por lo que su validación comunitaria es escasa.
- El formato EXL3 requiere ExLlamaV3 1.7.4 o superior y no es compatible con otros runtimes (llama.cpp, vLLM).
- El campo inference: false en los metadatos indica que el repositorio no está pensado para la API de inferencia del Hub.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-2.5bpw
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Coleccion de cuantizaciones EXL3: https://huggingface.co/collections/Honkware/nemotron-labs-cascade-3-30b-a3b-exl3-6b26d2fbb00bd45ef861e713
- Coleccion SC EXL3: https://huggingface.co/collections/Honkware/nemotron-labs-cascade-3-30b-a3b-exl3-sc-6b26d2fb240dc30859631da2
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- BlockQuant: https://github.com/Honkware/blockquant
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
