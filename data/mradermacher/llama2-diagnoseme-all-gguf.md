# mradermacher/llama2-diagnoseme-all-GGUF

## Resumen

`mradermacher/llama2-diagnoseme-all-GGUF` es una coleccion de cuantizaciones GGUF del modelo base `pavlopt/llama2-diagnoseme-all`, un ajuste fino de Llama 2 orientado aparentemente a tareas de diagnostico (el nombre sugiere ambito medico, aunque la model card no lo confirma). El trabajo de cuantizacion lo firma mradermacher, un autor conocido en el ecosistema por producir versiones GGUF de modelos populares para su uso en llama.cpp, Ollama y otros runners ligeros.

El modelo base tiene 6.738.415.616 parametros segun los metadatos del Hub, lo que corresponde a la arquitectura Llama 2 de 7B (aproximadamente 6.700 millones de parametros). Las cuantizaciones van desde Q2_K (2,6 GB) hasta f16 (13,6 GB), con variantes intermedias Q3, Q4, Q5, Q6 y Q8, lo que permite desplegar el modelo en hardware muy diverso, desde portatiles con GPU modesta hasta estaciones de trabajo.

La relevancia de esta ficha es practica: permite ejecutar un ajuste especializado de Llama 2 en local con llama.cpp u Ollama, sin necesidad de infraestructura de inferencia pesada. No obstante, la informacion publica es muy escasa: no se detalla el dataset de entrenamiento, no hay benchmarks, no se especifica licencia y el pipeline no esta declarado. Todo ello limita la evaluacion rigurosa del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 2, segun el nombre y el tamano de pesos) |
| Parametros totales | 6.738.415.616 (aprox. 6,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Llama 2 usa 4096 tokens, pero no se confirma en la informacion proporcionada) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de Llama 2, por lo que hereda la arquitectura transformer decoder-only con atencion causal, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El repositorio aqui descrito no contiene el modelo original sino sus versiones cuantizadas en formato GGUF, generadas con las herramientas de llama.cpp. Las cuantizaciones son estaticas (no hay variantes con imatrix segun la propia model card), lo que implica que la calibracion se hace por tipo de tensor sin ponderacion por importancia.

No se dispone de informacion sobre el dataset de entrenamiento del ajuste fino `pavlopt/llama2-diagnoseme-all`: no se indica numero de tokens, composicion, ni si hubo RLHF, DPO o ajuste supervisado. El nombre "diagnoseme" sugiere un corpus de diagnostico (posiblemente medico), pero no hay confirmacion documental. Tampoco se detallan innovaciones tecnicas adicionales mas alla de la cuantizacion.

## Capacidades

- Generacion de texto en ingles, heredada de Llama 2.
- Razonamiento basico y respuesta a preguntas, condicionado por el ajuste fino del modelo base.
- Presunta especializacion en tareas de diagnostico (por el nombre del modelo base), sin documentacion que lo respalde.
- No se confirma soporte de tool calling ni function calling.
- No se confirma soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles segun los metadatos.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Inferencia local en portatiles: con la cuantizacion Q4_K_M (4,2 GB) el modelo cabe en GPUs consumer de 6-8 GB de VRAM y permite experimentar con un ajuste de Llama 2 sin conexion.
- Prototipado de asistentes de dominio sanitario: dado el nombre del modelo base, puede usarse como punto de partida para probar respuestas a preguntas de diagnostico, siempre con supervision humana y sin valor clinico.
- Despliegue en edge con llama.cpp: la version Q2_K (2,6 GB) permite ejecucion en CPU en equipos modestos, util para demos offline.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes que permiten medir el impacto de la cuantizacion en perplejidad y calidad de respuesta sobre un mismo ajuste fino.
- Integracion en pipelines de investigacion: sirve como baseline cuantizado para estudiar el comportamiento de Llama 2 ajustado en tareas especificas antes de invertir en modelos mayores.
- Educacion y docencia: util para ilustrar el flujo completo de cuantizacion GGUF (descarga del base, conversion, publicacion) en cursos de IA open source.
- Pruebas de concepto de asistentes conversacionales en ingles: con Q5_K_M (4,9 GB) se obtiene buena calidad en GPU de 8 GB para dialogos multi-turno de longitud moderada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3 GB (Q2_K) y 14 GB (f16), pasando por 4-5 GB en Q4/Q5 y 7-8 GB en Q8_0.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para las variantes de mayor precision; A100/H100 solo si se busca throughput alto con lotes grandes.
- Cabe en GPU consumer: si, practicamente todas las variantes hasta Q8_0 en GPUs de 8 GB o mas; Q2_K y Q3 caben incluso en 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con la API de OpenAI mediante llama.cpp server.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen fuertemente del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| llama2-diagnoseme-all-GGUF (este) | 6,7B | no disponible | no disponible | GGUF | Ajuste especializado sin benchmarks publicos |
| Llama 2 7B Chat (Meta) | 6,7B | 4096 | Llama 2 Community License | safetensors, GGUF | Modelo generalista con benchmarks publicos |
| Mistral 7B Instruct | 7,2B | 8192 | Apache 2.0 | safetensors, GGUF | Alternativa open source con licencia permisiva |
| Zephyr 7B Beta | 7,2B | 4096 | MIT | safetensors, GGUF | Ajuste DPO con benchmarks publicos |

La comparativa es aproximada: no hay datos de rendimiento del modelo evaluado, por lo que la eleccion frente a alternativas debe basarse en la licencia, el soporte y la disponibilidad de evaluaciones, donde este repositorio queda en desventaja.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publica de calidad en tareas de diagnostico ni en tareas generales.
- Licencia no declarada: no se puede garantizar el uso comercial; hay que consultar el modelo base `pavlopt/llama2-diagnoseme-all` antes de desplegar.
- Riesgo de alucinacion elevado en dominio sanitario: cualquier uso en diagnostico requiere validacion clinica y supervision humana.
- Solo ingles: no se ha entrenado ni evaluado para castellano.
- Contexto no confirmado: si hereda Llama 2, sera de 4096 tokens, insuficiente para documentos largos.
- Cuantizaciones estaticas sin imatrix: las variantes de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad.
- Modelo base de 2023: por arquitectura y fecha, esta por detras de modelos actuales en razonamiento y codigo.
- Repositorio con muy poca traccion (4 descargas, 0 likes): no hay comunidad que reporte problemas ni mejoras.
- El nombre sugiere ambito medico, pero no hay documentacion que acredite el corpus ni la metodologia del ajuste fino.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/llama2-diagnoseme-all-GGUF
- Modelo base: https://huggingface.co/pavlopt/llama2-diagnoseme-all
- Pagina de descargas del autor: https://hf.tst.eu/model#llama2-diagnoseme-all-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
