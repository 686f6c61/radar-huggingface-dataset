# Honkware/Muse-Glimmer-1.5-30B-exl3-SC-4.0bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-SC-4.0bpw es una cuantizacion en formato EXL3 de 4.0 bits por peso (receta "SC", con codebook `mul1` y tasas semi-enteras) del modelo multimodal Muse-Glimmer-1.5-30B, publicado por el usuario Honkware. El modelo base lo desarrolla `meta-models` y esta orientado a tareas de codigo agentico, uso de herramientas y conversacion image-text-to-text. La cuantizacion reduce el peso en disco a 17,8 GB y el requisito de VRAM a unos 12,7 GiB, lo que permite ejecutar un modelo de 30B (8.875.407.744 parametros segun los metadatos del Hub) en GPUs de consumo de gama alta.

La relevancia de esta ficha radica en que ofrece una via practica de despliegue local de un modelo multimodal de 30B con licencia Apache 2.0, usando ExLlamaV3 (version 1.7.5 o superior) como motor de inferencia y con soporte de decodificacion especulativa mediante drafters DFlash-2 del mismo autor. La perdida de calidad frente al modelo sin cuantizar es muy baja: la perplexity pasa de 6,05 a 6,07 (+0,33 %) en la evaluacion `wiki2, 10x2048`.

No se dispone de informacion publicada sobre la arquitectura interna del modelo base, su longitud de contexto, los idiomas soportados ni sus datos de entrenamiento en la informacion proporcionada; esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; la cuantizacion emplea atencion con Q/K/V/G fusionados y suelo de atencion completa NoPE de >= 4 bits) |
| Parametros totales | 8.875.407.744 (metadatos del Hub); el nombre del repo indica 30B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3, 4.0 bpw (receta SC, codebook `mul1`, `k_step=0.5`); existen variantes hermanas de 2.0, 2.5, 3.0, 3.5, 5.0 y 6.0 bpw (SC) y una coleccion EXL3 estandar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato EXL3 (libreria `exllamav3`) |

## Arquitectura y entrenamiento

No se ha publicado en la informacion disponible la arquitectura interna del modelo base Muse-Glimmer-1.5-30B (tipo de transformer, atencion, capas, dimensiones) ni detalles de su entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). El pipeline declarado es `image-text-to-text`, lo que confirma que el modelo acepta imagenes y texto como entrada y genera texto.

La informacion disponible se centra en la cuantizacion: se trata de una build EXL3 de 4.0 bits por peso con receta SC, codebook `mul1` con tasas semi-enteras, 6 bits para cabezas y para la parte de vision, out-scales en modo `auto` y 250 filas de calibracion. La receta aplica atencion con Q/K/V/G fusionados y un suelo de atencion completa NoPE de al menos 4 bits. El autor publica ademas drafters DFlash-2 en varios anchos de bits (3.0, 4.0, 6.0 y 8.0 bpw) para decodificacion especulativa con ExLlamaV3 >= 1.7.5 o TabbyAPI.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `image-text-to-text`).
- Comprension de imagenes combinada con texto (entrada multimodal).
- Codigo agentico: el autor etiqueta el modelo con `agentic-coding`.
- Uso de herramientas y function calling (etiqueta `tool-use`).
- Razonamiento multi-paso orientado a agentes (segun las etiquetas del autor).
- Decodificacion especulativa mediante drafters DFlash-2 compatibles, con distintos niveles de compresion.
- Capacidades multilingues: no disponible.
- Modo de razonamiento o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo local en GPU de consumo: con 12,7 GiB de VRAM y 17,8 GB en disco, el modelo cabe en GPUs de 16 GB o 24 GB y puede servir autocompletado, refactorizacion y generacion de codigo mediante TabbyAPI con API compatible con OpenAI.
- Agente de programacion con uso de herramientas: las etiquetas `agentic-coding` y `tool-use` indican que el modelo esta pensado para invocar funciones y ejecutar flujos de varios pasos; se integraria en un bucle de agente que llame a herramientas locales (shell, editor, tests).
- Analisis de capturas y diagramas en documentacion tecnica: al ser image-text-to-text, puede recibir una imagen (captura de error, diagrama de arquitectura) junto con una pregunta y devolver texto explicativo.
- Atencion al cliente con contexto multimodal: conversaciones donde el usuario adjunta imagenes (recibos, pantallas) y el modelo responde en texto; la ventana de contexto real no esta disponible y debe verificarse antes de produccion.
- Servidor HTTP local compatible con OpenAI: desplegado con TabbyAPI, actua como sustituto local de la API de OpenAI para clientes existentes, con decodificacion especulativa opcional para reducir latencia.
- Evaluacion e investigacion de cuantizacion: el repo incluye metricas KL y PPL por ancho de bits, util para estudiar el compromiso calidad/VRAM en modelos multimodales de 30B.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial y modificacion sin restricciones copyleft, siempre que se cumplan las obligaciones de atribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica metricas de fidelidad de la cuantizacion frente al modelo sin cuantizar (PPL de referencia 6,05 en `wiki2, 10x2048`):

| BPW (SC) | Tamano | VRAM | med KL | mean KL | p95 KL | PPL | ΔPPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2.0 | 11,4 GB | 6,8 GiB | 0,0953 | 0,2662 | 1,0564 | 7,42 | +22,79 % |
| 2.5 | 13,1 GB | 8,3 GiB | 0,0369 | 0,1163 | 0,4392 | 6,58 | +8,76 % |
| 3.0 | 14,6 GB | 9,8 GiB | 0,0194 | 0,0703 | 0,2826 | 6,23 | +3,05 % |
| 3.5 | 16,2 GB | 11,3 GiB | 0,0098 | 0,0381 | 0,1558 | 6,14 | +1,61 % |
| **4.0 (este repo)** | **17,8 GB** | **12,7 GiB** | **0,0054** | **0,0288** | **0,1141** | **6,07** | **+0,33 %** |
| 5.0 | 20,9 GB | 15,6 GiB | 0,0019 | 0,0223 | 0,0676 | 6,01 | -0,60 % |
| 6.0 | 24,1 GB | 18,6 GiB | 0,0005 | 0,0017 | 0,0063 | 6,06 | +0,29 % |

## Requisitos de hardware

- VRAM estimada para inferencia: 12,7 GiB segun el autor (para pesos en EXL3 4.0 bpw); debe sumarse el espacio de cache KV, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: GPUs de 16 GB o 24 GB (por ejemplo, RTX 4080/4090 o A10G) para el modelo principal; con 12 GB el margen es muy estrecho y el autor sugiere drafters de 1,4 GB para GPUs de 12-16 GB.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas; en 12 GB solo con configuraciones muy ajustadas.
- Opciones de despliegue: ExLlamaV3 >= 1.7.5 (API Python directa), TabbyAPI (servidor HTTP compatible con OpenAI, con soporte de `draft_model`), text-generation-webui (loader ExLlamaV3). No es compatible con llama.cpp, Ollama ni TGI, que no cargan pesos EXL3.
- Latencia y throughput: no disponibles. El autor ofrece decodificacion especulativa DFlash-2 con drafters de 1,4 a 3,0 GB (EXL3) o 5,5 GB (BF16) para reducir latencia; el drafter de 6.0 bpw se recomienda como opcion por defecto.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de modelos comparables en la informacion proporcionada. La comparativa se limita a las variantes de cuantizacion del mismo modelo:

| Modelo | Parametros | Contexto | PPL (wiki2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (BF16, base) | 30B (segun nombre) | no disponible | 6,05 | Apache 2.0 | Hugging Face (`meta-models`) |
| Muse-Glimmer-1.5-30B-exl3-SC-3.0bpw | 30B | no disponible | 6,23 | Apache 2.0 | Hugging Face (`Honkware`) |
| Muse-Glimmer-1.5-30B-exl3-SC-4.0bpw (este repo) | 30B | no disponible | 6,07 | Apache 2.0 | Hugging Face (`Honkware`) |
| Muse-Glimmer-1.5-30B-exl3-SC-6.0bpw | 30B | no disponible | 6,06 | Apache 2.0 | Hugging Face (`Honkware`) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay informacion sobre sesgos del modelo base.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; como todo modelo generativo, requiere validacion en produccion.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan publicados en esta ficha; deben consultarse en la model card del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B` por si impone condiciones adicionales.
- Compatibilidad de motor: los pesos EXL3 solo se cargan con ExLlamaV3 >= 1.7.5, TabbyAPI o text-generation-webui con loader ExLlamaV3; no funcionan en llama.cpp, Ollama ni TGI.
- La cuantizacion a 4.0 bpw introduce una degradacion pequena pero no nula (+0,33 % de PPL); para tareas sensibles a precision puede ser preferible 5.0 o 6.0 bpw.
- El repo tiene muy pocas descargas (7) y 0 likes en el momento de la consulta; es una cuantizacion de terceros, no oficial del autor del modelo base.
- El numero de parametros de los metadatos del Hub (8.875.407.744) no coincide con el nombre del repo (30B); conviene verificar el conteo real antes de planificar hardware.

## Enlaces

- Repo de la cuantizacion: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-4.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion de cuantizaciones SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Coleccion EXL3 estandar: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- Variantes hermanas: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-2.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-2.5bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-3.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-3.5bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-5.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-6.0bpw
- Drafters DFlash-2: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw, https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
