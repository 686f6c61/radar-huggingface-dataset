# mradermacher/Ornith1.5-9B-3MPER0RR-abliterated-DeepSeek-V4.1-Flash-i1-GGUF

## Resumen

`mradermacher/Ornith1.5-9B-3MPER0RR-abliterated-DeepSeek-V4.1-Flash-i1-GGUF` es una coleccion de cuantizaciones GGUF en formato imatrix (prefijo `i1`) generada por mradermacher a partir del modelo base `3MPER0RR/Ornith1.5-9B-BF16-GGUF-Q8_0-Q4_K_M-3MPER0RR-abliterated-DeepSeek-V4.1-Flash`. El modelo subyacente tiene 8.953.803.264 parametros (aproximadamente 9B) y combina linaje declarado de Ornith1.5, Qwen3.5 y las series DeepSeek-V4 y DeepSeek-V4.1-Flash, segun las etiquetas del repositorio. Su proposito declarado es el razonamiento con cadena de pensamiento y la generacion de codigo, con enfasis en programacion competitiva, tras un proceso de ajuste supervisado (SFT) sobre datasets de destilacion de DeepSeek.

El repositorio es relevante para desarrolladores que necesitan ejecutar un modelo de 9B en hardware de consumo o en servidores modestos mediante llama.cpp y derivados, con opciones que van de 3,1 GB (IQ1_M) a 7,5 GB (Q6_K). Se trata de un derivado "abliterated", es decir, con las capas de rechazo atenuadas respecto al modelo original, y de una cuantizacion de tercera parte: no es un lanzamiento oficial del autor del modelo base. El repo ocupa 112,0 GB porque agrupa todas las variantes de cuantizacion, no porque el modelo requiera ese espacio en ejecucion.

No se dispone de informacion sobre longitud de contexto, composicion del dataset de entrenamiento, procesos de RLHF o DPO, ni resultados de benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante en la informacion disponible); etiquetas indican linaje Ornith1.5 / Qwen3.5 |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF imatrix: IQ1_M, IQ2_XXS, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_M, Q3_K_M, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q6_K (mas archivo imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (imatrix); el modelo base del que deriva se distribuye en BF16, Q8_0 y Q4_K_M y referencia safetensors |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna mas alla de las etiquetas del repositorio, que apuntan a una familia transformer con linaje declarado de Ornith1.5 y Qwen3.5. El modelo base se distribuye como un merge ("merged" en las etiquetas) en BF16 con cuantizaciones Q8_0 y Q4_K_M, y esta etiquetado como `conversational` y compatible con endpoints. El numero de parametros registrado en los metadatos del Hub es de 8.953.803.264, coherente con un modelo denso de clase 9B.

El entrenamiento del modelo base se asocia, segun los campos de metadatos, a ajuste supervisado (SFT) con destilacion y razonamiento de tipo chain-of-thought, sobre dos datasets: `Jackrong/DeepSeek-V4-Distill-8000x` y `Jackrong/DeepSeek-V4.1-Flash-Nemotron-Competitive-Coding-Distill`. El segundo esta orientado a programacion competitiva. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF, DPO o aprendizaje por refuerzo verificado. Tampoco se documenta que tecnica concreta se uso para el proceso de "abliteration" ni su impacto medido en calidad.

La aportacion propia de este repositorio es la cuantizacion: mradermacher ha generado variantes GGUF con calibracion imatrix (weighted/imatrix quants), lo que suele mejorar la fidelidad de las cuantizaciones de baja precision respecto a las estaticas equivalentes. El autor advierte que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamano similar, y recomienda en particular i1-Q4_K_M (5,8 GB, "fast, recommended"), i1-Q4_K_S (5,5 GB, "optimal size/speed/quality") y i1-Q6_K (7,5 GB, "practically like static Q6_K").

## Capacidades

- Generacion de texto conversacional en ingles, orientada a instrucciones.
- Razonamiento explicito con cadena de pensamiento (etiquetas de tipo think, segun las etiquetas `reasoning` y `chain-of-thought`).
- Generacion de codigo con enfasis en programacion competitiva, derivado del dataset de destilacion Nemotron-Competitive-Coding.
- Destilacion de patrones de razonamiento procedentes de DeepSeek-V4 y DeepSeek-V4.1-Flash.
- Modo conversacional y soporte de servicios compatibles con endpoints (etiqueta `endpoints_compatible`).
- Capacidad multimodal: la model card de mradermacher incluye una nota generica que indica que se trata de un modelo de vision y que los archivos `mmproj`, si existen, estarian en el repositorio estatico. No se confirma en los metadatos si este modelo concreto incluye proyeccion de vision.
- Multilingue: no. El unico idioma declarado es ingles.
- Tool calling, function calling y uso de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia a desarrolladores en resolucion de problemas de algoritmia y programacion competitiva: el modelo se ha entrenado sobre un dataset especifico de programacion competitiva de DeepSeek-V4.1-Flash, por lo que un asistente local que sugiera enfoques, complejidad asintotica y soluciones candidatas es un uso directo y alineado con los datos de entrenamiento.
- Generacion y revision de codigo en editor local: con la cuantizacion i1-Q4_K_M (5,8 GB) puede ejecutarse en una GPU de consumo de 8 GB o 12 GB, integrarse en extensiones tipo autocomplete o revision de parches sin enviar codigo a un servicio externo, y combinarse con un modelo mayor si se necesita supervision adicional.
- Razonamiento paso a paso en entornos sin conexion: la cuantizacion IQ4_XS o Q4_K_S permite desplegar un asistente con modo de razonamiento en portatiles con 8 GB de VRAM o incluso en CPU con llama.cpp, util para entornos de desarrollo aislados o prototipos en local.
- Experimentacion en investigacion sobre destilacion y abliteration: el repositorio permite comparar el modelo "abliterated" frente a variantes con rechazo intacto, y evaluaciones de fidelidad de las distintas cuantizaciones imatrix desde IQ1_M hasta Q6_K con un mismo punto de partida.
- Construccion de pipelines de conversion y cuantizacion: el repositorio incluye el archivo `.imatrix.gguf`, que sirve para reproducir o regenerar cuantizaciones propias y ensayar combinaciones de precision y tamano en despliegues con memoria limitada.
- Educacion y demos de razonamiento automatico: para explicar el funcionamiento de la cadena de pensamiento o el despliegue de modelos GGUF en una asignatura o taller, este modelo de 9B y su gama de cuantizaciones cubren desde una demo en CPU (IQ2_M, 3,8 GB) hasta una demo a velocidad interactiva (Q4_K_M, 5,8 GB).
- Evaluacion de sesgos y seguridad de modelos abliterated: las variantes sin capas de rechazo son un objeto de estudio habitual en evaluaciones de seguridad y utilidad; el repositorio ofrece multiples precisiones y una licencia permisiva que facilitan su uso en entornos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. En concreto, ni la model card del repositorio de cuantizaciones ni los metadatos del Hub incluyen cifras de MMLU, HumanEval, GSM8K, AIME ni de evaluaciones de programacion competitiva. Tampoco se documentan mediciones de perplejidad por cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: aproximadamente 3,1 GB para i1-IQ1_M; 3,8 GB para i1-IQ2_M; 4,6 GB para i1-IQ3_M; 5,5 GB para i1-Q4_K_S; 5,8 GB para i1-Q4_K_M; 7,5 GB para i1-Q6_K. Hay que sumar el espacio de la ventana de contexto, que no esta documentado.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 3070, RTX 4070) para cuantizaciones de 4 a 6 bits; 12 GB (RTX 3060 12 GB, RTX 4070 Ti) para Q6_K con contexto amplio. En hardware profesional, A100, H100, L40S o A10 son sobredimensionadas para un modelo de 9B y solo se justificarian por concurrencia o por servir en paralelo.
- Cabe en GPU de consumo: si. Las cuantizaciones IQ2 a Q6 entran en tarjetas de 4 a 8 GB de VRAM, siempre que el contexto adicional lo permita.
- Opciones de despliegue: llama.cpp y sus derivados (llama-server, Ollama, LM Studio, KoboldCpp, text-generation-webui), adaptadores compatibles con el formato GGUF y servidores que hagan de puente con endpoints compatibles. El repo incluye el archivo imatrix para crear cuantizaciones propias con llama-quantize. vLLM y TGI no consumen GGUF de forma nativa en todas sus versiones; para ese tipo de servidor habria que acudir a una variante en safetensors del modelo base, cuyas caracteristicas no se detallan aqui.
- Latencia y throughput: no disponibles. No hay cifras publicadas de tokens por segundo para ninguna cuantizacion ni por tipo de hardware.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de informacion detallada sobre los modelos base alternativos en la busqueda proporcionada, por lo que la comparativa se limita a caracteristicas estructurales declaradas en los metadatos.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith1.5-9B-3MPER0RR-abliterated-DeepSeek-V4.1-Flash (i1 GGUF, este repo) | 8,95B | no disponible | GGUF imatrix (i1) | apache-2.0 | Hugging Face, 0 descargas, 0 likes en el momento de la consulta |
| Ornith1.5-9B-3MPER0RR-abliterated-DeepSeek-V4.1-Flash (GGUF estatico, mismo autor) | 8,95B | no disponible | GGUF estatico + mmproj (si los hay) | apache-2.0 | Hugging Face |
| Ornith1.5-9B-BF16-GGUF-Q8_0-Q4_K_M-3MPER0RR-abliterated-DeepSeek-V4.1-Flash (modelo base) | 8,95B | no disponible | BF16, Q8_0, Q4_K_M | apache-2.0 (heredada) | Hugging Face |

No se dispone de datos sobre modelos comparables de otras familias (por ejemplo, de 9B de clase Qwen o Llama) dentro de la informacion proporcionada, ni de evaluaciones cotejadas que permitan afirmar ventajas o desventajas de rendimiento.

## Limitaciones y advertencias

- Sesgos y seguridad: el modelo es un derivado "abliterated"; las capas de rechazo han sido atenuadas respecto al original. Es esperable una menor adherencia a politicas de contenido y un mayor riesgo de generar material sensible o sesgado. No se han publicado evaluaciones de seguridad.
- Alucinacion: al ser una destilacion sobre datos de razonamiento y programacion competitiva, es probable que aparezca contenido incorrecto o inventado cuando se le piden hechos, referencias o resultados fuera de su dominio; no se dispone de mediciones de tasa de alucinacion.
- Idiomas: solo ingles declarado. El castellano no esta soportado oficialmente y su calidad no esta evaluada.
- Contexto: la longitud de contexto no se indica en la informacion disponible, por lo que no se puede garantizar el rendimiento en conversaciones o ficheros largos.
- Licencia: apache-2.0 según los metadatos del Hub, pero esta licencia procede del repositorio y no se acompanan los terminos originales del modelo base ni de los datos de destilacion. Antes de un uso comercial conviene verificar las condiciones de los datasets `Jackrong/DeepSeek-V4-Distill-8000x` y `Jackrong/DeepSeek-V4.1-Flash-Nemotron-Competitive-Coding-Distill`, asi como las del autor del modelo base.
- Cuantizaciones: las variantes de baja precision (IQ1_M, IQ2_XXS, Q2_K_S) estan etiquetadas por el propio autor como de calidad muy baja o "desperate". Las cuantizaciones inferiores a 4 bits degradan de forma apreciable el razonamiento y el codigo.
- Trazabilidad y soporte: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y no ha sido generado por el autor original del modelo. No hay informacion publica de incidencias, versionado de la cuantizacion distinta de la etiqueta `readme_rev: 1`, ni garantia de mantenimiento.
- Vision: la nota sobre `mmproj` es generica de la plantilla del cuantizador y no confirma que esta variante tenga capacidad de vision; hay que comprobar el repositorio estatico antes de asumirlo.
- Produccion: al no haber benchmarks publicados, no se recomienda su adopcion en produccion sin una evaluacion propia en las tareas objetivo frente al modelo base sin abliterar.

## Enlaces

- Repositorio de cuantizaciones i1 (este modelo): https://huggingface.co/mradermacher/Ornith1.5-9B-3MPER0RR-abliterated-DeepSeek-V4.1-Flash-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Ornith1.5-9B-3MPER0RR-abliterated-DeepSeek-V4.1-Flash-GGUF
- Modelo base: https://huggingface.co/3MPER0RR/Ornith1.5-9B-BF16-GGUF-Q8_0-Q4_K_M-3MPER0RR-abliterated-DeepSeek-V4.1-Flash
- Dataset de destilacion DeepSeek-V4: https://huggingface.co/datasets/Jackrong/DeepSeek-V4-Distill-8000x
- Dataset de destilacion DeepSeek-V4.1-Flash (programacion competitiva): https://huggingface.co/datasets/Jackrong/DeepSeek-V4.1-Flash-Nemotron-Competitive-Coding-Distill
- Pagina de resumen y lista de descargas del autor: https://hf.tst.eu/model#Ornith1.5-9B-3MPER0RR-abliterated-DeepSeek-V4.1-Flash-i1-GGUF
- Guia de uso de ficheros GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion y FAQ del autor: https://huggingface.co/mradermacher/model_requests
- Comparativa de calidad de tipos de cuantizacion (grafico de ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
