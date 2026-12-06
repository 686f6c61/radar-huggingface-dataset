# infosave/Qwen4-35B-A3B-1C-cmf

## Resumen

Qwen4-35B-A3B-1C-cmf es un ajuste fino del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario infosave. Su objetivo es dotar al modelo de un "skill" (habilidad) especializado en el lenguaje de consultas de 1C:Empresa 8, un ERP ampliamente usado en Rusia y el espacio postsovietico. El ajuste no modifica los pesos del modelo base ni el enrutador de expertos: anade un conjunto de multiplicadores (5,26 millones, uno por cada neurona de cada experto en las 40 capas) que ocupan solo 22 MB y se integran en los pesos existentes mediante el metodo DTG-MA implementado en la herramienta cortiq.

El modelo es un MoE (mixture of experts) con 256 expertos por capa, de los cuales 8 se activan por token, y una ventana de contexto no especificada en la informacion disponible. Los idiomas declarados son ruso, ingles y chino. La licencia es Apache 2.0 y los pesos se distribuyen en formato propietario CMF (Cortiq Model Format), no en safetensors ni GGUF.

La relevancia de este modelo radica en su enfoque de especializacion extrema: en lugar de reentrenar el modelo completo, aplica un ajuste de bajo rango sobre las activaciones de los expertos, logrando pasar de un 28,8 % de respuestas completamente correctas en el conjunto de validacion a un 99,0 %, con una perplejidad que cae de 3,786 a 1,010. El repositorio ocupa 229,7 GB, aunque los archivos CMF individuales pesan entre 26 y 56,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), 256 expertos por capa, 8 activos por token, 40 capas |
| Parametros totales | 35B (segun el nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4tp (31,4 GB), q2tp (26,0 GB), q8_2f (56,5 GB) en formato CMF |
| Idiomas soportados | ruso, ingles, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (Cortiq Model Format), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos: 256 expertos por capa, de los cuales 8 se activan por token, distribuidos en 40 capas. El ajuste fino no modifica los pesos del modelo base ni el enrutador de expertos. En su lugar, anade un skill de 22 MB compuesto por 5,26 millones de multiplicadores, uno por cada neurona de cada experto en todas las capas. Estos multiplicadores se integran directamente en los pesos existentes mediante el metodo DTG-MA, implementado en la herramienta cortiq (repositorio github.com/infosave2007/cmf).

Los datos de entrenamiento consisten en un dataset de consultas 1C con taxonomia etiquetada, proporcionado por Andrey Druzd. El skill se entreno con un system prompt especifico (incluido en el repositorio como system_prompt.txt) y sin modo de razonamiento (no-think). No se especifica el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es el enfoque de ajuste sobre expertos individuales sin reentrenamiento completo, lo que permite especializar el modelo con un coste computacional y de almacenamiento minimo (22 MB frente a los 35B parametros del modelo base).

## Capacidades

- Generacion de consultas en el lenguaje de 1C:Empresa 8 a partir de un esquema de metadatos proporcionado en el mensaje del usuario (objetos, campos, tablas virtuales).
- Explicacion de la solucion: el modelo devuelve secciones estructuradas de "Consulta", "Parametros" (con tipos) y "Por que asi" (justificacion).
- Generacion de codigo especializado en el dominio 1C, incluyendo consultas con tablas temporales, subconsultas, agregaciones, totales y funciones como ESNULL (ЕСТЬNULL).
- Soporte de conversaciones multi-turno (se mencionan "dialogos" en la evaluacion).
- Capacidades multilingues en ruso, ingles y chino (segun los metadatos del modelo).
- No se menciona soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- El modelo se usa sin modo de razonamiento (flag --no-think) y con decodificacion greedy.

## Casos de uso

- Generacion automatica de consultas 1C en herramientas de BI: el modelo recibe el esquema de metadatos de un registro de acumulacion o un catalogo y devuelve una consulta valida para extraer datos de ventas, stocks o movimientos, con explicacion de la logica.
- Asistencia a desarrolladores 1C: integrado en un IDE o chatbot interno, el modelo sugiere consultas para informes personalizados y explica por que usa determinadas construcciones (tablas virtuales, parametros, totales).
- Migracion y auditoria de consultas existentes: el modelo puede reescribir consultas mal formadas (por ejemplo, con construcciones inexistentes como "PO ITOGI PO ... PERIODAMI") y justificar la correccion.
- Formacion de nuevos desarrolladores: el modelo genera ejemplos de consultas con explicaciones paso a paso, util para documentacion interna o cursos sobre el lenguaje de consultas 1C.
- Automatizacion de informes periodicos: dado un esquema de metadatos y una pregunta de negocio ("ventas por contraparte y trimestre"), el modelo produce la consulta con agrupaciones y ordenaciones correctas.
- Validacion de consultas en pipelines de CI: el modelo puede actuar como revisor automatico que detecta construcciones invalidas en consultas 1C antes de desplegarlas en produccion.
- Generacion de consultas con totales y subtotales: aunque en el ejemplo 5 el modelo con skill fallo en un caso concreto (uso de "ITOGI PO" en lugar de "OBSHIE"), en los demas casos resuelve correctamente agregaciones y totales.

## Benchmarks y rendimiento

Los resultados se presentan sobre 192 dialogos de validacion (held-out) del dataset de consultas 1C. "Respuesta completamente correcta" significa que, con el prefijo de referencia, el modelo coloca el token de referencia en primer lugar en cada posicion de la respuesta.

| Metrica | Base q4tp | Con skill q4tp | Base q2tp | Con skill q2tp | Base q8_2f | Con skill q8_2f |
|---|---|---|---|---|---|---|
| Respuesta completa correcta (media por tipo de tarea) | 28,8 % | 99,0 % | 19,1 % | 99,0 % | 27,6 % | 97,3 % |
| Respuesta completa correcta (todos los dialogos) | 40,1 % | 98,6 % | no disponible | no disponible | no disponible | no disponible |
| Tokens de respuesta correctos | 77,4 % | 99,7 % | 73,5 % | 99,6 % | 77,7 % | 99,8 % |
| Pares correcto/incorrecto: el correcto es mas probable | 13,0 % | 99,4 % | no disponible | no disponible | no disponible | no disponible |
| Perplejidad de la respuesta de referencia | 3,786 | 1,010 | 4,592 | 1,016 | 3,668 | 1,009 |

En la evaluacion cualitativa de 6 tareas fuera del dataset, el modelo base fallo en 3 de 6 (tareas 2, 4 y 5) y acerto 3; el modelo con skill acerto 4 de 6 (fallo en la tarea 5 por usar "ITOGI PO" en lugar de "OBSHIE" y en la tarea 4 por omitir un punto y coma entre consultas del paquete).

## Requisitos de hardware

- VRAM estimada: los expertos ocupan 15,7 GiB en la GPU para el archivo q4tp y 10,7 GiB para el q2tp, segun la model card.
- GPU recomendadas: RTX PRO 6000 (probado, 197 tok/s con q4tp y 322 tok/s con la cabeza de borrador MTP). No se especifican otras GPU en la informacion disponible.
- Cabe en GPU de consumo: no se confirma explicitamente, pero el archivo q2tp con 10,7 GiB de expertos podria caber en GPUs con 12-16 GB de VRAM, aunque no se detalla en la model card.
- Opciones de despliegue: cortiq (CLI y libreria), con soporte para CUDA, CPU, Vulkan y Apple Metal. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 197 tok/s (q4tp) y 194 tok/s (q2tp) en RTX PRO 6000 sin cabeza de borrador; 322 tok/s (q4tp) y 313 tok/s (q2tp) con la cabeza de borrador MTP (archivo .mtp.cmf adicional).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-1C-cmf | 35B totales / 3B activos (MoE) | no disponible | Lenguaje de consultas 1C | Apache 2.0 | CMF (cortiq) |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos (MoE) | no disponible | Generico | Apache 2.0 | safetensors (presumiblemente) |
| Alternativas especializadas en 1C | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos especializados en el lenguaje de consultas 1C en la informacion proporcionada. La comparativa mas directa es con el modelo base Qwen4-35B-A3B, que sin el skill obtiene un 28,8 % de respuestas completamente correctas frente al 99,0 % del modelo ajustado.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en el lenguaje de consultas de 1C:Empresa 8; su rendimiento en tareas generales de generacion de texto o codigo no se ha evaluado en la informacion disponible.
- Requiere un system prompt especifico (system_prompt.txt) y ejecucion sin modo de razonamiento (--no-think) para funcionar correctamente; su uso fuera de estas condiciones puede degradar los resultados.
- El formato de pesos es CMF, propietario de la herramienta cortiq, lo que limita su uso a ese ecosistema y requiere instalar cortiq-cli (version 0.9.29 o superior).
- El repositorio ocupa 229,7 GB, aunque los archivos individuales son mas pequenos (26-56,5 GB); el espacio en disco necesario para descargar y ejecutar es considerable.
- En la evaluacion cualitativa, el modelo con skill fallo en 1 de 6 tareas (tarea 5: uso de "ITOGI PO" en lugar de "OBSHIE" para totales generales) y en la tarea 4 omitio un punto y coma entre consultas de un paquete.
- No se han publicado datos sobre sesgos, riesgo de alucinacion en dominios fuera de 1C, ni limitaciones de contexto o idioma mas alla de los idiomas declarados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener sus propias condiciones que se deben verificar.
- El modelo no ha sido probado en produccion con 1C real; los ejemplos fueron verificados por lectura, no ejecutados en 1C.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Qwen4-35B-A3B-1C-cmf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de cortiq (herramienta de despliegue): https://github.com/infosave2007/cmf
- Pagina de releases de cortiq: https://github.com/infosave2007/cmf/releases
- Archivos base del modelo (sin skill): https://huggingface.co/infosave/Qwen4-35B-A3B-cmf
- Ejemplos de tareas: ejemplos/task1.txt, examples/task2.txt (dentro del repositorio de Hugging Face)
- System prompt: system_prompt.txt (dentro del repositorio de Hugging Face)
