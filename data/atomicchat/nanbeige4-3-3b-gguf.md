# AtomicChat/Nanbeige4.3-3B-GGUF

## Resumen

Nanbeige4.3-3B es un modelo de lenguaje de tipo transformer decoder-only desarrollado por Nanbeige, publicado originalmente en pesos BF16 y empaquetado en formato GGUF por AtomicChat. Con 4.169.800.704 parámetros totales, se posiciona en la franja de los modelos compactos de aproximadamente 3B-4B, pensados para inferencia local en hardware de consumo. La relevancia de esta ficha concreta reside en el trabajo de cuantización: AtomicChat ofrece una escalera de 11 ficheros GGUF entre 1,96 GB y 4,43 GB, con métricas de divergencia (KLD) y acuerdo top-1 frente al checkpoint BF16, lo que permite elegir un compromiso explícito entre tamaño y fidelidad.

El modelo base está licenciado bajo Apache 2.0, lo que facilita su uso comercial y su redistribución sin las restricciones adicionales que imponen otras licencias de modelos abiertos. La model card del repositorio cuantizado no documenta la longitud de contexto nativa, los idiomas soportados ni la composición del dataset de entrenamiento; esa información correspondería a la model card del modelo base, que no se incluye en la información proporcionada.

Esta ficha cubre tanto el modelo subyacente como, de forma específica, los artefactos GGUF publicados por AtomicChat, incluyendo sus benchmarks en A100 y la comparativa de cuantizaciones, que son el principal valor añadido del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalle interno no disponible) |
| Parametros totales | 4.169.800.704 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AD-IQ2_S, AD-IQ3_XXS, AD-IQ3_S, Q4_K_M, AD-IQ4_XS, AD-Q4_K_M, Q5_K_M, AD-Q5_K_M, Q6_K, AD-Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (origen BF16 en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de tratarse de un transformer decoder-only para generación de texto. El repositorio cuantizado emplea una build de llama.cpp con soporte para "Nanbeige loop", lo que sugiere que el modelo incorpora alguna variante de atención o bucle recurrente que requiere soporte específico en el runtime; no se especifica en qué consiste exactamente. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste por instrucciones.

El trabajo técnico destacable de este repositorio es la cuantización con imatrix (los ficheros con prefijo AD, presumiblemente "Atomic Dynamic" o similar), que se comparan contra las cuantizaciones estándar de llama.cpp. Las mediciones se realizaron sobre 24 fragmentos de 4.096 tokens, reportando KLD medio y acuerdo top-1 frente a BF16. Los resultados muestran que las variantes AD superan sistemáticamente a sus equivalentes estándar: AD-Q6_K alcanza un 93,82% de acuerdo top-1 con 0,0583 de KLD, frente al 91,74% y 0,0800 de Q6_K, con un coste de tamaño de 3,93 GB frente a 3,42 GB.

## Capacidades

- Generación de texto conversacional multi-turno (tag "conversational" en el repositorio).
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que facilita su despliegue tras APIs compatibles con el formato de llama.cpp.
- Inferencia local mediante llama.cpp, con soporte para el mecanismo "Nanbeige loop" en builds actualizadas.
- Capacidades multilingües: no documentadas en la información disponible.
- Tool calling / function calling: no documentado.
- Razonamiento multi-paso y uso como agente: no documentado.
- Visión, audio o modo de razonamiento explícito (etiquetas think): no documentado.

## Casos de uso

- Asistente conversacional local en estación de trabajo: con cuantizaciones de 2,57 GB (Q4_K_M) o 2,74 GB (AD-Q4_K_M), el modelo cabe en GPUs de consumo de 8 GB de VRAM y permite mantener un chatbot privado sin conexión a servicios externos.
- Prototipado rápido de aplicaciones de texto: la licencia Apache 2.0 y el formato GGUF permiten integrar el modelo en un pipeline de desarrollo con llama-server y validar flujos conversacionales antes de migrar a un modelo mayor.
- Procesamiento por lotes en CPU: las variantes IQ2_S e IQ3_XXS (1,96-2,30 GB) permiten ejecutar generación de texto en máquinas sin GPU dedicada, útil para tareas de clasificación, resumen o extracción sobre volúmenes moderados de documentos.
- Despliegue en dispositivos de borde: el tamaño reducido de las cuantizaciones bajas hace viable la inferencia en mini-PC, Raspberry Pi de gama alta o portátiles sin GPU, siempre que se acepte la pérdida de fidelidad reflejada en el KLD.
- Evaluación comparativa de cuantizaciones: el repositorio sirve como banco de pruebas para medir el impacto de distintas estrategias de cuantización (estándar frente a AD) sobre un mismo modelo, con métricas reproducibles de KLD y acuerdo top-1.
- Generación de texto asistida en herramientas de escritorio: la integración con Atomic Chat y la compatibilidad con endpoints permiten incorporar el modelo como motor de redacción o autocompletado en aplicaciones de escritorio.
- Filtrado y preprocesado en pipelines de datos: para tareas de etiquetado ligero o generación de borradores previos a revisión humana, el coste computacional de un 3B cuantizado es sensiblemente menor que el de modelos de 7B o superiores.

## Benchmarks y rendimiento

Resultados publicados por AtomicChat en una A100 SXM4 40 GB con llama.cpp. Las puntuaciones de precisión cubren 128 preguntas de opción múltiple en zero-shot; la velocidad es la media de cinco ejecuciones de 128 tokens.

| GGUF | ARC-Challenge | HellaSwag | Generación (tok/s) |
|---|---:|---:|---:|
| BF16 | 50,8% | 39,1% | 80,6 |
| Q8_0 | 46,1% | 39,8% | 111,4 |
| Q4_K_M | 44,5% | 38,3% | 137,0 |
| Q6_K | 44,5% | 38,3% | 126,4 |
| Q5_K_M | 44,5% | 39,1% | 131,4 |
| AD-Q4_K_M | 49,2% | 39,8% | 132,0 |
| AD-IQ4_XS | 46,9% | 40,6% | 136,0 |
| AD-Q5_K_M | 46,1% | 38,3% | 127,0 |
| AD-IQ3_S | 39,8% | 35,2% | 141,3 |
| AD-Q6_K | 51,6% | 39,8% | 119,0 |
| AD-IQ3_XXS | 46,1% | 32,0% | 140,8 |
| AD-IQ2_S | 51,6% | 44,5% | 137,2 |

Métricas de fidelidad frente a BF16 (24 fragmentos de 4.096 tokens):

| GGUF | Tamaño (GB) | KLD medio | Acuerdo top-1 |
|---|---:|---:|---:|
| AD-IQ2_S | 1,96 | 0,6612 | 68,58% |
| AD-IQ3_XXS | 2,08 | 0,5110 | 74,42% |
| AD-IQ3_S | 2,30 | 0,3305 | 79,95% |
| Q4_K_M | 2,57 | 0,2887 | 81,00% |
| AD-IQ4_XS | 2,66 | 0,2007 | 85,36% |
| AD-Q4_K_M | 2,74 | 0,1777 | 86,46% |
| Q5_K_M | 2,99 | 0,1407 | 88,40% |
| AD-Q5_K_M | 3,09 | 0,1090 | 90,10% |
| Q6_K | 3,42 | 0,0800 | 91,74% |
| AD-Q6_K | 3,93 | 0,0583 | 93,82% |
| Q8_0 | 4,43 | 0,0458 | 94,82% |

Nota: la model card afirma en el texto que AD-Q6_K alcanza un 91,54% de acuerdo top-1, mientras que la tabla reporta 93,82%; se reproduce el dato de la tabla por ser el más detallado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 2,5 y 3 GB para las cuantizaciones Q4 (2,57-2,74 GB de fichero), y entre 4,5 y 5 GB para Q8_0 (4,43 GB), contando overhead de contexto y runtime.
- GPU recomendadas: A100 SXM4 40 GB para los benchmarks publicados; cualquier GPU con al menos 6-8 GB de VRAM para las cuantizaciones Q4/Q5 en la práctica.
- GPU de consumo compatibles: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; también GPUs de 8 GB como RTX 3060 Ti o RTX 4060 con cuantizaciones Q4.
- Despliegue: llama.cpp (requiere build con soporte Nanbeige loop), llama-server con el comando `llama-server -hf AtomicChat/Nanbeige4.3-3B-GGUF:Q4_K_M -c 8192`. No se documenta soporte en vLLM, TGI u Ollama en la información disponible.
- Throughput: 80,6 tok/s en BF16 y entre 111,4 y 141,3 tok/s en las cuantizaciones, medido en A100 SXM4 40 GB con llama.cpp. En GPUs de consumo el rendimiento será inferior y no está cuantificado.

## Comparativa con modelos similares

La información proporcionada no incluye datos de otros modelos de la misma categoría, por lo que no es posible establecer una comparativa con cifras verificables. A modo orientativo, esta es la comparación interna entre las propias cuantizaciones del repositorio:

| Criterio | AD-Q6_K | Q6_K | Q4_K_M |
|---|---|---|---|
| Tamaño | 3,93 GB | 3,42 GB | 2,57 GB |
| KLD medio | 0,0583 | 0,0800 | 0,2887 |
| Acuerdo top-1 | 93,82% | 91,74% | 81,00% |
| ARC-Challenge | 51,6% | 44,5% | 44,5% |
| Generación (A100) | 119,0 tok/s | 126,4 tok/s | 137,0 tok/s |

Comparativa con modelos externos: no disponible.

## Limitaciones y advertencias

- El modelo base no documenta sesgos conocidos ni composición del dataset; no es posible evaluar riesgos de sesgo sin esa información.
- Riesgo de alucinación inherente a modelos de 3B-4B: la capacidad de razonamiento y el conocimiento factual son limitados en comparación con modelos de mayor tamaño.
- Las cuantizaciones bajas (IQ2_S, IQ3_XXS) presentan un KLD elevado (0,66 y 0,51) y un acuerdo top-1 por debajo del 75%, lo que se traduce en degradación notable de la calidad; no son recomendables para tareas sensibles a la fidelidad.
- Los benchmarks publicados se limitan a ARC-Challenge y HellaSwag con 128 preguntas, una muestra pequeña que produce intervalos de confianza amplios; las diferencias entre cuantizaciones en esas métricas deben interpretarse con cautela.
- Todos los ficheros fallaron la prueba de extracción exacta de códigos de pedido según la model card, lo que sugiere debilidades en tareas de extracción estructurada precisa.
- La longitud de contexto no está documentada; el ejemplo de llama-server usa `-c 8192`, pero no se confirma que sea el máximo nativo.
- El soporte de idiomas no está documentado, por lo que no se puede garantizar un rendimiento adecuado en castellano.
- Requiere una build de llama.cpp con soporte Nanbeige loop; las builds estándar pueden no cargar el modelo correctamente.
- Licencia Apache 2.0: permite uso comercial y redistribución, pero conviene verificar las condiciones del modelo base en su repositorio original por si hubiera términos adicionales no reflejados en el GGUF.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/AtomicChat/Nanbeige4.3-3B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Guía de uso de Nanbeige: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- Perfil en X: https://x.com/atomic_chat_hq
- Otros GGUF relacionados: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF y https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
