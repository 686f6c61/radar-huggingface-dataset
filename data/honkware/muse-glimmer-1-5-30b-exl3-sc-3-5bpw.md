# Honkware/Muse-Glimmer-1.5-30B-exl3-SC-3.5bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-SC-3.5bpw es una cuantizacion en formato ExLlamaV3 (EXL3) del modelo multimodal Muse-Glimmer-1.5-30B, publicada por Honkware. El modelo base lo desarrolla meta-models y esta disenado para tareas de generacion de texto a partir de imagen y texto, con enfasis en codigo agentico y uso de herramientas (tool use).

Esta version concreta aplica una receta de cuantizacion SC (half-integer rates, codebook `mul1`) a 3.5 bits por peso, lo que reduce el peso del modelo a 16.2 GB y permite ejecutarlo en GPUs de consumo con unos 11.3 GiB de VRAM. La perdida de calidad frente al modelo sin cuantizar es minima: la perplejidad pasa de 6.05 a 6.14 (+1.61 %) y la KL media es de 0.0381.

Su relevancia actual radica en que permite desplegar localmente un modelo multimodal de 30B con capacidades agenticas y de tool calling en hardware de gama alta de consumo, mediante TabbyAPI o ExLlamaV3, con soporte de decodificacion especulativa DFlash-2 para acelerar la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; el modelo base es un transformer, pero la model card no detalla la arquitectura) |
| Parametros totales | 8.107.039.104 (metadatos del Hub; el nombre del modelo indica 30B, discrepancia no aclarada en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (ExLlamaV3), 3.5 bpw en esta version; existen versiones hermanas a 2.0, 2.5, 3.0, 4.0, 5.0 y 6.0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Muse-Glimmer-1.5-30B (tipo de atencion, capas, mecanismo de vision, etc.). La model card de esta cuantizacion menciona detalles de la receta de cuantizacion que implican ciertas caracteristicas estructurales: atencion con Q/K/V/G fusionados y tying, y una atencion completa NoPE con un minimo de 4 bits. Tambien se indica que la cuantizacion usa un codebook `mul1` con tasas semi-enteras (`k_step=0.5`), 6 bits para la cabeza de salida y para la parte de vision, y 250 filas de calibracion.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. El modelo base esta etiquetado como multimodal y orientado a codigo agentico y tool use, lo que sugiere un ajuste especifico para esos dominios, pero no se aportan detalles del proceso de entrenamiento.

## Capacidades

- Generacion de texto a partir de imagen y texto (pipeline image-text-to-text).
- Razonamiento y generacion de codigo, con orientacion a codigo agentico (etiqueta agentic-coding).
- Uso de herramientas y function calling (etiqueta tool-use).
- Capacidades multimodales: procesamiento de imagenes junto con texto.
- Conversacion multi-turno (etiqueta conversational).
- Soporte de decodificacion especulativa mediante drafters DFlash-2 en ExLlamaV3 >= 1.7.5 o TabbyAPI.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de codigo local con vision: el modelo puede recibir capturas de pantalla de errores o diagramas de arquitectura junto con una consulta de codigo y generar parches o explicaciones, gracias a su pipeline image-text-to-text y su orientacion a codigo agentico.
- Agente de automatizacion con tool calling: integrado en un bucle agentico que invoca funciones externas (APIs, shell, bases de datos) mediante function calling, el modelo puede resolver tareas multi-paso en local sin depender de la nube.
- Atencion al cliente multimodal: gestion de conversaciones multi-turno donde el usuario adjunta imagenes (capturas, fotos de productos) y el modelo responde con contexto conversacional.
- Revision de codigo en pipelines de CI/CD: el modelo puede analizar diffs y capturas de fallos de tests para sugerir correcciones, ejecutandose en una GPU local con TabbyAPI como servidor compatible con OpenAI.
- Prototipado de aplicaciones con vision en estaciones de trabajo: desarrolladores que necesitan un endpoint local compatible con OpenAI para pruebas de aplicaciones image-text-to-text sin coste de API.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con 11.3 GiB de VRAM, permite procesar imagenes y texto sensibles sin enviar datos a servicios externos.
- Aceleracion de inferencia con decodificacion especulativa: uso del drafter DFlash-2 de 1.4-3.0 GB para reducir la latencia en GPUs de 12-16 GB, manteniendo la aceptacion cercana a BF16.

## Benchmarks y rendimiento

La model card proporciona metricas de calidad de cuantizacion frente al modelo sin cuantizar (PPL de referencia 6.05, evaluado en `wiki2, 10x2048`):

| Version | Tamano | VRAM | med KL | mean KL | p95 KL | PPL | ΔPPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2.0 (SC) | 11.4 GB | 6.8 GiB | 0.0953 | 0.2662 | 1.0564 | 7.42 | +22.79 % |
| 2.5 (SC) | 13.1 GB | 8.3 GiB | 0.0369 | 0.1163 | 0.4392 | 6.58 | +8.76 % |
| 3.0 (SC) | 14.6 GB | 9.8 GiB | 0.0194 | 0.0703 | 0.2826 | 6.23 | +3.05 % |
| **3.5 (SC)** | **16.2 GB** | **11.3 GiB** | **0.0098** | **0.0381** | **0.1558** | **6.14** | **+1.61 %** |
| 4.0 (SC) | 17.8 GB | 12.7 GiB | 0.0054 | 0.0288 | 0.1141 | 6.07 | +0.33 % |
| 5.0 (SC) | 20.9 GB | 15.6 GiB | 0.0019 | 0.0223 | 0.0676 | 6.01 | -0.60 % |
| 6.0 (SC) | 24.1 GB | 18.6 GiB | 0.0005 | 0.0017 | 0.0063 | 6.06 | +0.29 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para esta cuantizacion: 11.3 GiB (16.2 GB en disco), segun la model card.
- GPUs recomendadas: la model card menciona GPUs de 12-16 GB para el drafter mas compacto y 16 GB para el intermedio; el modelo principal encaja en GPUs de 12 GB o superiores con margen para el contexto.
- Cabe en GPU de consumo: si, en tarjetas con al menos 12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090); en 16 GB (RTX 4060 Ti 16 GB, RTX 5070 Ti) hay margen adicional para contexto y drafter.
- Opciones de despliegue: TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui (loader ExLlamaV3) y la API Python directa de ExLlamaV3 >= 1.7.5.
- Decodificacion especulativa: compatible con drafters DFlash-2 de 1.4 GB (3.0 bpw), 1.7 GB (4.0 bpw), 2.4 GB (6.0 bpw, recomendado) y 3.0 GB (8.0 bpw); el drafter de 6.0 bpw iguala la aceptacion de BF16 con menos de la mitad de VRAM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La comparativa mas directa disponible es con las otras cuantizaciones del mismo modelo base:

| Version | Tamano | VRAM | PPL | ΔPPL | Licencia |
|---|---:|---:|---:|---:|---|
| 2.5 (SC) | 13.1 GB | 8.3 GiB | 6.58 | +8.76 % | Apache 2.0 |
| 3.0 (SC) | 14.6 GB | 9.8 GiB | 6.23 | +3.05 % | Apache 2.0 |
| **3.5 (SC)** | **16.2 GB** | **11.3 GiB** | **6.14** | **+1.61 %** | Apache 2.0 |
| 4.0 (SC) | 17.8 GB | 12.7 GiB | 6.07 | +0.33 % | Apache 2.0 |
| 5.0 (SC) | 20.9 GB | 15.6 GiB | 6.01 | -0.60 % | Apache 2.0 |

## Limitaciones y advertencias

- La cuantizacion a 3.5 bpw introduce una degradacion medida de +1.61 % en perplejidad y una KL media de 0.0381; para tareas sensibles a la precision puede ser preferible 4.0 bpw o superior.
- La model card no documenta sesgos conocidos ni tasas de alucinacion; al ser un modelo multimodal y agentico, existe riesgo de alucinacion en la interpretacion de imagenes y en la generacion de llamadas a herramientas.
- No se especifican los idiomas soportados; no hay garantia de calidad multilingue.
- La longitud de contexto no esta documentada, lo que complica dimensionar el uso en conversaciones largas o repositorios extensos.
- Existe una discrepancia entre el nombre del modelo (30B) y los parametros reportados en los metadatos del Hub (8.107.039.104); no se aclara en la informacion disponible.
- Requiere ExLlamaV3 >= 1.7.5; no es compatible con llama.cpp, Ollama ni vLLM, lo que limita las opciones de despliegue.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base (meta-models/Muse-Glimmer-1.5-30B) antes de productos en produccion.
- El repositorio tiene muy pocas descargas (7) y likes (1), por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-3.5bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion de cuantizaciones SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Coleccion de cuantizaciones EXL3 estandar: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- Drafter DFlash-2 3.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Drafter DFlash-2 4.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- Drafter DFlash-2 6.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw
- Drafter DFlash-2 8.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw
- Drafter de referencia BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
