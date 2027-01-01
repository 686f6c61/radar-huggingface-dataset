# MouseWurX/Wicked-Glimmer1.5-30B-Muse-GGUF

## Resumen

Wicked Glimmer1.5-30B-Muse-GGUF es una cuantización en formato GGUF del modelo denso Muse-Glimmer-1.5-30B de Meta (27.854.794.240 parámetros según los metadatos del Hub), publicada por el usuario MouseWurX bajo el método propio de cuantización denominado WickTrim, con mezcla de precisión y matrices de importancia (imatrix) orientadas a llama.cpp. El objetivo es hacer viable en hardware doméstico un modelo de 30B que, en su versión original, no cabe en GPU de consumo, reduciendo el peso a archivos de entre 10,7 GB y 19,8 GB con pérdida controlada de fidelidad frente al modelo completo.

La ficha resulta relevante porque documenta métricas explícitas de fidelidad de la cuantización (coincidencia del siguiente token frente al modelo de 30B completo) por nivel de compresión y por tipo de contenido (Wikipedia, código C y otro código), lo que permite elegir el archivo según la VRAM disponible. Además, el autor indica que el modelo base soporta entrada de imágenes con un archivo adicional, aunque esta versión GGUF se distribuye con pipeline de generación de texto. La licencia es Apache 2.0 y el repositorio acumula 42.125 descargas y 2 likes desde su creación el 22 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (sin expertos), según la etiqueta "dense" de la model card; detalles internos no disponibles |
| Parametros totales | 27.854.794.240 (metadatos del Hub); el nombre comercial indica 30B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ3_XXS, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M (GGUF, mezcla de precisión con imatrix) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base no incluido en este repo usa el formato original del Hub, no disponible |

## Arquitectura y entrenamiento

El modelo base, Muse-Glimmer-1.5-30B, es un transformer denso de Meta con 27.854.794.240 parámetros, publicado el 18 de diciembre de 2026. La model card indica que es denso y que soporta visión con un archivo adicional, pero no se dispone de datos sobre número de capas, dimensión de los estados ocultos, mecanismo de atención, longitud de contexto máxima, número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO.

La aportación de esta publicación es el proceso de cuantización WickTrim, documentado en un informe técnico propio, con enlaces a repositorios de código (Lamplight, Lightsmith, WickTrim) y vídeo explicativo. WickTrim emplea cuantización de mezcla de precisión guiada por imatrix y publica, para cada archivo, la tasa de coincidencia del siguiente token con el modelo completo sobre datos frescos (Wikipedia de abril de 2026, código C de tres proyectos y Python, Rust y TypeScript de otros tres). Los valores van del 87,8 % (Wikipedia) y 93,9 % (C) con IQ2_XXS hasta 97,4 % (Wikipedia) y 98,5 % (C) con Q5_K_M. Al ser un modelo denso, todos los pesos salvo los embeddings deben residir en la GPU para inferencia a velocidad completa, ya que no hay expertos que puedan descargarse a memoria RAM. La model card aclara que esta es una versión no oficial de MouseWurX y que Meta no la respalda.

## Capacidades

- Generación de texto conversacional y continuidad de contexto (pipeline text-generation, conversacional).
- Fidelidad medida frente al modelo de 30B en generación de texto tipo enciclopedia y en generación de código (C, Python, Rust, TypeScript) por nivel de cuantización.
- Capacidad de visión declarada para el modelo base mediante un archivo adicional (etiqueta "Capable of Vision"); no se documenta si el GGUF publicado la incluye reservando la fidelidad de la cuantización.
- Compatible con endpoints del Hub (etiqueta endpoints_compatible).
- Razonamiento matemático, tool calling, function calling, modo thinking y capacidad de agentes: no documentados en la información disponible.

## Casos de uso

- Asistencia de código en estación de trabajo con GPU de 16-24 GB: usar Q4_K_M (16,9 GB) o Q5_K_M (19,8 GB) mediante llama.cpp para autocompletado y generación de código en C, Python o Rust, con fidelidad al modelo completo del 96,9-98,1 %, lo que reduce las diferencias semánticas respecto al 30B original.
- Resumen y generación de documentación técnica en local: con la variante Q3_K_M (14,1 GB) en una GPU de 16 GB se conserva un 93,3 % de coincidencia con el modelo completo en texto enciclopédico, suficiente para tareas de redacción no crítica sin salida a APIs externas.
- Despliegue en portátil con GPU de 12 GB: la variante IQ2_XXS (10,7 GB) permite ejecutar el modelo con una tasa de coincidencia del 93,9 % en C y 92,7 % en otro código, adecuada para entornos de pruebas y desarrollo sin conexión.
- Evaluación comparativa de técnicas de cuantización: usar los archivos publicados con sus métricas de coincidencia por dominio para reproducir el estudio de WickTrim frente a cuantizaciones estándar Q4_K_M e IQ4_XS en cargas propias de C, Rust o Python.
- Prototipado de pipelines de generación en llama.cpp: integración vía la capa compatible con endpoints del Hub o el servidor de llama.cpp para pruebas de conversación multi-turno en un entorno controlado.
- Recepción de imágenes en local si se añade el archivo de visión documentado por el autor en el modelo base, para describir capturas o diagramas en flujos de trabajo privados.

## Benchmarks y rendimiento

No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las únicas métricas publicadas son las de fidelidad de la cuantización frente al modelo completo:

| Archivo | Descarga | VRAM (modelo) | Coincidencia Wikipedia | Código C | Otro código |
|---|---|---|---|---|---|
| 10.7GB-IQ2_XXS | 10,7 GB | 10,1 GB | 87,8 % | 93,9 % | 92,7 % |
| 11.5GB-IQ3_XXS | 11,5 GB | 10,9 GB | 89,6 % | 94,6 % | 93,6 % |
| 14.1GB-Q3_K_M | 14,1 GB | 13,3 GB | 93,3 % | 96,6 % | 95,7 % |
| 15.3GB-IQ4_XS | 15,3 GB | 14,5 GB | 94,4 % | 96,5 % | 95,7 % |
| 16.9GB-Q4_K_M | 16,9 GB | 16,2 GB | 95,8 % | 97,5 % | 96,9 % |
| 19.8GB-Q5_K_M | 19,8 GB | 18,9 GB | 97,4 % | 98,5 % | 98,1 % |

La métrica mide la frecuencia con la que la primera opción del modelo cuantizado para el siguiente token coincide con la del modelo completo; el autor advierte de que una coincidencia menor del 100 % no implica que la palabra sea incorrecta. Los datos de validación proceden de páginas de Wikipedia de abril de 2026, código de tres proyectos en C y otros tres en Python, Rust y TypeScript.

## Requisitos de hardware

- VRAM estimada para el modelo solo (sin embeddings, que pueden residir en RAM): 10,1 GB con IQ2_XXS, 10,9 GB con IQ3_XXS, 13,3 GB con Q3_K_M, 14,5 GB con IQ4_XS, 16,2 GB con Q4_K_M y 18,9 GB con Q5_K_M; debe añadirse margen para el contexto de chat.
- Recomendación del autor: empezar por el archivo de 10,7 GB en tarjetas de 12 GB y por el de 14,1 GB en tarjetas de 16 GB (cálculo por tamaño, no verificado en esas GPUs por el autor).
- Como el modelo es denso, todos los pesos salvo los embeddings deben caber en la GPU para inferencia a velocidad completa; no hay expertos que descargar a memoria del sistema.
- Opciones de despliegue: llama.cpp (formato nativo), con soporte para exponer una capa compatible con endpoints del Hub; no se documenta soporte de vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Rendimiento declarado |
|---|---|---|---|---|---|
| Wicked Glimmer1.5-30B-Muse-GGUF | 27,85B | No disponible | GGUF | Apache 2.0 | Fidelidad frente a Muse-Glimmer-1.5-30B de 87,8-98,5 % según archivo y dominio |
| Muse-Glimmer-1.5-30B (modelo base, Meta) | 27,85B | No disponible | Original del Hub | Apache 2.0 | Referencia completa; benchmarks no disponibles |
| Otras cuantizaciones GGUF del mismo base (no listadas) | 30B aprox. | No disponible | GGUF | Según autor | La model card menciona que en 14,1 GB y 15,3 GB archivos de terceros pueden ser más adecuados en algunos casos, sin ofrecer cifras |
| Alternativas de 30B de la misma categoría (Llama, Qwen, Mistral) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es una cuantización no oficial de MouseWurX: Meta no la respalda y la distribución no corresponde al lanzamiento oficial del modelo de 30B.
- Toda cuantización introduce deriva: en la variante más pequeña (IQ2_XXS) la coincidencia del siguiente token con el modelo completo baja al 87,8 % en Wikipedia, por lo que no es recomendable para texto de precisión sin revisión.
- Los benchmarks de tareas reales (razonamiento, matemáticas, código en evaluación estándar) no están publicados; las métricas disponibles miden coincidencia de token, no calidad funcional.
- La model card no documenta sesgos, idiomas soportados ni riesgo de alucinación; al tratarse de un modelo de texto generativo, persiste el riesgo habitual de alucinación.
- No se indica la longitud de contexto máxima, dato crítico para planificar conversaciones largas o documentos extensos.
- El soporte de visión no queda confirmado para este GGUF; el autor remite a un archivo adicional en el modelo base.
- En modelos densos, si el archivo no cabe íntegro en la GPU (salvo embeddings), la velocidad cae por descarga de capas a RAM; los archivos de 14,1 GB y 15,3 GB pueden ser superados por cuantizaciones de terceros en ciertos casos, según la propia model card.
- El tamaño del repositorio es de 221,3 GB por incluir todas las variantes; debe descargarse solo el archivo necesario.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base de Meta y las condiciones del método WickTrim publicadas por su autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MouseWurX/Wicked-Glimmer1.5-30B-Muse-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Historial de cambios del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/commits/main
- Anuncio de Meta: https://x.com/AIatMeta/status/2134035004175028414
- Historial de la primera publicación VecTrim/GGUF: https://huggingface.co/MouseWurX/Wicked-Muse-Glimmer-1.5-30B-GGUF/commits/main
- Informe técnico WickTrim: https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Repositorio WickTrim: https://github.com/MouseWurX/WickTrim
- Repositorio Lamplight: https://github.com/MouseWurX/lamplight
- Repositorio Lightsmith: https://github.com/MouseWurX/Lightsmith
- Perfil del autor: https://huggingface.co/MouseWurX
- Vídeo explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Informe Lightwell: https://huggingface.co/spaces/MouseWurX/Lightwell-paper
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Gráfico de memoria: https://mousewurx-wicktrim-paper.static.hf.space/graphs/memory-glimmer.svg
