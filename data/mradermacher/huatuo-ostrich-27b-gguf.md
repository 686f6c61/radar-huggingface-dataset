# mradermacher/Huatuo-Ostrich-27B-GGUF

## Resumen

Huatuo-Ostrich-27B-GGUF es la version cuantizada en formato GGUF del modelo DanMurdoch/Huatuo-Ostrich-27B, un modelo de 27.320.697.856 parametros (aproximadamente 27,3 mil millones) obtenido mediante un merge con mergekit usando el metodo SLERP. El autor de la cuantizacion es mradermacher, que publica conversiones estaticas a GGUF para su uso con llama.cpp y otros motores compatibles. El modelo base combina componentes etiquetados como qwen3_5 y qwen3.8, y esta orientado a dominios medico, salud, nutricion, ciencia y razonamiento, con soporte multimodal (vision) y de contexto largo.

La relevancia de esta publicacion radica en que ofrece el modelo en un formato de pesos cuantizados listo para ejecutarse en hardware de consumo, reduciendo el peso desde un repo de 191,1 GB hasta 11,4 GB en la cuantizacion Q2_K y 29,2 GB en Q8_0. La licencia es Apache 2.0 y el unico idioma declarado es ingles. No se han publicado datos de benchmarks ni informacion detallada de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de un merge de modelos qwen3_5 y qwen3.8 (mergekit, SLERP); multimodal con vision; etiquetas de razonamiento (think) |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (etiqueta "long-context" sin cifra) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas; no hay quants ponderados/imatrix disponibles) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de cuantizacion); el modelo base esta en safetensors |

## Arquitectura y entrenamiento

El modelo es un merge realizado con mergekit mediante el metodo SLERP sobre componentes etiquetados como qwen3_5 y qwen3.8. La model card del repo cuantizado no detalla la arquitectura interna mas alla de las etiquetas: transformer multimodal con vision, soporte de contexto largo y etiquetas de razonamiento (think). No se especifica si es denso o MoE, ni el numero de capas, dimensiones o cabezas de atencion.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La etiqueta "abliterated" sugiere que el modelo ha sido modificado para eliminar mecanismos de rechazo, pero no se documenta el procedimiento. Tampoco se describen innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con etiquetas think (modo de razonamiento).
- Conocimiento orientado a dominios medico, salud, nutricion y ciencia.
- Capacidades multimodales con vision (etiqueta "vision").
- Contexto largo (etiqueta "long-context", sin cifra concreta).
- Modelo "abliterated" y "uncensored": menor tasa de rechazos en consultas sensibles.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Asistente de consultas medicas y de salud en ingles: el modelo esta orientado a dominios medico y de nutricion, por lo que puede gestionar preguntas informativas y conversaciones multi-turno sobre sintomas, dietas o conceptos cientificos, siempre con supervision profesional y sin sustituir diagnostico clinico.
- Analisis de imagenes en contexto sanitario: gracias a la etiqueta de vision, puede procesar imagenes junto a texto para tareas como descripcion de graficos de resultados, etiquetas nutricionales o material divulgativo.
- Generacion de contenido cientifico y divulgativo: redaccion de resumenes, explicaciones y articulos tecnicos en ingles sobre temas de ciencia y salud.
- Razonamiento con modo think para problemas complejos: util en tareas que requieren descomposicion paso a paso, como interpretar estudios o resolver problemas cuantitativos.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_S (16,0 GB) y Q4_K_M (17,1 GB) permiten ejecutar el modelo en una GPU de 24 GB o en configuraciones con offload a CPU mediante llama.cpp.
- Investigacion sobre modelos sin censura: la variante abliterated es adecuada para estudios academicos sobre comportamiento de modelos, sesgos y tasas de rechazo en dominios sensibles.
- Prototipado con contexto largo: para documentos extensos en ingles donde se necesite mantener coherencia a lo largo de muchas paginas, aunque la longitud exacta de contexto no esta documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones medicas o multimodales.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (pesos): Q2_K 11,4 GB; Q3_K_S 12,4 GB; Q3_K_M 13,8 GB; Q3_K_L 15,1 GB; Q4_K_S 16,0 GB; Q4_K_M 17,1 GB; Q5_K_S 19,1 GB; Q5_K_M 19,8 GB; Q6_K 22,6 GB; Q8_0 29,2 GB. A esto hay que sumar la memoria de contexto KV, no cuantificada en la informacion.
- GPU recomendadas: para Q4_K_M cabe en una RTX 4090 (24 GB) o RTX 3090 (24 GB); Q8_0 requiere una GPU de 32 GB o superior (A100 40 GB, H100, RTX 5090 si dispone de suficiente VRAM). Para cuantizaciones bajas (Q2_K a Q3_K_L) puede caber en GPUs de 12-16 GB.
- Cabe en consumer GPU: si, en cuantizaciones Q2_K a Q4_K_M en GPUs de 12-24 GB; con offload parcial a CPU en GPUs menores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base en safetensors es compatible con transformers y con servidores tipo vLLM o TGI (no confirmado para esta arquitectura concreta).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huatuo-Ostrich-27B-GGUF | 27,3 B | no disponible | Apache 2.0 | GGUF | Merge SLERP, multimodal, abliterated, dominio medico |
| DanMurdoch/Huatuo-Ostrich-27B | 27,3 B | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar |
| Qwen3 32B (referencia de familia) | ~32 B | no disponible en esta ficha | Apache 2.0 | safetensors/GGUF | Modelo original de la familia qwen3; no confirmado como componente exacto del merge |

No se dispone de datos de rendimiento para comparar frente a alternativas; la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Solo soporta ingles; no hay soporte multilingue declarado.
- La condicion de "abliterated" y "uncensored" implica que el modelo puede producir contenido sensible sin filtros, lo que exige controles adicionales en produccion.
- Riesgo de alucinacion elevado en dominios medicos: no debe usarse como fuente de verdad clinica ni sustituir consejo profesional.
- No hay benchmarks publicados que respalden el rendimiento en razonamiento, codigo o tareas medicas.
- La longitud de contexto no esta documentada, por lo que no se puede garantizar el comportamiento en ventanas muy largas.
- Las cuantizaciones Q2_K y Q3_K_M tienen calidad reducida segun la propia model card; se recomienda Q4_K_S o superior para uso serio.
- No hay quants ponderados/imatrix disponibles, lo que limita la calidad en cuantizaciones bajas.
- El repo ocupa 191,1 GB en total por incluir todas las cuantizaciones; la descarga debe hacerse de forma selectiva.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los componentes del merge deben verificarse por separado.

## Enlaces

- Repo GGUF: https://huggingface.co/mradermacher/Huatuo-Ostrich-27B-GGUF
- Modelo base: https://huggingface.co/DanMurdoch/Huatuo-Ostrich-27B
- Pagina de descargas del autor: https://hf.tst.eu/model#Huatuo-Ostrich-27B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
