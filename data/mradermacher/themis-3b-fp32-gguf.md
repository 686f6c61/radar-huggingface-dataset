# mradermacher/Themis-3B-FP32-GGUF

## Resumen

Themis-3B-FP32-GGUF es la version cuantizada en formato GGUF del modelo Themis-3B-FP32, publicado por el usuario mradermacher a partir del modelo base TitleOS/Themis-3B-FP32. Se trata de un modelo de 3.402.836.480 parametros (aproximadamente 3,4 mil millones) orientado a tareas auxiliares dentro de un ecosistema de agentes denominado "hermes-agent", concretamente a la sumarizacion de titulos y a la aprobacion de comandos. El modelo esta etiquetado como conversacional y compatible con endpoints.

La relevancia de esta publicacion radica en que ofrece una bateria de cuantizaciones GGUF (desde Q2_K hasta f16) que permiten ejecutar un modelo de 3,4B en hardware de consumo, algo especialmente util para despliegues de agentes ligeros que necesitan componentes auxiliares de bajo coste. El repositorio ocupa 30,6 GB en total, aunque cada archivo individual de cuantizacion es mucho menor (entre 1,5 GB y 6,9 GB).

La model card del cuantizador es escasa en detalles tecnicos: no documenta la arquitectura interna, la longitud de contexto, los datos de entrenamiento ni resultados de benchmarks. Toda la informacion disponible proviene de los metadatos del Hub y de la propia model card, por lo que muchos campos de esta ficha quedan marcados como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 3.402.836.480 (~3,4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | other |
| Formato de pesos | GGUF (cuantizaciones estaticas) y safetensors en el modelo base |
| Modelo base | TitleOS/Themis-3B-FP32 |
| Tamano del repositorio | 30,6 GB |
| Libreria | transformers |
| Etiquetas | hermes-agent, hermes, auxiliary, title-summarization, command-approval |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base TitleOS/Themis-3B-FP32: la model card del cuantizador no menciona si se trata de un transformer denso, un MoE o una arquitectura hibrida, ni detalla el numero de capas, dimensiones de atencion o mecanismos de atencion empleados. Tampoco se documentan los datos de entrenamiento (numero de tokens, composicion del dataset) ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo unico que se puede inferir de las etiquetas es su proposito funcional: el modelo esta disenado como componente auxiliar ("auxiliary") dentro de un sistema de agentes llamado Hermes, con dos tareas declaradas explicitamente: sumarizacion de titulos ("title-summarization") y aprobacion de comandos ("command-approval"). La cuantizacion GGUF se ha realizado con el formato de salida de mradermacher (convert_type: hf, quantize_version: 2, output_tensor_quantised: 1), y el autor indica que no hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" del Hub.
- Sumarizacion de titulos: tarea declarada explicitamente en las etiquetas del modelo.
- Aprobacion de comandos: tarea declarada explicitamente, orientada a validar o autorizar comandos dentro de un flujo de agente.
- Integracion en sistemas de agentes del ecosistema Hermes ("hermes-agent", "hermes").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y agentes autonomos: no disponible como capacidad documentada, aunque las etiquetas sugieren uso como componente auxiliar de agentes.
- Capacidades multilingues: solo ingles ("en").
- Vision, audio o modo de razonamiento explicito: no disponible.

## Casos de uso

- Sumarizacion automatica de titulos en pipelines de agentes: el modelo puede generar titulos concisos para conversaciones, documentos o registros de actividad dentro de un sistema Hermes, aprovechando su etiqueta "title-summarization" y su naturaleza conversacional.
- Aprobacion de comandos en entornos de agente: puede actuar como filtro previo que valide si un comando propuesto por un agente es aceptable antes de ejecutarlo, gracias a su etiqueta "command-approval".
- Componente auxiliar de bajo coste en arquitecturas multi-modelo: al ser un modelo de 3,4B cuantizado a 2,1-2,5 GB (Q4_K_S/Q4_K_M), puede desplegarse junto a un modelo principal mas grande para tareas ligeras sin competir por VRAM.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_S (2,1 GB) y Q4_K_M (2,2 GB) caben en GPUs consumer de 4-8 GB de VRAM, lo que permite ejecutar el modelo en portatiles o estaciones de trabajo modestas mediante llama.cpp u Ollama.
- Prototipado rapido de agentes en local: para desarrolladores que quieran probar flujos de agente con un componente auxiliar ligero antes de escalar a modelos mayores.
- Clasificacion y enrutamiento de comandos en pipelines de CI/CD: el modelo podria evaluar comandos generados por otros sistemas y decidir si requieren aprobacion humana o pueden ejecutarse automaticamente, siempre que se valide su comportamiento en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (solo pesos, sin contar KV cache):
  - Q2_K: ~1,5 GB
  - Q3_K_S: ~1,7 GB
  - Q3_K_M: ~1,8 GB
  - Q3_K_L: ~2,0 GB
  - IQ4_XS: ~2,0 GB
  - Q4_K_S: ~2,1 GB (recomendado por el autor: "fast, recommended")
  - Q4_K_M: ~2,2 GB (recomendado por el autor: "fast, recommended")
  - Q5_K_S / Q5_K_M: ~2,5 GB
  - Q6_K: ~2,9 GB ("very good quality")
  - Q8_0: ~3,7 GB ("fast, best quality")
  - f16: ~6,9 GB ("16 bpw, overkill")
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, las cuantizaciones Q4 caben en GPUs consumer de 4-8 GB (por ejemplo, RTX 3050, RTX 4060, RTX 3060); las cuantizaciones Q8_0 y f16 requieren GPUs de 8 GB o superiores.
- Cabe en GPU consumer: si, practicamente todas las cuantizaciones Q2 a Q5 caben en GPUs de 4 GB o mas; Q8_0 y f16 requieren 8 GB o mas.
- Opciones de despliegue: llama.cpp y Ollama son los entornos naturales para GGUF; el modelo tambien declara compatibilidad con endpoints ("endpoints_compatible") y la libreria transformers para el modelo base en safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa rigurosa con modelos de la misma categoria, ya que no se conocen benchmarks ni especificaciones de arquitectura del modelo base. Como referencia estructural, se puede comparar con otros modelos de ~3B en formato GGUF:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Themis-3B-FP32-GGUF | ~3,4B | no disponible | other | GGUF | Cuantizaciones Q2_K a f16; orientado a tareas auxiliares de agente |
| Alternativas de ~3B en GGUF | ~3B | no disponible | variable | GGUF | No disponible en la informacion proporcionada |

No se identifican en la informacion proporcionada modelos comparables concretos con los que contrastar rendimiento, contexto o licencia.

## Limitaciones y advertencias

- La licencia es "other": no se especifican los terminos exactos, por lo que es imprescindible revisar la licencia del modelo base TitleOS/Themis-3B-FP32 antes de cualquier uso comercial.
- Solo soporta ingles ("en"); no hay evidencia de capacidades multilingues.
- No se documenta la longitud de contexto, lo que impide planificar despliegues que requieran ventanas largas.
- No hay benchmarks publicados: el rendimiento real en las tareas declaradas (sumarizacion de titulos, aprobacion de comandos) no esta verificado.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; al no haber datos de alineacion (RLHF/DPO) documentados, no se puede evaluar su mitigacion.
- El modelo esta disenado como componente auxiliar, no como modelo generalista de proposito general; usarlo fuera de ese rol puede dar resultados pobres.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion reciente y sin validacion comunitaria.
- Las cuantizaciones Q2_K y Q3_K_M estan marcadas por el autor como de menor calidad ("lower quality" en Q3_K_M); para produccion se recomienda Q4_K_S o superior.
- No hay cuantizaciones ponderadas/imatrix disponibles, segun indica el autor.
- El modelo base esta en FP32 (segun el nombre), lo que sugiere que la version original es pesada; las cuantizaciones GGUF son la via practica de despliegue.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Themis-3B-FP32-GGUF
- Modelo base: https://huggingface.co/TitleOS/Themis-3B-FP32
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Themis-3B-FP32-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
