# inferre/auryn-v1-gguf

## Resumen

auryn-v1-gguf es una distribucion en formato GGUF de un ajuste fino (finetune) sobre una base de la familia Qwen3, publicada por el usuario inferre en Hugging Face. El repositorio contiene un unico archivo de pesos cuantizado en Q4_K_M y un Modelfile de Ollama, lo que indica que su proposito es el despliegue local sencillo mediante llama.cpp u Ollama mas que la investigacion sobre el modelo base. El autor no documenta el proceso de entrenamiento, el dataset utilizado ni los objetivos del ajuste fino.

El modelo declara 1.720.574.976 parametros totales (aproximadamente 1,7 mil millones), aunque el nombre del archivo de pesos hace referencia a "qwen3-4b", lo que sugiere que la base podria ser un modelo Qwen3 de 4 mil millones de parametros. Esta discrepancia entre el recuento de parametros reportado y la nomenclatura del archivo no se aclara en la model card y debe tratarse con cautela. El repositorio ocupa 19,7 GB, un tamano desproporcionado para un unico archivo Q4_K_M de un modelo de ese orden de magnitud, lo que apunta a la presencia de artefactos adicionales no descritos.

La relevancia de esta ficha es limitada pero practica: se trata de un modelo conversacional pequeno, empaquetado para ejecucion en hardware de consumo, con compatibilidad declarada con endpoints y con la etiqueta conversational. No obstante, la ausencia de licencia, de idiomas declarados y de cualquier metrica de evaluacion hace que su adopcion en produccion requiera verificacion previa por parte del equipo tecnico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, segun tags y nombre de archivo; no confirmado en la model card) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |
| Tamano del repositorio | 19,7 GB |
| Archivos de pesos | qwen3-4b.Q4_K_M.gguf |
| Descargas | 56 |
| Fecha de creacion | 2026-05-23 |
| Ultima actualizacion | 2026-10-21 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna. Los tags (qwen3, llama.cpp, unsloth) y el nombre del archivo de pesos indican que se parte de un modelo de la familia Qwen3, presumiblemente de 4 mil millones de parametros, ajustado mediante las herramientas de Unsloth y posteriormente convertido a GGUF. El recuento de parametros reportado por Hugging Face (1,72 mil millones) no coincide con esa nomenclatura, por lo que la identificacion exacta del checkpoint base queda sin confirmar.

No se documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La unica afirmacion tecnica de la model card es que el entrenamiento y la conversion se realizaron con Unsloth, que el autor presenta como un entrenamiento "2x mas rapido". No se detallan innovaciones de arquitectura ni mecanismos de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta conversational del repositorio.
- Ejecucion local mediante llama.cpp con la instruccion `llama-cli -hf inferre/auryn-v1-gguf --jinja`, lo que habilita el uso de plantillas de chat Jinja.
- Compatibilidad declarada con endpoints (tag endpoints_compatible), orientada a su despliegue como servicio.
- Soporte de modelos multimodales a traves de `llama-mtmd-cli`, aunque no se especifica si este checkpoint concreto incluye torre de vision; la model card ofrece la instruccion de forma generica para modelos multimodales.
- Despliegue simplificado en Ollama mediante el Modelfile incluido.
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes o multilingueismo: no disponible, no documentadas por el autor.

## Casos de uso

- Prototipado local de asistentes conversacionales: el archivo Q4_K_M permite arrancar un chat en una maquina de sobremesa con `llama-cli --jinja`, lo que resulta adecuado para validar plantillas de prompt antes de escalar a un modelo mayor.
- Despliegue en Ollama para entornos de desarrollo: el Modelfile incluido reduce el tiempo de puesta en marcha de un endpoint conversacional en estaciones de trabajo o portatiles con GPU de gama media.
- Pruebas de integracion de pipelines con plantillas Jinja: la compatibilidad con `--jinja` permite verificar el formateo de mensajes y el comportamiento de turnos multi-turno en un entorno controlado.
- Evaluacion comparativa de ajustes finos: al ser un finetune pequeno y cuantizado, sirve como referencia barata para medir regresiones frente al modelo base en tareas de conversacion.
- Generacion de texto en local con requisitos de privacidad: al ejecutarse integramente en la maquina del usuario mediante llama.cpp, evita el envio de datos a servicios externos, lo que encaja en escenarios con datos sensibles.
- Base para experimentacion con cuantizaciones: el unico archivo Q4_K_M publicado permite medir el impacto de la cuantizacion en la calidad de salida antes de generar variantes Q5 o Q8.
- Docencia y demostraciones de inferencia LLM: su tamano reducido y su empaquetado GGUF facilitan demostraciones en aula sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Para un modelo de aproximadamente 1,7 a 4 mil millones de parametros en Q4_K_M, el peso de los pesos se situa en el rango de 1 a 2,5 GB, a lo que hay que sumar la cache KV; el tamano real del archivo no se detalla en la model card.
- GPU recomendadas: no disponible. Por el perfil del modelo, es plausible su ejecucion en GPU de consumo, pero el autor no aporta requisitos.
- Cabe en GPU de consumo: presumiblemente si, dado el formato Q4_K_M y el orden de magnitud de parametros; sin confirmacion oficial.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), Ollama mediante el Modelfile incluido, y cualquier runtime compatible con GGUF. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| auryn-v1-gguf | 1.720.574.976 (reportado) | no disponible | no disponible | GGUF (Q4_K_M) | Hugging Face, 56 descargas |
| Qwen3 (base de referencia) | no disponible en esta ficha | no disponible | no disponible | safetensors, GGUF | Hugging Face |
| Alternativas de ~1-4B cuantizadas | no disponible | no disponible | no disponible | GGUF | Hugging Face |

No se dispone de datos de rendimiento del modelo ni de sus alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no puede asumirse permiso para uso comercial ni para redistribucion; es imprescindible contactar con el autor o verificar la licencia del checkpoint base antes de cualquier despliegue en produccion.
- Idiomas no declarados: se desconoce si el ajuste fino conserva el multilingueismo del modelo base o si lo ha restringido.
- Sin benchmarks ni evaluacion publicada: no hay evidencia de calidad, lo que impide comparar con alternativas de forma objetiva.
- Discrepancia entre el recuento de parametros (1,72 mil millones) y el nombre del archivo (qwen3-4b): la identificacion del modelo base es incierta y debe verificarse antes de confiar en el comportamiento esperado.
- Tamano del repositorio (19,7 GB) desproporcionado respecto a un unico archivo Q4_K_M: conviene inspeccionar el arbol de archivos antes de descargar.
- Riesgo de alucinacion no cuantificado: al no haber evaluacion, no puede estimarse la tasa de errores facticos.
- Modelo con 56 descargas y 0 likes: comunidad practicamente inexistente, sin retroalimentacion ni issues que permitan conocer fallos conocidos.
- La instruccion para modelos multimodales (`llama-mtmd-cli`) aparece de forma generica en la model card; no se confirma que este checkpoint incluya capacidades de vision.
- Fecha de creacion y actualizacion en 2026: verificar la coherencia temporal de los metadatos antes de citar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/inferre/auryn-v1-gguf
- Unsloth (herramienta de entrenamiento y conversion citada): https://github.com/unslothai/unsloth
- llama.cpp (runtime implicito en las instrucciones de uso): no enlazado en la model card, no disponible en la informacion proporcionada.
