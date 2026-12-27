# Beer-Gut-Boomer/Qwen4-35B-A3B-Uncensored-Q4_K-Pascal-GP102-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Q4_K-Pascal-GP102-GGUF es una cuantizacion GGUF en Q4_K del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos. La publica el usuario Beer-Gut-Boomer como derivado no oficial del modelo base Qwen/Qwen4-35B-A3B, con modificaciones orientadas a eliminar los filtros de rechazo del modelo original, de ahi el sufijo "Uncensored".

El paquete esta especificamente optimizado para GPUs con arquitectura Pascal de arquitectura de computo sm_61 (Quadro P6000, Tesla P40, GTX 1080 Ti, GP102), un nicho habitualmente excluido de los flujos de cuantizacion modernos. Incluye elementos tecnicos etiquetados como sfnx y dflash2, y declara soporte de vision y de conversacion. El repositorio ocupa 44,8 GB, acumula 3.813 descargas y se creo el 13 de diciembre de 2026, con actualizacion el 26 de diciembre de 2026.

Su relevancia radica en que permite ejecutar un MoE de 35.000 millones de parametros en tarjetas Pascal de gama profesional que no soportan formatos de cuantizacion nativos de las librerias actuales, ademas de ofrecer una variante sin restricciones de contenido orientada a investigacion y generacion creativa. El acceso esta restringido: requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) sobre transformer; cuantizacion GGUF Q4_K con optimizaciones para sm_61 (Pascal, GP102) |
| Parametros totales | 35B (declarados en el identificador; recuento sin verificar) |
| Parametros activos | 3B (declarados en el identificador; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (unica variante publicada en este repositorio) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La ficha describe una cuantizacion de un modelo MoE con 35.000 millones de parametros totales y 3.000 millones activos, lo que reduce de forma sustancial el coste de inferencia por token frente a un modelo denso del mismo tamano. Al proceder de Qwen/Qwen4-35B-A3B, la arquitectura subyacente es un transformer con capas expertas dispersas, aunque la model card del repositorio no detalla el numero de capas, el numero de expertos por capa ni la estrategia de enrutamiento.

El proceso de cuantizacion emplea GGUF en precision Q4_K y etiquetas tecnicas denominadas sfnx y dflash2, asociadas segun los tags a la ejecucion en GPUs Pascal con arquitectura de computo sm_61 y nucleo GP102. Tambien se anuncia soporte de vision y una variante "uncensored" del modelo base. No hay informacion sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO en la informacion proporcionada. Tampoco se documenta si la variante sin censura fue obtenida mediante fine-tuning de ablacion de rechazo ni con que datos.

## Capacidades

- Generacion de texto conversacional en formato chat con soporte de multi-turno.
- Capacidades de vision declaradas en los tags del repositorio (entrada multimodal de imagenes).
- Razonamiento matematico: el autor declara un 90 % de acierto en AIME 2024 sobre una muestra de 10 problemas.
- Capacidades de agente y razonamiento multi-paso no documentadas explicitamente.
- Tool calling y function calling: no disponibles en la informacion proporcionada.
- Multilinguismo: no disponible; el cuantizador no lista idiomas.
- Variante "Uncensored": el autor indica que se han relajado los filtros de rechazo del modelo base, lo que cambia el comportamiento en consultas que el original rechazaria.

## Casos de uso

- Inferencia en GPUs Pascal profesionales: el cuantizador esta adaptado a sm_61 y GP102, de modo que puede desplegarse en Quadro P6000, Tesla P40 o GTX 1080 Ti, tarjetas que quedan fuera de muchas compilaciones modernas de vLLM o llama.cpp con kernels optimizados.
- Investigacion sobre alineacion y seguridad: la variante sin censura permite estudiar el comportamiento de un MoE de 35B sin las capas de rechazo del modelo original, comparando respuestas antes y despues de la ablacion.
- Generacion creativa y narrativa sin restricciones tematicas: escritura de ficcion, guiones o worldbuilding en los que los filtros del modelo alineado recortan el contenido.
- Prototipado de asistentes conversacionales de bajo coste: con 3B de parametros activos, el coste por token es una fraccion del de un modelo denso de 35B, lo que facilita iterar sobre prompts y flujos de dialogo en entornos locales.
- Evaluacion de razonamiento matematico: el rendimiento declarado de 9/10 en AIME 2024 lo hace util como banco de pruebas para pipelines de resolucion de problemas con verificado posterior.
- Analisis de imagenes en entornos locales con GPUs de 24 GB o mas: el tag de vision sugiere que puede procesar entradas visuales junto con texto, aunque no hay documentacion sobre resolucion maxima ni formato admitido.
- Cuantizacion y despliegue en infraestructura heredada: el repositorio sirve de receta para reproducir cuantizaciones GGUF Q4_K dirigidas a arquitecturas anteriores a Turing, donde la falta de kernels reduce el rendimiento de las alternativas estandar.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Benchmark | Metrica | Resultado |
|---|---|---|
| AIME 2024 (N=10) | Accuracy | 90 (9/10) |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. La muestra de AIME es de solo 10 problemas, por lo que el intervalo de confianza es amplio y el dato no es comparable con evaluaciones sobre el conjunto completo.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 44,8 GB en Q4_K; para cargarlo completo en GPU se necesita espacio libre equivalente o superior, aproximadamente 45 GB de VRAM o desbordamiento a RAM. El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de pesos.
- GPUs objetivo: Quadro P6000 (24 GB), Tesla P40 (24 GB) y GTX 1080 Ti (11 GB), todas con compute capability 6.1 (Pascal, GP102). En 24 GB el modelo no cabe entero y requerira offload de capas a CPU; en GTX 1080 Ti el offload sera aun mayor.
- Cabe en GPU consumer: si, pero en GPUs de 24 GB o mas (RTX 3090, RTX 4090, RTX 5090) con offload parcial en el caso de 24 GB; en tarjetas de 12 GB el rendimiento caera por el intercambio de capas.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) son los candidatos naturales para un GGUF Q4_K; vLLM y TGI no soportan GGUF directamente y requeririan pesos safetensors del modelo base.
- Latencia y throughput: no disponibles. No se han publicado mediciones de tokens por segundo para esta cuantizacion en Pascal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Q4_K-Pascal-GP102-GGUF | 35B totales / 3B activos (sin verificar) | no disponible | AIME 2024: 90 % sobre 10 problemas | apache-2.0 | GGUF Q4_K, acceso restringido (gated) |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible | no disponible en la informacion proporcionada | apache-2.0 | Pesos originales en Hugging Face; cuantizaciones comunitarias |
| Modelos MoE densos equivalentes de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- El modelo es una cuantizacion no oficial: el autor Beer-Gut-Boomer no esta afiliado a Qwen, y los cambios de cuantizacion y "uncensoring" no estan auditados.
- La eliminacion de filtros de rechazo implica ausencia de salvaguardas: no es apto para uso en produccion de cara al publico sin una capa de moderacion externa.
- Riesgo de alucinacion propio de un MoE de ese tamano; el benchmark declarado se basa en 10 preguntas, insuficiente para caracterizar el rendimiento general.
- Ausencia de documentacion sobre longitud de contexto: no es posible planificar ventanas largas sin verificar experimentalmente el limite real tras la cuantizacion.
- Idiomas no disponibles en la ficha: se desconoce si la cuantizacion preserva el soporte multilingue del modelo base.
- Conteo de parametros sin verificar: no se debe dimensionar infraestructura a partir del identificador de 35B sin medir los pesos reales.
- Licencia apache-2.0 heredada, pero el repositorio esta gated: es necesario aceptar condiciones en Hugging Face antes de descargar, y esos terminos pueden anadir restricciones propias.
- El soporte Pascal (sm_61) no esta garantizado por las librerias estandar: parte de las optimizaciones deben proceder de los elementos sfnx y dflash2 documentados en los tags, sin explicacion publica de su comportamiento.
- Tamanos de descarga grandes (44,8 GB) en un repositorio no oficial, con riesgo de cambios por parte del autor sin control de versiones formal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen4-35B-A3B-Uncensored-Q4_K-Pascal-GP102-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de evaluacion citado (AIME 2024): https://huggingface.co/datasets/HuggingFaceH4/aime_2024
