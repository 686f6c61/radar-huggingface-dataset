# Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-3.0bpw

## Resumen

Esta ficha cubre la cuantización EXL3 a 3,0 bits por peso (bpw) del modelo Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario Honkware. No es un modelo original, sino un artefacto derivado del modelo base de NVIDIA `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, empaquetado en el formato EXL3 de ExLlamaV3 para reducir el peso en disco a 13,0 GB y el requisito de VRAM a unos 12,1 GiB. El modelo base pertenece a la familia Nemotron y, por su nomenclatura (30B-A3B), se trata de una arquitectura de mezcla de expertos (MoE) con aproximadamente 30.000 millones de parámetros totales y unos 3.000 millones activos por token, orientada a razonamiento, programación agéntica y uso de herramientas.

La relevancia de esta variante radica en que permite ejecutar un modelo de categoría 30B MoE en GPU de consumo de gama alta (por ejemplo, una RTX 4090 de 24 GB) con una pérdida de perplejidad del +2,78 % respecto al modelo sin cuantizar (PPL 8,59 frente a 8,36 de referencia). El autor publica además una colección completa de cuantizaciones entre 2,0 y 6,0 bpw, lo que permite ajustar el compromiso entre tamaño y fidelidad.

La licencia del artefacto hereda la del modelo base, OpenMDW 1.1, y la cuantización no añade restricciones adicionales según la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (MoE según la nomenclatura 30B-A3B; detalles internos no disponibles) |
| Parametros totales | ~30.000 millones (6.477.165.632 parámetros de pesos en este repo cuantizado) |
| Parametros activos | ~3.000 millones (según nomenclatura A3B; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (3,0 bpw; colección con 2,0, 2,5, 3,0, 3,5, 4,0, 5,0 y 6,0 bpw) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (hereda la del modelo base) |
| Formato de pesos | safetensors (EXL3, librería exllamav3) |

## Arquitectura y entrenamiento

El modelo base `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` emplea la arquitectura Nemotron H, una variante de mezcla de expertos (MoE) con unos 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la convención de nomenclatura A3B. No se dispone en la información proporcionada de detalles sobre número de capas, dimensión del modelo, número de expertos, datos de entrenamiento, número de tokens vistos ni si se aplicó RLHF o DPO.

La cuantización se ha realizado con la herramienta BlockQuant sobre ExLlamaV3 1.7.4, usando formato EXL3 a 3,0 bpw, codebook `mul1`, 5 bits para la cabeza, out-scales en modo `auto` y una calibración de 250 filas por 2048 columnas. La evaluación de la pérdida se hizo sobre `wiki2, 10x2048` frente al modelo sin cuantizar (PPL de referencia 8,36), obteniendo una perplejidad de 8,59 y una KL media de 0,1251.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`).
- Razonamiento (etiqueta `reasoning` en el repositorio).
- Programación agéntica (etiqueta `agentic-coding`).
- Uso de herramientas y function calling (etiqueta `tool-use`).
- Capacidades multilingües: no confirmadas en la información disponible.
- Modo de pensamiento explícito: no confirmado en la información disponible.
- Visión y audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de programación agéntica en local: el modelo está etiquetado como `agentic-coding` y `tool-use`, por lo que puede integrarse en flujos que requieran invocar funciones o herramientas, ejecutando en una RTX 4090 con 24 GB gracias a sus 12,1 GiB de VRAM.
- Servidor HTTP compatible con OpenAI: mediante TabbyAPI se expone como endpoint drop-in para clientes OpenAI, útil para entornos de desarrollo que ya consumen esa API.
- Chat local en interfaz gráfica: con text-generation-webui y el loader ExLlamaV3, adecuado para uso personal o de investigación con privacidad total.
- Integración en pipelines Python: la API directa de ExLlamaV3 permite incrustar el modelo en scripts propios de generación o evaluación.
- Evaluación de compromiso calidad/tamaño: la colección de cuantizaciones de 2,0 a 6,0 bpw permite comparar fidelidad y requisitos de VRAM en un mismo modelo base.
- Prototipado de agentes multi-paso: las etiquetas `reasoning` y `tool-use` sugieren idoneidad para cadenas de razonamiento con llamadas a herramientas, aunque no hay benchmarks publicados que lo confirmen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye métricas de fidelidad de la cuantización frente al modelo sin cuantizar (PPL de referencia 8,36 sobre `wiki2, 10x2048`):

| BPW | Tamano | VRAM | med KL | mean KL | p95 KL | PPL | ΔPPL |
|---|---|---|---|---|---|---|---|
| 2,0 | 9,0 GB | 8,3 GiB | 0,2007 | 0,3645 | 1,2751 | 10,13 | +21,2 % |
| 2,5 | 10,9 GB | 10,2 GiB | 0,1040 | 0,1908 | 0,6545 | 8,88 | +6,20 % |
| 3,0 (este repo) | 13,0 GB | 12,1 GiB | 0,0647 | 0,1251 | 0,4308 | 8,59 | +2,78 % |
| 3,5 | 15,0 GB | 13,9 GiB | 0,0404 | 0,0822 | 0,2849 | 8,56 | +2,44 % |
| 4,0 | 17,0 GB | 15,8 GiB | 0,0243 | 0,0514 | 0,1761 | 8,46 | +1,21 % |
| 5,0 | 21,0 GB | 19,5 GiB | 0,0146 | 0,0316 | 0,1089 | 8,42 | +0,72 % |
| 6,0 | 25,0 GB | 23,2 GiB | 0,0056 | 0,0138 | 0,0456 | 8,33 | -0,40 % |

## Requisitos de hardware

- VRAM estimada para esta cuantización: 12,1 GiB según la model card (13,0 GB en disco).
- GPU recomendadas: no especificadas por el autor; por tamaño, encaja en tarjetas con 16 GB o más, como RTX 4090 (24 GB), RTX 4080 (16 GB) o A100/H100 si se busca mayor throughput.
- Compatibilidad con GPU de consumo: sí, cabe en RTX 4090 y en GPUs de 16 GB con margen para el contexto.
- Opciones de despliegue: TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui (loader ExLlamaV3) y la API Python directa de ExLlamaV3. No compatible con llama.cpp, Ollama ni TGI por el formato EXL3.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la información proporcionada, por lo que la comparativa se limita a variantes de cuantización del mismo modelo:

| Variante | BPW | Tamano | VRAM | PPL | ΔPPL vs base |
|---|---|---|---|---|---|
| EXL3 2,5 bpw | 2,5 | 10,9 GB | 10,2 GiB | 8,88 | +6,20 % |
| EXL3 3,0 bpw (este repo) | 3,0 | 13,0 GB | 12,1 GiB | 8,59 | +2,78 % |
| EXL3 3,5 bpw | 3,5 | 15,0 GB | 13,9 GiB | 8,56 | +2,44 % |
| EXL3 4,0 bpw | 4,0 | 17,0 GB | 15,8 GiB | 8,46 | +1,21 % |
| EXL3 6,0 bpw | 6,0 | 25,0 GB | 23,2 GiB | 8,33 | -0,40 % |

Comparativa con modelos de otros autores (Llama, Qwen, Mistral): no disponible.

## Limitaciones y advertencias

- La información sobre sesgos, alucinación y seguridad del modelo base no está incluida en esta ficha; debe consultarse el repositorio de `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`.
- La cuantización a 3,0 bpw introduce una degradación medible: +2,78 % de perplejidad y KL media de 0,1251 frente al modelo sin cuantizar. Para tareas sensibles a la fidelidad, considerar 4,0 bpw o superior.
- El formato EXL3 solo funciona con ExLlamaV3 y sus cargadores asociados (TabbyAPI, text-generation-webui); no es portable a llama.cpp, Ollama, vLLM ni TGI.
- La licencia OpenMDW 1.1 debe revisarse antes de uso comercial; la cuantización no añade restricciones, pero hereda las del modelo base.
- No hay datos publicados de contexto máximo, idiomas soportados ni benchmarks de tareas en la información disponible; no debe asumirse su comportamiento en producción sin validación previa.
- Repositorio con muy poca tracción (22 descargas, 0 likes en el momento de la consulta): conviene verificar la integridad de los pesos y contrastar con el modelo base antes de desplegar.

## Enlaces

- Repositorio de esta cuantización: https://huggingface.co/Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-3.0bpw
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Colección de cuantizaciones EXL3: https://huggingface.co/collections/Honkware/nemotron-labs-cascade-3-30b-a3b-exl3-6b26d2fbb00bd45ef861e713
- Colección SC EXL3: https://huggingface.co/collections/Honkware/nemotron-labs-cascade-3-30b-a3b-exl3-sc-6b26d2fb240dc30859631da2
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- BlockQuant: https://github.com/Honkware/blockquant
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
