# mradermacher/IndustryVL-2B-Instruct-GGUF

## Resumen

IndustryVL-2B-Instruct es un modelo vision-lenguaje (VLM) bilingue chino-ingles orientado a inspeccion visual industrial y respuesta a preguntas sobre imagenes de dominio industrial (industrial-VQA). El modelo original lo desarrolla XiaofengAlg, y esta ficha corresponde a la version cuantizada en GGUF publicada por mradermacher, que facilita su ejecucion en entornos con llama.cpp y hardware modesto. La arquitectura se basa en Qwen2-VL, segun indican las etiquetas del repositorio.

El modelo cuenta con aproximadamente 1.777 millones de parametros (1,77 B), lo que lo situa en la gama compacta de los VLM y permite desplegarlo en GPU de consumo e incluso en CPU con cuantizaciones bajas. Esta pensado para tareas de inspeccion, descripcion y diagnostico sobre imagenes tecnicas, con soporte bilingue zh/en. El contexto maximo no esta documentado en la informacion disponible.

La relevancia de esta publicacion radica en la disponibilidad de cuantizaciones estaticas (desde Q2_K hasta f16) bajo licencia Apache 2.0, lo que reduce la barrera de entrada para prototipos de vision industrial en produccion. No obstante, el repositorio no incluye datos de benchmarks ni detalles de entrenamiento, por lo que su evaluacion debe hacerse de forma empirica sobre el caso de uso concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje basada en Qwen2-VL (segun etiquetas del repo) |
| Parametros totales | 1.777.088.000 (aprox. 1,77 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (version cuantizada); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo se apoya en la arquitectura Qwen2-VL, un transformer multimodal que combina un codificador visual con un modelo de lenguaje para procesar imagenes y texto de forma conjunta. El numero de parametros reportado en safetensors es de 1.777.088.000, coherente con un VLM compacto de la familia de 2B. No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado adicional.

Tampoco se documentan innovaciones tecnicas especificas del modelo (por ejemplo, decodificacion especulativa o mecanismos de atencion lineal) mas alla de las propias de la arquitectura Qwen2-VL. Esta version concreta es una cuantizacion estatica realizada por mradermacher; la model card indica que no se han generado cuantizaciones ponderadas/imatrix en el momento de la publicacion.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre imagenes (VQA) en dominio industrial.
- Descripcion y analisis de imagenes tecnicas, con orientacion a inspeccion visual.
- Razonamiento multimodal bilingue chino-ingles.
- Conversacion multi-turno (etiqueta conversational en el repositorio).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades de codigo, matematicas o audio: no disponible en la informacion.

## Casos de uso

- Inspeccion visual de defectos en linea de produccion: el modelo recibe imagenes de piezas y responde preguntas sobre la presencia de anomalias, aprovechando su especializacion en industrial-VQA y su tamano reducido para inferencia en el borde.
- Asistencia tecnica en mantenimiento: un operario sube una foto de un componente y consulta al modelo sobre estado, posibles fallos o pasos de comprobacion, en chino o ingles.
- Documentacion automatica de inventario industrial: descripcion de imagenes de almacen y generacion de etiquetas textuales para catalogos, con un coste de computo bajo gracias a las cuantizaciones Q4/Q5.
- Control de calidad asistido por VLM en prototipos: integracion en pipelines de vision para preclasificar imagenes antes de la revision humana, usando Q4_K_M como equilibrio entre calidad y velocidad.
- Formacion de operarios: generacion de explicaciones sobre imagenes de equipos o procesos, en formato conversacional multi-turno.
- Despliegue en entornos con recursos limitados: ejecucion en CPU o GPU de consumo mediante llama.cpp y GGUF, util para pruebas de concepto en planta sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): aproximadamente 0,9 GB en Q2_K, 1,2 GB en Q4_K_M, 2,0 GB en Q8_0 y 3,7 GB en f16; a esto hay que sumar la memoria del codificador visual y del contexto.
- GPU recomendadas: cualquier GPU con 4-8 GB de VRAM es suficiente para cuantizaciones Q4-Q8; para f16 se recomienda al menos 6-8 GB. Modelos como RTX 3060, RTX 4060, RTX 4090 o A100 no suponen ningun problema.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con 6 GB o mas en cuantizaciones Q4/Q5.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) para GGUF; el modelo base puede ejecutarse con transformers y, potencialmente, con vLLM/TGI si se soporta la arquitectura Qwen2-VL en la version correspondiente.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| IndustryVL-2B-Instruct (esta ficha) | ~1,77 B | no disponible | Apache 2.0 | GGUF / safetensors | Especializado en industrial-VQA, bilingue zh/en |
| Qwen2-VL-2B-Instruct | ~2 B | no disponible en esta ficha | Apache 2.0 | safetensors / GGUF | Base arquitectonica generalista, sin especializacion industrial |
| Modelos VLM de 2B alternativos | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de resultados de benchmarks que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- No se han publicado datos de entrenamiento ni evaluacion, por lo que el rendimiento real en tareas fuera del dominio industrial es incierto.
- Riesgo de alucinacion en descripciones de imagenes y respuestas tecnicas, especialmente con cuantizaciones agresivas (Q2_K, Q3_K_S).
- Soporte limitado a chino e ingles; no se garantiza un buen comportamiento en castellano.
- La longitud de contexto no esta documentada, lo que dificulta planificar conversaciones largas o imagenes de alta resolucion.
- Aunque la licencia es Apache 2.0, conviene verificar los terminos del modelo base y de los datos de entrenamiento antes de un uso comercial critico.
- Las cuantizaciones Q3_K_M se marcan como de menor calidad en la propia model card; para produccion se recomienda Q4_K_M o superior.
- No hay informacion sobre sesgos especificos del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/IndustryVL-2B-Instruct-GGUF
- Modelo base: https://huggingface.co/XiaofengAlg/IndustryVL-2B-Instruct
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#IndustryVL-2B-Instruct-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
