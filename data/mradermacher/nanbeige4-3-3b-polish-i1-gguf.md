# mradermacher/Nanbeige4.3-3B-Polish-i1-GGUF

## Resumen

Nanbeige4.3-3B-Polish-i1-GGUF es la version cuantizada en formato GGUF, generada por mradermacher, del modelo shefowl/Nanbeige4.3-3B-Polish, un modelo de lenguaje de aproximadamente 3B parametros basado en la arquitectura Nanbeige 4.3 (looped transformer) y adaptado al polaco mediante continued pretraining. El modelo original parte de una base Nanbeige y se especializa en generacion de texto en polaco e ingles, con enfasis en tareas de escritura y conversacion.

Esta ficha cubre la publicacion cuantizada con metodo imatrix (etiqueta i1), que ofrece un rango amplio de niveles de cuantizacion desde IQ1_S (1,3 GB) hasta Q6_K (3,5 GB), permitiendo desplegar el modelo en hardware muy modesto. El repo ocupa 50,8 GB en total por incluir todas las variantes. La licencia Apache 2.0 facilita el uso comercial.

La relevancia actual radica en disponer de un modelo pequeno (3B) afinado para polaco, un idioma con menor cobertura en modelos generalistas, y en formato GGUF listo para llama.cpp, Ollama y otros motores de inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (familia Nanbeige 4.3), transformer con bucles de capas |
| Parametros totales | 4.169.800.704 segun metadatos del Hub (etiquetado como 3B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas i1/imatrix) |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix); modelo base en formato transformers |

## Arquitectura y entrenamiento

El modelo base shefowl/Nanbeige4.3-3B-Polish se construye sobre la arquitectura Nanbeige 4.3, descrita en las etiquetas como "looped transformer", un diseno en el que un bloque de capas se reutiliza en varios bucles para aumentar la profundidad efectiva sin incrementar proporcionalmente el numero de parametros. El proceso de adaptacion al polaco se realizo mediante continued pretraining sobre datasets polacos y multilingues: HuggingFaceFW/fineweb-2, HuggingFaceFW/fineweb-edu, SlayerLab/polish-dynaword y shefowl/polish-writing-eval.

No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion exacta del dataset, uso de RLHF/DPO ni detalles del proceso de cuantizacion mas alla de que se empleo imatrix (etiqueta i1) generado por mradermacher. La cuantizacion imatrix utiliza una matriz de importancia calibrada para reducir la perdida de calidad en niveles bajos de bits.

## Capacidades

- Generacion de texto en polaco e ingles, con especializacion en escritura en polaco (continued pretraining sobre corpus polacos).
- Conversacion multi-turno (etiqueta "conversational").
- Razonamiento y generacion de texto general heredados del modelo base Nanbeige.
- Compatibilidad con endpoints de inferencia (etiqueta "endpoints_compatible").
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, vision, audio o modo de razonamiento extendido.

## Casos de uso

- Generacion de contenido en polaco: redaccion de articulos, resumenes y correos en polaco aprovechando el continued pretraining sobre fineweb-2 y polish-dynaword, con calidad superior a modelos generalistas de 3B en ese idioma.
- Asistente conversacional local en polaco: despliegue en llama.cpp u Ollama con cuantizacion Q4_K_M (2,7 GB) para atencion al cliente o asistencia en escritorio con recursos limitados.
- Traduccion y adaptacion de textos entre polaco e ingles: el modelo maneja ambos idiomas, util para pipelines de localizacion de contenido.
- Evaluacion de calidad de escritura: el dataset polish-writing-eval sugiere uso en tareas de generacion y evaluacion de textos polacos.
- Prototipado rapido en entornos sin GPU: las cuantizaciones IQ2/IQ3 (1,5-2,4 GB) permiten ejecutar el modelo en CPU en portatiles modestos.
- Integracion en pipelines de transformers: el modelo base en formato transformers permite fine-tuning adicional o evaluacion con la libreria estandar.
- Generacion de texto en entornos con restricciones de memoria: la disponibilidad de 27 variantes de cuantizacion permite elegir el compromiso tamano/calidad adecuado para cada despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): desde aproximadamente 1,5-2 GB con IQ1/IQ2 hasta 3,5-4 GB con Q6_K, mas overhead de contexto KV.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060); en GPU de datacenter (A100, H100) el modelo es sobredimensionado para su tamano y no aprovecha su capacidad.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien en CPU con cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, kobold.cpp y otros motores compatibles con GGUF; el modelo base en transformers para vLLM o TGI (no confirmado para esta variante cuantizada).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Polish-i1-GGUF | ~4,17B (metadatos) | no disponible | pl, en | Apache 2.0 | GGUF |
| shefowl/Nanbeige4.3-3B-Polish | ~4,17B (metadatos) | no disponible | pl, en | Apache 2.0 | transformers |
| Nanbeige4.3-3B-Polish-GGUF (mradermacher, static) | ~4,17B | no disponible | pl, en | Apache 2.0 | GGUF |
| Modelos polacos de ~3B (p. ej. Bielik, Qwen adaptados) | no disponible | no disponible | pl | variable | variable |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo pequeno (~3B parametros): capacidad de razonamiento y conocimiento factual limitada frente a modelos de 7B o superiores; riesgo de alucinacion elevado en tareas factuales.
- Cobertura linguistica restringida a polaco e ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Las cuantizaciones por debajo de Q4 (especialmente IQ1/IQ2) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- No se dispone de informacion sobre longitud de contexto, sesgos conocidos ni evaluaciones de seguridad del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base shefowl/Nanbeige4.3-3B-Polish y de los datasets utilizados.
- El repo ocupa 50,8 GB por incluir todas las variantes; descargar solo el archivo GGUF deseado.
- No hay informacion sobre soporte de tool calling ni capacidades de agente, por lo que no debe asumirse su disponibilidad en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Nanbeige4.3-3B-Polish-i1-GGUF
- Modelo base: https://huggingface.co/shefowl/Nanbeige4.3-3B-Polish
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Nanbeige4.3-3B-Polish-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Nanbeige4.3-3B-Polish-i1-GGUF
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
