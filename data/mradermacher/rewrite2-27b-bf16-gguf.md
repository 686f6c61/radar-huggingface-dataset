# mradermacher/rewrite2-27b-bf16-GGUF

## Resumen

rewrite2-27b-bf16 es un modelo de lenguaje especializado en la reescritura y expansion de novelas en chino, desarrollado por el usuario beileng y cuantizado a formato GGUF por mradermacher. El modelo parte de una base de 26.895.998.464 parametros (aproximadamente 27B) en precision bf16 y esta afinado especificamente para tareas de reescritura narrativa (novel-rewrite) y expansion de texto literario (novel-expansion), segun las etiquetas declaradas en la model card.

El repositorio que nos ocupa no contiene los pesos originales, sino las cuantizaciones estaticas generadas por mradermacher a partir del modelo base beileng/rewrite2-27b-bf16. Se ofrecen once variantes de cuantizacion que van desde Q2_K (10,8 GB) hasta Q8_0 (28,7 GB), lo que permite desplegar el modelo en un rango amplio de hardware, desde equipos con GPU de consumo hasta servidores con aceleradores profesionales.

La relevancia de esta ficha radica en que se trata de un modelo de nicho, orientado a un caso de uso muy concreto (ficcion en chino) y del que la informacion publica disponible es escasa: no se detallan arquitectura interna, contexto, licencia ni resultados de benchmarks. Por tanto, esta ficha recoge de forma rigurosa lo que si se puede verificar a partir de los metadatos y la model card, y marca explicitamente como "no disponible" todo aquello que el autor no ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de tipo base, segun tags de transformers) |
| Parametros totales | 26.895.998.464 (aproximadamente 27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | chino (zh) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base esta en bf16 |

## Arquitectura y entrenamiento

No se dispone de informacion publicada sobre la arquitectura interna del modelo: la model card no detalla si se trata de un transformer denso, un modelo MoE o una arquitectura hibrida, ni especifica el numero de capas, dimensiones ocultas o mecanismo de atencion. Los tags de Hugging Face indican que el modelo base es compatible con la libreria transformers y que se distribuye en bf16, lo que sugiere un transformer denso convencional de aproximadamente 27B parametros, pero este extremo no esta confirmado por el autor.

Tampoco se han publicado datos sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Lo unico verificable es la especializacion declarada mediante etiquetas: rewrite2, novel-rewrite, novel-expansion y chinese, lo que indica un ajuste fino orientado a tareas de reescritura y expansion de ficcion narrativa en chino. El repositorio de cuantizaciones documenta el proceso de conversion (convert_type: hf, output_tensor_quantised: 1), pero no aporta detalles sobre el entrenamiento original.

## Capacidades

- Generacion de texto en chino, con especializacion en reescritura de novelas (novel-rewrite) y expansion de pasajes narrativos (novel-expansion).
- Generacion de texto conversacional, segun el tag "conversational" del repositorio.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su despliegue como servicio de inferencia.
- Capacidad de reescritura estilistica y ampliacion de contenido literario, orientada a autores y editores que trabajan con ficcion en chino.
- Soporte multilingue limitado al chino (zh) segun los metadatos; no se declaran otros idiomas.
- No se dispone de informacion sobre soporte de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Reescritura de capitulos de novela: el modelo puede tomar un borrador de capitulo en chino y reformularlo con un estilo mas pulido, manteniendo la trama y los personajes; su ajuste especifico en novel-rewrite lo hace adecuado frente a modelos generalistas para esta tarea.
- Expansion de escenas narrativas: a partir de un resumen o esquema breve, el modelo puede desarrollar descripciones, dialogos y transiciones, util para autores que necesitan ampliar un borrador sin perder coherencia con el texto original.
- Asistencia editorial para editoriales de ficcion en chino: revision y reescritura de manuscritos para mejorar fluidez y estilo antes de la fase de correccion, reduciendo el trabajo manual del editor.
- Generacion de variantes de un mismo pasaje: produccion de multiples reescrituras de un fragmento para que el autor elija la version que mejor encaje, aprovechando la naturaleza generativa del modelo.
- Adaptacion de textos entre registros: conversion de un texto narrativo a un registro mas formal o mas coloquial segun el publico objetivo, dentro del ambito del chino.
- Prototipado de herramientas de escritura creativa: integracion del modelo en aplicaciones de escritura asistida para autores chinos, desplegandolo en local mediante llama.cpp u Ollama con las cuantizaciones Q4_K_M o Q5_K_M para equilibrar calidad y requisitos de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K aproximadamente 10,8 GB; Q3_K_S 12,2 GB; Q3_K_M 13,4 GB; Q3_K_L 14,4 GB; IQ4_XS 15,3 GB; Q4_K_S 15,7 GB; Q4_K_M 16,6 GB; Q5_K_S 18,8 GB; Q5_K_M 19,3 GB; Q6_K 22,2 GB; Q8_0 28,7 GB. A estas cifras hay que sumar el overhead de contexto y de la propia aplicacion de inferencia.
- GPU recomendadas: para las cuantizaciones Q4_K_M y Q5_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) permite cargar el modelo completo en VRAM; para Q6_K y Q8_0 se recomienda una A100 40 GB, H100 o similar, o bien repartir el modelo entre varias GPU.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y, con cuantizaciones bajas (Q2_K a Q3_K_L), en GPU con 12-16 GB de VRAM como la RTX 4080 o la RTX 4070 Ti, aunque con perdida de calidad.
- Opciones de despliegue: llama.cpp y Ollama para las cuantizaciones GGUF; tambien es posible usar el modelo base en bf16 con transformers y, para servicio de alto rendimiento, vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponibles; dependen de la GPU, la cuantizacion y el backend empleado.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa fiable con modelos de la misma categoria. El modelo esta especializado en reescritura de novelas en chino y no se han publicado benchmarks ni especificaciones de contexto que permitan compararlo con alternativas como modelos generalistas de tamano similar. Se indica "no disponible".

## Limitaciones y advertencias

- La licencia no esta publicada en la informacion disponible, por lo que no se puede confirmar si se permite el uso comercial; es imprescindible contactar con el autor del modelo base antes de usarlo en produccion.
- El modelo esta orientado exclusivamente al chino; su rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Al ser un modelo generativo de ficcion, existe riesgo de alucinacion: puede inventar detalles, contradecir el texto original o introducir incoherencias narrativas en pasajes largos.
- No se han publicado datos sobre sesgos, composicion del dataset de entrenamiento ni evaluaciones de seguridad.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que limita la planificacion de casos de uso con documentos largos.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad; para produccion se recomienda Q4_K_M o superior.
- El repositorio de cuantizaciones tiene 186,3 GB de tamano total, por lo que conviene descargar solo la variante necesaria.
- No hay informacion sobre el pipeline de la tarea ni sobre el formato de prompt recomendado; habra que consultar el modelo base para obtener la plantilla de chat adecuada.

## Enlaces

- Repositorio de cuantizaciones: https://huggingface.co/mradermacher/rewrite2-27b-bf16-GGUF
- Modelo base: https://huggingface.co/beileng/rewrite2-27b-bf16
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/rewrite2-27b-bf16-i1-GGUF
- Pagina de resumen del modelo en el sitio de mradermacher: https://hf.tst.eu/model#rewrite2-27b-bf16-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
