# mradermacher/Qwen3.8-9B-Distill-abliterated-GGUF

## Resumen

Qwen3.8-9B-Distill-abliterated-GGUF es la version cuantizada en formato GGUF del modelo orztrickster/Qwen3.8-9B-Distill-abliterated, una variante "abliterada" (con las direcciones de rechazo suprimidas en los pesos) de un modelo de la familia Qwen3.8 de 9.197 millones de parametros. El trabajo de cuantizacion lo firma mradermacher, un publicador habitual de quants GGUF en Hugging Face, y esta pensado para su uso con llama.cpp, Ollama y otros runners compatibles con GGUF.

La relevancia de esta ficha reside en que se trata de un modelo derivado de Qwen3.8 afinado por destilacion y con las capas de rechazo eliminadas, lo que permite estudiar el comportamiento de modelos sin filtros de seguridad y desplegarlos en hardware de consumo mediante cuantizacion de 2 a 16 bits por peso. El modelo incluye ademas un proyector multimodal (mmproj), lo que sugiere capacidad de vision dentro de la arquitectura Qwen3.5/Qwen3.8.

El repositorio ocupa 85.6 GB e incluye 13 variantes de cuantizacion mas dos archivos mmproj (Q8_0 y f16). No consta informacion sobre contexto maximo, datos de entrenamiento ni benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.8/Qwen3.5 con proyector multimodal (mmproj); detalles internos no disponibles |
| Parametros totales | 9.197.093.888 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (derivado de safetensors/transformers) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-9B-Distill-abliterated, un fine-tune por destilacion de la familia Qwen3.8 que ha sido "abliterated": una tecnica de ortogonalizacion de pesos que elimina las direcciones de representacion asociadas al rechazo de instrucciones. La etiqueta qwen3_5 indica que la arquitectura comparte componentes con la generacion Qwen3.5, y la presencia de archivos mmproj confirma que el modelo admite entrada multimodal (vision mediante proyector).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo base. Tampoco se detalla el proceso de destilacion (modelo profesor, tamano de muestra, temperatura). Toda la documentacion disponible corresponde al pipeline de cuantizacion de mradermacher (quantize_version 2, output_tensor_quantised 1, conversion directa desde HF), no al entrenamiento original.

## Capacidades

- Generacion de texto conversacional en ingles y chino, con formato de chat multi-turno.
- Capacidad multimodal (vision) a traves de los archivos mmproj-Q8_0 y mmproj-f16, interpretables por llama.cpp y otros runners que soporten proyectores.
- Comportamiento "uncensored": la ablacion elimina parcialmente las respuestas de rechazo del modelo original, permitiendo generar contenido que el modelo alineado rechazaria.
- Destilacion de Qwen3.8: se espera que herede capacidades de razonamiento y codigo del modelo original, aunque no hay evaluaciones que lo confirmen.
- Soporte de tool calling: no disponible en la documentacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no documentado en la ficha.
- Capacidades de agente multi-paso: no documentadas.

## Casos de uso

- Evaluacion de seguridad y red-teaming: el modelo permite estudiar como responde una variante abliterada frente a prompts sensibles, util para construir clasificadores de contenido o testear guardarrailes en un entorno controlado.
- Investigacion sobre alineacion: comparando las salidas de este modelo con las de Qwen3.8 alineado se pueden medir los efectos de la ablacion de direcciones de rechazo en tareas de adversarial probing.
- Generacion de codigo en pipelines de desarrollo: con cuantizacion Q4_K_M (~5.9 GB) puede ejecutarse en una GPU de consumo y servir como autocompletador o asistente local en IDE, aprovechando las capacidades de codigo heredadas del base.
- Chat multi-turno en local con privacidad: el modelo corre en portatiles con 8-12 GB de VRAM en cuantizaciones Q4 y permite conversaciones en ingles y chino sin enviar datos a servicios externos.
- Generacion y analisis de imagenes en aplicaciones no restrictivas: usando los proyectores mmproj, el modelo puede describir imagenes o razonar sobre diagramas tecnicos en flujos creativos o de investigacion donde no se aplican politicas de contenido estrictas.
- Destilacion o generacion de datos sinteticos sin filtros: util para generar datasets de instruccion en ingles y chino que alimenten otros procesos de entrenamiento en entornos de investigacion.
- Prototipado con Ollama y llama.cpp: al estar en GGUF, se puede probar rapidamente en LocalAI, Ollama o llama-server para validar ideas de aplicacion antes de invertir en modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha del autor no incluye evaluaciones de MMLU, HumanEval, GSM8K ni comparativos con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (con overhead de contexto y KV cache):
  - Q2_K (~4.1 GB): ~5 GB de VRAM.
  - Q3_K_M (~4.9 GB): ~6 GB.
  - Q4_K_S / Q4_K_M (~5.6-5.9 GB): ~7-8 GB, recomendadas por el autor como "fast".
  - Q5_K_M (~6.8 GB): ~8-9 GB.
  - Q6_K (~7.7 GB): ~10 GB.
  - Q8_0 (~9.9 GB): ~12 GB.
  - f16 (~18.5 GB): ~20-22 GB.
  - Sumar ~1 GB adicional si se activa vision con mmproj-Q8_0 y ~1.1 GB con mmproj-f16.
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y RTX 5090 en cuantizaciones Q4 a Q6. Las versiones Q2/Q3 caben en GPUs de 6-8 GB (GTX 1660, RTX 3060 8 GB).
- GPU de datacenter: A100 40/80 GB, H100, L40S y similares pueden cargar el modelo en f16 con vision activada.
- Opciones de despliegue: llama.cpp, llama-server, Ollama (importando el GGUF), LM Studio, LocalAI, text-generation-webui y cualquier runtime con soporte GGUF. El modelo tambien puede cargarse desde transformers si se descarga el repositorio base en safetensors.
- Latencia y throughput: no disponibles en la documentacion. Como referencia general, un modelo de ~9B en Q4 sobre una RTX 4090 suele situarse en decenas de tokens por segundo, pero son estimaciones no verificadas para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-9B-Distill-abliterated-GGUF (este) | ~9.2 B | no disponible | Apache 2.0 | GGUF en HF | Abliterado, con propuesta multimodal |
| orztrickster/Qwen3.8-9B-Distill-abliterated | ~9.2 B | no disponible | Apache 2.0 | Safetensors en HF | Modelo base sin cuantizar del que deriva este |
| Qwen3.8-9B original | ~9 B | no disponible | Apache 2.0 | HF | Version alineada sin abliterar; no se ha confirmado en esta busqueda |
| Otros GGUF de 9B abliterados (p. ej. Llama o Mistral) | 7-9 B | 8K-128K en funcion del modelo | Apache 2.0 / Llama license | GGUF en HF | Comparativa no disponible con datos concretos para esta ficha |

La comparativa se limita al modelo base y a la variante sin cuantizar del mismo autor, ya que la informacion proporcionada no incluye referencias cuantitativas a otros modelos.

## Limitaciones y advertencias

- La ablacion de rechazo reduce las salvaguardas: el modelo puede generar contenido danino, ilegal o sujeto a politicas de plataforma. Su uso en produccion publica requiere filtros externos.
- Al ser un modelo destilado y posteriormente modificado, puede degradar la coherencia y el seguimiento de instrucciones respecto al Qwen3.8 original; no hay evaluaciones que cuantifiquen esta perdida.
- Riesgo de alucinacion no medido: no se han publicado evaluaciones de factualidad.
- Cobertura linguistica limitada al ingles y chino; el rendimiento en castellano no esta documentado.
- Longitud de contexto no disponible, lo que impide planificar cargas de trabajo que requieran ventanas largas.
- Los quants Q2_K y Q3_K_M pueden perder calidad notable segun las notas del propio autor ("lower quality"). Se recomienda Q4_K_M o superior para uso general.
- Aunque la licencia declarada es Apache 2.0, el modelo deriva de Qwen3.8; conviene revisar las condiciones de la familia Qwen para uso comercial antes de redistribuir el modelo modificado.
- Las cuantizaciones ponderadas o con imatrix no estaban disponibles en el momento de crear la ficha; el autor no garantiza su publicacion futura.
- La fecha de creacion del repositorio es muy reciente y el numero de descargas es 0; el modelo no cuenta con validacion de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.8-9B-Distill-abliterated-GGUF
- Modelo base (safetensors): https://huggingface.co/orztrickster/Qwen3.8-9B-Distill-abliterated
- Lista de cuants del autor: https://hf.tst.eu/model#Qwen3.8-9B-Distill-abliterated-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor (nethype GmbH): https://www.nethype.de/
