# MouseWurX/Muse-Glimmer-1.5-30B-WickTrim-GGUF

## Resumen

Muse-Glimmer-1.5-30B-WickTrim-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo base meta-models/Muse-Glimmer-1.5-30B de Meta, publicada por el usuario independiente MouseWurX bajo el metodo propio denominado WickTrim. El modelo base es un transformer conversacional de aproximadamente 27.850 millones de parametros (etiquetado comercialmente como 30B) que requirio 213,5 GB de pesos en su version completa; esta ficha lo distribuye comprimido entre 10,7 GB y 19,8 GB para que pueda ejecutarse en GPU de consumo.

El objetivo de la publicacion es reducir la degradacion de calidad frente al modelo original aplicando cuantizacion de precision mixta guiada por una matriz de importancia (imatrix). El autor publica tablas de error comparando cada archivo con el modelo completo de referencia, tanto en texto de Wikipedia como en codigo C y en otros lenguajes. Para desarrolladores e investigadores es relevante porque permite ejecutar localmente un modelo de 28B parametros en tarjetas de 12 a 24 GB sin salir del ecosistema llama.cpp.

La publicacion cuenta con 5.894 descargas y fue creada el 22 de diciembre de 2026, con actualizacion el 24 de diciembre del mismo ano. La licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (inferida del modelo base; no se detalla en la informacion disponible) |
| Parametros totales | 27.854.794.240 (~27,85B; etiquetado como 30B) |
| Parametros activos | no disponible (no se indica si el modelo base es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ3_XXS, Q3_K_M (R-Q3_K_M), IQ4_XS, Q4_K_M, Q5_K_M (metodo WickTrim) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El repositorio es una cuantizacion derivada (relacion `quantized` respecto a meta-models/Muse-Glimmer-1.5-30B), no un modelo entrenado desde cero. La arquitectura subyacente corresponde al modelo base de Meta, del que esta publicacion no documenta el numero de capas, cabezas de atencion, tipo de normalizacion ni regimen de atencion; no hay informacion disponible sobre datos de entrenamiento, numero de tokens, composicion del conjunto de entrenamiento ni uso de RLHF o DPO. Tampoco se especifica si el modelo original es denso o utiliza mezcla de expertos: solo consta el numero total de parametros (27,85B), por lo que no se puede confirmar que todos esten activos en cada token.

La innovacion tecnica documentada en esta ficha es el esquema WickTrim, que combina una matriz de importancia (imatrix) con cuantizacion de precision mixta, es decir, asignar distintos tipos de cuantizacion a distintos tensores segun su impacto en la distribucion de salida. El autor justifica el metodo con un informe tecnico propio, codigo en GitHub y dos referencias arXiv (arXiv:2505.22988 y arXiv:2611.26157). Ademas, la model card describe una campana de medicion de error logit-by-logit frente al modelo completo sobre tres dominios: texto de Wikipedia, codigo C y otros lenguajes. No hay informacion sobre las horas de computo, el hardware ni el calibrado utilizado para generar la imatrix.

## Capacidades

- Generacion de texto conversacional en modalidad solo texto: la model card indica explicitamente que los archivos manejan unicamente texto, sin vision ni audio.
- Razonamiento y generacion de codigo: el autor evalua la fidelidad frente al modelo original en un dominio especifico de codigo C y otro de otros lenguajes, lo que indica que el modelo base se orienta, entre otros usos, a tareas de programacion.
- Uso mediante endpoints compatibles: la etiqueta `endpoints_compatible` sugiere que la cuantizacion puede servirse a traves de APIs compatibles con llama.cpp.
- Tool calling, uso de agentes, modo de pensamiento extendido, capacidades multilingues y cualquier otra habilidad especial: no disponible en la informacion proporcionada (la model card no documenta estas funciones).
- Compatibilidad con llama.cpp y aplicaciones derivadas, con instruccion explicita de lanzar `llama-server -m ... --jinja -ngl 99`.
- Etiquetas `conversational`: el modelo base esta orientado a chat conversacional.

## Casos de uso

- Ejecucion local en estacion de trabajo con GPU de 12 GB: con el archivo WICK-10.7GB-IQ2_XXS (10,1 GB de memoria de graficos) el modelo se ajusta a una tarjeta de 12 GB dejando margen para el contexto de chat, permitiendo un asistente de codigo offline con un modelo de ~28B parametros.
- Despliegue en GPU de 16 GB: el archivo WICK-14.1GB-R-Q3_K_M ocupa 13,3 GB, lo que deja aproximadamente 2,7 GB para cache KV y ventana de chat, adecuado para tareas de generacion y revision de codigo en entornos sin acceso a la nube.
- Servicio conversacional en produccion interna con llama-server: la compatibilidad declarada con `endpoints_compatible` y la opcion `--jinja` facilitan exponer una API HTTP compatible con plantillas de chat Jinja sin reescribir el modelo.
- Pipelines de generacion de codigo documentados y auditados: los datos de error en C y otros lenguajes (por ejemplo 0,015 y 0,017 para WICK-4-R-Q4_K_M) permiten decidir la cuantizacion en funcion de la fidelidad requerida en la salida de codigo.
- Entornos con GPU de 24 GB (RTX 3090, RTX 4090): con el archivo WICK-5-R-Q5_K_M (18,9 GB de memoria) se puede mantener una ventana de contexto amplia y throughput decente, siendo la opcion mas fiel de la coleccion, con errores de 0,005-0,006 frente al modelo original.
- Comparativa interna y validacion de cuantizaciones: investigadores que quieran reproducir o contrastar el metodo WickTrim frente a GSQ-RCO (Xylolabs, ISTA DASLab) y Unsloth pueden usar las tablas publicadas y las graficas generadas como referencia para disenar sus propias pruebas.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de error logit-by-logit (distancia entre la distribucion del modelo cuantizado y la del modelo completo al predecir el siguiente token), calculadas sobre texto nuevo no visto durante el calibrado. No hay MMLU, HumanEval, GSM8K ni otras pruebas de capacidad.

| Archivo | Descarga | Memoria de graficos | Error Wikipedia | Error C | Error otros lenguajes |
|---|---|---|---|---|---|
| WICK-10.7GB-IQ2_XXS | 10,7 GB | 10,1 GB | 0,108 | 0,084 | 0,091 |
| WICK-11.5GB-IQ3_XXS | 11,5 GB | 10,9 GB | 0,079 | 0,062 | 0,066 |
| WICK-14.1GB-R-Q3_K_M | 14,1 GB | 13,3 GB | 0,034 | 0,026 | 0,032 |
| WICK-4-R-IQ4_XS | 15,3 GB | 14,5 GB | 0,024 | 0,031 | 0,034 |
| WICK-4-R-Q4_K_M | 16,9 GB | 16,2 GB | 0,011 | 0,015 | 0,017 |
| WICK-5-R-Q5_K_M | 19,8 GB | 18,9 GB | 0,005 | 0,006 | 0,006 |

Comparacion con otras cuantizaciones en el mismo tamano (segun la model card):

| Tamano | WickTrim | Unsloth | Xylolabs GSQ-RCO | ISTA DASLab |
|---|---|---|---|---|
| ~10 GB Wikipedia | 0,108 | 0,121 | 0,118 | 0,169 |
| ~11 GB Wikipedia | 0,079 | 0,085 | 0,085 | 0,107 |
| ~12 GB Wikipedia | no disponible | 0,078 | 0,056 | no disponible |
| ~13 GB Wikipedia | 0,034 | 0,036 | 0,031 | no disponible |
| ~16 GB Wikipedia | 0,011 | 0,013 | 0,021 | no disponible |
| ~18,5 GB Wikipedia | 0,005 | 0,007 | 0,010 | no disponible |

El autor reporta que a 10,7 GB WickTrim reduce el error un 11 % en Wikipedia, un 22 % en C y un 21 % en otros lenguajes frente a UD-IQ2_XXS de Unsloth, y un 8 %, 28 % y 30 % frente al IQ2_XXS de Xylolabs. A 11,5 GB la ventaja sobre Unsloth se concentra en codigo (19 % en C, 20 % en otros lenguajes). A 12,4 GB no hay archivo WickTrim y el autor recomienda los de Xylolabs para texto en ingles plano. Tambien aclara que los archivos llama.cpp "recipe" no se han puntuado sobre este texto.

## Requisitos de hardware

- VRAM estimada (memoria de graficos llenada por los pesos, segun el autor): 10,1 GB para IQ2_XXS, 10,9 GB para IQ3_XXS, 13,3 GB para R-Q3_K_M, 14,5 GB para IQ4_XS, 16,2 GB para Q4_K_M y 18,9 GB para Q5_K_M. Hay que anadir margen para cache KV y la propia conversacion.
- Cabe en GPU de consumo: si. El autor sugiere empezar por el archivo de 10,7 GB en tarjetas de 12 GB y por el de 14,1 GB en tarjetas de 16 GB, aunque aclara que esas recomendaciones se han calculado por tamanos y no se han ejecutado en esas tarjetas. Para 24 GB (RTX 3090, RTX 4090) los archivos de 16,9 GB y 19,8 GB resultan adecuados.
- GPU de datacenter (A100, H100, L40S): soportadas via llama.cpp, aunque el repositorio no las menciona especificamente; el uso previsto es local.
- Opciones de despliegue: llama.cpp (`llama-server -m archivo.gguf --jinja -ngl 99`) y cualquier aplicacion basada en llama.cpp que soporte Muse Glimmer 1.5. La etiqueta `endpoints_compatible` indica compatibilidad con APIs de endpoints.
- Latencia y throughput: no disponible.
- Nota de ejecucion: `-ngl 99` descarga todas las capas en GPU; en tarjetas con menos VRAM que el archivo habra que reducir `-ngl` y aceptar ejecucion parcial en CPU.

## Comparativa con modelos similares

No hay informacion sobre modelos de 30B conversacionales competidores aparte de las cuantizaciones del mismo modelo base. La comparativa disponible es entre formatos GGUF del mismo Muse-Glimmer-1.5-30B:

| Cuantizacion | Tamano | Error Wikipedia | Licencia | Disponibilidad |
|---|---|---|---|---|
| WickTrim (esta ficha) | 10,7-19,8 GB | 0,108 a 0,005 | Apache-2.0 (heredada) | MouseWurX/Muse-Glimmer-1.5-30B-WickTrim-GGUF |
| GSQ-RCO (Xylolabs) | ~10-13 GB | 0,118 a 0,031 | no disponible en la informacion | Xylolabs/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF |
| GSQ-RCO (ISTA DASLab) | ~8-11 GB | 0,301 a 0,107 | no disponible en la informacion | ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF |
| Unsloth GGUF | ~10-18,5 GB | 0,121 a 0,007 | no disponible en la informacion | unsloth/Muse-Glimmer-1.5-30B-GGUF |

Modelos comparables de otros autores o tamanos: no disponible.

## Limitaciones y advertencias

- Solo texto: la model card indica que estos archivos manejan unicamente texto; cualquier tarea multimodal (vision, audio) queda fuera.
- Cuantizacion agresiva en los archivos pequenos: con IQ2_XXS (10,7 GB) el error en Wikipedia es de 0,108 frente al modelo completo, lo que se traduce en respuestas estadisticamente distintas; para tareas sensibles conviene Q4_K_M o Q5_K_M.
- El modelo cuantizado no es identico al original: el autor reconoce que "reducir un modelo siempre cambia un poco sus respuestas". La fidelidad se mide solo como divergencia de distribucion, no como rendimiento en tareas aguas abajo; no hay evidencia publicada de MMLU, HumanEval ni similares.
- Sesgos y alucinaciones: no hay informacion disponible sobre sesgos del modelo base ni sobre su tasa de alucinacion; al derivar de un modelo de Meta, hereda los sesgos del original.
- Ventana de contexto e idiomas: no disponibles; no se debe asumir un contexto largo ni soporte multilingue sin verificar en el modelo base.
- Eleccion sesgada por diseno: el autor indica que los tres archivos mas pequenos y el ultimo paso de escala de los de 10,7 y 11,5 GB se eligieron segun sus propias metricas, aunque sobre texto nuevo no visto en el calibrado; aun asi, la seleccion no es independiente de las metricas reportadas.
- Licencia Apache-2.0 declarada en la ficha, pero conviene verificar las condiciones del modelo base de Meta antes de uso comercial; la informacion proporcionada no incluye la licencia del modelo original ni restricciones adicionales.
- Repositorio de 213,5 GB: descargar el conjunto completo no es necesario; basta con elegir un archivo. No hay pipeline definido en el Hub (`pipeline: no disponible`), por lo que las herramientas automaticas pueden no detectar la tarea.
- Cero likes y publicacion reciente (diciembre de 2026): el soporte y la validacion comunitaria son limitados.
- Recomendaciones de VRAM para 12 y 16 GB no verificadas empiricamente por el autor, segun sus propias declaraciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MouseWurX/Muse-Glimmer-1.5-30B-WickTrim-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B (referenciado como https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- Informe tecnico (Space): https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Codigo en GitHub: https://github.com/MouseWurX/WickTrim
- Perfil del autor: https://huggingface.co/MouseWurX
- Video explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Cuantizaciones GSQ-RCO de Xylolabs: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Cuantizaciones GSQ-RCO de ISTA DASLab: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Cuantizaciones de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Referencias arXiv: arXiv:2505.22988 y arXiv:2611.26157
- Graficas de error: https://mousewurx-wicktrim-paper.static.hf.space/graphs/glimmer-fresh-wiki.svg, https://mousewurx-wicktrim-paper.static.hf.space/graphs/glimmer-fresh-c.svg, https://mousewurx-wicktrim-paper.static.hf.space/graphs/glimmer-fresh-other.svg
