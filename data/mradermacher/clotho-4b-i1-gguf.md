# mradermacher/Clotho-4B-i1-GGUF

## Resumen

Clotho-4B-i1-GGUF es la version cuantizada en formato GGUF del modelo multimodal Clotho-4B, desarrollado originalmente por ModaLeap y convertida por mradermacher. Se trata de un modelo de 4.326 millones de parametros orientado a la comprension narrativa de contenido multimedia: novelas, manga, anime, video en streaming y audio en streaming, con capacidad de procesar flujos audiovisuales. La cuantizacion emplea tecnicas de imatrix (importance matrix) para preservar la calidad en rangos de compresion que van desde 1,6 GB (IQ1_S) hasta 3,7 GB (Q6_K).

El modelo es relevante porque combina multimodalidad (vision y audio) con un tamano compacto de 4B que permite su despliegue en hardware de consumo, incluyendo Apple Silicon mediante MLX. La model card menciona tecnicas como decodificacion especulativa y GRPO (Group Relative Policy Optimization) en su entrenamiento o inferencia, y soporta siete idiomas: chino, ingles, japones, frances, aleman, espanol y ruso. Su licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (multimodal, etiquetas: multimodal, narrative-understanding, audio-visual) |
| Parametros totales | 4.326.350.848 (aproximadamente 4,33B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-IQ3_XXS, i1-Q2_K, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-Q4_0, i1-IQ4_XS, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas imatrix) |
| Idiomas soportados | zh, en, ja, fr, de, es, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix); modelo base en transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base ModaLeap/Clotho-4B. Las etiquetas de la model card indican que es un modelo multimodal con capacidades de comprension narrativa, procesamiento de video y audio en streaming, y audio-visual. Se mencionan tecnicas de decodificacion especulativa y GRPO (Group Relative Policy Optimization), lo que sugiere un proceso de ajuste mediante refuerzo, aunque no se especifican detalles sobre el dataset, el numero de tokens de entrenamiento ni la composicion de los datos.

La cuantizacion i1-GGUF ha sido generada por mradermacher usando una importance matrix (imatrix) para mejorar la calidad de las cuantizaciones de baja precision. Los archivos mmproj (proyeccion multimodal) necesarios para el procesamiento de vision se encuentran en el repositorio estatico (Clotho-4B-GGUF), no en este repositorio i1.

## Capacidades

- Comprension narrativa de novelas, manga y anime.
- Procesamiento de video en streaming y audio en streaming.
- Capacidades audio-visuales (entrada combinada de audio y vision).
- Generacion de texto conversacional (etiqueta: conversational).
- Capacidades multilingues en siete idiomas (zh, en, ja, fr, de, es, ru).
- Compatibilidad con endpoints de inferencia (etiqueta: endpoints_compatible).
- Soporte de decodificacion especulativa (etiqueta: speculative-decoding).
- Soporte en Apple Silicon via MLX (etiqueta: mlx, apple-silicon).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de manga y anime: el modelo puede procesar secuencias de imagenes y audio para generar descripciones narrativas, resumenes de episodios o identificar personajes y tramas, aprovechando su entrenamiento especifico en narrativa visual japonesa.
- Comprension de novelas y textos largos: puede resumir, analizar y responder preguntas sobre obras literarias en varios idiomas, gracias a su orientacion a narrative-understanding y su soporte multilingue.
- Procesamiento de video en streaming: integrado en pipelines de analisis de video para generar subtitulos descriptivos, deteccion de escenas o resumenes automaticos de contenido audiovisual.
- Analisis de audio en streaming: transcripcion y comprension de contenido de audio combinado con video, util en aplicaciones de accesibilidad o moderacion de contenido.
- Asistente conversacional multimodal: despliegue en aplicaciones de chat que requieren entender imagenes o audio ademas de texto, con la ventaja de un modelo de 4B que cabe en hardware de consumo.
- Investigacion en comprension narrativa: uso como modelo base para experimentos academicos sobre entendimiento de historias, manga o contenido audiovisual, aprovechando su licencia Apache 2.0.
- Despliegue en Apple Silicon: mediante MLX, el modelo puede ejecutarse en Macs con chip Apple para prototipado rapido y aplicaciones locales de analisis multimedia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,6 GB (i1-IQ1_S) y 3,7 GB (i1-Q6_K) solo para los pesos; hay que anadir el archivo mmproj para vision y la memoria de contexto.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabe en GPUs consumer como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o superiores.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con 4 GB o mas de VRAM usando cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp (formato GGUF), Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers. Para vision, usar el archivo mmproj del repositorio estatico.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Apple Silicon: soporte via MLX segun las etiquetas del modelo.

## Comparativa con modelos similares

No se dispone de datos suficientes para establecer una comparativa rigurosa con modelos alternativos de la misma categoria (multimodales de 4B orientados a narrativa). La informacion proporcionada no incluye benchmarks ni especificaciones de modelos comparables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Clotho-4B-i1-GGUF | 4,33B | no disponible | Apache 2.0 | GGUF en HF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; como todo modelo generativo, existe riesgo, pero no se documenta.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; los idiomas soportados son zh, en, ja, fr, de, es y ru, sin indicacion de calidad relativa entre ellos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base ModaLeap/Clotho-4B.
- Las cuantizaciones de muy baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad; la model card recomienda Q4_K_M o superiores para uso real.
- Para capacidades de vision es necesario descargar el archivo mmproj del repositorio estatico (Clotho-4B-GGUF), no incluido en este repositorio i1.
- El repositorio ocupa 55,8 GB por incluir todas las cuantizaciones; no es necesario descargar el repositorio completo, solo el archivo GGUF deseado.
- No se documentan capacidades de tool calling ni de agentes, por lo que no deben asumirse en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Clotho-4B-i1-GGUF
- Repositorio estatico (quants estaticos y mmproj): https://huggingface.co/mradermacher/Clotho-4B-GGUF
- Modelo base: https://huggingface.co/ModaLeap/Clotho-4B
- Pagina de descarga del modelo: https://hf.tst.eu/model#Clotho-4B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
