# mradermacher/Qwen4-35B-A3B-Rogue-Abliterated-i1-GGUF

## Resumen

`Qwen4-35B-A3B-Rogue-Abliterated-i1-GGUF` es una coleccion de cuantizaciones GGUF, generadas con el metodo i1 (imatrix) por el usuario mradermacher, del modelo base `italianconcerto/Qwen4-35B-A3B-Rogue-Abliterated`. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 56.376.690.560 parametros totales en los metadatos del Hub y una designacion de 35B-A3B, es decir, aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos por token. El modelo base pertenece a la familia Qwen4 y ha sido modificado mediante tecnicas de "abliteration" para eliminar los mecanismos de rechazo, de ahi las etiquetas `abliterated`, `uncensored` y `rogue`.

La relevancia de esta publicacion es fundamentalmente practica: permite ejecutar un MoE de gran tamano en hardware de consumo o en servidores con VRAM limitada gracias a las cuantizaciones de 2 a 6 bits, con ficheros que van desde 20,1 GB (IQ1_S) hasta 51,8 GB (Q6_K). El repositorio acumula 47.564 descargas y ocupa 687,6 GB, lo que refleja el interes de la comunidad por variantes sin censura de modelos MoE eficientes.

La model card indica que se trata de un modelo de vision, con ficheros `mmproj` disponibles en el repositorio estatico complementario. La licencia declarada es Apache 2.0 y el unico idioma listado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, segun la nomenclatura 35B-A3B y la etiqueta `moe` |
| Parametros totales | 56.376.690.560 (metadatos del Hub); designacion comercial 35B |
| Parametros activos | aproximadamente 3B (segun la designacion A3B; no se detalla en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; fichero imatrix incluido |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion del modelo base. Lo unico deducible de los metadatos es que se trata de un transformer con capas Mixture of Experts, dado el patron de nomenclatura 35B-A3B (35.000 millones de parametros totales, unos 3.000 millones activos por token) y la etiqueta `moe`. El sufijo "Abliterated" indica que el modelo base ha sido sometido a un proceso de abliteration, una tecnica que identifica y neutraliza las direcciones de activacion asociadas al rechazo de peticiones, con el objetivo de reducir la censura del modelo. El termino "Rogue" en el nombre sugiere una variante mas agresiva de ese proceso, aunque no se aporta detalle tecnico.

Las cuantizaciones de este repositorio emplean el metodo i1 de mradermacher, que utiliza un fichero imatrix (importance matrix) de 0,5 GB para ponderar la cuantizacion por capas y reducir la perdida de calidad respecto a cuantizaciones estaticas del mismo tamano. La model card incluye notas del autor sobre calidad relativa: IQ1_S e IQ1_M se describen como "for the desperate" y "mostly desperate"; Q2_K_S como "very low quality"; Q4_K_S como "optimal size/speed/quality"; Q4_K_M como "fast, recommended"; y Q6_K como "practically like static Q6_K". Se ofrece tambien un repositorio estatico con cuantizaciones sin imatrix y los ficheros `mmproj` para la parte de vision.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta `conversational` y el pipeline declarado.
- Razonamiento y generacion de codigo: capacidades esperables de la familia Qwen4, aunque no se documentan explicitamente en la model card.
- Capacidad de vision: la model card indica explicitamente "This is a vision model", con ficheros `mmproj` en el repositorio estatico.
- Modo sin censura: el proceso de abliteration elimina o reduce los rechazos, orientado a usos donde se requiere menor filtrado de contenido.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado; no se documenta soporte de otros idiomas.
- Etiquetas think o modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el efecto de la abliteration comparando sus respuestas con las del modelo Qwen4 original, lo que resulta util para analizar que comportamientos se ven afectados al eliminar los mecanismos de rechazo.
- Generacion creativa sin filtros editoriales: escritura de ficcion, guiones o narrativa con tematicas adultas o controvertidas, donde un modelo alineado introduciria rechazos o evasivas; la cuantizacion Q4_K_M (36,7 GB) ofrece un equilibrio razonable de calidad y velocidad.
- Analisis de documentos e imagenes en local: al ser un modelo de vision con ficheros `mmproj`, puede procesar capturas, diagramas o documentos escaneados en entornos sin conexion, usando cuantizaciones de 4 bits en una GPU de 48 GB.
- Despliegue en estaciones de trabajo con VRAM limitada: las cuantizaciones IQ3_M (28,2 GB) o Q3_K_M (29,6 GB) permiten ejecutar el MoE en GPUs de 24-32 GB con perdida de calidad moderada, aprovechando que solo ~3B parametros se activan por token.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye 23 variantes de cuantizacion mas el fichero imatrix, lo que permite medir empiricamente la degradacion de calidad entre IQ1 y Q6 en una misma tarea.
- Prototipado de asistentes conversacionales en ingles: con llama.cpp u Ollama, la variante Q4_K_S (35,3 GB) se puede servir como endpoint compatible con la API de OpenAI (etiqueta `endpoints_compatible`) para pruebas internas de chat multi-turno.
- Fine-tuning o distillation de datos: el modelo puede usarse para generar datasets sinteticos en dominios donde el filtrado de contenido seria un obstaculo, siempre que se cumplan los requisitos legales y eticos del caso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones comparativas; solo aporta notas cualitativas del autor sobre la calidad relativa de cada cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion elegida. Orientativamente, el tamano del fichero mas un margen para la cache KV y buffers: IQ1_S ~20,1 GB, IQ2_M ~24,4 GB, IQ3_M ~28,2 GB, Q4_K_S ~35,3 GB, Q4_K_M ~36,7 GB, Q5_K_M ~41,6 GB y Q6_K ~51,8 GB. Para contexto largo, anadir varios GB adicionales de cache KV.
- GPU recomendadas: A100 80 GB o H100 para Q5/Q6 con contexto amplio; A6000/L40S 48 GB para Q4_K_M; RTX 4090 24 GB solo con cuantizaciones IQ1/IQ2 o descarga parcial a RAM.
- Cabe en GPU de consumo: si, con cuantizaciones de 1 a 2 bits en GPUs de 24 GB (RTX 3090/4090), aunque el autor advierte de calidad muy baja en ese rango. En GPUs de 32 GB (RTX 5090) caben IQ3_M o Q3_K_M con margen ajustado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; la etiqueta `endpoints_compatible` sugiere compatibilidad con servidores de endpoints tipo OpenAI. Para el modelo base en transformers, vLLM o TGI sobre los pesos originales (no sobre estos GGUF).
- Latencia y throughput estimados: no disponible. Al ser un MoE con ~3B parametros activos, el throughput por token deberia ser sustancialmente mayor que el de un modelo denso de 35B, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Rogue-Abliterated-i1-GGUF (este) | 56,4B totales, ~3B activos | no disponible | Apache 2.0 | GGUF i1 | Variante abliterated, solo ingles, vision |
| italianconcerto/Qwen4-35B-A3B-Rogue-Abliterated | 56,4B totales | no disponible | Apache 2.0 | transformers/safetensors | Modelo base sin cuantizar del que deriva este |
| mradermacher/Qwen4-35B-A3B-Rogue-Abliterated-GGUF | 56,4B totales | no disponible | Apache 2.0 | GGUF estatico | Mismas cuantizaciones sin imatrix; incluye mmproj |
| Qwen4-35B-A3B original (familia Qwen) | ~35B totales, ~3B activos | no disponible | no disponible | safetensors | Modelo de referencia sin abliteration; no se dispone de ficha en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card. Al derivar de un modelo abliterated, es previsible que el filtrado de contenido sesgado o danino sea menor, lo que aumenta el riesgo de respuestas inapropiadas en produccion.
- Riesgo de alucinacion: no se aportan evaluaciones de fidelidad; como cualquier LLM, puede generar contenido incorrecto con aparente seguridad.
- Limitaciones de contexto e idioma: solo se declara ingles; no se especifica la longitud de contexto soportada, lo que impide planificar despliegues con ventanas largas sin probar empiricamente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el proceso de abliteration puede afectar a las condiciones de uso del modelo original de Qwen; conviene revisar la licencia y los terminos del modelo base antes de un despliegue comercial.
- Calidad de las cuantizaciones bajas: el propio autor advierte que IQ1_S, IQ1_M y Q2_K_S tienen calidad muy baja o son "for the desperate"; no son aptas para produccion.
- Caveat de vision: los ficheros `mmproj` no estan en este repositorio sino en el estatico; hay que descargarlos por separado para usar la capacidad multimodal.
- Caveat de fecha y origen: el repositorio figura creado el 2026-12-14 y el modelo base procede de un autor de terceros (`italianconcerto`), no de Alibaba/Qwen; la procedencia del proceso de abliteration no esta auditada.
- Modelo "uncensored": no debe desplegarse en aplicaciones orientadas al publico sin una capa adicional de moderacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Rogue-Abliterated-i1-GGUF
- Modelo base: https://huggingface.co/italianconcerto/Qwen4-35B-A3B-Rogue-Abliterated
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Rogue-Abliterated-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Rogue-Abliterated-i1-GGUF
- README de referencia sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
