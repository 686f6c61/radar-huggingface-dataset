# mradermacher/Qwen3.8-27B-Fable-5-Coding-Distilled-i1-GGUF

## Resumen

Qwen3.8-27B-Fable-5-Coding-Distilled-i1-GGUF es una cuantizacion en formato GGUF del modelo khazarai/Qwen3.8-27B-Fable-5-Coding-Distilled, un modelo de 27.320.697.856 parametros (aproximadamente 27,3 mil millones) especializado en generacion de codigo, depuracion y flujos de trabajo agenticos. El autor de esta version cuantizada es mradermacher, un conocido publicador de cuantizaciones GGUF para la comunidad de inferencia local, y el modelo base fue entrenado a partir de trazas de codigo y depuracion del dataset DSFFGFG456/fable-5-coding-and-debugging-traces.

El modelo se presenta como un modelo destilado con capacidades de razonamiento y codigo agentico, orientado a tareas de programacion multi-paso. La model card indica que se trata de un modelo de vision, con ficheros mmproj disponibles en el repositorio estatico del mismo autor. La licencia es Apache 2.0, lo que facilita su uso comercial y su integracion en productos derivados. Esta cuantizacion concreta emplea cuantizaciones ponderadas con imatrix, lo que suele mejorar la calidad respecto a cuantizaciones estaticas equivalentes en tamano.

La relevancia de esta ficha radica en que permite desplegar un modelo de 27B en hardware de consumo mediante cuantizaciones de 4 bits (entorno a 16-17 GB), manteniendo un enfoque especifico en codigo y razonamiento. El repositorio ocupa 311,6 GB e incluye un amplio abanico de cuantizaciones desde IQ1_S hasta Q6_K, lo que cubre desde escenarios de memoria muy limitada hasta despliegues de mayor fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, segun tags de transformers) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, Q3_K_S, IQ3_S, IQ3_XS, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K, imatrix |
| Idiomas soportados | en (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones ponderadas con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la informacion proporcionada. El modelo base se distribuye a traves de la libreria transformers y la model card lo etiqueta como modelo de vision, lo que sugiere la presencia de un componente multimodal (proyector mmproj en la version GGUF estatica). Los tags indican que es un modelo destilado ("distilled") y que se ha entrenado con el dataset DSFFGFG456/fable-5-coding-and-debugging-traces, orientado a trazas de codigo y depuracion. Tambien aparece el tag "unsloth", lo que sugiere que el entrenamiento o el ajuste fino pudo realizarse con las herramientas de Unsloth.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La cuantizacion i1 de mradermacher utiliza ficheros imatrix para ponderar la cuantizacion, lo que constituye una mejora tecnica relevante respecto a las cuantizaciones estaticas del mismo autor.

## Capacidades

- Generacion de codigo y depuracion: el modelo esta especializado en tareas de programacion y correccion de errores, segun los tags coding y agentic-coding.
- Razonamiento: incorpora capacidades de razonamiento segun el tag reasoning.
- Codificacion agentica: disenado para flujos de trabajo multi-paso donde el modelo actua como agente que planifica y ejecuta acciones.
- Vision: la model card indica que es un modelo de vision, con ficheros mmproj en el repositorio estatico.
- Destilacion: el tag distilled indica que las capacidades se han transferido desde un modelo mayor o desde trazas de un profesor.
- Conversacional: el tag conversational sugiere soporte para dialogos multi-turno.
- Compatibilidad con endpoints: el tag endpoints_compatible indica que puede desplegarse detras de APIs compatibles.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Asistente de programacion en IDE: el modelo puede integrarse en extensiones de editor para autocompletar codigo, explicar funciones y sugerir correcciones, aprovechando su especializacion en codigo y depuracion.
- Depuracion automatica de errores: dado un mensaje de error y el contexto del codigo, el modelo puede proponer causas raiz y parches, gracias a su entrenamiento sobre trazas de depuracion.
- Agente de refactorizacion multi-paso: en pipelines agenticos, el modelo puede planificar una refactorizacion, aplicar cambios por pasos y verificar el resultado, apoyandose en sus capacidades de razonamiento y codigo agentico.
- Generacion de tests unitarios: el modelo puede producir casos de prueba a partir de la firma de funciones y de la documentacion, reduciendo el trabajo manual en proyectos con cobertura baja.
- Revision de codigo automatizada: integrado en un flujo de CI/CD, el modelo puede analizar diffs y senalar posibles bugs, malas practicas o problemas de seguridad antes del merge.
- Documentacion tecnica: el modelo puede generar docstrings, README y guias de API a partir del codigo fuente, manteniendo coherencia con el estilo del proyecto.
- Analisis de capturas de pantalla o diagramas: al ser un modelo de vision, puede interpretar imagenes de interfaces o diagramas de arquitectura para generar codigo o explicaciones asociadas, siempre que se use la version con mmproj.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones Q4_K_M (16,9 GB) e IQ4_XS (15,4 GB), puede ejecutarse en GPUs de consumo con 24 GB de VRAM para tareas de asistencia de codigo sin enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB con IQ1_S/IQ1_M, 10-11 GB con IQ2_M/Q2_K, 12-13 GB con IQ3_S/IQ3_M, 15-17 GB con IQ4_XS/Q4_K_S/Q4_K_M, 19-20 GB con Q5_K_S/Q5_K_M y en torno a 22-25 GB con Q6_K (estimaciones a partir del tamano de fichero, sin contar overhead de contexto KV cache).
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para cuantizaciones Q4_K_M y Q5_K_S; A100 40/80 GB o H100 para cuantizaciones altas y contextos largos; GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) para IQ3_M o IQ4_XS con contexto moderado.
- Cabe en GPU de consumo: si, en GPUs de 16 GB con cuantizaciones IQ3/IQ4_XS y en GPUs de 24 GB con Q4_K_M o Q5_K_S; las cuantizaciones IQ1/IQ2 permiten incluso GPUs de 12 GB con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el tag endpoints_compatible sugiere despliegue detras de APIs. Para el modelo base en safetensors, vLLM o TGI si el soporte de la arquitectura esta disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni comparaciones con otros modelos de la misma categoria, por lo que no es posible establecer una comparativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse sobre trazas de codigo, puede heredar sesgos de estilo, lenguaje y practicas presentes en dichos datos.
- Riesgo de alucinacion: como todo modelo generativo, puede producir APIs, funciones o fragmentos de codigo inexistentes; es necesario validar el codigo generado antes de usarlo en produccion.
- Limitaciones de idioma: la model card declara unicamente ingles; el rendimiento en castellano no esta garantizado.
- Limitaciones de contexto: la longitud de contexto no esta documentada en la informacion disponible, lo que dificulta planificar tareas con repositorios grandes.
- Cuantizaciones agresivas: las variantes IQ1_S, IQ1_M, IQ2_XXS y Q2_K_S degradan notablemente la calidad; la propia model card las describe como "for the desperate" o "very low quality". Para uso en produccion se recomienda Q4_K_M o superior.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset de entrenamiento antes de redistribuir derivados.
- Dependencia de vision: las capacidades multimodales requieren los ficheros mmproj del repositorio estatico; no estan incluidas en esta cuantizacion i1.
- Fecha de creacion futura: el repositorio figura creado el 2026-09-16, lo que debe tenerse en cuenta al evaluar su madurez y soporte de la comunidad (690 descargas y 3 likes en el momento de la consulta).

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/mradermacher/Qwen3.8-27B-Fable-5-Coding-Distilled-i1-GGUF
- Modelo base: https://huggingface.co/khazarai/Qwen3.8-27B-Fable-5-Coding-Distilled
- Cuantizaciones estaticas del mismo autor: https://huggingface.co/mradermacher/Qwen3.8-27B-Fable-5-Coding-Distilled-GGUF
- Pagina de descargas del autor para este modelo: https://hf.tst.eu/model#Qwen3.8-27B-Fable-5-Coding-Distilled-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
