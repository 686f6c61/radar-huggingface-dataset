# Lwei3341/Inkling-2-Mini-GGUF

## Resumen

Inkling 2 Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab, Inc. y publicado el 20 de noviembre de 2026 bajo licencia Apache 2.0. Acepta entradas de texto e imagen y genera texto, y está orientado a aplicaciones de agentes, uso de herramientas, asistentes de código, chatbots y sistemas de generación aumentada por recuperación (RAG). Su arquitectura es un transformer decodificador con capas MoE dispersas y un mecanismo de "looping" que reutiliza los pesos de las 12 capas centrales tres veces, lo que incrementa la profundidad efectiva sin aumentar el número de parámetros.

El modelo cuenta con 26.200 millones de parámetros totales y 3.400 millones de parámetros activos por paso, aunque al ejecutar tres pasadas sobre las capas centrales el cómputo efectivo por token asciende a unos 5.400 millones de parámetros activos. Incorpora visión nativa mediante un vision transformer y proyecta imágenes y texto a un espacio oculto compartido. Se distribuye en un checkpoint de aproximadamente 20 GB en precisiones mixtas NVFP4 y MXFP8, lo que permite ejecutarlo en hardware de consumo con 32 GB de memoria o más.

Esta ficha corresponde a la cuantización GGUF del modelo base, publicada por el usuario Lwei3341 con el formato Unsloth Dynamic 3.1, que ofrece múltiples niveles de cuantización desde UD-IQ1_S (7,76 GB) hasta UD-Q8_K_XL (22,87 GB). Es relevante para desarrolladores que necesitan desplegar un modelo multimodal MoE en local con llama.cpp u Ollama sin renunciar a capacidades de razonamiento, código y visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador con MoE dispersa y capas centrales reutilizadas (looped transformer); vision transformer para imágenes |
| Parametros totales | 26.200 millones (26.070.390.272 según safetensors) |
| Parametros activos | 3.400 millones por paso; 5.400 millones efectivos por token (3 pasadas) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Unsloth Dynamic 3.1: UD-IQ1_S, UD-IQ1_M, UD-IQ2_XXS, UD-Q2_K_XL, UD-IQ3_XXS, UD-Q3_K_XL, UD-IQ4_XS, UD-Q4_K_M, UD-Q4_K_XL, UD-Q8_K_XL; checkpoint original en NVFP4 y MXFP8 |
| Idiomas soportados | Inglés y soporte multilingüe general; múltiples lenguajes de programación |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (esta ficha); checkpoint original en precisiones mixtas NVFP4/MXFP8 |

## Arquitectura y entrenamiento

Inkling 2 Mini es un transformer autorregresivo multimodal de 24 capas con capas de feed-forward MoE dispersas. La innovación principal es el mecanismo de "looping": las 12 capas centrales se ejecutan tres veces con pesos compartidos, de modo que cada token atraviesa 48 aplicaciones de capa a partir de 24 capas de pesos. En cada capa, cada token se enruta a 8 de 128 expertos. La atención es híbrida, combinando capas locales y globales. El modelo es nativamente multimodal: las imágenes se codifican mediante un vision transformer y se proyectan junto con el texto a un espacio oculto compartido que procesa el decodificador de forma conjunta.

El modelo se distribuye con soporte numérico NVFP4 y MXFP8 en un único checkpoint de unos 20 GB. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificación especulativa o atención lineal. La cuantización GGUF de Unsloth incluye una matriz de importancia (imatrix) y ofrece métricas de degradación frente a UD-Q8_K_XL, con valores de KLD medio que van de 0,0911 en UD-IQ1_S a 0,0107 en UD-Q4_K_XL, y coincidencia de token top-1 entre el 89,4 % y el 98,0 %.

## Capacidades

- Generación de texto conversacional e instrucciones de propósito general.
- Razonamiento multimodal: acepta imágenes y texto y genera respuestas textuales.
- Generación y asistencia de código en múltiples lenguajes de programación.
- Soporte de tool calling y function calling, orientado a sistemas de agentes.
- Razonamiento multi-paso para flujos agénticos.
- Capacidades multilingües generales, con inglés como idioma principal.
- Integración con la plataforma Tinker para fine-tuning y acceso vía API.
- Entrenamiento y ajuste fino mediante Unsloth.
- Ejecución local vía llama.cpp y Unsloth Desktop GUI.

## Casos de uso

- Asistentes de código en local: el modelo puede integrarse en editores o pipelines de CI/CD para autocompletar, revisar y generar código en varios lenguajes, aprovechando su soporte de tool calling y su tamaño reducido en cuantizaciones de 4 bits (16-17 GB).
- Agentes con uso de herramientas: su soporte de function calling y razonamiento multi-paso permite construir agentes que consulten APIs, ejecuten comandos y encadenen acciones, con despliegue en una DGX Spark o en Apple Silicon con 32 GB.
- Chatbots multimodales: al aceptar imágenes y texto, puede gestionar conversaciones en las que el usuario adjunta capturas, diagramas o fotos, y el modelo responde con texto en un espacio compartido.
- RAG multimodal: puede combinarse con un recuperador para responder preguntas sobre documentos que incluyan figuras o tablas, procesando la imagen y el texto recuperado de forma conjunta.
- Automatización de escritorio y MCP: la model card muestra un ejemplo de ejecución en 4 bits dentro de Blender con MCP, lo que ilustra su uso para controlar aplicaciones mediante protocolos de herramientas.
- Fine-tuning específico de dominio: al estar bajo Apache 2.0 y ser compatible con Unsloth y Tinker, puede ajustarse para tareas verticales (soporte técnico, análisis de documentos) sin restricciones de uso comercial.
- Procesamiento de documentación técnica con imágenes: extracción de información de manuales, planos o capturas en entornos con hardware de consumo, gracias a las cuantizaciones de 8-13 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card solo incluye métricas de cuantización del GGUF:

| Cuantización | Tamaño (GB) | KLD medio vs UD-Q8_K_XL | Mismo token top-1 |
|---|---|---|---|
| UD-IQ1_S | 7,76 | 0,0911 | 89,4 % |
| UD-IQ1_M | 8,02 | 0,0867 | 90,2 % |
| UD-IQ2_XXS | 8,49 | 0,0726 | 90,6 % |
| UD-Q2_K_XL | 9,14 | 0,0595 | 91,6 % |
| UD-IQ3_XXS | 11,66 | 0,0269 | 94,7 % |
| UD-Q3_K_XL | 13,63 | 0,0174 | 96,3 % |
| UD-IQ4_XS | 15,73 | 0,0109 | 97,7 % |
| UD-Q4_K_M | 16,61 | 0,0108 | 97,9 % |
| UD-Q4_K_XL | 17,63 | 0,0107 | 98,0 % |
| UD-Q8_K_XL | 22,87 | referencia | — |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 8 GB (UD-IQ1_S) y 23 GB (UD-Q8_K_XL) para los pesos; se recomienda margen adicional para contexto y overhead.
- El checkpoint original requiere unos 20 GB y se ejecuta en 1x NVIDIA DGX Spark, Apple Silicon con 32 GB o más, u otras GPUs con 32 GB o más de VRAM recomendados.
- Cabe en GPUs de consumo: RTX 4090 (24 GB) para cuantizaciones de hasta Q4_K_XL (17,63 GB) o Q8_K_XL (22,87 GB) con margen ajustado; RTX 3090 (24 GB) de forma similar; GPUs de 16 GB pueden usar UD-IQ3_XXS (11,66 GB) o UD-Q3_K_XL (13,63 GB); GPUs de 8-12 GB pueden usar las cuantizaciones IQ1/IQ2.
- Opciones de despliegue: llama.cpp, Unsloth Desktop GUI, Ollama (formato GGUF), y la plataforma Tinker para inferencia vía API.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el propio modelo base thinkingmachines/Inkling-2-Mini es la alternativa directa en precisión original (NVFP4/MXFP8), mientras que esta ficha ofrece la variante GGUF cuantizada para despliegue local.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Inkling 2 Mini (esta ficha) | 26,2B totales / 3,4B activos | no disponible | Apache 2.0 | GGUF |
| Inkling 2 Mini (base) | 26,2B totales / 3,4B activos | no disponible | Apache 2.0 | NVFP4/MXFP8 |
| Alternativas de mismo tamaño | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos conocidos del modelo.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones específicas de fidelidad.
- La longitud de contexto no está especificada, lo que impide planificar cargas de trabajo con ventanas largas.
- El soporte multilingüe es general, con inglés como idioma principal; el rendimiento en castellano no está documentado.
- Aunque la licencia es Apache 2.0, existe una Política de Uso Aceptable del modelo que puede imponer restricciones adicionales al uso comercial; conviene revisarla.
- Las cuantizaciones de baja precisión (IQ1, IQ2) degradan la calidad de forma notable: UD-IQ1_S pierde más del 10 % de coincidencia top-1 frente a Q8.
- El repo GGUF tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.
- El modelo base se publicó en noviembre de 2026 y esta cuantización en diciembre de 2026; la información disponible es limitada y puede cambiar.

## Enlaces

- Hugging Face (esta cuantización GGUF): https://huggingface.co/Lwei3341/Inkling-2-Mini-GGUF
- Modelo base en Hugging Face: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Guía de ejecución de Unsloth: https://unsloth.ai/docs/models/inkling-2-mini
- Benchmarks de cuantización Unsloth Dynamic 3.1: https://unsloth.ai/docs/basics/unsloth-dynamic-v3.0-gguf
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Discord de Unsloth: https://discord.gg/unsloth
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
