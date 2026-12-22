# mradermacher/Muse-Glimmer-1.5-30B-Heretic-NoSlop-i1-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Heretic-NoSlop-i1-GGUF es una cuantizacion en formato GGUF, generada con el metodo imatrix, del modelo SolsticeAI/Muse-Glimmer-1.5-30B-Heretic-NoSlop, un modelo vision-language de aproximadamente 27.854 millones de parametros (etiquetado como "30B" por su autor). La cuantizacion la publica mradermacher, un autor conocido por distribuir versiones GGUF de modelos abiertos para su uso en llama.cpp y entornos de inferencia local.

El modelo base pertenece a la familia "Heretic-NoSlop", una variante derivada de Muse-Glimmer 1.5 con tecnicas de abliteration (eliminacion de direcciones de rechazo) y "NoSlop" (presumiblemente orientada a reducir respuestas genericas o de relleno). Al tratarse de una cuantizacion, el aporte de este repositorio no es un modelo nuevo, sino un conjunto de pesos comprimidos en multiples niveles de cuantizacion (desde IQ1_S hasta Q6_K) que permiten ejecutar un modelo de vision-lenguaje de casi 28.000 millones de parametros en hardware de consumo.

Es relevante ahora porque ofrece una via practica para desplegar un VLM grande en local con llama.cpp, con licencia Apache 2.0 y soporte de vision mediante ficheros mmproj (disponibles en el repositorio estatico del mismo autor). El repositorio tiene un uso muy bajo (24 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que se trata de un artefacto reciente y poco contrastado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo vision-language; detalles de la arquitectura del modelo base no disponibles) |
| Parametros totales | 27.854.794.240 (metadatos del Hub; etiquetado como 30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (cuantizaciones ponderadas con imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix; fichero imatrix.gguf incluido) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de transformer, atencion, capas, dimensiones) ni sobre el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card de esta cuantizacion no incluye estos datos y se limita a referenciar el modelo base SolsticeAI/Muse-Glimmer-1.5-30B-Heretic-NoSlop.

Lo unico documentado es el proceso de cuantizacion: se trata de cuantizaciones ponderadas con imatrix (metodo i1) generadas por mradermacher a partir del modelo base, con fichero imatrix incluido para crear cuantizaciones propias. La etiqueta "vision-language" indica que el modelo base es multimodal (texto e imagen), y la model card advierte de que los ficheros mmproj, necesarios para la parte de vision, se encuentran en el repositorio estatico (mradermacher/Muse-Glimmer-1.5-30B-Heretic-NoSlop-GGUF), no en este repositorio i1. Las etiquetas "heretic", "abliterated" y "uncensored" indican que el modelo base ha sido modificado para reducir mecanismos de rechazo, y "noslop" sugiere un ajuste orientado a reducir respuestas genericas.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta "conversational").
- Capacidad vision-language: el modelo base es multimodal, aunque los ficheros mmproj necesarios para la vision estan en el repositorio estatico del mismo autor, no en este.
- Modelo "abliterated" / "uncensored": el modelo base ha sido modificado para reducir rechazos, lo que amplia el rango de temas que responde sin negativas.
- Ajuste "NoSlop": orientado a reducir respuestas de relleno o genericas, segun la denominacion del modelo base.
- Compatible con endpoints (etiqueta "endpoints_compatible").
- Soporte de tool calling, agentes, razonamiento multi-paso, matematicas o codigo: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado ("en"); no se documenta soporte de otros idiomas.
- Modo de razonamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede ejecutarse con llama.cpp en hardware de consumo usando cuantizaciones Q4_K_M (17,0 GB) o Q5_K_M (19,9 GB), lo que permite un chatbot privado sin dependencia de la nube.
- Analisis de imagenes en local: al ser un modelo vision-language, puede emplearse para describir o interpretar imagenes siempre que se cargue el fichero mmproj del repositorio estatico junto con la cuantizacion; adecuado para prototipos de accesibilidad o clasificacion visual sin enviar datos a terceros.
- Investigacion sobre modelos abliterated: util para estudiar el efecto de la abliteration y el ajuste "NoSlop" en el comportamiento del modelo, comparando cuantizaciones i1 frente a las estaticas del repositorio hermano.
- Despliegue en entornos con VRAM limitada: las cuantizaciones IQ2_M (9,9 GB) o IQ3_M (12,9 GB) permiten ejecutar un modelo de casi 28.000 millones de parametros en GPUs de 12-16 GB, a costa de perdida de calidad.
- Generacion de texto sin filtros en aplicaciones creativas: la naturaleza "uncensored" del modelo base lo hace adecuado para escritura creativa o generacion de contenido donde los filtros de seguridad estandar resultan restrictivos, siempre que el operador asuma la responsabilidad del contenido.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye 23 niveles de cuantizacion y el fichero imatrix, lo que permite medir el compromiso calidad/tamano en un mismo modelo y elegir el punto optimo para un presupuesto de memoria dado.
- Integracion en pipelines de inferencia con endpoints compatibles: la etiqueta "endpoints_compatible" sugiere que puede servirse mediante APIs compatibles con OpenAI, aunque no se documenta el servidor concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano del fichero GGUF; se anade margen para contexto y overhead):
  - IQ1_S (6,6 GB): ~8 GB de VRAM.
  - IQ2_M (9,9 GB): ~12 GB de VRAM.
  - IQ3_M (12,9 GB): ~15-16 GB de VRAM.
  - Q4_K_M (17,0 GB): ~20 GB de VRAM.
  - Q5_K_M (19,9 GB): ~23 GB de VRAM.
  - Q6_K (tamano no mostrado en el extracto; el repositorio ocupa 303,4 GB en total): ~26 GB o mas de VRAM.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) equivalente; GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080) para IQ2_M e IQ3_M.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizaciones Q4_K_M o Q5_K_M, y en GPUs de 12-16 GB con cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, servidores compatibles con GGUF; para la parte de vision es necesario cargar el mmproj del repositorio estatico. vLLM y TGI no se documentan para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Heretic-NoSlop-i1-GGUF (este) | ~27,85B | no disponible | GGUF (i1, imatrix) | Apache 2.0 | Cuantizacion i1; mmproj en repo estatico; 24 descargas |
| Muse-Glimmer-1.5-30B-Heretic-NoSlop-GGUF (mradermacher) | ~27,85B | no disponible | GGUF (estaticas) | Apache 2.0 | Mismo modelo base, cuantizaciones estaticas; incluye mmproj |
| SolsticeAI/Muse-Glimmer-1.5-30B-Heretic-NoSlop | ~27,85B | no disponible | safetensors (presumible) | Apache 2.0 | Modelo base sin cuantizar |
| Otros VLM abliterated de ~30B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas; la comparativa se limita a formato, licencia y origen.

## Limitaciones y advertencias

- Solo ingles declarado: no hay soporte documentado de espanol ni de otros idiomas.
- Modelo "abliterated" y "uncensored": la eliminacion de mecanismos de rechazo puede producir respuestas inapropiadas o inseguras; no es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad; como cualquier modelo generativo, puede inventar hechos, y las cuantizaciones de baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad.
- Cuantizaciones de baja precision: IQ1_S (6,6 GB, "for the desperate") e IQ1_M (7,2 GB, "mostly desperate") tienen calidad muy reducida segun las propias notas del autor; Q2_K_S esta marcado como "very low quality".
- Vision incompleta en este repositorio: los ficheros mmproj no estan aqui; sin ellos el modelo solo funciona como modelo de texto.
- Repositorio poco contrastado: 24 descargas y 0 likes; creado en diciembre de 2026, sin validacion de la comunidad.
- Longitud de contexto no documentada: no se puede planificar el uso con conversaciones largas sin verificar el limite real del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el operador asume la responsabilidad sobre el contenido generado por un modelo sin filtros.
- El repositorio ocupa 303,4 GB en total por incluir todas las cuantizaciones; descargar solo el fichero deseado.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Heretic-NoSlop-i1-GGUF
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Heretic-NoSlop-GGUF
- Modelo base: https://huggingface.co/SolsticeAI/Muse-Glimmer-1.5-30B-Heretic-NoSlop
- Pagina de descargas del autor para este modelo: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-Heretic-NoSlop-i1-GGUF
- README de referencia sobre uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
