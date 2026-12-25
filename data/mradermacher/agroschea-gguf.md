# mradermacher/agroschea-GGUF

## Resumen

`mradermacher/agroschea-GGUF` es la distribucion en formato GGUF del modelo `jiajunzhu/AgroSchema-NF4`, un modelo multimodal de aproximadamente 1.543 millones de parametros (entorno a 1,54 B) orientado a conversacion y con soporte de entrada de imagen, ya que el repositorio incluye ficheros `mmproj` de proyeccion multimodal. La publicacion la firma el usuario mradermacher, conocido por generar cuantizaciones GGUF de terceros para su uso con llama.cpp y herramientas derivadas; el autor del modelo original es jiajunzhu.

El valor practico de este repositorio es que ofrece el modelo ya cuantizado en una bateria de variantes que van de los 0,8 GB (Q2_K) a los 3,2 GB (f16), lo que permite ejecutarlo en hardware modesto, incluso en GPU de consumo, y desplegarlo mediante llama.cpp u Ollama sin necesidad de infraestructura de servidor. El modelo se publica bajo licencia Apache 2.0 y declara soporte unicamente de ingles.

Resulta relevante ahora porque demuestra el flujo tipico de la IA open source actual: un modelo base generado por un investigador comunitario, cuantizado por un tercero especializado y consumible en equipos locales. No obstante, la ausencia de documentacion tecnica detallada, de benchmarks y de model card descriptiva limita su evaluacion rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de tipo transformers; el repo GGUF incluye proyeccion multimodal `mmproj`) |
| Parametros totales | 1.543.714.304 (~1,54 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas `mmproj-Q8_0` y `mmproj-f16` |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (los ficheros del repo); el modelo base `jiajunzhu/AgroSchema-NF4` se publica para transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Los metadatos del Hub indican que es un modelo de tipo transformers, con 1.543.714.304 parametros almacenados en el checkpoint, y la presencia de ficheros `mmproj` en el repo GGUF es consistente con una arquitectura multimodal que acepta imagenes ademas de texto. Tambien aparece la etiqueta `conversational`, lo que sugiere un uso afinado para dialogo.

No se han publicado datos sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si hubo etapas de RLHF o DPO. La model card del repositorio GGUF se limita a documentar el proceso de cuantizacion (cuantizacion estatica, `quantize_version: 2`, `convert_type: hf`) y las variantes generadas; no describe decisiones arquitectonicas ni metodologia de entrenamiento del modelo original. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento.

## Capacidades

- Generacion de texto conversacional en ingles, de acuerdo con la etiqueta `conversational` del repositorio.
- Procesamiento de entradas multimodales: el repositorio incluye ficheros `mmproj` etiquetados como "multi-modal supplement", lo que habilita entrada de imagen junto con texto en el ecosistema llama.cpp.
- Uso como modelo de chat multi-turno en integraciones que lean GGUF.
- Despliegue mediante endpoints compatibles (`endpoints_compatible` aparece entre los tags).
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Capacidades de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingues: limitadas al ingles; no se declara soporte de otros idiomas.
- Modos especiales (thinking mode, audio, grounding): no disponible.

## Casos de uso

- Asistente conversacional en local: al pesar entre 0,8 y 3,2 GB segun cuantizacion, el modelo se puede ejecutar en un portatil o en una pequeña maquina en el borde y atender dialogos en ingles sin conexion a la nube.
- Analisis de imagenes de campo con texto asociado: gracias a los ficheros `mmproj`, puede recibir una imagen y una pregunta textual en llama.cpp; encaja en escenarios de inspeccion de cultivos o fichas visuales donde se requiera una descripcion o extraccion narrativa.
- Prototipado rapido en pipelines de IA: al estar disponible en GGUF con multiples niveles de calidad y tamaño, permite al desarrollador elegir el compromiso calidad/rendimiento (por ejemplo, Q4_K_M de 1,1 GB para iteracion y Q8_0 de 1,7 GB para validacion) sin cambiar la aplicacion.
- Inferencia en CPU y dispositivos con aceleracion parcial: con cuantizaciones de 0,8-1,2 GB, es viable en Raspberry Pi de gama alta, mini-PC y equipos sin GPU dedicada, ejecutando vistas previas de un servicio conversacional.
- Despliegue en contenedores y entornos de borde: un unico fichero GGUF simplifica empaquetar el modelo junto con el servidor de llama.cpp dentro de un contenedor para entornos donde no se puede confiar en APIs externas.
- Evaluacion comparativa de cuantizaciones: el repositorio sirve como sujeto de estudio reproducible para medir la perdida de calidad entre Q2_K y f16 en tareas de chat con el mismo modelo base y el mismo loader.
- Generacion de texto de proposito general con baja huella de memoria: entornos con presupuesto de VRAM o RAM muy limitado (por ejemplo, menos de 2 GB) pueden usar las variantes Q3/Q4 para tareas de resumen y respuesta breve.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni el repositorio GGUF ni los metadatos facilitados incluyen cifras de MMLU, HumanEval, GSM8K, evaluaciones multimodales ni comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia, segun cuantizacion: aproximadamente 0,8-1,0 GB para Q2_K; 1,0-1,2 GB para Q3 y Q4; 1,2-1,5 GB para Q5 y Q6; 1,7-2,0 GB para Q8_0; 3,2-3,5 GB para f16. Para el componente multimodal hay que sumar el `mmproj` elegido (0,8 GB en Q8_0 o 1,4 GB en f16).
- GPU recomendadas: no hay recomendaciones publicadas. Por tamaño, cabe en cualquier GPU de consumo con al menos 2 GB de VRAM para Q4_K_M, y en GPUs de datacenter (A100, H100) con una utilizacion minima.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4070 o superiores con holgura, y en GPUs integradas con al menos 3-4 GB de memoria compartida para las variantes pequenas.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, LM Studio, servidor `llama-server` de llama.cpp y cualquier runtime que consuma GGUF. El modelo base puede servirse con bibliotecas de transformers, pero este repositorio solo contiene pesos GGUF.
- Latencia y throughput: no disponibles. No se han publicado mediciones. El tamano reducido de los ficheros sugiere tiempos de carga muy cortos, pero no hay cifras verificables.

## Comparativa con modelos similares

No hay benchmarks ni especificaciones comparativas publicadas para este modelo. Los modelos de referencia en el entorno de ~1,5 B multimodales de la comunidad son escasos y no se dispone de datos de rendimiento del modelo original `jiajunzhu/AgroSchema-NF4`.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad en GGUF | Datos comparativos |
|---|---|---|---|---|---|
| mradermacher/agroschea-GGUF | ~1,54 B | no disponible | Apache 2.0 | Si, en este repo | No disponible |
| jiajunzhu/AgroSchema-NF4 (modelo base) | ~1,54 B | no disponible | Apache 2.0 | No en este repo | No disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han podido identificar con la informacion disponible modelos comparables de forma fiable; por tanto, no se ofrecen cifras de comparacion.

## Limitaciones y advertencias

- Documentacion tecnica ausente: no se describe la arquitectura, el entrenamiento ni la evaluacion del modelo base, lo que impide valorar su calidad de forma objetiva.
- Idioma restringido: solo se declara soporte de ingles; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinacion: no se documenta ningun mecanismo de mitigacion ni evaluacion de fidelidad; en un modelo de ~1,5 B sin datos de entrenamiento conocidos, el riesgo es alto y no cuantificable con la informacion disponible.
- Cuantizaciones agresivas: las variantes Q2_K y Q3_K_S tienen documentado en el propio repositorio un aviso de calidad reducida (`lower quality` para Q3_K_M), por lo que no son aptas para tareas que exijan precision.
- Componente multimodal sujeto a dependencias: el uso de imagenes requiere cargar tambien el `mmproj` correspondiente, lo que incrementa el consumo de memoria y exige un runtime de llama.cpp actualizado.
- Licencia: Apache 2.0 permite uso comercial con atribucion; no obstante, esta es la licencia declarada en el repositorio de cuantizacion y conviene verificar que coincide con la del modelo base antes de distribuirlo.
- Advertencia de origen: el repositorio del cuantizador incluye comentarios HTML con el proceso de generacion; no debe interpretarse como garantia de calidad del modelo original.
- Sin informacion sobre sesgos.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/agroschea-GGUF
- Modelo base: https://huggingface.co/jiajunzhu/AgroSchema-NF4
- Listado y descarga de cuantizaciones (pagina del cuantizador): https://hf.tst.eu/model#agroschea-GGUF
- Guia de uso de ficheros GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Comentarios sobre calidad de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Proveedor del cuantizador: https://www.nethype.de/
