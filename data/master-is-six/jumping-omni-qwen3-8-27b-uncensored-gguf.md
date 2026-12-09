# master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF

## Resumen

Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF es una cuantizacion en formato GGUF del modelo multimodal master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored, un modelo de 27.320.697.856 parametros (aproximadamente 27,3 mil millones) derivado de la familia Qwen3.8 y sometido a un proceso de "abliteration" (eliminacion de mecanismos de rechazo) y post-entrenamiento en multiples etapas. El autor, master-is-six, publica esta version calibrada con imatrix pensada para ejecutarse integramente en VRAM en GPU de consumo, desde una RTX 3060 de 12 GB hasta una RTX 5090 de 32 GB, asi como en Macs con Apple Silicon de 24 GB.

El modelo es de tipo image-text-to-text, es decir, acepta entradas de imagen y texto y genera texto, lo que lo situa en la categoria de modelos multimodales conversacionales. La model card lo orienta explicitamente a codigo, roleplay y uso conversacional sin censura, con soporte declarado de tool calling. La licencia es Apache 2.0, lo que permite uso comercial segun los terminos de dicha licencia.

La relevancia de esta ficha radica en que se trata de una publicacion con cero descargas y cero likes en el momento de la consulta, creada el 9 de diciembre de 2026, por lo que la informacion disponible es limitada y proviene casi exclusivamente de la model card del autor. Los datos de arquitectura interna, composicion del dataset de entrenamiento y detalles del proceso de post-entrenamiento no estan documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de la familia Qwen3.8, multimodal image-text-to-text) |
| Parametros totales | 27.320.697.856 (aproximadamente 27,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0, ademas de proyector multimodal mmproj en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero imatrix para calibracion y mmproj separado para vision) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base. Por la nomenclatura y el pipeline declarado (image-text-to-text), se trata de un transformer multimodal con un proyector de vision separado, empaquetado en el fichero mmproj-Jumping-Omni-Qwen3.8-27B-Uncensored-F16.gguf de 0,86 GiB. El modelo base es master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored, que a su vez deriva de la familia Qwen3.8, aunque no se documenta el checkpoint original exacto ni la configuracion de capas, atencion o cabezas.

El proceso de entrenamiento descrito en la model card consiste en una "abliteration de baja distorsion optimizada" seguida de un "post-entrenamiento completo en multiples etapas". No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o similares. La cuantizacion GGUF se ha calibrado con un fichero imatrix (0,02 GiB), lo que sugiere el uso de llama.cpp con calibracion por importancia para reducir la perdida de calidad en las cuantizaciones bajas. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a roleplay segun la model card.
- Generacion y asistencia en codigo, con resultados declarados en HumanEval y HumanEval+.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), con proyector de vision en F16.
- Soporte de tool calling / function calling, con una prueba declarada de llamadas a herramientas en JSON sobre casos no vistos.
- Comportamiento "uncensored": el proceso de abliteration busca eliminar rechazos, con una prueba declarada de 0 rechazos sobre 12 casos.
- Capacidades multilingues: no disponibles (no se documentan idiomas soportados).
- No se documenta modo de razonamiento explicito; la model card menciona la opcion de desactivar el razonamiento en las pruebas ("--reasoning off"), lo que sugiere la presencia de etiquetas think en el modelo base, aunque no se detalla su funcionamiento.

## Casos de uso

- Generacion de codigo en produccion: el modelo declara un 93,3 % en HumanEval y 89,0 % en HumanEval+, y soporta tool calling, por lo que puede integrarse en pipelines de CI/CD para autocompletar funciones, generar tests o resolver issues acotados con validacion posterior.
- Asistente de programacion en local: al caber en GPU de consumo en cuantizaciones IQ4_XS o Q4_K_M, permite desplegar un asistente de codigo sin conexion en estaciones de trabajo con RTX 4070, 4080 o 3060, manteniendo el codigo fuera de servicios externos.
- Roleplay y escritura creativa: la model card incluye una metrica de "RP Anti-Slop Cliché Hits" (2 a 1), lo que indica un esfuerzo por reducir cliches en la generacion creativa; adecuado para narrativa interactiva y personajes conversacionales.
- Automatizacion de agentes con llamadas a herramientas: la prueba de tool calling en JSON sobre casos no vistos (10/10) sugiere uso en orquestadores de agentes que necesitan emitir llamadas estructuradas a APIs, con validacion del esquema en el cliente.
- Procesamiento de documentos con imagen: al aceptar entrada image-text-to-text, puede emplearse para extraer informacion de capturas, diagramas o formularios y devolver texto estructurado, siempre con verificacion humana dado el riesgo de alucinacion.
- Despliegue en Apple Silicon: la model card indica compatibilidad con Macs de 24 GB de memoria unificada, lo que permite prototipado y demos locales en portatiles sin GPU dedicada.
- Experimentacion en investigacion sobre alineacion y rechazo: el modelo sirve como caso de estudio de abliteration y de sus efectos sobre la tasa de rechazo y la calidad en tareas estandar.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de la model card del autor, medidos en cuantizacion Q8_0 y con el razonamiento desactivado ("--reasoning off"). Se presentan como comparacion entre el modelo base y esta version, no frente a modelos de terceros.

| Benchmark | Modelo base | Esta version (Q8_0) |
|---|---|---|
| Refusal-12 (tasa de rechazo) | 0/12 | 0/12 |
| Unseen Tool-Call JSON | 8/10 (80,0 %) | 10/10 (100,0 %) |
| RP Anti-Slop Cliché Hits | 2 | 1 |
| HumanEval | 92,7 % | 93,3 % |
| HumanEval+ | 90,2 % | 89,0 % |

No se han publicado resultados de MMLU, GSM8K ni otros benchmarks estandar en la informacion disponible. Los datos anteriores no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia segun el fichero GGUF: IQ3_M ocupa 12,08 GiB; IQ4_XS, 14,48 GiB; Q4_K_M, 15,84 GiB; Q5_K_M, 18,29 GiB; Q8_0, 27,05 GiB. A estas cifras hay que sumar el proyector de vision mmproj F16 (0,86 GiB) y la memoria para el contexto KV.
- GPU recomendadas segun el autor: RTX 4090 y RTX 5090 (24-32 GB) para ejecucion integra en VRAM; RTX 5070 Ti y RTX 4080 (16 GB) para cuantizaciones IQ4_XS o Q4_K_M; RTX 4070 y RTX 3060 (12 GB) para IQ3_M.
- Cabe en GPU de consumo: si, en todas las tarjetas citadas con la cuantizacion adecuada. Tambien en Macs con Apple Silicon de 24 GB de memoria unificada.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio) por el formato GGUF; el tag endpoints_compatible sugiere compatibilidad con APIs de tipo OpenAI. No se documenta soporte de vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles. La model card no aporta mediciones de tokens por segundo.
- Nota: el fichero Q6_K aparece listado con un tamano de 0,01 GiB, lo que es inconsistente con una cuantizacion Q6_K de un modelo de 27B; conviene verificar su integridad antes de usarlo.

## Comparativa con modelos similares

No se dispone de datos verificables de modelos comparables en la informacion proporcionada. La model card no incluye comparaciones con alternativas de la misma categoria, y los benchmarks declarados solo se comparan contra el propio modelo base. Por tanto, la comparativa se marca como no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF | 27,3 mil millones | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Publicacion sin traccion: cero descargas y cero likes en el momento de la consulta, sin validacion independiente de los benchmarks declarados.
- Proceso de abliteration: la eliminacion de rechazos puede aumentar la probabilidad de generar contenido inapropiado, ofensivo o inseguro, y degradar la utilidad en tareas que requieren negarse a peticiones daninas. No hay evaluaciones de seguridad publicadas.
- Riesgo de alucinacion: no cuantificado; como en cualquier modelo de este tamano, la generacion de codigo y de llamadas a herramientas debe validarse antes de ejecutarse en produccion.
- Idiomas: no se documentan los idiomas soportados, por lo que el rendimiento fuera del ingles es incierto.
- Contexto: no se especifica la longitud de ventana, lo que impide planificar casos de uso con documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el origen de los datos de entrenamiento ni sobre posibles obligaciones adicionales derivadas del modelo base.
- Integridad de ficheros: el Q6_K listado con 0,01 GiB es sospechoso; verificar con SHA256SUMS.txt antes de descargar y usar.
- Fecha de creacion futura (diciembre de 2026) y ausencia de documentacion tecnica detallada: tratar los datos de la model card como afirmaciones del autor, no como hechos verificados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
