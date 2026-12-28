# mradermacher/SixanAI-Fast-1-i1-GGUF

## Resumen

SixanAI-Fast-1-i1-GGUF es la coleccion de cuantizaciones GGUF (formato i1, generado con imatrix) del modelo SixanAI/SixanAI-Fast-1, publicada por el cuantizador mradermacher. El modelo original es un LLM conversacional y multilingue de aproximadamente 4.650 millones de parametros (4.647.450.147 segun los metadatos del Hub), etiquetado como perteneciente a la familia gemma4 y construido con herramientas de Unsloth y TRL.

Su relevancia practica radica en que permite ejecutar un modelo de ~4.6B parametros en hardware de consumo, desde 2,4 GB (i1-IQ1_S) hasta 3,9 GB (i1-Q6_K), mediante llama.cpp y derivados. El repositorio esta marcado como "deprecated" por el autor, lo que conviene tener en cuenta antes de desplegarlo. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia gemma4, segun las etiquetas del repositorio); detalles de capas, atencion y configuracion interna no disponibles |
| Parametros totales | 4.647.450.147 (~4,6B), segun los metadatos del Hub |
| Parametros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K_S, Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; tambien existe un fichero imatrix y un repositorio aparte con cuantizaciones estaticas |
| Idiomas soportados | Multilingue (sin lista detallada de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es SixanAI/SixanAI-Fast-1, de arquitectura de tipo transformer y etiquetado en el repositorio como perteneciente a gemma4. Las etiquetas del repositorio mencionan Unsloth y TRL, lo que sugiere un proceso de ajuste fino o entrenamiento supervisado sobre un modelo previo utilizando esas herramientas, aunque no se detallan hiperparametros, regimen de datos ni si se aplicaron tecnicas de RLHF o DPO.

El repositorio GGUF es una conversion y cuantizacion del modelo original mediante llama.cpp con cuantizacion ponderada por imatrix (version 2, segun los comentarios de la model card). No se proporcionan detalles sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en modo multilingue.
- Ajuste orientado a dialogos (etiqueta "conversational").
- Compatibilidad con endpoints y text-generation-inference, segun las etiquetas del repositorio.
- Posible soporte de vision: la model card indica que es un "vision model", aunque los ficheros mmproj (si existen) se encuentran en el repositorio de cuantizaciones estaticas; el detalle exacto no esta disponible.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, audio): no disponible.

## Casos de uso

- Despliegue local en portatiles o equipos de escritorio: con cuantizaciones Q4_K_M (3,5 GB) o Q5_K_M (3,7 GB) el modelo puede ejecutarse con llama.cpp u Ollama en una GPU de 8 GB o incluso en CPU, lo que permite asistentes conversacionales offline sin dependencia de la nube.
- Prototipado de aplicaciones conversacionales multilingues: el modelo declara soporte multilingue y comportamiento conversacional, por lo que es adecuado para probar flujos de chat en distintos idiomas antes de escalar a un modelo mayor.
- Integracion en pipelines de text-generation-inference: las etiquetas del repositorio incluyen compatibilidad con endpoints y TGI, lo que facilita servirlo detras de una API compatible con OpenAI en entornos de desarrollo.
- Experimentos academicos o de investigacion con modelos de ~4,6B: ofrece un checkpoint intermedio entre modelos de 1-2B y 7-8B con una licencia permisiva (Apache 2.0), util para ablaciones o para estudiar el efecto de las cuantizaciones i1 frente a las estaticas.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye un espectro amplio desde IQ1_S hasta Q6_K, por lo que sirve para medir perdida de calidad y velocidad segun el nivel de cuantizacion en tareas de generacion de texto.
- Uso en entornos con restricciones de memoria: variantes de 2,4 a 3,0 GB permiten ejecutar el modelo en GPUs con 4 GB de VRAM o en dispositivos integrados, aunque con perdida de calidad apreciable en los niveles mas bajos segun las notas del cuantizador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM minima estimada: aproximadamente 2,4-3,0 GB para cuantizaciones IQ1_S a Q2_K (con margen adicional para contexto y KV cache); 3,4-3,6 GB para IQ4_XS, Q4_0, Q4_K_S, Q4_K_M y Q4_1; 3,7-3,9 GB para Q5_K_S, Q5_K_M y Q6_K.
- GPU recomendada: cualquier GPU con al menos 6-8 GB de VRAM para las cuantizaciones de calidad media (Q4_K_M, Q5_K_M); tampoco requiere GPU dedicada si se ejecuta en CPU via llama.cpp.
- Cabe en GPU de consumo como RTX 3060 12 GB, RTX 4060 8 GB o superiores; en tarjetas de 4 GB solo caben las cuantizaciones de menor tamano.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (mencionado en las etiquetas) y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| SixanAI-Fast-1-i1-GGUF | ~4,6B | No disponible | Apache 2.0 | GGUF | No disponible |
| Alternativas de 7B/Q4 (p. ej. Mistral 7B Instruct GGUF) | ~7B | No disponible en esta ficha | Apache 2.0 | GGUF | No disponible |
| Alternativas de 3-4B (p. ej. Phi-3-mini GGUF) | ~3,8B | No disponible en esta ficha | MIT | GGUF | No disponible |

Nota: no se dispone de datos verificados de estos modelos alternativos en la informacion proporcionada; la tabla solo resume la categoria y la disponibilidad conocida de cuantizaciones GGUF equivalentes.

## Limitaciones y advertencias

- El repositorio esta marcado como "deprecated" por el autor: no se recomienda como opcion para nuevos despliegues sin verificar el estado del modelo base.
- Riesgo de alucinacion: no se han publicado evaluaciones ni mitigaciones (por ejemplo, RLHF o DPO) que lo cuantifiquen en la informacion disponible.
- Sesgos conocidos: no disponibles; el autor no documenta analisis de sesgo.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y la lista concreta de idiomas no se detalla; solo se declara "multilingue".
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificaciones con atribucion, pero conviene revisar las condiciones del modelo base SixanAI/SixanAI-Fast-1 por si estas impusieran requisitos adicionales.
- Fiabilidad de las etiquetas: el repositorio menciona gemma4 y vision, pero no se documenta la arquitectura ni los ficheros mmproj en este repositorio, por lo que el soporte multimodal deberia validarse en la practica.
- Las cuantizaciones de muy baja precision (IQ1, IQ2 y Q2_K) degradan notablemente la calidad segun las notas del propio cuantizador.

## Enlaces

- Repositorio de cuantizaciones i1: https://huggingface.co/mradermacher/SixanAI-Fast-1-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/SixanAI-Fast-1-GGUF
- Modelo base: https://huggingface.co/SixanAI/SixanAI-Fast-1
- Pagina de descargas de mradermacher para este modelo: https://hf.tst.eu/model#SixanAI-Fast-1-i1-GGUF
- Guia de uso de ficheros GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Graph de comparacion de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ sobre solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
