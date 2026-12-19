# mradermacher/Clairvoyance-e4b-i1-GGUF

## Resumen

Clairvoyance-e4b-i1-GGUF es la version cuantizada en formato GGUF, generada por mradermacher con metodo imatrix, del modelo Clairvoyance-e4b de sumergoconicio. El modelo base se presenta como un modelo multimodal (vision) de tipo conversacional, construido sobre la familia Nemotron 3.5 de NVIDIA y con referencias a Gemma 4 en sus etiquetas, y ajustado mediante LoRA. La ficha corresponde a una publicacion de cuantizaciones (i1) que abarca desde IQ1_S hasta Q6_K, con un rango de tamanos de fichero de 3,4 GB a 6,3 GB.

El modelo declara soporte para 32 idiomas, incluido el castellano, y esta orientado a tareas conversacionales y multimodales. Su relevancia practica radica en que permite ejecutar un modelo multimodal de aproximadamente 4.000 millones de parametros (segun la nomenclatura "e4b") en hardware de consumo mediante llama.cpp y derivados, algo que las versiones en precision completa no permiten en GPUs de gama media.

La licencia es openmdw-1.1, un marco abierto con condiciones especificas que deben revisarse antes de un uso comercial. No hay datos publicados de benchmarks, contexto ni composicion de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas: nemotron-3.5, gemma4, multimodal, lora) |
| Parametros totales | no disponible (nomenclatura "e4b" sugiere ~4.000 millones; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q2_K_S, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en, ar, bg, cs, da, de, el, es, et, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, nl, no, pl, pt, ro, ru, sk, sl, sv, th, tr, uk, vi, zh (32) |
| Licencia | openmdw-1.1 (enlace: https://openmdw.ai/license/1-1/) |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); repositorio estatico adicional en GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Las etiquetas de la model card apuntan a una combinacion de referencias a "nemotron-3.5" (familia de NVIDIA) y "gemma4", junto con las etiquetas "multimodal" y "lora", lo que sugiere un modelo base de la familia Nemotron 3.5 adaptado mediante LoRA y con capacidades de vision. No se especifica si la arquitectura es transformer denso, MoE o hibrida.

Los datasets declarados son nvidia/nemotron-post-training-v3 y nvidia/nemotron-pre-training-datasets, lo que indica que el entrenamiento y el post-entrenamiento se apoyan en datos publicados por NVIDIA. No se informa del numero de tokens, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La cuantizacion i1 de mradermacher utiliza un fichero imatrix (0,1 GB) para calibrar los pesos cuantizados, lo que mejora la calidad frente a cuantizaciones estaticas del mismo tamano. Los ficheros mmproj para la parte de vision, si existen, se alojan en el repositorio estatico (Clairvoyance-e4b-GGUF), no en este.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Capacidades multimodales (vision): el modelo se declara como "vision model" y los ficheros mmproj se distribuyen en el repositorio estatico.
- Soporte multilingue en 32 idiomas, incluido el castellano.
- No se documenta soporte explicito de tool calling, function calling, modo de razonamiento extendido ni capacidades de audio.
- No se documenta soporte de agentes ni de razonamiento multi-paso.

## Casos de uso

- Asistente conversacional local en castellano: el modelo puede desplegarse con llama.cpp u Ollama en un equipo de sobremesa y mantener conversaciones multi-turno en castellano, aprovechando el soporte declarado de 32 idiomas.
- Analisis de imagenes en entornos sin conexion: al ser un modelo multimodal cuantizado de ~4B, permite describir o clasificar imagenes localmente en una GPU de consumo, usando los ficheros mmproj del repositorio estatico.
- Prototipado rapido de aplicaciones multimodales: la disponibilidad de cuantizaciones desde 3,4 GB permite iterar en portatiles con 8 GB de VRAM o incluso en CPU antes de pasar a versiones de mayor precision.
- Clasificacion y extraccion de informacion sobre documentos escaneados: combinando vision y generacion de texto, el modelo puede resumir o extraer campos de imagenes de documentos en un pipeline local.
- Educacion y demostraciones: por su tamano reducido y su licencia abierta, es adecuado para talleres y entornos de aprendizaje donde se ensena a desplegar modelos multimodales con llama.cpp.
- Evaluacion comparativa de cuantizaciones: la amplia matriz de cuantizaciones (IQ1 a Q6_K) permite medir el compromiso calidad/tamano en un mismo modelo, util para calibrar despliegues en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~3,5 GB (IQ1_S, 3,4 GB de fichero) y ~6,5 GB (Q6_K, 6,3 GB de fichero), mas el overhead de contexto y, en su caso, los ficheros mmproj de vision.
- GPU recomendadas: no hay datos especificos del autor. Por tamano, el modelo cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 o superiores con las cuantizaciones Q4_K_M (5,4 GB) o Q5_K_M (5,9 GB). En GPUs de datacenter (A100, H100) sobra capacidad, pero no es el escenario tipico para un modelo de este tamano.
- Cabe en GPU de consumo: si, en la mayoria de GPUs con 8 GB o mas de VRAM usando cuantizaciones IQ4 o Q4_K; las cuantizaciones IQ1/IQ2 permiten incluso 4-6 GB de VRAM, con perdida de calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el repositorio declara "endpoints_compatible". Para la parte de vision se requieren los ficheros mmproj del repositorio estatico.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo pertenece a la categoria de modelos multimodales de ~4B cuantizados en GGUF, pero no se aportan cifras que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato | Datos de rendimiento |
|---|---|---|---|---|---|
| Clairvoyance-e4b-i1-GGUF | ~4B (no verificado) | no disponible | openmdw-1.1 | GGUF (i1) | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No hay benchmarks publicados, por lo que el rendimiento real en tareas concretas es desconocido.
- Las cuantizaciones de baja precision (IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "mostly desperate".
- La parte de vision requiere ficheros mmproj adicionales que no estan en este repositorio, sino en el repositorio estatico; un despliegue solo con los GGUF de este repo no tendra vision.
- La licencia openmdw-1.1 impone condiciones que deben revisarse antes de uso comercial; no es una licencia permisiva tipo Apache 2.0.
- El modelo es una adaptacion LoRA de un modelo base de NVIDIA con datos de NVIDIA; los sesgos y limitaciones del modelo base se heredan y no se documentan aqui.
- Riesgo de alucinacion no cuantificado; al no haber benchmarks ni evaluaciones de seguridad, no se recomienda su uso en produccion sin validacion previa.
- El recuento de parametros no esta verificado; el tamano "e4b" es una inferencia de la nomenclatura, no un dato confirmado.
- La longitud de contexto no esta documentada, lo que limita el diseno de aplicaciones que dependan de ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Clairvoyance-e4b-i1-GGUF
- Repositorio estatico (cuantizaciones estaticas y mmproj): https://huggingface.co/mradermacher/Clairvoyance-e4b-GGUF
- Modelo base: https://huggingface.co/sumergoconicio/Clairvoyance-e4b
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Pagina de solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
