# Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-4.0bpw

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B es un modelo de lenguaje de NVIDIA Labs (familia Nemotron) con arquitectura híbrida `nemotron_h`, etiquetado para razonamiento, programación agéntica y uso de herramientas. Esta ficha corresponde a la cuantización EXL3 de 4,0 bits por peso publicada por Honkware, que reduce el repositorio a 17,0 GB (unos 15,8 GiB de VRAM) frente a los 8.491.767.872 parámetros del checkpoint original.

La relevancia práctica de esta variante es que permite ejecutar un modelo de 30B en GPUs de consumo con pérdida mínima de calidad: según la model card, el PPL en `wiki2` (10x2048) es 8,46 frente a 8,36 del modelo sin cuantizar, un incremento del 1,21 %. El formato EXL3 está pensado para ExLlamaV3, con servidores compatibles con la API de OpenAI como TabbyAPI.

No se dispone de información detallada sobre la arquitectura interna, la longitud de contexto, los idiomas soportados ni los datos de entrenamiento en la información proporcionada; se indica como "no disponible" en cada apartado correspondiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida `nemotron_h` (según tag del Hub; detalles internos no disponibles) |
| Parametros totales | 8.491.767.872 (metadatos del Hub); el nombre del modelo indica 30B-A3B, dato no verificable con la información disponible |
| Parametros activos | No disponible (el sufijo A3B sugiere MoE con 3B activos, no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 2.0, 2.5, 3.0, 3.5, 4.0 (esta ficha), 5.0 y 6.0 bpw; codebook `mul1`, head bits 6, out-scales auto |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 (hereda las condiciones del modelo base `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`) |
| Formato de pesos | EXL3 (safetensors), librería `exllamav3` |

## Arquitectura y entrenamiento

El modelo base es `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, de NVIDIA Labs. El tag `nemotron_h` indica una arquitectura híbrida propia de la familia Nemotron, pero la información proporcionada no detalla la composición exacta (atención, capas recurrentes, configuración MoE, etc.). El sufijo `30B-A3B` del nombre sugiere una arquitectura de mezcla de expertos con aproximadamente 30B parámetros totales y 3B activos, aunque los metadatos del Hub para esta cuantización reportan 8.491.767.872 parámetros de pesos completos, cifra que no coincide con esa interpretación y que conviene verificar en el repositorio base.

No hay datos disponibles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO u otras. La cuantización EXL3 se generó con BlockQuant y ExLlamaV3 1.7.4, usando 250 filas y 2048 columnas de calibración. La model card reporta métricas de degradación frente al modelo sin cuantizar (PPL de referencia 8,36 en `wiki2`, 10x2048): a 4,0 bpw el PPL es 8,46 (+1,21 %), con KL media de 0,0514 y p95 de 0,1761.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento (tag `reasoning`); la model card no especifica si existe un modo de pensamiento con etiquetas think.
- Programación agéntica (tag `agentic-coding`) y uso de herramientas (tag `tool-use`).
- Soporte de function calling / tool calling según los tags del repositorio.
- Capacidades multilingües: no disponible.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente de programación agéntico en local: el modelo está etiquetado para `agentic-coding` y `tool-use`, por lo que puede integrarse en flujos que invocan herramientas (ejecución de tests, edición de ficheros) mediante un servidor compatible con OpenAI como TabbyAPI.
- Servidor de inferencia local con API de OpenAI: TabbyAPI expone el modelo como endpoint HTTP compatible, lo que permite sustituir llamadas a la API de OpenAI en aplicaciones existentes sin cambiar el cliente.
- Chat multi-turno en estación de trabajo: con 15,8 GiB de VRAM a 4,0 bpw, cabe en GPUs de consumo de gama alta (por ejemplo, RTX 4090 de 24 GB) y permite conversaciones locales sin enviar datos a la nube.
- Automatización de tareas de razonamiento con herramientas: el tag `reasoning` junto con `tool-use` lo hace adecuado para pipelines que combinan cadenas de razonamiento con llamadas a funciones externas.
- Evaluación e investigación de cuantización: la colección de cuantizaciones de 2,0 a 6,0 bpw con métricas KL y PPL publicadas permite estudiar el compromiso entre tamaño y calidad en un mismo modelo.
- Integración en pipelines de Python: la API directa de ExLlamaV3 permite incrustar el modelo en código propio sin levantar un servidor, útil para procesamiento por lotes o prototipos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye métricas de degradación por cuantización:

| BPW | Tamano | VRAM | med KL | mean KL | p95 KL | PPL | ΔPPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2.0 | 9.0 GB | 8.3 GiB | 0.2007 | 0.3645 | 1.2751 | 10.13 | +21.2% |
| 2.5 | 10.9 GB | 10.2 GiB | 0.1040 | 0.1908 | 0.6545 | 8.88 | +6.20% |
| 3.0 | 13.0 GB | 12.1 GiB | 0.0647 | 0.1251 | 0.4308 | 8.59 | +2.78% |
| 3.5 | 15.0 GB | 13.9 GiB | 0.0404 | 0.0822 | 0.2849 | 8.56 | +2.44% |
| 4.0 | 17.0 GB | 15.8 GiB | 0.0243 | 0.0514 | 0.1761 | 8.46 | +1.21% |
| 5.0 | 21.0 GB | 19.5 GiB | 0.0146 | 0.0316 | 0.1089 | 8.42 | +0.72% |
| 6.0 | 25.0 GB | 23.2 GiB | 0.0056 | 0.0138 | 0.0456 | 8.33 | -0.40% |

Evaluado en `wiki2, 10x2048` frente a la referencia sin cuantizar (PPL 8,36).

## Requisitos de hardware

- VRAM estimada: 15,8 GiB a 4,0 bpw (según la model card); 8,3 GiB a 2,0 bpw y 23,2 GiB a 6,0 bpw.
- GPU recomendadas: no hay recomendaciones explícitas en la información disponible. Por tamaño, 4,0 bpw cabe en GPUs de 24 GB (RTX 4090, RTX 3090) y en GPUs de datacenter (A100, H100).
- GPU de consumo: sí, en tarjetas de 16 GB o más con margen para contexto y caché KV; a 2,0 bpw podría caber en GPUs de 12 GB.
- Opciones de despliegue: TabbyAPI (servidor compatible con OpenAI), text-generation-webui (loader ExLlamaV3), ExLlamaV3 como API de Python. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos comparables ni datos de rendimiento de tareas que permitan una comparación rigurosa. La única comparación interna posible es entre las distintas cuantizaciones EXL3 del mismo modelo (véase la tabla de benchmarks y rendimiento).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card remite a la documentación de seguridad del repositorio base de NVIDIA.
- Riesgo de alucinación: no cuantificado en la información disponible; aplican las advertencias habituales de un modelo de lenguaje.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: licencia openmdw-1.1; el uso y la licencia siguen las condiciones del modelo base `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, que deben consultarse antes de uso comercial. La cuantización no añade restricciones adicionales según el autor.
- La cuantización a 4,0 bpw introduce una degradación medible (PPL +1,21 %, KL media 0,0514); para tareas sensibles a la precisión conviene evaluar 5,0 o 6,0 bpw.
- El formato EXL3 solo es compatible con ExLlamaV3 y sus servidores (TabbyAPI, text-generation-webui); no es directamente utilizable con vLLM, llama.cpp u Ollama.
- El repositorio tiene muy poca tracción (28 descargas, 0 likes en el momento de la consulta) y la discrepancia entre el nombre del modelo (30B-A3B) y los parámetros reportados por el Hub (8.491.767.872) debe verificarse antes de confiar en las cifras de tamaño.
- `inference: false` en los metadatos: el Hub no ofrece inferencia alojada para este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-4.0bpw
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Colección de cuantizaciones EXL3: https://huggingface.co/collections/Honkware/nemotron-labs-cascade-3-30b-a3b-exl3-6b26d2fbb00bd45ef861e713
- Colección SC EXL3: https://huggingface.co/collections/Honkware/nemotron-labs-cascade-3-30b-a3b-exl3-sc-6b26d2fb240dc30859631da2
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- BlockQuant: https://github.com/Honkware/blockquant
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
