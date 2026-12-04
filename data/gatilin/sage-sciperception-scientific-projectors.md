# gatilin/sage-sciperception-scientific-projectors

## Resumen

Sage SciPerception scientific projectors es un paquete de componentes extraidos del modelo multimodal internlm/Sage-SciPerception, publicado por el usuario gatilin en Hugging Face. No se trata de un modelo completo, sino de la preservacion de los nueve checkpoints de proyeccion (projectors) liberados por separado junto con sus ficheros de configuracion, en la revision `f37ae2ae98467b3b6d377e1fe2c8926e34f18b5b` del repositorio original. Cada proyector es un mapeo especifico de tarea que transforma caracteristicas de entrada cientifica al espacio de embeddings de un modelo de lenguaje.

Los proyectores cubren nueve dominios cientificos: estructuras cristalinas, ADN, ECG, EEG, secuencias de proteinas, estructuras de proteinas, ARN, espectros y difraccion de rayos X. Segun la model card, no son codificadores de vision ni modelos de difusion, sino modulos de adaptacion entre un codificador cientifico (no incluido) y un modelo de lenguaje GLM compatible (tampoco incluido). El paquete conserva el cargador original, el codigo de arquitectura, el indice raiz, las configuraciones de tarea y la licencia Apache-2.0.

Su relevancia es fundamentalmente de preservacion e integridad: el autor verifico cada fichero de pesos completo contra el SHA-256 del LFS de origen (documentado en `provenance.json`) y confirmo que cada proyector carga estrictamente con el cargador original y produce salidas finitas con entradas sinteticas FP32 en CPU (documentado en `validation.json`). Es un recurso util para quien quiera reutilizar los proyectores sin depender del repositorio upstream, pero no permite inferencia de extremo a extremo por si solo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyectores especificos de tarea sobre modelo base multimodal internlm/Sage-SciPerception (arquitectura exacta no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en FP32 verificados en validacion) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (ficheros de pesos completos verificados por SHA-256; el repo ocupa 0,2 GB) |

## Arquitectura y entrenamiento

El paquete contiene nueve proyectores independientes, cada uno con su configuracion y dependencias fijadas, que mapean caracteristicas de un dominio cientifico concreto al espacio de embeddings de un modelo de lenguaje GLM. La model card no detalla la arquitectura interna de los proyectores ni el proceso de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO). Lo que si se documenta es que cada configuracion especifica sus dependencias y el modelo base fijado, y que los proyectores no son codificadores de vision ni modelos de difusion.

La innovacion destacable es de ingenieria y trazabilidad: la verificacion criptografica de cada fichero de pesos contra el LFS de origen y la validacion de carga estricta con el cargador original, generando salidas finitas para entradas sinteticas en CPU. No se probaron codificadores cientificos reales, el modelo de lenguaje GLM correspondiente, el preprocesado de caracteristicas ni la precision de tarea de extremo a extremo.

## Capacidades

- Proyeccion de caracteristicas de estructuras cristalinas al espacio de embeddings del modelo de lenguaje.
- Proyeccion de secuencias de ADN.
- Proyeccion de senales ECG.
- Proyeccion de senales EEG.
- Proyeccion de secuencias de proteinas.
- Proyeccion de estructuras de proteinas.
- Proyeccion de secuencias de ARN.
- Proyeccion de espectros.
- Proyeccion de datos de difraccion de rayos X.
- Carga mediante `load_projector.load_projector(local_component_directory)`.
- No incluye generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues por si mismo: depende del modelo de lenguaje GLM compatible y del codificador cientifico, que no forman parte del paquete.

## Casos de uso

- Preservacion de componentes: archivar los nueve proyectores con verificacion SHA-256 para garantizar reproducibilidad aunque el repositorio upstream cambie o se retire.
- Reutilizacion en pipelines cientificos: cargar el proyector del dominio correspondiente (por ejemplo, proteinas o espectros) e integrarlo con el codificador cientifico y el modelo GLM para construir un sistema multimodal de analisis.
- Investigacion en adaptadores multimodales: estudiar como se mapean caracteristicas de dominios cientificos heterogeneos al espacio de embeddings de un LLM.
- Desarrollo de asistentes cientificos: usar los proyectores como puente entre datos experimentales (ECG, EEG, difraccion) y un modelo de lenguaje para generar descripciones o responder preguntas sobre esos datos.
- Auditoria y validacion: emplear `provenance.json` y `validation.json` como base para verificar integridad en entornos regulados o de investigacion reproducible.
- Prototipado con entradas sinteticas: aprovechar la validacion en CPU FP32 para pruebas de integracion del cargador antes de disponer de datos cientificos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion documentada es la carga estricta de cada proyector con el cargador original y la produccion de salidas finitas para entradas sinteticas FP32 en CPU, sin evaluacion de precision de tarea ni comparacion con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio completo ocupa 0,2 GB, por lo que el conjunto de proyectores es ligero, pero la inferencia real requiere ademas el codificador cientifico y el modelo GLM compatible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; la validacion documentada se realizo en CPU con FP32.
- Opciones de despliegue: carga mediante `load_projector.load_projector(local_component_directory)`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatilin/sage-sciperception-scientific-projectors | Paquete de proyectores extraidos | no disponible | no disponible | Apache-2.0 | Hugging Face (28 descargas) |
| internlm/Sage-SciPerception | Modelo multimodal completo de origen | no disponible | no disponible | Apache-2.0 (segun model card) | Hugging Face |
| Otros proyectores cientificos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el codificador cientifico correspondiente y el modelo de lenguaje GLM compatible no puede realizar inferencia de extremo a extremo.
- La validacion se limita a entradas sinteticas FP32 en CPU; no se probaron datos cientificos reales ni precision de tarea.
- No se documentan sesgos conocidos, pero al no haberse evaluado con datos reales no puede descartarse un comportamiento degradado en dominios especificos.
- Riesgo de alucinacion: no evaluado; depende del modelo de lenguaje GLM que se conecte aguas abajo.
- Idiomas soportados no disponibles; el paquete no incluye capacidades linguisticas propias.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y de las dependencias fijadas en cada configuracion.
- Para produccion es imprescindible validar con datos reales y con el stack completo (codificador, preprocesado y LLM) antes de desplegar.
- El repositorio tiene muy poca traccion (28 descargas, 0 likes) y fue creado y actualizado el mismo dia, lo que limita la evidencia de uso en la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gatilin/sage-sciperception-scientific-projectors
- Modelo base upstream: https://huggingface.co/internlm/Sage-SciPerception
- Revision de origen: `f37ae2ae98467b3b6d377e1fe2c8926e34f18b5b` (referenciada en la model card)
- Ficheros de procedencia y validacion: `provenance.json` y `validation.json` dentro del repositorio
