# DivyumKinger/resume-jd-extractor-gguf

## Resumen

`DivyumKinger/resume-jd-extractor-gguf` es un modelo publicado por el usuario DivyumKinger en Hugging Face, distribuido en formato GGUF y orientado, segun su nombre y etiquetas, a la extraccion de informacion de curriculos y descripciones de puesto (resume y job description). El repositorio tiene un tamano aproximado de 0,4 GB y declara 494.032.768 parametros en los metadatos del Hub, lo que lo situa en la categoria de modelos ligeros ejecutables en hardware de consumo.

El modelo se publica con la etiqueta `conversational` y `endpoints_compatible`, y su model card practicamente no contiene informacion tecnica: solo una linea de licencia declarada como `unknown`. No hay detalles sobre arquitectura base, datos de entrenamiento, idiomas ni proceso de cuantizacion. Esto limita seriamente cualquier evaluacion rigurosa y obliga a tratar esta ficha como una referencia preliminar de disponibilidad, no como una validacion de calidad.

Su relevancia es principalmente practica: un modelo de ~494 millones de parametros en GGUF puede desplegarse en CPU o en GPU de consumo con llama.cpp u Ollama para tareas de extraccion estructurada en pipelines de seleccion de personal. Sin embargo, la ausencia de documentacion, licencia definida y benchmarks impide recomendarlo para produccion sin una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre no indica arquitectura; los metadatos solo confirman formato GGUF) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo esta en formato GGUF; no se detallan los niveles disponibles) |
| Idiomas soportados | no disponible |
| Licencia | unknown |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No hay informacion en la model card sobre la arquitectura del modelo base. El unico dato objetivo es el recuento de parametros en los metadatos del Hub (494.032.768) y el formato de distribucion GGUF, propio de cuantizacion para inferencia local con llama.cpp y ecosistemas compatibles. El tamano del repositorio (0,4 GB) es coherente con una cuantizacion de baja precision (en torno a 4 bits) de un modelo de ~0,5 mil millones de parametros.

Tampoco se documentan datos de entrenamiento, numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO, SFT) ni innovaciones tecnicas. La etiqueta `conversational` sugiere que el modelo esta preparado para mantener turnos de conversacion, probablemente mediante una plantilla de chat, pero no se publica ninguna plantilla ni especificacion de formato de prompt. No consta que exista un proceso de ajuste especifico documentado para extraccion de curriculos o descripciones de puesto mas alla de lo que sugiere el nombre del repositorio.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` indica soporte para intercambio de mensajes en formato chat, aunque no se documenta la plantilla ni el numero de turnos.
- Extraccion de informacion estructurada de curriculos y descripciones de puesto: es el proposito declarado en el nombre del modelo, pero no hay ejemplos, esquemas de salida ni evaluaciones que lo confirmen.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que el formato sigue las convenciones esperadas por los endpoints de Hugging Face.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidades especiales (modo de razonamiento, vision, audio): no disponible.

## Casos de uso

Los casos siguientes son aplicaciones plausibles derivadas del nombre, el tamano y el formato del modelo, pero deben validarse experimentalmente antes de su adopcion:

- Extraccion de campos estructurados de curriculos en un ATS: el modelo podria convertir texto libre de un CV en un JSON con nombre, experiencia, formacion y habilidades, ejecutandose en local con llama.cpp sin enviar datos personales a terceros.
- Normalizacion de descripciones de puesto: permitiria transformar ofertas de empleo heterogeneas en un esquema comun (sector, seniority, requisitos, ubicacion) para alimentar motores de busqueda o matching dentro de un portal de empleo.
- Clasificacion y criba inicial de candidaturas: con ~0,5 mil millones de parametros y cuantizacion GGUF, podria puntuar preliminarmente candidatos frente a una oferta en lotes nocturnos sobre CPU, reservando modelos mayores para revisiones criticas.
- Soporte en pipelines de recursos humanos con requisitos de confidencialidad: al ejecutarse en hardware propio, encaja en entornos con RGPD estricto donde no se permite enviar CV a APIs externas.
- Generacion de preguntas de entrevista: a partir de la oferta y el curriculo, el modelo podria proponer cuestiones tecnicas por turnos si se le proporciona una plantilla de chat que no se ha documentado.
- Prototipado rapido de asistentes conversacionales sectoriales: su tamano reducido permite pruebas en portatiles con Ollama o llama.cpp para iterar prompts antes de migrar a un modelo mayor.
- Rellenado de formularios internos: dado un texto de candidatura, el modelo podria completar campos predefinidos en formularios internos de RRHH, siempre con validacion humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No consta ninguna evaluacion de MMLU, HumanEval, GSM8K, ni metricas especificas de extraccion de entidades sobre curriculos o descripciones de puesto. Tampoco se han publicado resultados de perplexidad, latencia o throughput.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,4 GB, lo que corresponde a una cuantizacion de ~4 bits de un modelo de 494 millones de parametros. La inferencia deberia caber en menos de 1 GB de VRAM o RAM, aunque no se acepta oficialmente ninguna cifra.
- GPU compatibles: cualquier GPU con al menos 1-2 GB de VRAM libre deberia poder ejecutarlo; no se publican pruebas con modelos concretos como A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas NVIDIA GTX/RTX con poca VRAM, y muy probablemente en CPU mediante llama.cpp, pero es una estimacion no verificada por el autor.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y el servidor embebido de llama.cpp son compatibles por el formato GGUF; la compatibilidad con vLLM o TGI no se garantiza y no esta documentada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de arquitectura del modelo, por lo que la comparativa se limita a parametros y disponibilidad.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| DivyumKinger/resume-jd-extractor-gguf | 494 M | no disponible | unknown | GGUF | no disponible |
| Modelos small de extraccion de entidades (familia ~500 M, p. ej. Qwen2.5-0.5B-Instruct) | 0,5 M | 32.768 tokens (segun documentacion publica del modelo base) | Apache o similar | GGUF, safetensors | MMLU bajo, util en tareas acotadas |
| Modelos de 3-8 B orientados a chat | 3-8 B | 8.192 - 128.000 tokens | variable | GGUF, safetensors | mayor calidad general, mas recursos |

Los datos de los modelos comparables deben consultarse en sus propias fichas; no se dispone de comparativas publicadas en el repositorio evaluado.

## Limitaciones y advertencias

- Licencia `unknown`: sin licencia definida no hay permiso claro para uso comercial, redistribucion ni modificacion. Es un bloqueo importante para cualquier despliegue serio.
- Ausencia total de documentacion: no se especifica arquitectura, titulo base, contexto, idiomas, plantilla de chat ni formato de salida esperado.
- Riesgo de alucinacion no cuantificado: al ser un modelo de ~494 M de parametros y sin evaluaciones publicadas, es probable una tasa alta de errores en extraccion de campos, especialmente con textos largos o no ingleses.
- Limitaciones de contexto: no se informa la longitud maxima; los curriculos y descripciones largas podrian truncarse de forma impredecible.
- Idiomas: no se declaran idiomas soportados, por lo que el comportamiento en castellano no esta garantizado.
- Datos personales: aunque se pueda ejecutar en local, no hay garantia sobre sesgos, memorizacion de datos de entrenamiento ni cumplimiento de normativa de proteccion de datos.
- No hay ejemplos de prompts ni de salida esperada: la integracion requiere ingenieria de prompt y evaluacion manual.
- Ausencia de pruebas de seguridad, red teaming o evaluaciones de robustez.
- Datos de popularidad nulos: 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto sin revision comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DivyumKinger/resume-jd-extractor-gguf
- No se ha encontrado ningun otro enlace (paper, blog, demo, repositorio de codigo) en la busqueda web disponible.
