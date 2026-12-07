# FlagRelease/Xing4.1-Preview-W8A8-ascend-FlagOS

## Resumen

Xing4.1-Preview es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) perteneciente a la familia Xingchen Semantic Large Model, disenado especificamente para programacion de agentes y tareas complejas de horizonte largo. Cuenta con 285.000 millones de parametros totales (286.548.019.456 exactos segun los pesos en safetensors) y activa aproximadamente 17.000 millones por token, lo que lo situa en la categoria de modelos masivos con coste de inferencia contenido. Soporta de forma nativa una ventana de contexto de 1 millon de tokens.

La relevancia de esta publicacion concreta reside en que se trata de una adaptacion de FlagRelease para plataformas de computo domesticas chinas: el repositorio distribuye los pesos en cuantizacion W8A8 (8 bits para pesos y activaciones) empaquetados para su despliegue sobre 16 NPU Ascend 910C mediante el runtime FlagOS, SGLang y el plugin sglang-fl. Esto permite ejecutar un modelo de 285B en hardware no-NVIDIA, un escenario historicamente limitado.

El modelo incorpora mecanismos tecnicos avanzados como MLA (Multi-head Latent Attention) para compresion de KV, atencion dispersa DSA, modo de razonamiento conmutables (thinking mode), tool calling y salida estructurada. La licencia es Apache 2.0, lo que facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA y atencion dispersa DSA; 45 capas, 42 de ellas MoE |
| Parametros totales | 286.548.019.456 (~285B) |
| Parametros activos | ~17B por token |
| Longitud de contexto | 1.000.000 tokens nativo; 65.536 tokens en el despliegue FlagOS documentado |
| Tipos de cuantizacion | W8A8 (8 bits pesos y activaciones, compressed-tensors); pesos originales presumiblemente en BF16/FP8 (no confirmado) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con custom_code y compressed-tensors |
| Enrutamiento MoE | 256 expertos enrutados + 1 compartido; top-8 por token |
| Tamano del repositorio | 294,8 GB |
| Hardware de referencia | 16 x Ascend 910C (CANN 8.5.0, driver 25.5.0) |
| Runtime de inferencia | SGLang 0.5.11 + sglang-fl 0.1.0 + FlagGems-sglang |
| Paralelismo | Attention data parallelism (16 ranks) + DeepEP expert parallelism (16 ranks) |

## Arquitectura y entrenamiento

Xing4.1-Preview emplea una columna vertebral Transformer de 45 capas, de las cuales 42 son capas MoE. Cada token activa 8 expertos enrutados de un total de 256, mas un experto compartido siempre activo, lo que da lugar a los ~17B parametros activos sobre los 285B totales. La representacion KV se comprime mediante MLA (Multi-head Latent Attention), tecnica popularizada por DeepSeek que reduce drasticamente el coste de memoria de la cache KV en contextos largos. Adicionalmente incorpora DSA (sparse attention), un mecanismo de atencion dispersa que permite manejar la ventana de 1M de tokens sin un coste cuadratico prohibitivo.

Segun la model card, la serie Xing 4 fue entrenada integramente en plataformas de computo domesticas chinas, lo que constituye una de sus senas de identidad. No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; la model card unicamente menciona que el checkpoint desplegado corresponde a la variante "RL-1114", lo que sugiere al menos una fase de reinforcement learning, aunque sin confirmacion explicita. La adaptacion FlagOS introduce ademas optimizaciones de kernel: FlagGems-sglang para la mascara de atencion dispersa y kernels W8A8 dinamicos de compressed-tensors para operaciones lineales y MoE.

## Capacidades

- Generacion de texto en chino e ingles con calidad de modelo frontera.
- Razonamiento matematico avanzado (Math-500: 94,40 en la version Ascend).
- Razonamiento cientifico de nivel graduado (GPQA Diamond: 89,18).
- Generacion de codigo y programacion de agentes, proposito principal del modelo.
- Tool calling y function calling nativos.
- Salida estructurada (structured output) para integracion en pipelines.
- Modo de razonamiento conmutable (thinking mode on/off) mediante etiquetas think.
- Razonamiento multi-paso y ejecucion de tareas de horizonte largo.
- Manejo de contextos de hasta 1M de tokens (65.536 en el despliegue FlagOS documentado).
- Flujos de trabajo de oficina multi-paso y escenarios empresariales intensivos en documentos.
- No se menciona soporte de vision ni audio en la informacion disponible.

## Casos de uso

- **Programacion de agentes autonomos**: el modelo esta disenado especificamente para orquestar agentes que ejecutan tareas multi-paso con tool calling; su ventana de 1M tokens permite mantener el historial completo de una sesion de agente sin truncar.
- **Investigacion profunda (deep research)**: puede ingerir corpus documentales extensos (informes, papers, expedientes) en una sola pasada gracias al contexto de 1M tokens y sintetizar conclusiones con razonamiento explicito.
- **Generacion de codigo en produccion**: con soporte de salida estructurada y tool calling, se integra en pipelines de CI/CD para generar, revisar y parchear codigo, asi como para invocar herramientas de build y test.
- **Flujos de oficina automatizados**: automatizacion de tareas administrativas multi-paso (redaccion de correos, cumplimentacion de formularios, extraccion de datos de documentos) en entornos empresariales chinos o bilingues.
- **Analisis de documentacion juridica o financiera**: el contexto largo permite procesar contratos o informes anuales completos y responder preguntas con trazabilidad sobre el texto fuente.
- **Asistente de atencion al cliente de nivel empresarial**: conversaciones multi-turno con memoria extensa del historial del cliente, con salida estructurada para integrarse en sistemas CRM.
- **Despliegue en infraestructura no-NVIDIA**: organizaciones con acceso a clústeres Ascend 910C pueden servir un modelo de 285B sin depender de GPUs NVIDIA, usando la imagen FlagOS documentada.

## Benchmarks y rendimiento

| Benchmark | Xing4.1-Preview-Nvidia-Origin | Xing4.1-Preview-Ascend-FlagOS |
|---|---|---|
| Math-500 | 94,19 | 94,40 |
| GPQA Diamond | 89,58 | 89,18 |

Los unicos datos publicados en la informacion disponible son estos dos benchmarks. No se han divulgado resultados de MMLU, HumanEval, GSM8K ni otros en la model card. La comparacion entre ambas variantes muestra una degradacion practicamente nula (dentro del ruido de evaluacion) al pasar de NVIDIA a Ascend con cuantizacion W8A8, lo que valida la fidelidad del port.

## Requisitos de hardware

- **VRAM/NPU estimada**: con W8A8, los 285B parametros ocupan aproximadamente 285 GB, mas cache KV y overhead; el despliegue de referencia usa 16 NPU Ascend 910C (cada una con 64 GB de HBM, ~1 TB agregados).
- **GPU/NPU recomendadas**: configuracion documentada de 16 x Ascend 910C con CANN 8.5.0. Para la variante NVIDIA original se requeriria un clúster multi-GPU equivalente (no detallado).
- **Consumer GPU**: no cabe en ninguna GPU de consumo (RTX 4090, 5090, etc.) ni en configuraciones multi-GPU de gama alta convencionales.
- **Opciones de despliegue**: SGLang 0.5.11 con plugin sglang-fl sobre FlagOS; imagen Docker publicada en harbor.baai.ac.cn. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI para esta variante.
- **Paralelismo**: attention data parallelism en 16 ranks y DeepEP expert parallelism en 16 ranks; prefill en modo eager y decode con replay de grafo.
- **Latencia y throughput**: no disponibles en la informacion proporcionada. Se documenta un chunk de prefill de 1.024 tokens por grupo y captura de grafos de decode para batch sizes 1, 2 y 4.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Xing4.1-Preview | 285B / ~17B | 1M | Apache 2.0 | MoE con MLA y DSA; entrenado en hardware domestico chino |
| DeepSeek-V3 | 671B / 37B | 128K | MIT (codigo) / licencia propia | MoE con MLA; referencia en eficiencia de activacion |
| Qwen3-235B-A22B | 235B / 22B | 128K (extensible) | Apache 2.0 | MoE denso en capacidades multilingues |
| Llama 4 Maverick | 400B / 17B | 1M | Licencia comunitaria Llama | MoE multimodal con contexto largo |

La comparativa se ofrece a titulo orientativo: no se dispone de evaluaciones cruzadas publicadas en la informacion proporcionada que permitan contrastar rendimiento directo entre estos modelos. La principal ventaja diferencial de Xing4.1-Preview es su soporte nativo de hardware Ascend via FlagOS y su contexto de 1M tokens con licencia Apache 2.0.

## Limitaciones y advertencias

- Solo se declaran idiomas chino e ingles; el rendimiento en castellano u otras lenguas no esta garantizado ni evaluado.
- Riesgo de alucinacion inherente a los modelos de gran escala; no se documentan tasas especificas.
- Sesgos potenciales derivados de la composicion del corpus de entrenamiento, no detallada en la model card.
- El despliegue documentado limita el contexto a 65.536 tokens pese al soporte nativo de 1M; para aprovechar el contexto completo seria necesaria otra configuracion no descrita.
- La configuracion por defecto desactiva prefix caching y multi-token prediction (MTP), lo que puede reducir el throughput frente a otras implementaciones.
- La cuantizacion W8A8 introduce una perdida minima pero no nula de precision (observese la variacion en GPQA Diamond: 89,58 a 89,18).
- El despliegue esta atado a un stack muy especifico (Ascend 910C, CANN 8.5.0, SGLang 0.5.11, imagen Docker concreta); la portabilidad a otros entornos no esta documentada.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de los pesos originales de Xing4.1-Preview antes de un uso comercial a gran escala.
- No hay informacion sobre limites de tasa, SLA ni soporte oficial para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FlagRelease/Xing4.1-Preview-W8A8-ascend-FlagOS
- Imagen Docker FlagOS: harbor.baai.ac.cn/flagrelease-public/xing4.1-preview-ascend001-gems0.0-treenone-cxnone-pluginnone-vllmnone-sglang0.5.11-sglangfl0.1.0-cp311-ptnpu28-cann85-a64-25.5.0:202611230405
- Repositorio de pesos via ModelScope: `modelscope download --model FlagRelease/Xing4.1-Preview-W8A8-ascend-FlagOS`
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios de codigo o demos.
