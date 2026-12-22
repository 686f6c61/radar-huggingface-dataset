# mradermacher/gemma-4-12B-it-faithful-i1-GGUF

## Resumen

`mradermacher/gemma-4-12B-it-faithful-i1-GGUF` es una coleccion de cuantizaciones GGUF en formato i1 (imatrix) del modelo `abacusai/gemma-4-12B-it-faithful`, un derivado afinado de la familia Gemma 4 de 12.000 millones de parametros orientado a resumenes fieles y a la reduccion de alucinaciones (etiquetas `summarization`, `faithfulness`, `hallucination`, `dial`). El repositorio lo publica mradermacher, un autor habitual de cuantizaciones GGUF para llama.cpp, y esta pensado para ejecutar el modelo en hardware de consumo o en servidores sin GPU de gama alta.

El modelo base tiene 11.907.350.576 parametros en pesos completos y se distribuye bajo licencia Apache 2.0. La model card indica que se trata de un modelo con capacidad de vision, por lo que los ficheros `mmproj` (proyector multimodal) se publican en el repositorio estatico hermano y no en este repositorio i1. El repositorio ocupa 140,4 GB en total porque incluye todas las variantes de cuantizacion, desde IQ1_S (3,1 GB) hasta Q6_K (9,9 GB).

Su relevancia actual radica en que permite desplegar un modelo de 12B especializado en fidelidad de resumenes con cuantizaciones de 4 a 8 bits que caben en GPUs de consumo de 8-12 GB de VRAM, manteniendo un equilibrio razonable entre calidad y huella de memoria gracias al uso de matrices de importancia (imatrix).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; detalles internos no disponibles) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas i1/imatrix) |
| Idiomas soportados | Ingles (segun la model card; no se declaran otros) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `abacusai/gemma-4-12B-it-faithful` mas alla de su pertenencia a la familia Gemma 4 y de su pipeline de `summarization`. Los tags de la model card (`faithfulness`, `hallucination`, `dial`) sugieren un ajuste fino orientado a tareas de resumen con evaluacion de fidelidad frente a la fuente, probablemente mediante tecnicas de alineacion supervisada y posiblemente preferencias, aunque no se especifica el dataset, el numero de tokens de entrenamiento ni si se empleo RLHF o DPO.

La innovacion tecnica de este repositorio concreto es el uso de cuantizacion i1 con matriz de importancia (imatrix), que pondera los tensores segun su impacto en la perplejidad y permite que variantes de baja precision (IQ2, IQ3) conserven mejor la calidad que las cuantizaciones estaticas equivalentes. La model card incluye la advertencia de que el modelo base es multimodal (vision), de modo que el proyector `mmproj` debe obtenerse del repositorio estatico `mradermacher/gemma-4-12B-it-faithful-GGUF` si se quiere usar la entrada de imagenes.

## Capacidades

- Generacion de texto conversacional en ingles con ajuste instruccional (sufijo `-it`).
- Resumen de documentos con enfasis en fidelidad al contenido fuente y mitigacion de alucinaciones.
- Capacidad multimodal de vision heredada del modelo base, siempre que se cargue el fichero `mmproj` del repositorio estatico.
- Razonamiento y generacion de codigo basicos propios de la familia Gemma 4 (no verificados en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Resumen fiel de documentacion tecnica: el modelo esta afinado para resumir sin inventar contenido, lo que lo hace adecuado para condensar manuales, RFCs o documentacion de API donde una alucinacion tiene coste alto.
- Verificacion de actas y transcripciones: en flujos de reunion o soporte, se le pasan transcripciones largas para obtener resumenes que respeten lo dicho; la etiqueta `faithfulness` apunta a este escenario.
- Generacion de resumenes de noticias o informes financieros en pipelines batch: con cuantizaciones Q4_K_M (7,5 GB) se puede servir en una RTX 4090 o incluso en GPUs de 12 GB con throughput alto.
- Asistente de lectura de documentos con imagenes: cargando el `mmproj` del repositorio estatico, puede resumir capturas, graficos o paginas escaneadas junto con texto, util en extraccion documental.
- Despliegue en portatiles o estaciones sin GPU dedicada: las variantes IQ2/IQ3 (3,7-6,2 GB) permiten ejecucion en CPU via llama.cpp u Ollama con RAM modesta, para prototipos o uso personal.
- Filtrado y resumen en pipelines de datos: integrado en un flujo de preprocesado para condensar corpus en ingles antes de indexarlos en un sistema RAG, aprovechando la licencia Apache 2.0 para uso comercial.
- Evaluacion de fidelidad como modelo de referencia: por su ajuste especifico, puede emplearse como generador de resumenes de referencia en estudios comparativos de alucinacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni overhead):
  - IQ1_S / IQ1_M: 3,1-3,3 GB
  - IQ2_XXS a IQ2_M: 3,7-4,5 GB
  - IQ3_XXS a IQ3_M: 4,9-5,8 GB
  - Q4_K_S / Q4_K_M: 7,1-7,5 GB (recomendado como punto de equilibrio)
  - Q5_K_M: 8,6 GB
  - Q6_K: 9,9 GB
- GPU recomendadas: RTX 3060 12 GB, RTX 4070/4080, RTX 4090 para Q4_K_M y superiores; A100/H100 solo si se necesita alto throughput en servidor.
- Cabe en GPU de consumo: si, desde Q4_K_S (7,1 GB) en tarjetas de 8 GB con margen justo, y con holgura en tarjetas de 12 GB o mas. Las variantes IQ2/IQ3 caben en GPUs de 6-8 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF (por ejemplo, vLLM con soporte GGUF experimental o TGI no lo soporta de forma nativa). El tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| mradermacher/gemma-4-12B-it-faithful-i1-GGUF | 11,9B | No disponible | GGUF (i1/imatrix) | Apache 2.0 | Cuantizaciones de 3,1 a 9,9 GB, especializado en fidelidad de resumen |
| abacusai/gemma-4-12B-it-faithful | 11,9B | No disponible | Safetensors (transformers) | Apache 2.0 | Modelo base original, requiere GPU de mayor VRAM (fp16 ~24 GB) |
| mradermacher/gemma-4-12B-it-faithful-GGUF | 11,9B | No disponible | GGUF (estatico) | Apache 2.0 | Cuantizaciones estaticas y ficheros `mmproj` para vision |
| Otros modelos de 12B de la familia Gemma 4 | ~12B | No disponible | Varios | Apache 2.0 | No se dispone de datos comparativos concretos en la informacion proporcionada |

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Al ser un modelo afinado para fidelidad en resumenes, puede ser menos creativo o mas conservador en tareas generativas abiertas.
- Riesgo de alucinacion reducido pero no eliminado; en tareas fuera del dominio de resumen la mitigacion no aplica necesariamente.
- Las cuantizaciones IQ1/IQ2 y Q2_K estan marcadas por el autor como de calidad baja o "para desesperados"; no son recomendables para produccion.
- La cuantizacion introduce perdida de calidad frente al modelo base en safetensors; para tareas criticas conviene validar con Q5_K_M o Q6_K.
- La capacidad de vision requiere descargar el fichero `mmproj` del repositorio estatico; sin el, el modelo funciona solo como texto.
- El repositorio completo ocupa 140,4 GB; hay que descargar solo la variante necesaria.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base `abacusai/gemma-4-12B-it-faithful` por si anaden restricciones adicionales.
- No hay informacion sobre longitud de contexto, por lo que no se debe asumir una ventana concreta sin consultar la model card del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/gemma-4-12B-it-faithful-i1-GGUF
- Modelo base: https://huggingface.co/abacusai/gemma-4-12B-it-faithful
- Repositorio de cuantizaciones estaticas (incluye `mmproj`): https://huggingface.co/mradermacher/gemma-4-12B-it-faithful-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#gemma-4-12B-it-faithful-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
