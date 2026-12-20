# Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-SC-4.0bpw-H6

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-exl3-SC-4.0bpw-H6 es una cuantizacion en formato EXL3 (ExLlamaV3) del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario Honkware. Se trata de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con arquitectura hibrida que combina capas de atencion con capas Mamba-2, disenado para tareas de razonamiento, codigo agentico y uso de herramientas. El modelo base declara 30.000 millones de parametros totales, de los cuales aproximadamente 3.000 millones estarian activos por token (segun la nomenclatura A3B del nombre), aunque los metadatos del Hub reportan 8.491.724.864 parametros en los pesos del repositorio cuantizado.

Esta variante concreta aplica cuantizacion de 4.0 bits por peso (bpw) con asignacion selectiva de bits (SC, self-sampled calibration) y codebook mul1, produciendo un repositorio de 17,0 GB que requiere aproximadamente 15,8 GiB de VRAM para inferencia. El objetivo de la publicacion es ofrecer una version reducida del modelo base que mantenga la calidad del original (perdida de perplejidad del +0,76 % frente al modelo sin cuantizar en wiki2 con 10x2048) y que pueda ejecutarse en GPUs de consumo o de gama profesional con 16-24 GB de VRAM.

La relevancia de esta ficha radica en que permite evaluar rapidamente si esta cuantizacion es adecuada para despliegues locales con ExLlamaV3, TabbyAPI o text-generation-webui, especialmente en escenarios de generacion de codigo agentico y tool calling donde el modelo base esta optimizado. El modelo se publico en diciembre de 2026 y cuenta con 27 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: atencion (transformer) + Mamba-2 + Mixture-of-Experts (MoE) con expertos compartidos y enrutados |
| Parametros totales | 30B declarados en el nombre del modelo base; 8.491.724.864 en los pesos del repositorio cuantizado (metadatos del Hub) |
| Parametros activos | Aproximadamente 3B (segun la nomenclatura A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 (ExLlamaV3) a 4.0 bpw con asignacion selectiva de bits (SC), codebook mul1, head bits 6, out-scales auto |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 (hereda la del modelo base; la cuantizacion no anade restricciones) |
| Formato de pesos | safetensors (formato EXL3 de ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base Nemotron-Labs-Cascade-3-30B-A3B emplea una arquitectura hibrida que combina capas de atencion con capas Mamba-2, un diseno de espacio de estados (SSM) que reduce el coste computacional en secuencias largas frente a la atencion completa. Sobre esa columna vertebral se aplica un esquema Mixture-of-Experts con expertos compartidos y expertos enrutados: la receta de cuantizacion del repositorio muestra 5888 tensores en el grupo de expertos MoE enrutados (up/down_proj), 46 tensores en expertos compartidos, 46 en Mamba-2 (in/out_proj) y 24 en atencion (q/k/v/o_proj).

La cuantizacion EXL3 de Honkware usa calibracion SC (self-sampled trace) con 250 filas y 2048 columnas, y una asignacion de bits por tipo de modulo que concentra la precision en las capas mas sensibles: atencion a 7,67 bpw de media (rango 7-8), Mamba-2 a 7,13 bpw (rango 6-8), expertos compartidos a 7,00 bpw (rango 5-8) y expertos MoE enrutados a 3,85 bpw (rango 3-5). El resultado global es de 4,0000 bpw efectivos. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento (etiquetado como "reasoning" en las tags del repositorio).
- Codigo agentico ("agentic-coding").
- Uso de herramientas / function calling ("tool-use").
- Soporte de agentes y razonamiento multi-paso (implicito en las tags de agentic-coding y tool-use).
- Capacidades multilingues: no disponible.
- Capacidades especiales: no se documentan vision, audio ni modo de pensamiento explicito en la informacion disponible.

## Casos de uso

- Asistente de codigo agentico en local: el modelo puede integrarse en un flujo de edicion de codigo con tool calling, ejecutando acciones sobre el repositorio mediante function calling y manteniendo conversaciones multi-turno; es adecuado porque las tags del repositorio lo orientan explicitamente a "agentic-coding" y "tool-use".
- Servidor compatible con OpenAI para desarrollo: mediante TabbyAPI se expone como endpoint HTTP compatible con clientes OpenAI, lo que permite sustituir llamadas a APIs externas en prototipos y entornos de desarrollo con 16 GB de VRAM.
- Generacion de codigo en pipelines de CI/CD: el modelo puede invocarse desde scripts para generar parches, tests o revisiones de codigo en un runner con GPU consumer, aprovechando su cuantizacion a 4 bpw para caber en 16 GiB.
- Chat local con text-generation-webui: como interfaz de chat personal en una estacion de trabajo con RTX 4090 o similar, seleccionando el loader ExLlamaV3 en el desplegable de modelos.
- Razonamiento asistido en tareas de analisis: el modelo base esta etiquetado como "reasoning", por lo que puede emplearse para descomponer problemas en pasos y generar cadenas de razonamiento en entornos donde no se quiera enviar datos a la nube.
- Evaluacion comparativa de cuantizaciones: este repositorio sirve como referencia para medir el impacto de la cuantizacion a 4.0 bpw frente a las variantes de 2.0 a 6.0 bpw de la misma coleccion, usando las metricas KL y PPL publicadas.
- Despliegue en servidores con GPU de gama profesional: con 15,8 GiB de VRAM, el modelo cabe en una A100 40GB, H100 o L40S con margen para contexto adicional, adecuado para cargas de inferencia en produccion con ExLlamaV3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye metricas de calidad de cuantizacion evaluadas en wiki2 con 10x2048 frente al modelo sin cuantizar (PPL de referencia 8,36):

| Metrica | Valor (4.0 SC) |
|---|---|
| med KL | 0,0146 |
| mean KL | 0,0333 |
| p95 KL | 0,1160 |
| PPL | 8,42 |
| Delta PPL | +0,76 % |

## Requisitos de hardware

- VRAM estimada para inferencia: 15,8 GiB segun la model card (tamano del repositorio 17,0 GB).
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40GB, H100, L40S; cualquier GPU con al menos 16 GB de VRAM libre.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090, RTX 4080 Super (16 GB) con margen ajustado; no cabe en GPUs de 12 GB o menos a 4.0 bpw (para ello existen variantes de 2.0 y 2.5 bpw de 8,3 y 10,2 GiB).
- Opciones de despliegue: ExLlamaV3 (API Python directa), TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui (loader ExLlamaV3). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | VRAM | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-exl3-SC-4.0bpw-H6 (este) | 30B MoE (~3B activos) | No disponible | EXL3 4.0 bpw | 15,8 GiB | openmdw-1.1 | Hugging Face (Honkware) |
| Nemotron-Labs-Cascade-3-30B-A3B-exl3-SC-3.0bpw-H5 | 30B MoE (~3B activos) | No disponible | EXL3 3.0 bpw | 12,1 GiB | openmdw-1.1 | Hugging Face (Honkware) |
| Nemotron-Labs-Cascade-3-30B-A3B-exl3-SC-5.0bpw-H6 | 30B MoE (~3B activos) | No disponible | EXL3 5.0 bpw | 19,5 GiB | openmdw-1.1 | Hugging Face (Honkware) |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (base) | 30B MoE (~3B activos) | No disponible | safetensors sin cuantizar | No disponible | openmdw-1.1 | Hugging Face (NVIDIA) |

No se dispone de datos de benchmarks ni de contexto para comparar con modelos de otras familias (por ejemplo, Qwen o Llama) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; se remite a la documentacion de seguridad del modelo base en NVIDIA.
- Riesgo de alucinacion: no cuantificado en la model card; el modelo base esta orientado a razonamiento y codigo, donde la alucinacion puede manifestarse como APIs o funciones inexistentes.
- Limitaciones de contexto o idioma: no se documenta la longitud de contexto ni los idiomas soportados; no asumir multilingue sin verificar en el modelo base.
- Restricciones de licencia: la licencia openmdw-1.1 hereda las condiciones del modelo base; la cuantizacion no anade restricciones, pero deben revisarse los terminos de openmdw-1.1 y la documentacion de NVIDIA para uso comercial.
- Caveat de produccion: el repositorio declara `inference: false`, es decir, no es un checkpoint listo para cargar con librerias genericas; requiere ExLlamaV3 1.7.4 o superior y el loader adecuado (TabbyAPI o text-generation-webui con ExLlamaV3).
- La cuantizacion a 4.0 bpw introduce una perdida de perplejidad del +0,76 % frente al modelo sin cuantizar; para tareas sensibles a precision puede ser preferible la variante de 5.0 o 6.0 bpw.
- El modelo tiene solo 27 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es minima.
- Los metadatos del Hub reportan 8,49B parametros en los pesos, lo que no coincide con los 30B del nombre; conviene verificar la arquitectura real del modelo base antes de asumir el tamano.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-SC-4.0bpw-H6
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Coleccion de cuantizaciones SC: https://huggingface.co/collections/Honkware/nemotron-labs-cascade-3-30b-a3b-exl3-sc-6b26d2fb240dc30859631da2
- Coleccion de cuantizaciones EXL3 estandar: https://huggingface.co/collections/Honkware/nemotron-labs-cascade-3-30b-a3b-exl3-6b26d2fbb00bd45ef861e713
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- BlockQuant (herramienta de cuantizacion): https://github.com/Honkware/blockquant
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
