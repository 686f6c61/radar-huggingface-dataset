# linuxid10t/G9v3-39A5B-GGUF

## Resumen

G9v3-39A5B-GGUF es la coleccion de conversiones no oficiales a formato GGUF del modelo G9v3-39A5B de AI9Stars, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso con aproximadamente 39.000 millones de parametros totales y unos 5.000 millones activos por token. La publica el usuario linuxid10t en Hugging Face y esta pensada para su ejecucion en llama.cpp, incluyendo cuantizaciones desde BF16 hasta Q3_K_M.

El modelo base esta disenado para generacion de texto conversacional con ventana de contexto de 131.072 tokens, soporte de tool calling y modos de razonamiento conmutables (etiquetas think). Su interes practico reside en que combina una arquitectura MoE de 320 expertos enrutados con una ventana de contexto muy amplia, lo que permite desplegar capacidades de contexto largo en hardware de gama alta de consumo o en una unica GPU profesional de 48-80 GB segun la cuantizacion elegida.

Al tratarse de un lanzamiento de vista previa (preview release) del modelo base y de conversiones no oficiales, la ficha debe leerse como material de evaluacion tecnica: incluye comparativas de calidad frente a BF16 mediante divergencia KL y acuerdo en el token mas probable, pero no dispone de resultados de benchmarks de tareas publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | G9v3ForCausalLM, MoE disperso (38 capas: 1 densa + 37 MoE) |
| Parametros totales | ~39B (38.967.481.920 segun metadatos del Hub) |
| Parametros activos | ~5B por token |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_M (receta v2), IQ4_XS (con matriz de importancia), Q3_K_M |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo base en safetensors no confirmado en la informacion disponible |

Detalles arquitectonicos adicionales del modelo base:

| Parametro | Valor |
|---|---|
| Tamano oculto | 2.048 |
| Atencion | 32 cabezas de consulta, 2 cabezas de clave/valor, dimension de cabeza 128 |
| Expertos | 320 enrutados, 32 seleccionados por token, mas 1 experto compartido |
| Tamano intermedio de experto | 512 |
| Vocabulario | 130.560 tokens |
| Tamano del repo GGUF | 370,5 GB (todos los archivos) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE disperso con 38 capas: una primera capa densa seguida de 37 capas MoE. Cada capa MoE dispone de 320 expertos enrutados, de los que se activan 32 por token, ademas de un experto compartido y una capa feed-forward densa. Con tamano oculto 2.048, 32 cabezas de consulta y solo 2 de clave/valor (GQA), y una dimension de cabeza de 128, el modelo mantiene una huella de atencion reducida pese a sus 131.072 tokens de contexto maximo. El vocabulario es de 130.560 tokens, coherente con el soporte bilingue ingles-chino.

Sobre el entrenamiento no se dispone de datos en la informacion proporcionada: no se indica el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card del modelo base apunta a un lanzamiento de vista previa. En el lado de las conversiones GGUF si hay detalle tecnico: la "receta v2" mantiene en Q8_0 los tensores de atencion, experto compartido, embeddings de token y salida, y aplica el formato nominal a los expertos enrutados y a la capa densa; esto anade un ~3% de tamano a Q4_K_M. La matriz de importancia v2 anade unos 285.000 tokens de texto con formato de chat a los 338.000 originales para que cada experto enrutado supere las 2.048 muestras.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con dos modos conmutables: Think y No-Think (etiquetas think).
- Tool calling / function calling.
- Contexto largo de hasta 131.072 tokens.
- Capacidades bilingues en ingles y chino.
- Soporte de agentes y razonamiento multi-paso derivado del tool calling y del modo de razonamiento.
- No se documentan capacidades de vision, audio ni generacion de codigo especifica en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: con 131.072 tokens de contexto puede mantener conversaciones multi-turno con historial extenso y documentos adjuntos sin truncar, y el tool calling permite consultar sistemas de ticketing o bases de conocimiento.
- Analisis de documentos largos en ingles o chino: resumen, extraccion de entidades y preguntas y respuestas sobre contratos, informes o codigo fuente que superen decenas de miles de tokens.
- Agentes con uso de herramientas: integracion en pipelines donde el modelo decide llamadas a APIs, con el modo Think para planificacion y el modo No-Think para respuestas rapidas.
- Despliegue en local con llama.cpp: la disponibilidad de Q4_K_M-v2 (22,64 GiB) y Q3_K_M (18,23 GiB) permite ejecutar el modelo en una unica GPU de 24-48 GB o en configuraciones con RAM del sistema de 32-48 GiB.
- Evaluacion de cuantizaciones en investigacion: el repo publica matrices de importancia y metricas KL frente a BF16, lo que sirve como banco de pruebas reproducible para estudiar el impacto de la cuantizacion en modelos MoE.
- Procesamiento de conversaciones bilingues ingles-chino: clasificacion, moderacion o generacion de respuestas en entornos con ambos idiomas.
- Servidores compatibles con endpoints: la etiqueta endpoints_compatible indica que puede exponerse tras una API compatible con el formato de endpoints de Hugging Face para prototipado interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Lo unico publicado son metricas de fidelidad de cuantizacion frente a BF16:

| Archivo | KL, WikiText-2 | Mismo token top-1, WikiText-2 | KL, chat | Mismo token top-1, chat |
|---|---:|---:|---:|---:|
| Q8_0 | 0,006 | 96,4% | no medido | no medido |
| Q6_K (v2) | 0,007 | 96,0% | 0,020 | 96,7% |
| Q5_K_M (v2) | 0,011 | 95,4% | 0,023 | 96,1% |
| Q4_K_M-v2 (v2) | 0,022 | 93,3% | 0,033 | 94,7% |
| Q3_K_M (v2) | 0,062 | 89,0% | 0,062 | 91,9% |
| Q4_K_M (original) | 0,101 | 85,7% | no medido | no medido |

WikiText-2 corresponde a 60 fragmentos de 512 tokens del conjunto de test. "Chat" son unos 35.000 tokens de conversaciones reservadas (generales, codigo, matematicas, chino y uso de herramientas). IQ4_XS no fue medido. El autor advierte que son muestras pequenas y no sustituyen a benchmarks de tarea.

## Requisitos de hardware

- VRAM/RAM recomendada por archivo (segun el autor, con margen para runtime, contexto y sistema operativo): BF16 96 GiB o mas; Q8_0 48 GiB o mas; Q6_K 40 GiB o mas; Q5_K_M 36 GiB o mas; Q4_K_M-v2 y Q4_K_M 32 GiB o mas; IQ4_XS 32 GiB o mas; Q3_K_M 24 GiB o mas.
- Tamanos exactos: BF16 72,63 GiB; Q8_0 38,63 GiB; Q6_K 30,22 GiB; Q5_K_M 26,31 GiB; Q4_K_M-v2 22,64 GiB; Q4_K_M 21,94 GiB; IQ4_XS 19,44 GiB; Q3_K_M 18,23 GiB.
- Cabe en GPU de consumo: Q3_K_M e IQ4_XS pueden ajustarse en GPUs de 24 GB solo con contexto reducido o descarga parcial a RAM; Q4_K_M-v2 y Q5_K_M requieren 24-32 GB o mas (p. ej. RTX 3090/4090 de 24 GB con offload parcial, o GPUs de 32-48 GB).
- GPU profesionales recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB para Q5_K_M en adelante.
- Opciones de despliegue: exclusivamente llama.cpp por ahora, usando la rama `feature/g9v3-support` del fork de linuxid10t; las builds estandar de llama.cpp no cargan este modelo hasta que se integre el soporte G9v3 upstream. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La informacion disponible no incluye modelos comparables con datos verifiables. A continuacion se indican unicamente los datos del propio modelo, sin inventar cifras de terceros:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Benchmarks |
|---|---|---|---|---|---|
| G9v3-39A5B (GGUF) | ~39B totales / ~5B activos | 131.072 | Apache-2.0 | GGUF no oficial en Hugging Face | no disponibles |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

Punto de referencia util solo por tamano: dentro del mismo repo, la comparativa relevante es entre cuantizaciones del propio modelo (ver tabla de fidelidad frente a BF16 en la seccion de benchmarks).

## Limitaciones y advertencias

- Modelo base en vista previa: el autor califica el lanzamiento como preview, por lo que el comportamiento puede cambiar en versiones posteriores.
- Conversion no oficial: no ha sido validada por AI9Stars y no cuenta con soporte upstream en llama.cpp; requiere una rama especifica del fork.
- Idiomas limitados a ingles y chino: no hay soporte declarado de castellano ni de otros idiomas.
- Riesgo de alucinacion inherente a un modelo generativo sin benchmarks de tarea publicados; no hay datos de evaluaciones de veracidad.
- Sesgos conocidos: no se documentan en la informacion disponible.
- Las metricas de calidad publicadas son de fidelidad de cuantizacion con muestras pequenas; no sustituyen a benchmarks de tarea.
- Licencia Apache-2.0 permite uso comercial, pero al derivar de un modelo base en preview conviene revisar la model card de ai9stars/G9v3-39A5B por si impone condiciones adicionales.
- Los requisitos de memoria son orientativos y crecen con el tamano de contexto y los ajustes de llama.cpp; con 131.072 tokens la KV cache es significativa.
- IQ4_XS no fue medido frente a BF16, por lo que su degradacion exacta es desconocida.

## Enlaces

- Repositorio GGUF: https://huggingface.co/linuxid10t/G9v3-39A5B-GGUF
- Modelo base: https://huggingface.co/ai9stars/G9v3-39A5B
- Rama de llama.cpp con soporte G9v3: https://github.com/linuxid10t/llama.cpp/tree/feature/g9v3-support
- Matriz de importancia (original): archivo `G9v3-39A5B.imatrix.gguf` en el repositorio
- Matriz de importancia v2: archivo `G9v3-39A5B.imatrix-v2.gguf` en el repositorio
