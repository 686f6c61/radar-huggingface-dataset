# Eurdem/Muse-Glimmer-1.5-30B-ScaleDistill-Multilingual-GGUF

## Resumen

Muse-Glimmer-1.5-30B-ScaleDistill-Multilingual-GGUF es una coleccion de cuantizaciones GGUF de 3 y 2 bits del modelo multimodal Muse-Glimmer-1.5-30B, publicada por el usuario Eurdem sobre el modelo base meta-models/Muse-Glimmer-1.5-30B. El objetivo es reducir el peso del modelo para que quepa en GPUs de consumo (12-16 GB de VRAM) manteniendo la fidelidad al modelo original en siete idiomas: ingles, turco, aleman, espanol, arabe, ruso y chino.

La distincion tecnica de esta publicacion es el metodo de destilacion de escalas (ScaleDistill): tras cuantizar cada tensor con GPTQ por bloques, se entrenan unicamente las escalas de bloque y las normas para reproducir las salidas del modelo BF16 original. El pipeline declarado es image-text-to-text, con ficheros mmproj separados para la torre de vision.

La relevancia practica es alta: un modelo de aproximadamente 27.850 millones de parametros queda en ficheros de 11,0 a 13,4 GB, lo que permite inferencia local en tarjetas de 12 GB con contexto de 32K (IQ3_XXS) o en 16 GB con la variante de mayor calidad (IQ3_S). La licencia Apache 2.0 y la compatibilidad con llama.cpp facilitan el despliegue tanto en entornos de desarrollo como en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal de tipo transformer; el repo solo distribuye cuantizaciones GGUF) |
| Parametros totales | 27.854.794.240 (metadatos del Hub; aproximadamente 27,85B) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 32K recomendado en 12 GB (se menciona hasta 128K tokens por pregunta en la evaluacion de GPQA Diamond; no se especifica el maximo oficial) |
| Tipos de cuantizacion | IQ3_S, IQ3_XXS (3 bits); IQ2_S, IQ2_XS (2 bits); mmproj en BF16 y Q8_0 |
| Idiomas soportados | en, tr, de, es, ar, ru, zh (siete idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no distribuido en este repo) |

Ficheros publicados:

| Fichero | Descripcion | VRAM estimada | Tamano |
|---|---|---|---|
| Muse-Glimmer-1.5-30B-ScaleDistill-IQ3_S.gguf | 3 bits, la de mayor calidad | 10,7 GB | 13,4 GB |
| Muse-Glimmer-1.5-30B-ScaleDistill-IQ3_XXS.gguf | 3 bits, para tarjetas de 12 GB | 9,9 GB | 12,6 GB |
| Muse-Glimmer-1.5-30B-ScaleDistill-IQ2_S.gguf | 2 bits, la mayor de las dos | 9,1 GB | 11,8 GB |
| Muse-Glimmer-1.5-30B-ScaleDistill-IQ2_XS.gguf | 2 bits, la mas pequena | 8,3 GB | 11,0 GB |
| mmproj-Muse-Glimmer-1.5-30B-BF16.gguf | Torre de vision, calidad completa | 3,9 GB | 3,9 GB |
| mmproj-Muse-Glimmer-1.5-30B-Q8_0.gguf | Torre de vision en 8 bits | 2,1 GB | 2,1 GB |

En cada fichero de modelo, 2,7 GB corresponden al embedding de tokens, que se mantiene en BF16 y que llama.cpp ubica en memoria del sistema. El tamano total del repositorio es de 54,7 GB. Se debe seleccionar un unico fichero mmproj segun el caso de uso.

## Arquitectura y entrenamiento

La publicacion no describe la arquitectura interna del modelo base (tipo de atencion, numero de capas, dimensiones ocultas ni detalles del entrenamiento original). Lo que si se documenta es el procedimiento de cuantizacion: se elige el ancho de bits de cada tensor individualmente, se cuantiza con GPTQ por bloques y, a continuacion, se entrenan solo las escalas de bloque y las normas para que las salidas coincidan con las del modelo BF16 original. El autor senala que RoleQ (arXiv:2610.21808) emplea un paso de destilacion de escalas similar para modelos ternarios.

El corpus de entrenamiento de esa etapa de destilacion combina textos de Wikipedia, soluciones matematicas escritas por humanos (principalmente del conjunto de entrenamiento de MATH) y respuestas generadas tanto por la propia cuantizacion como por DeepSeek V4.1 Flash. Las etiquetas objetivo proceden siempre del modelo BF16 original, no de los generadores auxiliares. No se han publicado detalles sobre RLHF, DPO u otras etapas de alineamiento del modelo base.

## Capacidades

- Generacion de texto conversacional en siete idiomas (en, tr, de, es, ar, ru, zh).
- Entrada de imagen mediante los ficheros mmproj (pipeline image-text-to-text), con opcion de desactivarla con `--no-mmproj`.
- Razonamiento y resolucion de problemas de matematicas: el autor evalua sobre el conjunto MATH y reporta resultados en GPQA Diamond con hasta 128K tokens de contexto por pregunta.
- Generacion y comprension de codigo: la evaluacion de fidelidad de cuantizacion usa soluciones de HumanEval.
- Capacidad multilingue medida sobre pasajes de Belebele en los siete idiomas.
- No se documenta soporte de tool calling, function calling ni modos de razonamiento explicitos (etiquetas think) en la informacion disponible.
- No se documenta soporte de audio ni de video.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de 12 GB: la variante IQ3_XXS ocupa 9,9 GB en GPU y permite contexto de 32K, adecuada para asistentes personales y pruebas de desarrollo sin coste de API.
- Asistentes multilingues en produccion: al cubrir turco, aleman, espanol, arabe, ruso y chino ademas de ingles, sirve para atencion al cliente o soporte interno en organizaciones con mercados en esos idiomas, ejecutandose en un unico nodo con GPU de consumo.
- Analisis de documentos con imagen: con el fichero mmproj Q8_0 (2,1 GB) se puede procesar capturas, formularios o diagramas y generar resumenes o extraccion estructurada en local, sin enviar datos a servicios externos.
- Razonamiento matematico verificable: los datos de GPQA Diamond (173 de 198 aciertos, 87,4%, con hasta 128K tokens por pregunta) indican que el modelo tolera preguntas largas de varias disciplinas, util para pipelines de evaluacion de problemas cientificos.
- Generacion de codigo en entornos con restricciones de red: integrable en editores o scripts locales mediande llama-server, con la ventaja de que el embedding de tokens se mantiene en RAM del sistema y libera VRAM para contexto.
- Prototipado de agents de vision: la combinacion de entrada de imagen y conversacion multi-turno permite construir flujos de pregunta-respuesta sobre imagenes en prototipos, siempre que se valide el comportamiento con imagenes reales porque no se ha probado este aspecto.
- Evaluacion comparativa de cuantizaciones: los ficheros publicados permiten medir divergencia KL frente al original BF16 en siete idiomas, codigo y matematicas, util para equipos que deciden que nivel de compresion aceptar.

## Benchmarks y rendimiento

| Metrica | IQ3_XXS | ISTA GSQ-RCO (mismo tamano) | Notas |
|---|---|---|---|
| GPQA Diamond (aciertos) | 173 de 198 (87,4%) | 171 de 198 (86,4%) | Una sola ejecucion, hasta 128K tokens por pregunta; diferencia no concluyente |

Resultados cualitativos de fidelidad (divergencia KL frente al BF16 original, menor es mejor); no son puntuaciones de benchmark:

| Comparacion | Resultado |
|---|---|
| IQ3_XXS, IQ2_S, IQ2_XS frente a ISTA | Mas cercanos al original en los siete idiomas |
| IQ3_S frente a ISTA | Mas cercano en seis idiomas; ISTA es mas cercano en ingles |
| Codigo y matematicas | IQ3_XXS por delante; IQ2_S por delante en codigo y aproximadamente igual en matematicas; IQ3_S e IQ2_XS aproximadamente iguales |

Las mediciones de idiomas se hicieron sobre pasajes de Belebele, las de codigo sobre soluciones de HumanEval y las de matematicas sobre soluciones del conjunto de test de MATH. No se ejecuto GPQA Diamond en el resto de ficheros. No se han publicado resultados de MMLU ni de otras suites estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en GPU: 10,7 GB (IQ3_S), 9,9 GB (IQ3_XXS), 9,1 GB (IQ2_S) y 8,3 GB (IQ2_XS). A esto se suman 2,7 GB de embedding en memoria del sistema y, si se usa vision, 2,1 GB (mmproj Q8_0) o 3,9 GB (mmproj BF16).
- Tarjetas de 16 GB: el autor indica que es el encaje adecuado para IQ3_S, el fichero mas fiel al original.
- Tarjetas de 12 GB: IQ3_XXS con contexto de 32K; para ejecucion solo texto hay que anadir `--no-mmproj`, ya que la torre de vision consume unos 2 GB adicionales.
- Tarjetas de 24 GB o superiores (RTX 4090, A100 40 GB, H100): caben todas las variantes con margen para contextos mayores que 32K; no se han publicado cifras de latencia ni throughput.
- Despliegue: llama.cpp es el unico runtime probado por el autor; se invoca con `llama-server -hf Eurdem/Muse-Glimmer-1.5-30B-ScaleDistill-Multilingual-GGUF:IQ3_XXS -ngl 99 -c 32768`. Otras aplicaciones compatibles con GGUF deberian funcionar, pero no estan verificadas. No se documenta compatibilidad con vLLM, TGI ni Ollama en la informacion disponible.
- Repositorio con etiqueta endpoints_compatible, lo que indica que el autor lo declara apto para endpoints gestionados del Hub.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Eurdem Muse-Glimmer-1.5-30B-ScaleDistill (este repo) | 27,85B | GGUF IQ3/IQ2 | 32K en 12 GB; hasta 128K en evaluacion | Apache 2.0 | Destilacion de escalas tras GPTQ; siete idiomas |
| meta-models/Muse-Glimmer-1.5-30B | 27,85B | safetensors (BF16) | no disponible | Apache 2.0 | Modelo original; requiere mucha mas VRAM (sin cuantizar) |
| ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF | 27,85B | GGUF (GSQ-RCO) | no disponible | no disponible | Referencia de comparacion del autor; misma familia de cuantizacion |
| IQ3_XXS / IQ3_S / IQ2_S / IQ2_XS del mismo repo | 27,85B | GGUF | no disponible | Apache 2.0 | Variantes internas con distinto compromiso tamano-fidelidad |

## Limitaciones y advertencias

- La cuantizacion a 3 y 2 bits introduce deriva respecto al modelo BF16; los ficheros de 2 bits (IQ2_S, IQ2_XS) son entre 0,8 y 1,6 GB mas pequenos que IQ3_XXS pero se alejan mas del original, segun el propio autor.
- La entrada de imagen no ha sido probada por el autor; el fichero mmproj BF16 no esta cuantizado, por lo que no se esperan cambios grandes con imagenes, pero es una suposicion no verificada.
- El contexto muy largo tampoco se ha probado, pese a que la evaluacion de GPQA usara hasta 128K tokens por pregunta.
- La evaluacion de GPQA Diamond es una unica ejecucion y la diferencia frente a ISTA (2 preguntas) es demasiado pequena para declarar un ganador.
- Solo se ha verificado el funcionamiento en llama.cpp; otros runtimes GGUF pueden presentar incompatibilidades.
- Los datos de rendimiento, sesgos, riesgo de alucinacion y comportamiento fuera de los siete idiomas soportados no estan documentados en la informacion disponible.
- Licencia Apache 2.0, igual que el modelo original: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- El tamano del repositorio (54,7 GB) obliga a descargar unicamente el fichero GGUF y el mmproj necesarios en lugar de clonar todo el repo.

## Enlaces

- Hugging Face: https://huggingface.co/Eurdem/Muse-Glimmer-1.5-30B-ScaleDistill-Multilingual-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantizacion de referencia ISTA: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Organizacion ISTA DASLab: https://huggingface.co/ISTA-DASLab
- Paper RoleQ (arXiv:2610.21808): https://arxiv.org/abs/2610.21808
- Imagen de resultados KL: assets/kld.png (relativa al repositorio)
- Imagen de banner: assets/banner.png (relativa al repositorio)
