# kaitchup/Inkling-2-Mini-dondon-GGUF

## Resumen

Inkling-2-Mini-dondon-GGUF es un conjunto de cuantizaciones de baja precisión del modelo Thinking Machines Inkling 2 Mini, publicadas por el usuario kaitchup (The Kaitchup) bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de un trabajo de recompresión: parte de los GGUF existentes (tanto propios como los UD GGUF de Unsloth) y reajusta la precisión matriz por matriz, además de reentrenar las escalas de cuantización para reducir la degradación respecto a BF16. El modelo base cuenta con 26.070.385.664 parámetros (unos 26.000 millones) y una arquitectura con bucle iterativo (inkling2_loop), según se deduce de las etiquetas y del material del autor.

La relevancia de esta ficha radica en que permite ejecutar un modelo de ~26B en hardware de consumo: los ficheros van desde 6,48 GB (Q2_K_XXS) hasta 11,66 GB (Q3_K_M), frente a los 52,23 GB del BF16. El autor publica métricas de fidelidad frente a BF16 (KL@10 y EAR@10) y resultados en GPQA Diamond, lo que facilita evaluar el compromiso entre tamaño y calidad antes de desplegar.

El repositorio incluye además dos artefactos auxiliares: un codificador de visión en GGUF (mmproj-BF16.gguf, 0,64 GB) y un drafter DSpark derivado de los pesos MTP para decodificación especulativa (dspark-Inkling-2-Mini-Q8_0.gguf, 0,40 GB). El conjunto suma 45,2 GB de repositorio y acumula 7.526 descargas y 15 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle iterativo (etiqueta `inkling2_loop`); detalles internos no disponibles |
| Parametros totales | 26.070.385.664 (~26B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (usado en la evaluación del autor) |
| Tipos de cuantizacion | GGUF: Q2_K_XXS, Q2_K_XS, Q2_K_S, Q3_K_S, Q3_K_M (mixed-precision con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Tamano de ficheros | 6,48 GB a 11,66 GB segun cuantizacion |
| Artefactos auxiliares | mmproj-BF16.gguf (vision, 0,64 GB), dspark-Inkling-2-Mini-Q8_0.gguf (drafter, 0,40 GB) |
| Libreria | gguf / llama.cpp |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini emplea una arquitectura de transformer con un mecanismo de bucle iterativo, tal como indica la etiqueta `inkling2_loop` y el análisis del autor sobre el coste en memoria del looping. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo original.

El trabajo de esta ficha es exclusivamente de cuantización. El autor describe un marco de recuantización propio que reajusta la precisión de los GGUF existentes (propios y los de Unsloth) y reentrena las escalas de cuantización. Los ficheros son de precisión mixta: la matriz de formatos se distribuye por capa a lo largo de los 24 bloques del decodificador, y se emplea imatrix para guiar la asignación. La evaluación se realizó con kaiLLM frente al GGUF BF16 de ggml-org, ejecutado en llama.cpp. El repositorio incluye además un drafter DSpark construido a partir de los pesos MTP, pensado para decodificación especulativa.

## Capacidades

- Generación de texto conversacional y de razonamiento, con modo thinking habilitado y esfuerzo de razonamiento alto en las evaluaciones del autor.
- Razonamiento matemático y de opción múltiple: la evaluación cubre dominios de matemáticas y razonamiento tipo test.
- Razonamiento sobre código y código fuente: incluido en los dominios de evaluación.
- Seguimiento de instrucciones (instruction following).
- Texto multilingüe de web: dominio evaluado explícitamente, aunque la lista de idiomas no está publicada.
- Razonamiento agéntico y agentic coding: dominios incluidos en el conjunto de evaluación.
- Procesamiento de trazas de razonamiento mixtas.
- Capacidad de visión: se distribuye un codificador visual separado (mmproj-BF16.gguf) compatible con llama.cpp.
- Decodificación especulativa: drafter DSpark derivado de los pesos MTP incluido como fichero aparte.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en estación de trabajo con GPU de consumo: los ficheros Q2_K_XXS (6,48 GB) y Q2_K_S (7,99 GB) permiten ejecutar un modelo de ~26B en tarjetas con 8-12 GB de VRAM, usando llama.cpp con offload parcial o total según el caso.
- Razonamiento matemático y de opción múltiple en local: el autor reporta 81,1-85,9 % en GPQA Diamond según la cuantización, lo que hace viable usar el modelo para resolver problemas de razonamiento sin depender de API externa.
- Asistencia de código en entornos con recursos limitados: el modelo cubre razonamiento sobre código y agentic coding; con Q3_K_M (11,66 GB) se obtiene un KL@10 de 0,0319, la mejor fidelidad de la familia dondon.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite analizar repositorios, informes o transcripciones extensas en una sola pasada, aunque el KV cache debe dimensionarse en consecuencia.
- Inferencia con decodificación especulativa: cargando el drafter DSpark (0,40 GB) junto al modelo principal se puede acelerar la generación en llama.cpp a costa de VRAM adicional.
- Aplicaciones multimodales ligeras: con el codificador mmproj-BF16.gguf se puede añadir entrada de imagen a un pipeline de texto ya desplegado, por ejemplo para descripción de capturas o extracción de información de documentos escaneados.
- Evaluación comparativa de cuantizaciones: el repositorio publica métricas KL@10 y EAR@10 por fichero, útil para equipos que necesiten elegir el punto de compromiso tamaño/calidad en su propio hardware.

## Benchmarks y rendimiento

Resultados publicados por el autor frente al GGUF BF16 de ggml-org, medidos con kaiLLM en llama.cpp. GPQA Diamond con thinking a esfuerzo alto, temperatura 1.0, contexto de 262.144 tokens y caché KV en FP8; media de dos ejecuciones por pregunta con EvalScope 1.15.0 (semilla 42).

| Checkpoint | GB | KL@10 ↓ | EAR@10 (%) ↑ | GPQA Diamond (%) ↑ |
|---|---:|---:|---:|---:|
| dondon Q2_K_XXS | 6,48 | 0,1002 | 89,61 | 81,1 |
| dondon Q2_K_XS | 8,00 | 0,0760 | 91,17 | 85,1 |
| dondon Q2_K_S | 7,99 | 0,0686 | 91,64 | 83,8 |
| dondon Q3_K_S | 10,00 | 0,0459 | 93,55 | 84,6 |
| dondon Q3_K_M | 11,66 | 0,0319 | 94,91 | 85,9 |
| chimachima Q2_K_XXS | 6,50 | 0,0614 | 92,34 | 84,3 |
| chimachima Q2_K_XS | 8,00 | 0,0456 | 93,62 | 86,4 |
| chimachima Q2_K_S | 8,00 | 0,0451 | 93,61 | 86,6 |
| chimachima Q3_K_S | 10,00 | 0,0298 | 95,19 | 85,9 |
| chimachima Q3_K_M | 12,00 | 0,0223 | 96,15 | 87,9 |
| unsloth UD-IQ1_S | 7,76 | 0,1012 | 89,70 | 83,8 |
| unsloth UD-IQ1_M | 8,02 | 0,0985 | 90,41 | 84,8 |
| unsloth UD-Q2_K_XL | 9,14 | 0,0681 | 91,76 | 84,3 |
| unsloth UD-IQ3_XXS | 11,66 | 0,0351 | 94,72 | 86,6 |
| Inkling 2 Mini BF16 | 52,23 | — | — | 86,4 |

El autor advierte de que las diferencias en GPQA están dentro del ruido entre ejecuciones, con un error estándar pareado de aproximadamente 1,5 puntos. La única excepción clara es dondon Q2_K_XXS, 5,3 puntos por debajo de BF16 con un error estándar pareado de 2,0. La evaluación de KL@10 y EAR@10 se realizó sobre 192 muestras de 65.536 tokens en dominios de matemáticas, razonamiento de opción múltiple, código, seguimiento de instrucciones, texto web multilingüe, libros, chat humano, trazas de razonamiento mixtas y agentic coding.

## Requisitos de hardware

- VRAM estimada para pesos: 6,48 GB (Q2_K_XXS), 7,99-8,00 GB (Q2_K_XS y Q2_K_S), 10,00 GB (Q3_K_S) y 11,66 GB (Q3_K_M). A esto hay que sumar el KV cache para contexto largo y los buffers de llama.cpp.
- Contexto largo: con 262.144 tokens el KV cache es el factor dominante; el autor menciona explícitamente el coste en memoria del bucle y de un KV cache mayor en su análisis del modelo base.
- GPU de consumo: los ficheros Q2 caben en tarjetas de 12 GB (RTX 3060 12 GB, RTX 4070) y, con offload parcial, en 8 GB. Q3_K_M requiere 16 GB o más para pesos y contexto moderado.
- GPU de gama alta: RTX 4090 (24 GB), RTX 5090, A100 (40/80 GB) y H100 permiten cargar Q3_K_M con contexto amplio y margen para el drafter y el codificador visual.
- Despliegue: llama.cpp es el runtime de referencia empleado por el autor. No se confirma soporte de vLLM, TGI u Ollama en la información proporcionada, aunque el formato GGUF es compatible con Ollama y otros frontends de llama.cpp.
- Aceleración opcional: drafter DSpark (0,40 GB) para decodificación especulativa y mmproj-BF16.gguf (0,64 GB) para visión; ambos consumen VRAM adicional.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

Comparación entre las distintas familias de cuantización del mismo modelo base, con datos del autor:

| Alternativa | GB | KL@10 ↓ | EAR@10 (%) ↑ | GPQA Diamond (%) ↑ |
|---|---:|---:|---:|---:|
| dondon Q3_K_M | 11,66 | 0,0319 | 94,91 | 85,9 |
| chimachima Q3_K_M | 12,00 | 0,0223 | 96,15 | 87,9 |
| unsloth UD-IQ3_XXS | 11,66 | 0,0351 | 94,72 | 86,6 |
| dondon Q2_K_S | 7,99 | 0,0686 | 91,64 | 83,8 |
| unsloth UD-Q2_K_XL | 9,14 | 0,0681 | 91,76 | 84,3 |
| BF16 (referencia) | 52,23 | — | — | 86,4 |

En el mismo rango de tamaño, chimachima supera a dondon en fidelidad (menor KL@10 y mayor EAR@10) y en GPQA, mientras que dondon Q2_K_S ofrece una fidelidad comparable a unsloth UD-Q2_K_XL con 1,15 GB menos. El autor recomienda chimachima si se puede usar kaiLLM, por ser más preciso a igual tamaño. No se dispone de comparación con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones de 2 bits degradan la calidad: dondon Q2_K_XXS queda 5,3 puntos por debajo de BF16 en GPQA Diamond, una diferencia que el autor considera fuera del ruido.
- Las diferencias de GPQA entre el resto de cuantizaciones están dentro del ruido de ejecución (error estándar pareado de ~1,5 puntos), por lo que no deben interpretarse como mejoras reales.
- El autor advierte explícitamente de que se pruebe el modelo antes de confiar en sus números.
- El modelo base no se distribuye con esta ficha; los derechos y restricciones del modelo original (thinkingmachines/Inkling-2-Mini) deben verificarse por separado, aunque esta cuantización se publica bajo Apache 2.0.
- Idiomas soportados no documentados: no hay lista oficial de lenguas, lo que limita la planificación de despliegues multilingües.
- Riesgo de alucinación: inherente a los modelos generativos; no se han publicado evaluaciones específicas de factualidad para estas cuantizaciones.
- Sesgos: no se han documentado sesgos conocidos en la información disponible.
- El contexto de 262.144 tokens exige un KV cache grande; en hardware de consumo esto puede obligar a reducir la ventana efectiva o a usar cuantización del KV cache (el autor empleó FP8 en sus pruebas).
- El soporte de tool calling y de agentes no está confirmado en la documentación de esta ficha.
- Los gráficos comparativos del repositorio no incluyen los ficheros nuevos del 30 de noviembre (Q2_K_XXS y Q2_K_S).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kaitchup/Inkling-2-Mini-dondon-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF BF16 de referencia: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- GGUF de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Cuantización alternativa chimachima (kaiPTQ): https://huggingface.co/kaitchup/Inkling-2-Mini-chimachima-kaiPTQ
- Herramienta kaiLLM: https://github.com/the-kaitchup/kaiLLM
- Artículo del autor sobre Inkling 2 Mini: https://kaitchup.substack.com/p/inkling-2-mini-vs-qwen36-35b-a3b-vs-gemma-4-26b-a4b
- Newsletter del autor: https://kaitchup.substack.com/subscribe
- Apoyo al autor: https://buymeacoffee.com/kaitchup
