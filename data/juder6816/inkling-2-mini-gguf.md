# Juder6816/Inkling-2-Mini-GGUF

## Resumen

Inkling 2 Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab, Inc., publicado el 20 de noviembre de 2026. Acepta entradas de texto e imagen y genera texto, y está pensado para desarrolladores que construyen aplicaciones de IA: sistemas agénticos y de uso de herramientas, asistentes de código, chatbots y sistemas de generación aumentada por recuperación (RAG). Se distribuye con pesos abiertos bajo licencia Apache 2.0, lo que facilita su investigación, ajuste fino e integración en productos de terceros.

Arquitectura y escala: es un transformer autoregresivo multimodal con bucle (looped transformer), 24 capas de decoder con mezcla de expertos (MoE) dispersa en las capas feed-forward, y atención híbrida local/global. Las 12 capas centrales se ejecutan tres veces con pesos compartidos, de modo que cada token atraviesa 48 aplicaciones de capa a partir de 24 capas de pesos. Tiene 26.200 millones de parámetros totales y 3.400 millones activos, aunque cada pasada adicional por las capas en bucle añade aproximadamente 1.000 millones de parámetros activos efectivos, resultando en 5.400 millones de parámetros activos efectivos por token con las tres pasadas.

Esta ficha corresponde a la cuantización GGUF publicada por Juder6816 (Inkling-2-Mini-GGUF), orientada a inferencia local con llama.cpp y el ecosistema Unsloth. El checkpoint original se distribuye en precisión mixta NVFP4 y MXFP8 con un tamaño de unos 20 GB, y esta versión GGUF ofrece múltiples niveles de cuantización desde UD-IQ1_S (7,76 GB) hasta UD-Q8_K_XL (22,87 GB), lo que permite ejecutarlo en hardware de consumo y en estaciones compactas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only autoregresivo multimodal con bucle (looped transformer), MoE dispersa y atención híbrida local/global |
| Parametros totales | 26.200 millones (26.070.390.272 según safetensors) |
| Parametros activos | 3.400 millones (5.400 millones activos efectivos por token con las tres pasadas del bucle) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Unsloth Dynamic 3.1: UD-IQ1_S, UD-IQ1_M, UD-IQ2_XXS, UD-Q2_K_XL, UD-IQ3_XXS, UD-Q3_K_XL, UD-IQ4_XS, UD-Q4_K_M, UD-Q4_K_XL, UD-Q8_K_XL; checkpoint original en NVFP4 y MXFP8 |
| Idiomas soportados | Inglés y soporte multilingüe general; múltiples lenguajes de programación |
| Licencia | Apache 2.0 (con Model Acceptable Use Policy) |
| Formato de pesos | GGUF (este repo); safetensors en el modelo base |

## Arquitectura y entrenamiento

Inkling 2 Mini es un transformer decoder-only de 24 capas con capas feed-forward de mezcla de expertos (MoE) dispersa. En cada capa, cada token se enruta a 8 de 128 expertos. Las 12 capas centrales se ejecutan tres veces con pesos compartidos, lo que produce 48 aplicaciones de capa por token a partir de 24 capas de pesos; cada pasada adicional añade aproximadamente 1.000 millones de parámetros activos efectivos. La atención combina capas locales y globales. El modelo es nativamente multimodal: las imágenes se codifican mediante un vision transformer y las entradas de imagen y texto se proyectan a un espacio oculto compartido que el decoder procesa conjuntamente.

El checkpoint original se distribuye en precisión mixta NVFP4 y MXFP8 con un tamaño aproximado de 20 GB. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Esta versión GGUF ha sido generada con Unsloth Dynamic 3.1, que incluye cuantización selectiva por capas (imatrix) y publica métricas de divergencia KL y coincidencia de top-1 frente a la cuantización de referencia UD-Q8_K_XL.

## Capacidades

- Generación de texto conversacional e instrucciones de propósito general.
- Comprensión de imágenes: entrada image-text-to-text con codificación mediante vision transformer.
- Razonamiento y resolución de tareas de lenguaje natural.
- Programación en múltiples lenguajes de código.
- Soporte de tool calling / function calling para sistemas agénticos.
- Razonamiento multi-paso orientado a agentes.
- Soporte multilingüe general, con inglés como idioma principal.
- Ajuste fino disponible mediante la plataforma Tinker de Thinking Machines Lab.
- Compatible con endpoints (tag endpoints_compatible) y con el ecosistema llama.cpp y Unsloth.

## Casos de uso

- Asistentes de código en producción: el modelo soporta múltiples lenguajes de programación y tool calling, por lo que puede integrarse en pipelines de CI/CD para revisión de código, generación de parches y explicación de errores.
- Sistemas agénticos con uso de herramientas: su soporte de function calling y razonamiento multi-paso permite construir agentes que consultan APIs, ejecutan comandos y encadenan acciones con verificación intermedia.
- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno y puede combinarse con RAG para responder con documentación interna; su naturaleza multimodal permite adjuntar capturas o imágenes de producto.
- Análisis de documentos e imágenes: al aceptar entradas de imagen y texto conjuntamente, sirve para extraer información de capturas, diagramas o formularios y responder preguntas sobre ellos.
- Generación aumentada por recuperación (RAG): la model card lo señala explícitamente como caso de uso; se puede desplegar con llama.cpp u Ollama para responder sobre bases de conocimiento.
- Despliegue local en estaciones de trabajo: con cuantizaciones desde 7,76 GB (UD-IQ1_S) hasta 22,87 GB (UD-Q8_K_XL), es viable en Apple Silicon con 32 GB o más y en GPUs con 32 GB o más de VRAM, útil para prototipado sin depender de la nube.
- Ajuste fino e investigación: los pesos abiertos bajo Apache 2.0 y la integración con Tinker y Unsloth permiten adaptar el modelo a dominios específicos y experimentar con arquitecturas en bucle.
- Automatización de flujos con MCP: la model card muestra un ejemplo de ejecución en 4 bits dentro de Unsloth con Blender y MCP, lo que ilustra su uso como controlador de herramientas externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye métricas de calidad de cuantización frente a la referencia UD-Q8_K_XL:

| Cuantización | Tamano (GB) | KLD media vs UD-Q8_K_XL | Mismo token top-1 |
|---|---|---|---|
| UD-IQ1_S | 7,76 | 0,0911 | 89,4% |
| UD-IQ1_M | 8,02 | 0,0867 | 90,2% |
| UD-IQ2_XXS | 8,49 | 0,0726 | 90,6% |
| UD-Q2_K_XL | 9,14 | 0,0595 | 91,6% |
| UD-IQ3_XXS | 11,66 | 0,0269 | 94,7% |
| UD-Q3_K_XL | 13,63 | 0,0174 | 96,3% |
| UD-IQ4_XS | 15,73 | 0,0109 | 97,7% |
| UD-Q4_K_M | 16,61 | 0,0108 | 97,9% |
| UD-Q4_K_XL | 17,63 | 0,0107 | 98,0% |
| UD-Q8_K_XL | 22,87 | referencia | — |

## Requisitos de hardware

- VRAM estimada para inferencia: desde unos 8 GB con UD-IQ1_S hasta unos 23 GB con UD-Q8_K_XL; el checkpoint original en NVFP4/MXFP8 ocupa unos 20 GB.
- Hardware soportado oficialmente por el modelo base: 1x NVIDIA DGX Spark, dispositivos Apple Silicon con 32 GB o más de memoria (MacBook, Mac mini, Mac Studio) y otras GPUs con 32 GB o más de VRAM recomendados.
- GPU de consumo: las cuantizaciones de 1 a 4 bits (7,76-17,63 GB) caben en GPUs consumer con 16-24 GB de VRAM, como RTX 4090 o RTX 4080, aunque la model card recomienda 32 GB o más para el checkpoint original.
- Opciones de despliegue: llama.cpp, Unsloth Desktop GUI (hasta 1,9x más rápido según la model card), Ollama y endpoints compatibles; el modelo base también está disponible vía la API de Tinker.
- Latencia y throughput: no disponibles. La model card solo indica la mejora relativa de hasta 1,9x con la GUI de Unsloth.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparativas con otros modelos de la misma categoría, por lo que no es posible establecer una comparación rigurosa de parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo entrenado con datos web, es previsible que herede sesgos de esos datos, pero no se documentan.
- Riesgo de alucinación: no cuantificado en la model card; como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en tareas de razonamiento o con imágenes ambiguas.
- Limitaciones de contexto e idioma: la longitud de contexto no está disponible; el idioma principal es el inglés y el soporte multilingüe se describe como general, sin garantías por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo está sujeto a la Model Acceptable Use Policy de Thinking Machines Lab, que puede imponer condiciones adicionales.
- Precisión del checkpoint original: NVFP4 y MXFP8 son formatos de baja precisión; las cuantizaciones GGUF de 1-2 bits (UD-IQ1_S, UD-IQ1_M, UD-IQ2_XXS, UD-Q2_K_XL) muestran una divergencia KL notable (0,0595-0,0911) y una coincidencia top-1 del 89-92%, por lo que pueden degradar la calidad en tareas sensibles.
- Producción: al no haber benchmarks de tareas publicados, conviene validar el modelo en el dominio concreto antes de desplegarlo; el uso de cuantizaciones agresivas exige evaluación adicional.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Juder6816/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Guía de Unsloth para Inkling-2-Mini: https://unsloth.ai/docs/models/inkling-2-mini
- Benchmarks de cuantización Unsloth Dynamic 3.1: https://unsloth.ai/docs/basics/unsloth-dynamic-v3.0-gguf
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Discord de Unsloth: https://discord.gg/unsloth
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
