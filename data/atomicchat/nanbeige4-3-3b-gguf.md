# AtomicChat/Nanbeige4.3-3B-GGUF

## Resumen

Nanbeige4.3-3B-GGUF es la version cuantizada en formato GGUF del modelo Nanbeige4.3-3B, desarrollado originalmente por Nanbeige y cuantizado por AtomicChat. Se trata de un modelo de generacion de texto de aproximadamente 4.170 millones de parametros totales (segun los metadatos del Hub), orientado a inferencia local y conversacional. AtomicChat publica once variantes GGUF con tamanos que van desde 1,96 GB hasta 4,43 GB, construidas a partir del checkpoint BF16 original.

La relevancia de esta publicacion radica en que facilita el despliegue del modelo en hardware de consumo mediante llama.cpp, con opciones de cuantizacion que permiten ajustar el equilibrio entre calidad y huella de memoria. AtomicChat proporciona metricas de fidelidad frente a BF16 (KLD medio y acuerdo top-1) y benchmarks en una A100 SXM4 de 40 GB, lo que permite evaluar el impacto de cada nivel de cuantizacion antes de desplegar.

El modelo se distribuye bajo licencia Apache 2.0 y esta etiquetado como compatible con endpoints, lo que simplifica su integracion en infraestructuras de inferencia existentes. No obstante, la informacion disponible sobre arquitectura interna, contexto e idiomas es limitada y se detalla como "no disponible" en los apartados correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Nanbeige4.3-3B; llama.cpp requiere soporte de bucle Nanbeige) |
| Parametros totales | 4.169.800.704 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de llama-server usa -c 8192) |
| Tipos de cuantizacion | AD-IQ2_S, AD-IQ3_XXS, AD-IQ3_S, Q4_K_M, AD-IQ4_XS, AD-Q4_K_M, Q5_K_M, AD-Q5_K_M, Q6_K, AD-Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (11 archivos, de 1,96 GB a 4,43 GB en GB decimales) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Nanbeige4.3-3B en la documentacion proporcionada. La model card de la version GGUF indica que llama.cpp necesita una build con soporte de bucle Nanbeige ("Nanbeige loop support"), lo que sugiere que el modelo emplea algun mecanismo de bucle o recurrencia en su arquitectura, pero no se especifican detalles tecnicos al respecto.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion se realizo con el metodo imatrix (etiqueta "imatrix" en el repositorio) a partir del checkpoint BF16 original, generando once variantes que cubren desde 2 bits hasta 8 bits. AtomicChat reporta metricas de fidelidad frente a BF16 medidas sobre 24 fragmentos de 4.096 tokens, con KLD medio y acuerdo top-1 como indicadores de calidad.

## Capacidades

- Generacion de texto conversacional (etiqueta "conversational" en el repositorio).
- Compatibilidad con endpoints de inferencia (etiqueta "endpoints_compatible").
- Inferencia local mediante llama.cpp y aplicaciones compatibles con GGUF.
- No se documentan capacidades especificas de razonamiento, codigo, matematicas, vision, tool calling, agentes o modo thinking en la informacion disponible.
- Capacidades multilingues: no disponibles.
- La evaluacion de chat aritmetico fue superada por los 12 archivos (11 GGUFs y BF16), pero la extraccion exacta de codigos de pedido fallo en todos ellos.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse en un portatil o estacion de trabajo mediante llama.cpp con la variante Q4_K_M (2,57 GB), ofreciendo respuestas conversacionales sin depender de la nube y con una huella de memoria reducida.
- Chatbot integrado en aplicaciones de escritorio: Atomic Chat distribuye el modelo para inferencia local, lo que permite incorporar un asistente conversacional en aplicaciones de escritorio sin conexion a Internet.
- Prototipado rapido de aplicaciones de texto: las variantes mas pequenas (AD-IQ2_S de 1,96 GB o AD-IQ3_XXS de 2,08 GB) permiten iterar rapidamente en entornos con recursos limitados, aceptando una menor fidelidad frente a BF16.
- Despliegue en servidores con GPU de gama media: con la variante Q8_0 (4,43 GB) o AD-Q6_K (3,93 GB) se obtiene un acuerdo top-1 del 94,82% y 93,82% respectivamente frente a BF16, adecuado para servicios de generacion de texto en produccion con requisitos moderados de calidad.
- Evaluacion comparativa de cuantizaciones: los datos de KLD y acuerdo top-1 publicados permiten seleccionar la cuantizacion optima segun las restricciones de memoria y los requisitos de calidad del caso de uso concreto.
- Integracion en pipelines de inferencia compatibles con endpoints: la etiqueta "endpoints_compatible" facilita el despliegue en infraestructuras que consumen modelos GGUF a traves de APIs estandarizadas.

## Benchmarks y rendimiento

AtomicChat publica resultados de fidelidad frente a BF16 (KLD medio y acuerdo top-1 sobre 24 fragmentos de 4.096 tokens) y benchmarks en una A100 SXM4 de 40 GB en llama.cpp (128 preguntas zero-shot de opcion multiple; velocidad media de cinco ejecuciones de 128 tokens).

| GGUF | Tamano (GB) | KLD medio | Acuerdo top-1 | ARC-Challenge | HellaSwag | Generacion (tok/s) |
|---|---:|---:|---:|---:|---:|---:|
| BF16 | no disponible | referencia | referencia | 50,8% | 39,1% | 80,6 |
| AD-IQ2_S | 1,96 | 0,6612 | 68,58% | 51,6% | 44,5% | 137,2 |
| AD-IQ3_XXS | 2,08 | 0,5110 | 74,42% | 46,1% | 32,0% | 140,8 |
| AD-IQ3_S | 2,30 | 0,3305 | 79,95% | 39,8% | 35,2% | 141,3 |
| Q4_K_M | 2,57 | 0,2887 | 81,00% | 44,5% | 38,3% | 137,0 |
| AD-IQ4_XS | 2,66 | 0,2007 | 85,36% | 46,9% | 40,6% | 136,0 |
| AD-Q4_K_M | 2,74 | 0,1777 | 86,46% | 49,2% | 39,8% | 132,0 |
| Q5_K_M | 2,99 | 0,1407 | 88,40% | 44,5% | 39,1% | 131,4 |
| AD-Q5_K_M | 3,09 | 0,1090 | 90,10% | 46,1% | 38,3% | 127,0 |
| Q6_K | 3,42 | 0,0800 | 91,74% | 44,5% | 38,3% | 126,4 |
| AD-Q6_K | 3,93 | 0,0583 | 93,82% | 51,6% | 39,8% | 119,0 |
| Q8_0 | 4,43 | 0,0458 | 94,82% | 46,1% | 39,8% | 111,4 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,96 GB y 4,43 GB para los pesos en funcion de la cuantizacion elegida, mas el overhead de la ventana de contexto y del runtime de llama.cpp.
- GPU recomendadas: los benchmarks se realizaron en una A100 SXM4 de 40 GB; no se publican pruebas en otras GPU.
- Compatibilidad con GPU de consumo: las variantes mas pequenas (AD-IQ2_S, AD-IQ3_XXS, Q4_K_M) caben en GPU de consumo con 4 GB o mas de VRAM; las variantes Q6_K y Q8_0 requieren al menos 6 GB de VRAM.
- Opciones de despliegue: llama.cpp (se requiere una build con soporte de bucle Nanbeige), aplicacion Atomic Chat y servidores compatibles con endpoints GGUF. El ejemplo de la model card usa llama-server con -c 8192.
- Throughput estimado: en A100 SXM4 40 GB con llama.cpp, entre 111,4 tok/s (Q8_0) y 141,3 tok/s (AD-IQ3_S), con BF16 a 80,6 tok/s.
- Latencia: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. AtomicChat menciona enlaces a otros modelos propios (Inkling 2 Mini Uncensored y Qwen4 Uncensored) como alternativas de mayor tamano, pero no se ofrecen datos comparativos de parametros, contexto, rendimiento ni licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-GGUF | 4.169.800.704 | no disponible | ver tabla de benchmarks | Apache 2.0 | GGUF en Hugging Face |
| Inkling 2 Mini Uncensored | no disponible | no disponible | no disponible | no disponible | GGUF en Hugging Face |
| Qwen4 Uncensored | no disponible | no disponible | no disponible | no disponible | GGUF en Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no se documenta; la evaluacion de chat aritmetico fue superada por todos los archivos, pero la extraccion exacta de codigos de pedido fallo en todos ellos, lo que sugiere limitaciones en tareas de extraccion estructurada.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el ejemplo de despliegue usa 8192 tokens, pero se desconoce el maximo real. Los idiomas soportados no estan disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y la atribucion correspondiente.
- La cuantizacion AD-IQ2_S, aunque obtiene un ARC-Challenge alto (51,6%), presenta un acuerdo top-1 bajo (68,58%) y un KLD alto (0,6612), por lo que no es recomendable para tareas que requieran fidelidad al modelo original.
- El modelo requiere una build de llama.cpp con soporte especifico de bucle Nanbeige; las builds estandar pueden no funcionar.
- La documentacion sobre arquitectura, entrenamiento y capacidades es escasa, lo que dificulta evaluar su idoneidad para casos de uso avanzados (tool calling, agentes, vision).
- No se han publicado resultados de benchmarks en la informacion disponible para tareas estandar como MMLU, HumanEval o GSM8K.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/AtomicChat/Nanbeige4.3-3B-GGUF
- Modelo base original: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Atomic Chat: https://atomic.chat/?utm_source=huggingface&utm_medium=referral&utm_campaign=hf_nanbeige43_3b&utm_content=h1_app
- Discord de AtomicChat: https://discord.gg/8wGSsvmg4V
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Cuenta de X de AtomicChat: https://x.com/atomic_chat_hq
- Inkling 2 Mini Uncensored GGUF: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF
- Qwen4 Uncensored GGUF: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
