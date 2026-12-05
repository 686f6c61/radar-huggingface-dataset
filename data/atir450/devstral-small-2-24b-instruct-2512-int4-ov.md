# ATIR450/Devstral-Small-2-24B-Instruct-2512-int4-ov

## Resumen

Devstral-Small-2-24B-Instruct-2512-int4-ov es una cuantizacion INT4 en formato OpenVINO IR del modelo mistralai/Devstral-Small-2-24B-Instruct-2512, publicada por el usuario ATIR450. No se trata de un modelo entrenado desde cero ni de un fine-tuning: los pesos subyacentes son los originales de Mistral AI, convertidos mediante cuantizacion directa weight-only con la herramienta optimum-cli de optimum-intel. El objetivo es permitir el despliegue del modelo Devstral en hardware Intel (CPU, iGPU, NPU y aceleradores) con un footprint de memoria notablemente reducido.

El modelo base pertenece a la familia Devstral de Mistral AI, orientada a tareas de ingenieria de software y uso agente (coding agents). Con 24 mil millones de parametros, esta pensado para flujos de trabajo donde el modelo debe interpretar repositorios, editar ficheros y ejecutar herramientas en multiples pasos. Esta version cuantizada a INT4 reduce el peso de los pesos a aproximadamente una cuarta parte del original en FP16, lo que facilita su ejecucion en equipos sin GPUs de gran VRAM.

La relevancia de esta ficha radica en que combina un modelo de codigo y agentes de tamano medio con un runtime (OpenVINO) historicamente menos cubierto en el ecosistema de cuantizaciones (donde dominan GGUF, AWQ y GPTQ). Para desarrolladores que trabajan sobre infraestructura Intel, esta variante ofrece una via directa de despliegue sin necesidad de GPUs NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base Mistral; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 24B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT4 weight-only (direct-quantization a OpenVINO IR) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | OpenVINO IR (INT4) |
| Tamano del repositorio | 26,3 GB |
| Herramienta de conversion | optimum-intel (optimum-cli export openvino --weight-format int4) |
| Modelo base | mistralai/Devstral-Small-2-24B-Instruct-2512 |

## Arquitectura y entrenamiento

Esta publicacion no incluye entrenamiento propio: es una conversion de pesos. El autor declara explicitamente que los pesos upstream no han sido modificados (sin fine-tuning, sin merging, sin weight ablation) y que la unica transformacion aplicada es la cuantizacion weight-only a INT4 en formato OpenVINO IR mediante optimum-cli con los parametros por defecto de compresion de pesos. Por tanto, las caracteristicas arquitectonicas, el dataset de entrenamiento, el proceso de alineacion (si lo hubo) y cualquier innovacion tecnica del modelo base deben consultarse en la model card de mistralai/Devstral-Small-2-24B-Instruct-2512, que no forma parte de la informacion proporcionada en esta ficha.

La unica innovacion tecnica documentada en esta publicacion es la propia cuantizacion: la compresion INT4 weight-only reduce el peso de los pesos a nivel de almacenamiento y acelera la inferencia en hardware Intel a traves de OpenVINO. El autor advierte de un efecto secundario concreto de este esquema: con temperature 0.0 y sin penalizacion de repeticion, el modelo puede entrar en bucles de atencion durante auditorias de codigo estructuradas o salidas largas y repetitivas. Por ello recomienda unos parametros de muestreo especificos (ver seccion de limitaciones).

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Capacidades de codigo y tareas de ingenieria de software heredadas del modelo base Devstral (orientado a coding agents).
- Uso en flujos agente y multi-step: el modelo base Devstral esta disenado para interpretar repositorios y ejecutar herramientas; esta variante conserva esas capacidades en la medida en que la cuantizacion INT4 las preserve.
- Tool calling / function calling: no confirmado de forma explicita en la informacion proporcionada para esta variante.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.
- Ejecucion en hardware Intel mediante OpenVINO (CPU, iGPU, NPU y aceleradores compatibles).

## Casos de uso

- Asistente de codigo en estaciones de trabajo Intel: al estar en formato OpenVINO IR, el modelo puede desplegarse en portatiles y equipos de sobremesa con CPU Intel moderna o iGPU, sin GPU dedicada, para autocompletado y explicacion de codigo.
- Revision de codigo automatizada en CI: el modelo puede analizar diffs y ficheros en pipelines de integracion continua ejecutados sobre runners con CPU Intel, aprovechando la inferencia INT4 para reducir coste por ejecucion. Conviene fijar los parametros de muestreo recomendados para evitar bucles en auditorias largas.
- Agentes de refactorizacion en local: para tareas de edicion multi-fichero y multi-paso donde el desarrollador prefiere no enviar codigo propietario a la nube, el modelo corre en hardware propio con OpenVINO.
- Despliegue en entornos edge o air-gapped: al no requerir GPUs NVIDIA y caber en un repositorio de 26,3 GB, puede instalarse en servidores Intel aislados sin acceso a servicios externos.
- Prototipado de asistentes conversacionales tecnicos: con pipeline text-generation y soporte conversacional, sirve para construir chatbots de soporte a desarrolladores sobre infraestructura Intel existente.
- Evaluacion comparativa de runtimes: util para equipos que quieran medir el rendimiento de Devstral en OpenVINO frente a otras cuantizaciones (GGUF, AWQ, GPTQ) antes de comprometerse con un stack de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 26,3 GB en INT4; la inferencia requiere al menos esa cantidad de memoria disponible (RAM del sistema o memoria unificada en iGPU), mas overhead del runtime OpenVINO. No se dispone de cifras exactas de pico de memoria en la informacion proporcionada.
- GPU recomendadas: al ser una conversion OpenVINO, el objetivo principal es hardware Intel (CPU, iGPU integrada, NPU y aceleradores Intel). No se documenta soporte para GPUs NVIDIA en esta publicacion.
- ¿Cabe en GPU de consumo? No hay datos para GPUs NVIDIA de consumo; en el ecosistema Intel, cabe en equipos con suficiente RAM del sistema o memoria unificada (por encima de 26 GB disponibles), lo que excluye configuraciones de 16 GB.
- Opciones de despliegue: runtime OpenVINO (OpenVINO GenAI / optimum-intel). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Devstral-Small-2-24B-Instruct-2512-int4-ov (esta ficha) | 24B | no disponible | OpenVINO IR INT4 | apache-2.0 | Cuantizacion comunitaria para hardware Intel |
| mistralai/Devstral-Small-2-24B-Instruct-2512 (base) | 24B | no disponible | safetensors (presumiblemente) | apache-2.0 | Pesos originales de Mistral AI; referencia de calidad |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | 24B | no disponible | GGUF / AWQ / GPTQ | apache-2.0 (segun derivado) | No se dispone de datos concretos de estas variantes en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado ni afinado: cualquier limitacion, sesgo o riesgo de alucinacion del modelo base se hereda sin cambios; consultese la model card de mistralai/Devstral-Small-2-24B-Instruct-2512 para el detalle.
- Bucles de atencion con temperature 0.0: el autor advierte de que la cuantizacion INT4 puede provocar repeticiones en auditorias de codigo estructuradas o salidas largas. Recomienda temperature 0.25, repetition_penalty 1.15, frequency_penalty 0.35 y presence_penalty 0.2.
- Degradacion por cuantizacion: la compresion INT4 weight-only puede reducir la calidad frente a los pesos originales en tareas sensibles; no se han publicado evaluaciones que cuantifiquen esta perdida.
- Dependencia de OpenVINO: el formato no es portable a runtimes como llama.cpp, vLLM u Ollama, lo que limita su uso fuera del ecosistema Intel.
- Idiomas soportados no documentados en esta publicacion.
- Longitud de contexto no documentada en esta publicacion.
- Licencia apache-2.0: permite uso comercial, pero debe verificarse que la licencia del modelo base y de los datos subyacentes sea compatible (la model card del base es la fuente autoritativa).
- Publicacion comunitaria con 125 descargas y 0 likes en el momento de la consulta: no es una conversion oficial de Mistral AI ni de Intel; conviene validar la integridad de los pesos antes de usarla en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ATIR450/Devstral-Small-2-24B-Instruct-2512-int4-ov
- Modelo base: https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512
- optimum-intel (herramienta de conversion): no se proporciona enlace en la informacion disponible
- OpenVINO: no se proporciona enlace en la informacion disponible
