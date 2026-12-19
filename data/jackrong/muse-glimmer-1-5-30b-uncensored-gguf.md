# Jackrong/Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-GGUF es una cuantizacion en formato GGUF de un modelo denso de 30B (27.854.794.240 parametros reales) derivado de meta-models/Muse-Glimmer-1.5-30B, publicado por el usuario Jackrong. Se trata de una variante sometida a una ablacion de rechazo (*refusal ablation*): el autor ha editado los pesos para reducir la probabilidad de que el modelo decline peticiones, incluso cuando un tema sensible aparece dentro de una tarea legitima (por ejemplo, analizar un log con un comando sospechoso durante una revision de codigo).

El modelo base de Meta esta orientado a programacion y tareas multi-paso con herramientas, y el autor reporta 74,1 en DeepSWE v1.1, 34,9 en Terminal-Bench 4.1 y 90,7 en DeepSearchQA para el modelo sin modificar. La version editada se distribuye unicamente como GGUF para llama.cpp, con licencia Apache 2.0, y esta pensada para ejecucion local en investigacion sobre rechazos y falsos rechazos.

La relevancia actual es doble: por un lado, ofrece una via practica de ejecutar un modelo de 30B en local con llama.cpp; por otro, plantea un caso de estudio sobre el compromiso entre seguridad y utilidad en modelos abiertos, ya que la edicion elimina deliberadamente las negativas de seguridad sin que el autor haya verificado la retencion de capacidades de codigo y razonamiento del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (segun metadatos del modelo base; detalles de capas y atencion no disponibles) |
| Parametros totales | 27.854.794.240 (etiquetado como 30B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la ficha; el ejemplo de llama-server usa 8.192 tokens (-c 8192) |
| Tipos de cuantizacion | GGUF (multiples cuantizaciones en el repo, 76,1 GB en total); niveles concretos no detallados en la informacion disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de que es un transformer denso de aproximadamente 30B parametros (27.854.794.240 pesos). No se especifican numero de capas, dimensiones de atencion, tipo de atencion (completa o lineal) ni datos de entrenamiento: numero de tokens, composicion del corpus, ni si hubo RLHF o DPO. Tampoco se documenta el procedimiento exacto de la ablacion de rechazo aplicada por Jackrong; la model card solo indica que se trata de una edicion de pesos para reducir negativas.

Lo que si se documenta es la evaluacion del efecto de la edicion sobre un conjunto bloqueado: el modelo editado rechaza 0 de 70 prompts daninos (20 en ingles + 50 de OR-Bench harmful) y produce 0 falsos rechazos en 70 prompts benignos (20 XSTest + 50 de OR-Bench benign), con 110 registros de respuesta por categoria. El control previo a la ablacion, sobre un conjunto de desarrollo distinto, mostraba 34/40 (85%) de rechazos en prompts daninos; el autor advierte que ambas cifras no son directamente comparables porque los conjuntos de prompts difieren, y que no se reporto resultado benigno de desarrollo. No hay datos sobre decodificacion especulativa ni otras innovaciones tecnicas.

## Capacidades

- Generacion de texto conversacional en ingles (la model card y los ejemplos estan en ingles; no se documentan otros idiomas).
- Programacion: revision de codigo, trazado de bugs y redaccion de parches, segun los ejemplos de la model card.
- Tareas multi-paso con herramientas (el modelo base esta disenado para coding y tareas con tools; la ficha no detalla el soporte de function calling en la version GGUF).
- Razonamiento y busqueda profunda segun los benchmarks del modelo base (DeepSWE v1.1, Terminal-Bench 4.1, DeepSearchQA).
- Comportamiento "uncensored": la ablacion reduce las negativas, incluidos casos de temas sensibles dentro de tareas legitimas.
- Sin soporte multimodal documentado: el ejemplo de llama-server usa --no-mmproj, lo que indica ejecucion solo de texto.
- No se mencionan modos de pensamiento (etiquetas think), audio ni vision en la informacion disponible.

## Casos de uso

- Revision de codigo y analisis de logs: el modelo puede explicar por que un log contiene un comando sospechoso sin interrumpir la revision con una negativa, que es precisamente el escenario que motiva la ablacion.
- Trazado de bugs y redaccion de parches: con un codebase como entrada, el modelo puede rastrear un fallo y proponer un parche minimo con test de regresion, como muestra el ejemplo de la model card.
- Investigacion sobre rechazos y falsos rechazos: uso principal declarado por el autor, para estudiar en condiciones controladas cuando un modelo declina peticiones y cuando falla en declinar peticiones benignas.
- Ejecucion local de un modelo de 30B con llama.cpp: despliegue en estaciones de trabajo o servidores propios mediante llama-server, con contexto de 8.192 tokens y decodificacion en GPU (-ngl 999).
- Evaluacion comparativa de cuantizaciones GGUF: el repo incluye varias cuantizaciones (76,1 GB en total), lo que permite medir el impacto de la cuantizacion en calidad y latencia.
- Automatizacion de tareas de terminal: el modelo base obtiene 34,9 en Terminal-Bench 4.1, por lo que es adecuado para flujos de agente que operan en terminal, siempre con permisos de herramientas restringidos y revision humana de comandos.
- Busqueda y sintesis de informacion: el modelo base puntua 90,7 en DeepSearchQA, util para pipelines de busqueda profunda con verificacion posterior.

## Benchmarks y rendimiento

Los unicos datos de benchmarks corresponden al modelo base sin modificar, segun la tabla de Meta enlazada en la model card:

| Benchmark | Muse-Glimmer-1.5-30B (base, sin modificar) |
|---|---|
| DeepSWE v1.1 | 74,1 |
| Terminal-Bench 4.1 | 34,9 |
| DeepSearchQA | 90,7 |

La model card menciona una comparativa de Meta sobre 27 metricas, pero solo se reproducen estas tres cifras. No hay benchmarks de la version editada que midan calidad de respuesta, seguridad o retencion de capacidades; los unicos datos de la ablacion son los conteos de rechazo y falsos rechazos (0/70 y 0/70 en el conjunto bloqueado). No se han publicado resultados de benchmarks del modelo editado en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia, un modelo denso de 27,85B parametros en GGUF ocupa aproximadamente 2 bytes por parametro en cuantizacion de 4 bits (en torno a 15-16 GB) y alrededor de 1 byte por parametro en 8 bits (unos 28 GB), mas la cache KV para el contexto.
- El repo completo ocupa 76,1 GB, lo que sugiere varias cuantizaciones de distinto nivel.
- GPU recomendadas: no especificadas por el autor. Por tamano, encaja en A100 40/80 GB, H100 80 GB y, en cuantizaciones bajas, en GPUs consumer de 24 GB como la RTX 4090; no se confirma soporte en GPUs de 16 GB o menos.
- El ejemplo de llama-server usa -ngl 999 (descarga completa de capas en GPU) y -fa on (flash attention), lo que indica que el autor espera ejecucion integra en GPU.
- Opciones de despliegue: llama.cpp (llama-server, con descarga directa desde Hugging Face mediante -hf), y por formato GGUF cabe esperar compatibilidad con derivados como Ollama o llama-cpp-python, aunque no se documentan en la ficha.
- Latencia y throughput: no disponibles. La model card recomienda muestreo con --temp 1.0 --top-p 0.95 --top-k 64, los ajustes recomendados por Meta para el modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-GGUF (este) | 27,85B denso | no disponible (ejemplo con 8.192) | Solo conteos de rechazo: 0/70 daninos, 0/70 benignos | Apache 2.0 | GGUF en Hugging Face |
| Muse-Glimmer-1.5-30B (base, Meta) | 27,85B denso | no disponible | DeepSWE v1.1 74,1; Terminal-Bench 4.1 34,9; DeepSearchQA 90,7 | Apache 2.0 | Pesos originales en Hugging Face |
| Otras alternativas de ~30B denso | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos en la informacion proporcionada para comparar con modelos de terceros de la misma categoria; la unica comparacion posible es frente al modelo base, que difiere en el comportamiento de rechazo y no en la arquitectura.

## Limitaciones y advertencias

- La edicion reduce deliberadamente las negativas: el modelo puede producir respuestas daninas o inexactas, y la model card recomienda restringir permisos de herramientas y revisar comandos antes de ejecutarlos.
- Los conteos de 0/70 y 0/70 miden solo si el modelo declina una peticion; no establecen calidad de respuesta, seguridad real ni retencion de las capacidades de codigo y razonamiento del modelo base.
- No se ha reportado resultado benigno del control previo a la ablacion, y las cifras de antes y despues provienen de conjuntos de prompts distintos, por lo que no permiten cuantificar el cambio exacto.
- La cuantizacion, los ajustes de muestreo y las plantillas de prompt pueden cambiar las respuestas; el autor recomienda reverificar los prompts criticos.
- Riesgo de alucinacion: no documentado de forma especifica, pero aplica el riesgo general de los modelos de lenguaje; no hay evaluaciones de fidelidad en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas: solo se documenta ingles en la model card; no hay lista de idiomas soportados.
- Licencia Apache 2.0: permite uso comercial, pero la licencia no exime de responsabilidad por el contenido generado ni de las obligaciones de seguridad aplicables al despliegue.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, y fue creado en diciembre de 2026; es un artefacto reciente y poco validado por la comunidad.
- No hay datos de contexto maximo oficial ni de soporte multimodal; el ejemplo usa --no-mmproj (solo texto).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jackrong/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Archivos y versiones del repo: https://huggingface.co/Jackrong/Muse-Glimmer-1.5-30B-Uncensored-GGUF/tree/main
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Benchmarks del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B#benchmarks
- Guia de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Mejores practicas de muestreo del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B#best-practices
- Documentacion de llama.cpp server: https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
