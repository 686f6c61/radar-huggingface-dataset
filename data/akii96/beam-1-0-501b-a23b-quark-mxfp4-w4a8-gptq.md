# akii96/Beam-1.0-501B-A23B-Quark-MXFP4-W4A8-GPTQ

## Resumen

Beam-1.0-501B-A23B-Quark-MXFP4-W4A8-GPTQ es una cuantizacion experimental del modelo base reflection/Beam-1.0-501B-A23B, un modelo de mezcla de expertos (MoE) con 501.000 millones de parametros totales y 23.000 millones activos. La cuantizacion ha sido realizada por el usuario akii96 mediante la herramienta AMD Quark en su version 0.14.1, aplicando un esquema de pesos MXFP4 con runtime W4A8 y una tecnica hibrida LocalHessian seguida de GPTQ.

El objetivo de esta publicacion es reducir el peso en disco y los requisitos de memoria del modelo base manteniendo la precision en los componentes criticos. Para ello, solo los expertos enrutados de las capas 3 a 51 se han cuantizado a OCP MXFP4, mientras que la atencion, las capas densas iniciales, el router, los embeddings y las normas permanecen en BF16 o F32. El repositorio ocupa 93,2 GB y esta pensado para su despliegue con vLLM.

Su relevancia radica en que permite ejecutar un MoE de medio billon de parametros en infraestructura con VRAM limitada respecto a la version original en BF16, aunque se trata de una cuantizacion no oficial y sin benchmarks publicados todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con atencion transformer; capas densas en 0-2 y expertos enrutados en capas 3-51 |
| Parametros totales | 501B (segun nomenclatura del modelo base) |
| Parametros activos | 23B (segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 peso-only (W4A8 runtime), group_size=32, formato e8m0, pack_method="reorder"; GPTQ con block_size=128, damp_percent=1.0, desc_act=True |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos: las tres primeras capas (0-2) son densas, mientras que las capas 3 a 51 contienen expertos enrutados por un router `mlp.gate`. Esta cuantizacion no retrena ni modifica la arquitectura; unicamente transforma los pesos de los expertos a OCP MXFP4.

El proceso de cuantizacion usa AMD Quark 0.14.1 con cuantizacion peso-only y runtime W4A8, agrupando en bloques de 32 elementos con escala e8m0 y metodo de empaquetado "reorder". Para reducir el error de cuantizacion se aplica LocalHessian seguido de GPTQ con bloques de 128, damp_percent de 1,0 y desc_act activado; los expertos frios con menos de 1024 tokens de calibracion se dejan en cuantizacion RTN. La atencion, las capas densas, el router, `embed_tokens`, `lm_head` y las normas se mantienen en BF16/F32. No se dispone de informacion sobre los datos de entrenamiento del modelo base, el numero de tokens utilizados, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva propia de un transformer MoE; no se detallan capacidades especificas del modelo base en la informacion disponible.
- Razonamiento, codigo, matematicas y vision: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo de pensamiento, vision, audio): no disponible.

La informacion proporcionada se limita a los detalles de la cuantizacion, por lo que no se pueden confirmar capacidades funcionales especificas del modelo base.

## Casos de uso

- Despliegue en vLLM: el repositorio esta etiquetado explicitamente para vLLM y usa un esquema de cuantizacion compatible con ese motor. Resulta adecuado para servir el modelo en produccion con kernels optimizados para W4A8 y reducir la VRAM necesaria frente al modelo base en BF16.
- Evaluacion de cuantizacion en MoE de gran tamano: permite a investigadores comparar la calidad de MXFP4 con GPTQ frente al modelo base reflection/Beam-1.0-501B-A23B en tareas propias. Es relevante como caso de estudio de cuantizacion selectiva de expertos congelados en alta precision.
- Prototipos en infraestructura con VRAM limitada: al mantener atencion, router y embeddings en BF16/F32 y cuantizar solo los expertos, puede ejecutarse en configuraciones multipunto donde la version original no cabe, siempre aceptando la perdida de precision inherente a MXFP4.
- Investigacion de cuantizacion W4A8: el modelo sirve como referencia reproducible del pipeline LocalHessian seguido de GPTQ con Quark 0.14.1, incluida la regla de dejar expertos frios en RTN.
- Despliegue en entornos AMD ROCm: al estar generada con AMD Quark, es una opcion razonable para equipos con GPUs AMD que quieran servir un MoE de gran tamano.
- Baseline experimental para comparar metodos de cuantizacion MXFP4 frente a otros formatos (FP8, AWQ o GPTQ puro) en modelos de escala 500B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las evaluaciones "coming soon" y no incluye comparaciones numericas frente al modelo base ni frente a otras alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia, los pesos del repositorio suman 93,2 GB, por lo que se requieren al menos dos GPUs de 80 GB o un numero equivalente de aceleradores, mas memoria para el contexto y los buffers de ejecucion.
- GPU recomendadas: no hay recomendaciones oficiales; por el tamano del repositorio, son razonables GPUs con 80 GB de memoria o superior (A100, H100, MI300, MI210), sujeto a soporte del motor vLLM con cuantizacion MXFP4.
- Cabe en consumer GPU: previsiblemente no, dado que el repositorio ocupa 93,2 GB; una RTX 4090 (24 GB) o 5090 (32 GB) no pueden alojar los pesos completos en una sola tarjeta.
- Opciones de despliegue: vLLM es la opcion respaldada por las etiquetas del repositorio. No se mencionan llama.cpp, Ollama ni TGI; la cuantizacion MXFP4 con pack_method "reorder" y runtime W4A8 limita la portabilidad a motores que implementen ese esquema.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| akii96/Beam-1.0-501B-A23B-Quark-MXFP4-W4A8-GPTQ | 501B totales, 23B activos | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| reflection/Beam-1.0-501B-A23B (modelo base) | 501B totales, 23B activos | no disponible | no disponible | no disponible (no se confirma, aunque el derivado declara apache-2.0) | Hugging Face |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para identificar modelos comparables con datos de rendimiento verificables.

## Limitaciones y advertencias

- No es un lanzamiento oficial de AMD; es una cuantizacion experimental realizada por un usuario.
- La cuantizacion MXFP4 con runtime W4A8 introduce perdida de precision en los expertos enrutados y puede degradar el rendimiento frente al modelo base en BF16; no hay benchmarks que cuantifiquen esta perdida.
- Los expertos con menos de 1024 tokens de calibracion se dejan en RTN, lo que puede generar mayor error en expertos poco representados en los datos de calibracion.
- La portabilidad de estos pesos esta limitada a motores que soporten MXFP4 con el empaquetado "reorder" y el runtime W4A8; vLLM es la unica opcion referenciada.
- Licencia apache-2.0 declarada en el derivado, pero no se ofrece informacion sobre la licencia del modelo base reflection/Beam-1.0-501B-A23B; conviene verificar las condiciones antes de un uso comercial.
- Idiomas y longitud de contexto no disponibles, lo que dificulta planificar casos de uso multilingues o con ventanas largas.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad ni de pruebas independientes de calidad.
- Riesgo de alucinacion y sesgos: no evaluados para este modelo ni para su base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/akii96/Beam-1.0-501B-A23B-Quark-MXFP4-W4A8-GPTQ
- Modelo base: https://huggingface.co/reflection/Beam-1.0-501B-A23B
- AMD Quark (herramienta de cuantizacion): no se proporciona enlace en la informacion disponible.
- Papers, blogs, repositorios adicionales o demos: no disponible.
