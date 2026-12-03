# DeepDive404-4/Inkling-2-Mini-GGUF

## Resumen

Inkling 2 Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab, Inc., publicado bajo licencia Apache 2.0 el 20 de noviembre de 2026. Acepta entradas de texto e imagen y genera texto, y está diseñado para aplicaciones de agentes, asistentes de código, chatbots y sistemas de generación aumentada por recuperación (RAG). La versión aquí descrita es una cuantización GGUF publicada por el usuario DeepDive404-4, generada con herramientas de Unsloth a partir del checkpoint original.

La arquitectura es un transformer decoder-only de 24 capas con capas de alimentación de tipo Mixture-of-Experts (MoE) disperso: cada token se enruta a 8 de 128 expertos por capa. Las 12 capas centrales se ejecutan tres veces con pesos compartidos (looped transformer), de modo que cada token atraviesa 48 aplicaciones de capa a partir de 24 capas de pesos. El modelo tiene 26 200 millones de parámetros totales y 3400 millones activos por pasada, con 5400 millones de parámetros activos efectivos por token al ejecutarse con tres pasadas. La atención combina capas locales y globales, y la modalidad visual se codifica mediante un vision transformer que proyecta las imágenes al mismo espacio oculto que el texto.

La relevancia de esta ficha radica en que la versión GGUF permite ejecutar el modelo en hardware de consumo con cuantizaciones desde 7,76 GB (UD-IQ1_S) hasta 22,87 GB (UD-Q8_K_XL), manteniendo una fidelidad de token superior al 97 % en las cuantizaciones de 4 bits. El checkpoint original se distribuye en precisiones mixtas NVFP4 y MXFP8 con un tamaño aproximado de 20 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE disperso y capas centrales repetidas (looped transformer); vision transformer para imágenes |
| Parametros totales | 26 070 390 272 (26,2 B) |
| Parametros activos | 3,4 B por pasada; 5,4 B efectivos por token con las tres pasadas |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Unsloth Dynamic 3.1: UD-IQ1_S, UD-IQ1_M, UD-IQ2_XXS, UD-Q2_K_XL, UD-IQ3_XXS, UD-Q3_K_XL, UD-IQ4_XS, UD-Q4_K_M, UD-Q4_K_XL, UD-Q8_K_XL; checkpoint original en NVFP4 y MXFP8 |
| Idiomas soportados | Inglés y soporte multilingüe general (sin listado detallado) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (esta versión); checkpoint original en precisiones mixtas NVFP4/MXFP8 |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo multimodal con 24 capas de pesos. Las 12 capas centrales se aplican tres veces con pesos compartidos, lo que da 48 aplicaciones de capa por token. Cada capa usa capas de alimentación MoE con 128 expertos y enrutamiento de 8 expertos por token, lo que mantiene el coste computacional por token bajo (3,4 B parámetros activos por pasada) pese a los 26,2 B totales. La atención es híbrida, combinando capas locales y globales. La modalidad visual se procesa con un vision transformer cuyas representaciones se proyectan al mismo espacio oculto que los tokens de texto, de modo que el decoder procesa conjuntamente ambas modalidades.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo se distribuye con pesos abiertos y la model card indica que está pensado para investigación, fine-tuning e integración en productos de terceros. La versión GGUF ha sido generada con cuantización dinámica de Unsloth (Dynamic 3.1), que asigna precisión variable por tensor; la model card incluye métricas de divergencia KL y coincidencia de token superior frente a la cuantización de referencia UD-Q8_K_XL.

## Capacidades

- Generación de texto conversacional multi-turno con instrucciones.
- Comprensión de imágenes y respuesta en texto (image-text-to-text).
- Razonamiento y tareas de lenguaje natural de propósito general.
- Soporte de múltiples lenguajes de programación según la model card.
- Uso en sistemas agénticos y de tool-use según la descripción del autor.
- Soporte multilingüe general, con inglés como idioma principal.
- Integración con el ecosistema Unsloth para entrenamiento y con llama.cpp para inferencia.
- Compatible con endpoints (tag endpoints_compatible).

## Casos de uso

- Asistentes de código en producción: el modelo puede integrarse en pipelines de CI/CD y editores para autocompletado, revisión y generación de parches, apoyándose en su soporte de múltiples lenguajes de programación y en la cuantización UD-Q4_K_M (16,61 GB) para despliegues en servidores con GPU de 24 GB.
- Agentes con uso de herramientas: su orientación a sistemas agénticos y tool-use permite construir flujos multi-paso que consultan APIs, ejecutan código y encadenan acciones, con la ventaja de que las cuantizaciones de 4 bits mantienen el 97,9 % de coincidencia de token.
- Atención al cliente automatizada: chatbot multimodal que acepta capturas de pantalla o fotos de producto junto con texto, ejecutable en local con la cuantización UD-IQ2_XXS (8,49 GB) en GPUs de consumo.
- Análisis de documentos e imágenes en RAG: extracción y descripción de contenido visual combinada con recuperación de texto, usando la ventana de contexto del modelo (no disponible) para concatenar pasajes recuperados.
- Despliegue en estaciones de trabajo Apple Silicon: la model card original indica soporte para dispositivos Apple con 32 GB o más de memoria, lo que permite ejecutar la cuantización UD-Q4_K_XL (17,63 GB) en MacBook, Mac mini o Mac Studio.
- Prototipado e investigación con fine-tuning: al estar bajo Apache 2.0 y ser compatible con Unsloth, se puede ajustar con LoRA sobre las cuantizaciones GGUF para dominios específicos.
- Ejecución en NVIDIA DGX Spark: la model card original valida el checkpoint para 1x DGX Spark, lo que facilita entornos de desarrollo compactos.

## Benchmarks y rendimiento

La model card de esta versión GGUF no publica resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí incluye métricas de calidad de cuantización frente a la referencia UD-Q8_K_XL:

| Cuantizacion | Tamano (GB) | KLD media vs UD-Q8_K_XL | Mismo token top-1 |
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

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Checkpoint original: aproximadamente 20 GB en NVFP4/MXFP8; requiere 32 GB o más de VRAM recomendados.
- Cuantizaciones GGUF: desde 7,76 GB (UD-IQ1_S) hasta 22,87 GB (UD-Q8_K_XL). Para 4 bits se recomienda al menos 16-18 GB de VRAM; para 8 bits, 24 GB o más.
- GPU recomendadas: NVIDIA DGX Spark (validado por el autor original), GPUs con 32 GB o más de VRAM (A100 40 GB, H100, RTX 6000 Ada, etc.). En consumer, RTX 4090 (24 GB) puede ejecutar UD-Q8_K_XL con margen ajustado y UD-Q4_K_XL con holgura.
- Apple Silicon: MacBook, Mac mini y Mac Studio con 32 GB o más de memoria unificada.
- Opciones de despliegue: llama.cpp, Unsloth Desktop GUI (con mejora de velocidad de hasta 1,9x según el autor), y presumiblemente vLLM/TGI para el checkpoint original (no confirmado en la información disponible).
- Latencia y throughput: no disponibles. La model card menciona una mejora de hasta 1,9x con la GUI de Unsloth, pero sin cifras absolutas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. A modo orientativo, el modelo se posiciona en la categoría de modelos multimodales MoE de ~26 B totales con ~3-5 B activos, un segmento con alternativas como variantes MoE de tamaño medio, pero no se dispone de sus cifras para contrastar.

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling 2 Mini | 26,2 B | 3,4 B / 5,4 B efectivos | no disponible | Apache 2.0 | GGUF, NVFP4/MXFP8 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos conocidos, por lo que se recomienda evaluar el modelo en el dominio de aplicación antes de producción.
- Riesgo de alucinación inherente a los modelos generativos; no hay evaluaciones publicadas de fidelidad factual.
- La longitud de contexto no está documentada en la información disponible, lo que impide planificar cargas de contexto largo con garantías.
- El soporte multilingüe es "general" según la model card; el rendimiento fuera del inglés no está cuantificado.
- La licencia Apache 2.0 permite uso comercial, pero el autor original publica una Política de Uso Aceptable que conviene revisar.
- Las cuantizaciones de 1 y 2 bits (UD-IQ1_S, UD-IQ1_M, UD-IQ2_XXS) degradan la coincidencia de token top-1 por debajo del 91 %, lo que puede afectar a tareas sensibles a la precisión.
- Esta versión GGUF es una cuantización de terceros (DeepDive404-4) con 0 likes y sin validación de la comunidad; para producción conviene contrastar con el checkpoint oficial.
- El tamaño del repo (268 GB) refleja la suma de todas las cuantizaciones; descargar solo el archivo necesario.
- No se dispone de información sobre latencia ni throughput absolutos para dimensionar despliegues.

## Enlaces

- Repositorio GGUF: https://huggingface.co/DeepDive404-4/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Guía de ejecución de Unsloth: https://unsloth.ai/docs/models/inkling-2-mini
- Benchmarks de cuantización Unsloth Dynamic 3.1: https://unsloth.ai/docs/basics/unsloth-dynamic-v3.0-gguf
- Repositorio Unsloth: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
