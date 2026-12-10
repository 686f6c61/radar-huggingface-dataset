# adubrou/bird-35b-v3-gguf

## Resumen

Bird 35B v3 GGUF es una distribucion cuantizada en formato GGUF de un modelo de generacion de texto de aproximadamente 35.000 millones de parametros, publicada por el usuario adubrou bajo licencia Apache 2.0. El repositorio se presenta como una version adaptada al ecosistema GGUF, lo que permite su ejecucion con motores de inferencia orientados a CPU y GPU de consumo como llama.cpp u Ollama, a diferencia de los pesos originales en safetensors. La model card no documenta la arquitectura interna, el proceso de entrenamiento ni los datos utilizados, por lo que la informacion tecnica disponible es muy limitada.

El modelo declara soporte para frances e ingles, y los tags incluyen la etiqueta "conçu-en-france" (disenado en Francia), lo que sugiere un origen frances del desarrollo, aunque no se especifica la organizacion responsable ni el linaje del modelo base. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el acceso esta restringido (gated), requiriendo aceptar condiciones en Hugging Face antes de poder descargar los pesos.

La relevancia de esta ficha es limitada por la escasez de datos publicados: no hay benchmarks, no hay especificaciones de contexto y no se detalla la composicion del dataset de entrenamiento. Se recomienda precaucion antes de evaluar su uso en produccion, dado que no existe documentacion tecnica verificable mas alla de los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | aproximadamente 35B (inferido del nombre; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no especificadas) |
| Idiomas soportados | frances (fr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la model card ni en los metadatos del repositorio. El nombre sugiere un transformer de aproximadamente 35.000 millones de parametros, pero no se confirma si se trata de un modelo denso o de una mezcla de expertos (MoE), ni se detalla el numero de capas, dimensiones ocultas o mecanismo de atencion.

Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, la existencia de fases de RLHF, DPO o ajuste por instrucciones, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Toda esta seccion debe considerarse no disponible a efectos practicos.

## Capacidades

- Generacion de texto en frances e ingles, segun los idiomas declarados en los metadatos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de vision, audio ni modo de razonamiento extendido (thinking mode).
- No se documentan capacidades especificas de generacion de codigo o matematicas mas alla de lo esperable en un modelo de texto generico de su tamano.
- La unica capacidad verificable es la generacion de texto en los dos idiomas indicados.

## Casos de uso

- Generacion de texto en frances para contenidos editoriales: el modelo declara soporte nativo de frances, por lo que podria emplearse en la redaccion de borradores, resumenes o parafraseo en ese idioma, siempre que se valide la calidad con pruebas propias dado que no hay benchmarks publicados.
- Traduccion frances-ingles y ingles-frances: al cubrir ambos idiomas, es plausible su uso en tareas de traduccion, aunque la ausencia de evaluaciones publicadas obliga a medir la calidad antes de integrarlo en un pipeline.
- Prototipado local con llama.cpp u Ollama: al distribuirse en GGUF, permite experimentar en estaciones de trabajo sin GPU de datacenter, lo que facilita pruebas de concepto y evaluacion interna.
- Generacion aumentada por recuperacion (RAG) en entornos francofonos: podria integrarse como generador en un pipeline RAG, pero la longitud de contexto no documentada impide planificar el troceado de documentos con garantias.
- Asistencia conversacional en frances para herramientas internas: su tamano de 35B permite respuestas mas elaboradas que modelos de 7B, aunque la falta de datos sobre ajuste por instrucciones hace necesaria una evaluacion previa de seguimiento de instrucciones.
- Investigacion sobre cuantizacion GGUF: el repositorio puede servir para estudiar el comportamiento de un modelo de 35B cuantizado en hardware de consumo, comparando calidad frente a los pesos originales si estuvieran disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo denso de 35B, una cuantizacion Q4 requiere del orden de 20-22 GB de VRAM, una Q8 del orden de 37-38 GB y FP16 del orden de 70 GB; estas cifras son estimaciones genericas y no estan confirmadas para este modelo concreto.
- GPU recomendadas: no especificadas por el autor. Para cuantizaciones de 4 bits, una RTX 4090 (24 GB) podria ser suficiente si el modelo es denso y la cuantizacion es agresiva; para cuantizaciones mayores se requeririan A100 40/80 GB o H100.
- Compatibilidad con GPU de consumo: probable en cuantizaciones de 4 bits en GPUs de 24 GB, no confirmado.
- Opciones de despliegue: llama.cpp, Ollama y otros motores compatibles con GGUF; vLLM y TGI no son la via natural para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no identifica el modelo base ni permite establecer comparaciones fiables con alternativas de la misma categoria. Cualquier comparacion con modelos de 30-35B ampliamente documentados (por ejemplo, familias tipo Mixtral, Qwen o Llama de tamano similar) seria especulativa y no se incluye.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no se detalla arquitectura, contexto, datos de entrenamiento ni proceso de alineacion, lo que impide evaluar riesgos de sesgo y alucinacion con fundamento.
- Riesgo de alucinacion desconocido: sin benchmarks ni evaluaciones publicadas, no hay evidencia sobre la fiabilidad factual del modelo.
- Cobertura limitada de idiomas: solo se declaran frances e ingles; el rendimiento en castellano no esta garantizado.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas que requieran ventanas largas.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que anade friccion a la descarga y al despliegue automatizado.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero al no conocerse el linaje del modelo base no se puede descartar que existan obligaciones adicionales derivadas de los pesos originales; conviene verificar la procedencia antes de un uso comercial.
- Repositorio sin traccion: 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.
- Fecha de creacion futura en los metadatos (2026-12-10), lo que sugiere posible error de publicacion o manipulacion de los campos; conviene tratar los metadatos con escepticismo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/adubrou/bird-35b-v3-gguf
