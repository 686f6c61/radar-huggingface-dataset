# mradermacher/SuperMuse-Glimmer-1.5-Uncensored-i1-GGUF

## Resumen

SuperMuse-Glimmer-1.5-Uncensored-i1-GGUF es una coleccion de cuantizaciones GGUF con imatrix del modelo SuperMuse-Glimmer-1.5-Uncensored, publicada por el usuario mradermacher. El modelo original, de Jiunsong, es un modelo multimodal de aproximadamente 27.850 millones de parametros (27,85 B) etiquetado como "uncensored", entrenado con SFT y aprendizaje por refuerzo sobre datasets como GSM8K, MBPP y BigBench. La ficha cubre esta variante cuantizada, orientada a ejecucion local con llama.cpp y herramientas compatibles con GGUF.

La relevancia de esta publicacion radica en que permite desplegar un modelo multimodal de casi 28 B en hardware de consumo o estaciones de trabajo con VRAM limitada, gracias a un amplio abanico de niveles de cuantizacion (desde IQ1_S de 6,6 GB hasta Q6_K de aproximadamente 22 GB). El repositorio incluye tambien el fichero imatrix empleado para generar las cuantizaciones ponderadas, lo que facilita reproducir o ajustar el proceso.

Al tratarse de una cuantizacion derivada, las capacidades, el contexto y el comportamiento del modelo son los del modelo base; la model card no aporta detalles adicionales sobre arquitectura interna, contexto o datos de entrenamiento mas alla de las etiquetas proporcionadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetada como multimodal; detalles internos no publicados) |
| Parametros totales | 27.854.794.240 (27,85 B, segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (i1): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (tambien existen cuantizaciones estaticas en repositorio aparte) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base esta en formato transformers/Hugging Face |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Las etiquetas indican que se trata de un modelo multimodal (vision) con entrenamiento en dos fases: ajuste supervisado (SFT) y aprendizaje por refuerzo (reinforcement learning), con fusion de pesos (merged). Los datasets citados en la model card son openai/gsm8k, google-research-datasets/mbpp y tasksource/bigbench, lo que sugiere enfasis en razonamiento matematico, generacion de codigo y evaluacion generalista.

Esta variante concreta es una cuantizacion GGUF ponderada con imatrix (i1), generada por mradermacher a partir de Jiunsong/SuperMuse-Glimmer-1.5-Uncensored. El proceso de imatrix usa un fichero de importancia de pesos para mejorar la calidad de las cuantizaciones de baja precision. El repositorio incluye el fichero `SuperMuse-Glimmer-1.5-Uncensored.imatrix.gguf` (0,1 GB) para quien quiera generar sus propias cuantizaciones. Al ser un modelo de vision, los ficheros mmproj necesarios para el procesamiento de imagenes se distribuyen en el repositorio estatico, no en este.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento matematico y resolucion de problemas, respaldado por el entrenamiento con GSM8K.
- Generacion de codigo, respaldado por el entrenamiento con MBPP.
- Capacidades multimodales (vision): el modelo esta etiquetado como multimodal y requiere ficheros mmproj para el procesamiento de imagenes.
- Entrenamiento con aprendizaje por refuerzo, lo que suele asociarse a mejoras en el seguimiento de instrucciones y la calidad de las respuestas.
- Variante "uncensored": el modelo base ha sido modificado para reducir los rechazos y las restricciones de contenido.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta explicitamente).
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo de pensamiento (etiquetas think): no disponible.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede ejecutarse en estaciones de trabajo o equipos de consumo mediante llama.cpp con cuantizaciones Q4_K_M (17 GB) o Q3_K_M (13,8 GB), ofreciendo respuestas conversacionales sin depender de la nube.
- Generacion de codigo asistida en entornos sin conexion: el entrenamiento con MBPP lo hace adecuado para autocompletado y explicacion de codigo en pipelines internos, siempre que se use una cuantizacion de calidad media o alta (Q4_K_M o superior).
- Resolucion de problemas matematicos paso a paso: el entrenamiento con GSM8K lo respalda para tareas de aritmetica y razonamiento cuantitativo en entornos educativos o de analisis.
- Procesamiento de imagenes con modelos de vision locales: al ser un modelo multimodal, puede emplearse para descripcion de imagenes o preguntas visuales si se cargan los ficheros mmproj del repositorio estatico.
- Prototipado de investigacion sobre modelos "uncensored": util para estudios sobre comportamiento de modelos sin filtros de seguridad, siempre que se asuma la responsabilidad del contenido generado.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 20+ niveles de cuantizacion con imatrix, lo que permite medir el impacto de la precision en calidad y velocidad sobre el mismo modelo base.
- Despliegue en hardware con VRAM limitada: las cuantizaciones IQ2/IQ3 (8-15 GB) permiten ejecutar el modelo en GPUs de 12-16 GB, aunque con perdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): IQ1_S ~6,6 GB; IQ2_M ~9,9 GB; Q3_K_M ~13,8 GB; Q4_K_M ~17,0 GB; Q5_K_M ~19,9 GB; Q6_K ~22 GB (mas overhead de contexto y KV cache).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o Q5_K_M; A100 40/80 GB o H100 para cuantizaciones altas y contextos largos; RTX 3090 (24 GB) para Q4_K_M.
- Cabe en GPU de consumo: si, en GPUs de 16-24 GB con cuantizaciones Q3_K_M a Q5_K_M; en GPUs de 8-12 GB solo con cuantizaciones IQ2/IQ3 de menor calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; el modelo base (no cuantizado) admite transformers y vLLM/TGI si se dispone de hardware suficiente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SuperMuse-Glimmer-1.5-Uncensored-i1-GGUF (este) | 27,85 B | no disponible | Apache 2.0 | GGUF | Multimodal, uncensored, solo ingles |
| SuperMuse-Glimmer-1.5-Uncensored (base) | 27,85 B | no disponible | Apache 2.0 | transformers | Modelo original sin cuantizar |
| SuperMuse-Glimmer-1.5-Uncensored-GGUF (estatico) | 27,85 B | no disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas y ficheros mmproj |
| Alternativas de ~27-30 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta soporte multilingue.
- La naturaleza "uncensored" implica que el modelo puede generar contenido sensible o inapropiado; no es adecuado para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: no se documenta evaluacion de fidelidad; como todo modelo de lenguaje, puede inventar hechos.
- Las cuantizaciones de baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad; la propia model card advierte de "very low quality" en Q2_K_S y "for the desperate" en IQ1_S.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es una modificacion "uncensored" cuyos datos de entrenamiento y procedencia exacta no se detallan; conviene revisar la model card del modelo base antes de uso en produccion.
- No se dispone de informacion sobre longitud de contexto, tool calling ni capacidades de agente, lo que limita su uso en pipelines complejos sin validacion previa.
- Para vision es necesario descargar los ficheros mmproj del repositorio estatico; no estan incluidos en este repositorio.
- El tamano del repositorio (303,4 GB) refleja todas las cuantizaciones; descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/SuperMuse-Glimmer-1.5-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/Jiunsong/SuperMuse-Glimmer-1.5-Uncensored
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/SuperMuse-Glimmer-1.5-Uncensored-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#SuperMuse-Glimmer-1.5-Uncensored-i1-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
