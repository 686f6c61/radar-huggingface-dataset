# hletrd/Qwen3.8-27B-Uncensored-NVFP4

## Resumen

hletrd/Qwen3.8-27B-Uncensored-NVFP4 es una cuantizacion en formato NVFP4 (FP4 de 4 bits con escalas de bloque, generada con NVIDIA ModelOpt) del modelo Qwen/Qwen3.8-27B, publicada por el usuario hletrd el 11 de diciembre de 2026 y actualizada el 29 de diciembre de 2026. Se trata de una variante "abliterated" y "uncensored", es decir, con las capas de rechazo atenuadas mediante tecnicas de abliteration, distribuida en safetensors y consumible con la libreria transformers.

El modelo es multimodal de tipo image-text-to-text con pipeline conversacional, etiquetado con la arquitectura qwen3_5 y con soporte declarado de ingles y coreano. Su interes practico reside en ofrecer una version de 4 bits del modelo base de 27.000 millones de parametros, lo que reduce el peso del repositorio a 20,6 GB frente a los aproximadamente 54 GB que ocuparia el modelo en BF16, a cambio de asumir la perdida de calidad inherente a la cuantizacion FP4 y, sobre todo, la ausencia de filtros de seguridad del modelo original.

El repositorio tiene acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. Acumula 421 descargas y 0 likes en el momento de la consulta, y su licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), etiqueta de arquitectura qwen3_5; detalles internos de capas y atencion no disponibles |
| Parametros totales | 27B segun el nombre del modelo y el modelo base; el recuento de parametros del repo no esta verificado |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 con escalas de bloque via NVIDIA ModelOpt); el repo se etiqueta tambien como 8-bit |
| Idiomas soportados | en (ingles), ko (coreano) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La informacion disponible identifica el modelo como una cuantizacion NVFP4 de Qwen/Qwen3.8-27B, un modelo del que no se detallan en esta ficha el numero de capas, la dimension de atencion ni la configuracion exacta del codificador visual. La cuantizacion NVFP4 es un esquema de 4 bits con escalas de bloque compartidas desarrollado por NVIDIA e implementado en ModelOpt, pensado para acelerar la inferencia en GPU Blackwell y, con soporte adecuado de kernels, en generaciones anteriores.

No se publica informacion sobre el corpus de entrenamiento, el numero de tokens vistos, la composicion del dataset, ni si hubo fases de RLHF o DPO. Como modificacion sobre el modelo base, la variante "abliterated/uncensored" implica una intervencion sobre los pesos o las activaciones para reducir el comportamiento de rechazo aprendido durante el alineamiento; el autor no detalla la metodologia empleada ni los datos usados para validar el resultado.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y coreano.
- Comprension de imagenes (pipeline image-text-to-text) con generacion de texto a partir de instrucciones y entradas visuales.
- Razonamiento y respuesta a instrucciones, condicionado por el alineamiento reducido del modelo abliterated.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito con etiquetas think: el modelo base no documenta esta capacidad en la informacion disponible.
- Capacidades de codigo, matematicas o audio concretas: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre desalineamiento y jailbreaks: el modelo permite estudiar de forma reproducible como se comporta un modelo de 27B con los filtros de rechazo atenuados, comparando sus respuestas con la version original de Qwen.
- Evaluacion de cuantizacion FP4: util para medir la degradacion de calidad (perplejidad, benchmarks de razonamiento) entre el modelo base en BF16 y su version NVFP4, y validar kernels de 4 bits en pipelines propios.
- Despliegue en entornos con VRAM limitada: el tamano de 20,6 GB en disco permite ejecutar un modelo de 27B en GPUs consumer de 24 GB como la RTX 4090, algo inviable en BF16 sin offload.
- Redaccion y generacion de contenido creativo sin rechazos en dominios como ficcion, guiones o narrativa: la ausencia de filtros permite trabajar con temas delicados sin bloqueos, bajo responsabilidad del operador.
- Analisis de imagenes y transcripcion descriptiva en coreano e ingles: el pipeline image-text-to-text sirve para tareas de captioning y VQA en ambos idiomas.
- Integracion en flujos de trabajo con transformers: al publicarse en safetensors con la libreria transformers, se puede cargar con AutoModel y AutoProcessor para prototipos rapidos.
- Bases de datos conversacionales o asistentes internos de uso privado: desplegable en infraestructura propia sin depender de APIs externas, con la advertencia de que la salida no esta alineada con politicas de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, ni del modelo cuantizado ni de su base. Tampoco se documenta la diferencia de calidad respecto a Qwen/Qwen3.8-27B en BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 20,6 GB en disco en NVFP4. Como referencia, una carga con overhead de activaciones y KV cache para un modelo de 27B en 4 bits puede requerir entre 22 y 28 GB segun longitud de contexto y batch, aunque este dato no se publica oficialmente.
- GPU recomendadas: GPUs NVIDIA Blackwell (B200, GB200, RTX 50) cuentan con soporte nativo de NVFP4; las generaciones anteriores (Ada/RTX 4090, Hopper/H100, Ampere/A100) necesitan kernels que implementen FP4 emulado o decompresion, con rendimiento no garantizado.
- GPU consumer: cabe en 24 GB (RTX 4090, RTX 5090) si el overhead de runtime no es elevado; en 16 GB no cabria sin offload a CPU o descarga de capas.
- Opciones de despliegue: transformers (soporte oficial declarado); vLLM, llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible y, en el caso de llama.cpp, NVFP4 no es un formato que este soporte de forma nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Acceso |
|---|---|---|---|---|---|
| hletrd/Qwen3.8-27B-Uncensored-NVFP4 | 27B (sin verificar) | no disponible | NVFP4, safetensors | apache-2.0 | Gated |
| Qwen/Qwen3.8-27B | 27B | no disponible | BF16, safetensors | apache-2.0 | Segun el autor |
| Variantes uncensored en otros formatos del mismo base | 27B | no disponible | no disponible | apache-2.0 (heredada) | no disponible |

El modelo base Qwen/Qwen3.8-27B es la alternativa directa cuando se requiere una salida alineada y maxima calidad numerica. Las variantes "uncensored" del mismo base en GGUF o en cuantizaciones de 8 bits permitirian mayor compatibilidad con llama.cpp, pero no se dispone de datos verificados sobre su existencia en la informacion proporcionada.

## Limitaciones y advertencias

- Eliminacion parcial de los filtros de seguridad: siempre existe riesgo de generar contenido danino, ilegal o gravemente perjudicial; el operador es plenamente responsable de las salidas.
- Riesgo de alucinacion: como cualquier LLM de su tamano, y agravado por la cuantizacion FP4, puede producir informacion factualmente incorrecta con alta confianza.
- Idiomas limitados: solo ingles y coreano de forma declarada; el castellano no figura, por lo que la calidad en espanol no esta garantizada.
- Contexto y arquitectura no documentados: la ficha del repo no indica longitud de contexto ni configuracion de capas, lo que complica planificar despliegues.
- Restricciones de cuantizacion: NVFP4 requiere kernels especificos; en hardware no Blackwell el rendimiento puede degradarse o no estar soportado. El recuento de parametros y la eficiencia real de la cuantizacion no estan verificados por el autor.
- Licencia Apache 2.0: permite uso comercial, pero no exime del cumplimiento de normativa aplicable (reglamentos de IA, proteccion de datos) ni de las condiciones de la variante abliterated, que podrian afectar a la imagen del proyecto.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face para descargar, lo que puede complicar la automatizacion en CI.
- Mantenimiento comunitario: autor individual con 0 likes y 421 descargas, sin evidencia de soporte continuado.
- No se documenta ninguna evaluacion empírica: no hay benchmarks que acrediten la calidad tras la abliteration ni tras la cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- NVIDIA ModelOpt (herramienta de cuantizacion NVFP4): no disponible en la informacion proporcionada
- Paper o blog del modelo base: no disponible en la informacion proporcionada
- Repositorio de codigo o demo: no disponible en la informacion proporcionada
