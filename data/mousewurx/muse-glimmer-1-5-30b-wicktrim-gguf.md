# MouseWurX/Muse-Glimmer-1.5-30B-WickTrim-GGUF

## Resumen

Wicked Muse Glimmer 1.5 30B GGUF es una cuantización en formato GGUF del modelo denso Muse-Glimmer-1.5-30B publicado por meta-models el 18 de diciembre de 2026. La cuantización la desarrolla el usuario MouseWurX mediante su método propio WickTrim, que combina imatrix (importancia de pesos) con precisión mixta para reducir el tamaño del modelo manteniendo el máximo de fidelidad respecto al original de referencia.

El modelo base tiene 27.854.794.240 parámetros según los metadatos del Hub, es de arquitectura densa (sin mezcla de expertos) y dispone de capacidad de visión además de generación de texto; la versión GGUF añade visión mediante un archivo extra. El objetivo de esta cuantización es permitir la ejecución local del modelo en tarjetas gráficas de consumo (desde 12 GB de VRAM con la variante IQ2_XXS) con llama.cpp y compatibilidad con endpoints de Hugging Face.

Es relevante porque ofrece seis niveles de cuantización entre 10,7 GB y 19,8 GB con informes de fidelidad publicados (coincidencia en la siguiente palabra frente al modelo completo entre el 87,8 % y el 97,4 % en Wikipedia). El repo acumula 40.417 descargas y 2 likes, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Densa (sin MoE), segun etiqueta del modelo base; detalles internos no disponibles |
| Parametros totales | 27.854.794.240 (metadatos Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con imatrix y precision mixta (WickTrim): IQ2_XXS, IQ3_XXS, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), tamaño total del repo 221,3 GB |

Variantes disponibles y fidelidad frente al modelo completo:

| Fichero | Descarga | VRAM (solo modelo) | Wikipedia | Codigo C | Otro codigo |
|---|---|---|---|---|---|
| 10.7GB-IQ2_XXS | 10,7 GB | 10,1 GB | 87,8 % | 93,9 % | 92,7 % |
| 11.5GB-IQ3_XXS | 11,5 GB | 10,9 GB | 89,6 % | 94,6 % | 93,6 % |
| 14.1GB-Q3_K_M | 14,1 GB | 13,3 GB | 93,3 % | 96,6 % | 95,7 % |
| 15.3GB-IQ4_XS | 15,3 GB | 14,5 GB | 94,4 % | 96,5 % | 95,7 % |
| 16.9GB-Q4_K_M | 16,9 GB | 16,2 GB | 95,8 % | 97,5 % | 96,9 % |
| 19.8GB-Q5_K_M | 19,8 GB | 18,9 GB | 97,4 % | 98,5 % | 98,1 % |

## Arquitectura y entrenamiento

El modelo base, Muse-Glimmer-1.5-30B, es de arquitectura densa según la etiqueta de la model card y tiene aproximadamente 27,85 mil millones de parámetros. Al ser denso, no dispone de expertos que puedan residir en memoria RAM convencional, por lo que todos los pesos (salvo las embeddings de palabras) deben caber en la GPU para inferencia a velocidad completa. La model card de la cuantización no detalla la arquitectura interna del transformer original ni los datos de entrenamiento.

La innovación de esta versión es el método WickTrim: una cuantización de precisión mixta guiada por imatrix que busca minimizar la divergencia respecto al modelo a tamaño completo. La fidelidad se mide como la tasa de coincidencia de la siguiente palabra entre la versión cuantizada y el modelo original, evaluada sobre textos frescos: páginas de Wikipedia de abril de 2026, código C de tres proyectos y código Python, Rust y TypeScript de otros tres proyectos. No hay información sobre RLHF, DPO u otros ajustes en la información disponible.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Visión: la model card indica capacidad de ver imágenes mediante un archivo adicional.
- Razonamiento y generación de código (evaluada en C, Python, Rust y TypeScript por la fidelidad de WickTrim).
- Compresión redundante: las etiquetas indican aptitud para procesar documentos largos (etiqueta `arxiv:2407.09141`).
- Compatibilidad con endpoints de Hugging Face y llama.cpp.
- Tool calling, agentes, pensamiento multi-paso y habilidades multilingües: no disponibles explícitamente en la información.

## Casos de uso

- Asistente de código en local: con Q4_K_M o Q5_K_M el modelo mantiene entre el 96,9 % y el 98,1 % de coincidencia en la siguiente palabra para código no-C, lo que permite ejecutar tareas de autocompletado y explicación de código en una estación de trabajo sin enviar datos a terceros.
- Análisis de documentos técnicos largos: la etiqueta de compresión redundante (arxiv:2407.09141) sugiere que el modelo está pensado para contextos extensos, útil en revisión de especificaciones o documentación de proyecto.
- Chatbot de atención al cliente autohospedado: la disponibilidad de variantes desde 10,7 GB permite desplegar un asistente conversacional en un servidor con una sola GPU de 16-24 GB, con coste de servicio controlado al no depender de API externa.
- Revisión de código en pipelines de CI/CD: con llama.cpp y una variante Q4_K_M, se puede integrar el modelo en un runner con GPU para generar resúmenes de commits, explicar diffs o proponer parches.
- Asistente multimodal doméstico: el soporte de visión mediante un archivo adicional permite hacer preguntas sobre capturas o fotografías sin salir del entorno local, con la variante que quepa en la GPU.
- Prototipado de agentes locales: la licencia Apache 2.0 y la compatibilidad con `llama.cpp` facilitan usar el modelo como cerebro de agentes experimentales en local sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos cuantitativos son las tasas de coincidencia de siguiente palabra frente al modelo original, resumidas en la tabla de especificaciones.

## Requisitos de hardware

- VRAM mínima: 10,1 GB con IQ2_XXS; 10,9 GB con IQ3_XXS; 13,3 GB con Q3_K_M; 14,5 GB con IQ4_XS; 16,2 GB con Q4_K_M; 18,9 GB con Q5_K_M (solo modelo, las embeddings pueden residir en RAM).
- Tarjetas de consumo: la model card recomienda IQ2_XXS para GPU de 12 GB y Q3_K_M para GPU de 16 GB; el resto de variantes encajan en GPUs de 24 GB como la RTX 4090.
- GPUs de centro de datos: A100 (40/80 GB) y H100 ejecutan cualquier variante con holgura.
- Al ser modelo denso, no hay expertos en RAM; excepto las embeddings, todo debe caber en la GPU para velocidad completa.
- Despliegue: llama.cpp (formato nativo), endpoints compatibles de Hugging Face; vLLM, Ollama y TGI no se mencionan en la información.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (original, meta-models) | 27,85 B | No disponible | Referencia (100 %) | Apache 2.0 | Hugging Face (18 dic 2026) |
| Wicked Muse Glimmer 1.5 30B GGUF (MouseWurX) | 27,85 B | No disponible | 87,8 %-97,4 % según variante | Apache 2.0 | Hugging Face, 6 variantes GGUF |
| Otros modelos similares en tamano | No disponibles | No disponibles | No disponibles | No disponibles | No disponibles |

No se dispone de información sobre otras cuantizaciones comparables del mismo modelo base más allá de la mención a "ficheros de otros" que podrían ser preferibles a 14,1 GB y 15,3 GB.

## Limitaciones y advertencias

- Es una versión no oficial: la model card aclara que Meta no respalda esta cuantización.
- La cuantización cambia las respuestas respecto al modelo completo; las tasas de fidelidad de siguiente palabra indican hasta un 12,2 % de divergencia en IQ2_XXS sobre Wikipedia.
- Sesgos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente a un modelo de 27,85 B sin datos específicos de evaluación.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera del inglés.
- Longitud de contexto no especificada, lo que impide planificar aplicaciones que dependan de ventanas muy largas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base y de los ficheros cuantizados heredados.
- Requisito de VRAM: al ser denso, la inferencia con offloading de pesos a RAM degrada la velocidad de forma severa.
- El repo pesa 221,3 GB, por lo que conviene descargar solo la variante necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MouseWurX/Muse-Glimmer-1.5-30B-WickTrim-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio Lamplight: https://github.com/MouseWurX/lamplight
- Repositorio Lightsmith: https://github.com/MouseWurX/Lightsmith
- Repositorio WickTrim: https://github.com/MouseWurX/WickTrim
- Informe técnico WickTrim: https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Informe técnico Lightwell: https://huggingface.co/spaces/MouseWurX/Lightwell-paper
- Perfil de MouseWurX: https://huggingface.co/MouseWurX
- Vídeo explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Anuncio de Meta: https://x.com/AIatMeta/status/2134035004175028414
- Historial del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/commits/main
- Historial de la cuantización: https://huggingface.co/MouseWurX/Wicked-Muse-Glimmer-1.5-30B-GGUF/commits/main
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
