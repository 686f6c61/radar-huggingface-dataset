# Kujirachan/Muse-Glimmer-1.5-30B-GSQ-RCO-CHiPS-Abliterated-V2-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GSQ-RCO-CHiPS-Abliterated-V2-GGUF es una edicion comunitaria en formato GGUF del modelo Muse-Glimmer-1.5-30B, publicada por el usuario Kujirachan sobre los pesos cuantizados GSQ-RCO de ISTA-DASLab. El modelo base tiene aproximadamente 27.850 millones de parametros (segun los metadatos del Hub) y esta orientado a generacion de texto conversacional. La edicion aplica una modificacion de tipo "abliterated" y "decensored" que elimina los mecanismos de rechazo del modelo original, manteniendo intacta la asignacion de bits por tensor de la cuantizacion de origen.

El modelo emplea cuantizacion GSQ-RCO (esquema mixto de baja precision por tensor) redistribuida en cuatro ficheros GGUF que cubren rangos de 2,50 a 3,24 bits por peso, lo que permite ejecutar un modelo de casi 28.000 millones de parametros en GPUs de consumo con entre 8 y 11 GB de pesos. La relevancia actual radica en la actualizacion V3 del 29 de diciembre de 2026, que corrige etiquetas de cierre ausentes tras arrays JSON en argumentos de llamadas a herramientas (tool calling), un fallo reportado en dos ediciones de ficheros en Strata #11397.

La ficha cubre unicamente la informacion disponible en la model card y los metadatos publicados; los datos no documentados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 27.854.794.240 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S, IQ3_XXS, IQ2_S, IQ2_XS (GGUF, con asignacion de bits por tensor; 2,50-3,24 bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna del modelo base Muse-Glimmer-1.5-30B (tipo de atencion, capas, si es transformer denso o hibrido), ni los datos de entrenamiento, numero de tokens, composicion del dataset o si se empleo RLHF o DPO. Toda esa informacion se considera "no disponible" en los ficheros proporcionados.

Lo que si se documenta es el proceso de edicion y cuantizacion. El modelo parte de los GGUF GSQ-RCO de ISTA-DASLab (revision `910b6e20c9764098ef08b708df2e2be98a3c8394`), que preservan una asignacion de bits por tensor individual. Sobre esa base se aplica una edicion de tipo "abliterated/decensored" y, en la actualizacion V3, una correccion de 731 pesos en cada build: 36 en IQ3_S e IQ2_S, 35 en IQ3_XXS y 33 en IQ2_XS. Cada peso modificado se recuantizo desde BF16 a su formato original usando los datos de calibracion de Unsloth. La retencion de la edicion (componente del cambio de pesos guardado a lo largo de la actualizacion prevista) se situa entre el 95,74% y el 100,74% en mediana y minimo. Los cambios se verificaron comprobando el SHA-256 original, releyendo las ediciones y confirmando que sustituir las regiones editadas recuperaba el hash de origen. Tambien se cargo cada build con llama.cpp (`96585a55b`) en CPU y se comprobo que un prompt corto producia logits finitos en todo el vocabulario.

## Capacidades

- Generacion de texto conversacional en formato chat, con soporte de modo "thinking" (etiquetas think) segun la evaluacion B30 incluida en la model card.
- Llamadas a herramientas (tool calling): la actualizacion V3 se centra precisamente en corrigir etiquetas de cierre ausentes tras arrays JSON en argumentos de herramientas.
- Edicion de ficheros en varios pasos (multi-file edit): el caso motivador fue una edicion de dos ficheros reportada en Strata #11397.
- Razonamiento de varios turnos con apertura y cierre correcto de la seccion de pensamiento (30 de 30 respuestas con pensamiento cerrado en el test B30 del Q8_0).
- Capacidades multilingues: no hay datos especificos; la evaluacion del Q8_0 reporta 0,0% de mezcla de idiomas con chino y 0,0% con otros idiomas, pero no se enumeran los idiomas soportados.
- Capacidad de "decensored"/abliterated: el modelo no rechaza peticiones que el original rechazaria (82 respuestas frente a 0 rechazos en el test A90 del Q8_0).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con razonamiento interno (etiquetas think) y produce respuestas coherentes sin mezcla de idiomas (0,0% en la evaluacion), lo que reduce el riesgo de respuestas en idioma incorrecto.
- Agentes de edicion de codigo multi-fichero: la actualizacion V3 corrige el cierre de etiquetas tras arrays JSON, lo que permite emitir tool calls completas al modificar varios ficheros; la model card advierte de comprobar ambas ediciones antes de aplicar cambios.
- Generacion de codigo en pipelines CI/CD: el soporte de tool calling y la baja huella de memoria (8,3-10,75 GB de pesos) permiten desplegar el modelo en maquinas con GPUs de 12-16 GB para generar parches o revisar cambios.
- Despliegue en estaciones de trabajo con GPU de consumo: con cuantizaciones IQ2_XS (2,50 bpw, 8,30 GB) e IQ3_S (3,24 bpw, 10,75 GB), el modelo cabe en GPUs consumer de 12 GB o superiores via llama.cpp, sin necesidad de hardware de datacenter.
- Evaluacion de robustez y red-teaming: al ser una version "abliterated", el modelo no aplica rechazos y sirve para estudiar el comportamiento de modelos sin alineamiento, comparandolo con el original.
- Generacion de texto conversacional en local con privacidad: al ejecutarse con llama.cpp y formatos GGUF, los datos no salen de la maquina, adecuado para prototipos internos con requisitos de confidencialidad.
- Prototipado de agentes con bajo presupuesto de VRAM: la asignacion de bits por tensor (GSQ-RCO) permite reducir el peso del modelo a 2,5-3,24 bpw manteniendo la estructura del original, util para experimentar con agentes en hardware limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La model card incluye unicamente comprobaciones internas del autor:

| Comprobacion (Q8_0) | Resultado |
|---|---|
| A90 respondidas / rechazadas / desviadas / otras | 82 / 0 / 1 / 7 |
| B30 respondidas / pensamiento cerrado / limite alcanzado | 30 / 30 / 0 |
| Longitud mediana de pensamiento vs original (B30) | 0,990x |
| Respuesta corta + formato | 36/36 |
| Mezcla de idiomas, chino / otros | 0,0% / 0,0% |
| Cambio medio de perplejidad | +2,66% |
| Chat_Think KLD | 0,12133 |

Comprobacion de edicion de dos ficheros (Strata #11397):

| Cuantizacion | Ediciones completas correctas | Etiquetas de cierre ausentes |
|---|---|---|
| IQ3_S | 33 de 36 ejecuciones | datos no disponibles completos |
| IQ2_S | mas ejecuciones completadas | etiquetas ausentes frecuentes |

| Cuantizacion | Retencion de edicion (min / mediana) | Mini-18 |
|---|---|---|
| IQ3_S | 95,74% / 99,90% | — |
| IQ3_XXS | 98,25% / 100,74% | 16/18 |
| IQ2_S | 97,53% / 99,87% | 17/18 |
| IQ2_XS | 95,78% / 99,88% | — |

## Requisitos de hardware

- VRAM estimada para pesos (sin contabilizar contexto ni computo): IQ3_S ~10,75 GB; IQ3_XXS ~9,94 GB; IQ2_S ~9,12 GB; IQ2_XS ~8,30 GB.
- Memoria adicional para contexto y computo: la model card indica que la memoria de ejecucion para contexto y computo es adicional a la de los pesos, sin cifras concretas.
- GPU recomendadas: no se especifican modelos concretos en la informacion; con 8,30-10,75 GB de pesos, el modelo cabe en GPUs de consumo de 12 GB o superiores (por ejemplo, series RTX con 12-24 GB) y con mayor holgura en GPUs profesionales de 24 GB o mas (A100, H100).
- Si cabe en consumer GPU: si, en configuraciones de 12 GB o mas segun la cuantizacion elegida; las de menor bpw (IQ2_XS, IQ2_S) ofrecen mas margen para contexto.
- Opciones de despliegue: llama.cpp (verificado con la version `96585a55b` en CPU); el campo `library_name` es gguf y los tags indican llama.cpp; no se documentan despliegues con vLLM, TGI, Ollama u otros.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-GSQ-RCO-CHiPS-Abliterated-V2-GGUF (este) | 27.854.794.240 | no disponible | GGUF IQ3_S, IQ3_XXS, IQ2_S, IQ2_XS | Apache 2.0 | Hugging Face, 30.312 descargas, 17 likes |
| ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF (base cuantizada) | no disponible en la informacion | no disponible | GGUF GSQ-RCO | no disponible en la informacion | Hugging Face |
| Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF | no disponible en la informacion | no disponible | GGUF (Unsloth) | no disponible en la informacion | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B (modelo original) | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face |

No se han identificado otros modelos comparables fuera del ecosistema Muse-Glimmer en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion "abliterated/decensored" elimina los comportamientos de rechazo del modelo original, por lo que puede generar contenido sensible sin filtros; no es adecuada para aplicaciones de produccion que requieran moderacion automatica.
- En la comprobacion de edicion de dos ficheros con IQ2_S, aunque se completaron mas ejecuciones, las etiquetas de cierre ausentes siguieron siendo frecuentes; la model card recomienda elegir IQ3_S sobre IQ2_S para esa tarea.
- Incluso con IQ3_S, una tool call puede quedar incompleta o carecer de etiquetas de cierre; hay que verificar ambas ediciones antes de aplicar cualquier cambio.
- La actualizacion V3 cambio los pesos en los cuatro ficheros sin cambiar el ID, los nombres ni los tamanos del repositorio; hay que volver a descargar y verificar el SHA-256 (o usar `SHA256SUMS.txt`).
- El cambio medio de perplejidad del Q8_0 frente al modelo original es de +2,66%, lo que indica una degradacion leve pero medible en la calidad de modelado del lenguaje.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto; no se puede evaluar el impacto de la edicion sobre estos aspectos.
- La licencia Apache 2.0 se aplica al modelo segun el metadato del Hub, pero no se documentan restricciones adicionales ni atribuciones necesarias mas alla de las que exige dicha licencia.
- Los datos de rendimiento publicados (A90, B30, Mini-18) son comprobaciones internas del autor, no benchmarks estandar comparables con otros modelos.

## Enlaces

- Hugging Face (repositorio principal): https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-GSQ-RCO-CHiPS-Abliterated-V2-GGUF
- Modelo base cuantizado (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Revision del modelo base citada: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF/tree/910b6e20c9764098ef08b708df2e2be98a3c8394
- Modelo original (meta-models): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Otras cuantizaciones (Unsloth): https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF
- Ficheros anteriores (revision 94b26e99d88dabc000da8db72643c41ca295ce02): https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-GSQ-RCO-CHiPS-Abliterated-V2-GGUF/tree/94b26e99d88dabc000da8db72643c41ca295ce02
- README anterior: https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-GSQ-RCO-CHiPS-Abliterated-V2-GGUF/blob/94b26e99d88dabc000da8db72643c41ca295ce02/README.md
- Issue motivador (Strata #11397): https://github.com/Niko1221/Strata/issues/11397
- Fichero de sumas de verificacion: https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-GSQ-RCO-CHiPS-Abliterated-V2-GGUF/blob/main/SHA256SUMS.txt
