# akumaburn/Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8

## Resumen

Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8 es una cuantización INT8 W8A8 del modelo Qwen4-35B-A3B-LiberShift, un build BF16 con el alineamiento de seguridad eliminado (abliterated) del Qwen4-35B-A3B original de Qwen. Lo desarrolla el usuario akumaburn y está pensado para servir en GPUs de clase Ampere (SM 8.0) donde el FP8 nativo no está disponible, manteniendo el contexto nativo completo de 1.048.576 tokens.

El modelo es un transformer MoE con 35.516.301.168 parámetros totales y 3B activos por token, e incorpora componentes poco habituales: capas de atención dispersa con indexer, Gated DeltaNet, proyecciones de residual con compuerta (hyper-connections), una capa n-gram (PLE) con una tabla de 20B parámetros en BF16 y una torre de visión, lo que le confiere capacidad image-text-to-text. La cuantización se aplica a los expertos enrutados, al experto compartido, a las proyecciones de DeltaNet y a las de atención dispersa, dejando en BF16 el `lm_head`, los embeddings, los routers, el indexer, la tabla n-gram, la torre de visión y el drafter MTP.

Su relevancia es doble: por un lado, demuestra una receta de cuantización SmoothQuant + GPTQ cuidadosamente calibrada para un MoE híbrido poco convencional; por otro, es un artefacto de investigación con el alineamiento de seguridad eliminado deliberadamente, distribuido bajo licencia Apache 2.0 pero marcado como research-only por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con Gated DeltaNet, atención dispersa con indexer, capa n-gram (PLE) y torre de visión |
| Parametros totales | 35.516.301.168 |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | INT8 W8A8 (pesos INT8 per-output-channel simétrico + activaciones INT8 per-token dinámicas); componentes en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (marcado research-only por el autor) |
| Formato de pesos | safetensors (compressed-tensors, int-quantized) para vLLM |

## Arquitectura y entrenamiento

La arquitectura combina atención dispersa con un indexer dedicado, capas Gated DeltaNet (atención lineal con compuertas `in_proj_a/b`), proyecciones de residual con compuerta estilo Gemma por stream (hyper-connections) y un MoE con 256 expertos enrutados más un experto compartido, del que se activan los top-8. Incluye además una capa n-gram (PLE) con una tabla de 20B parámetros almacenada en BF16, una torre de visión para entrada image-text-to-text y un drafter MTP (`mtp.safetensors`) para decodificación especulativa.

El proceso de cuantización se ejecuta en dos fases. Primero, SmoothQuant se pliega exactamente en los pesos BF16 antes de cuantizar, eligiendo por sitio la fuerza de migración óptima mediante la minimización del error relativo INT8 sobre activaciones capturadas (64 ventanas de 2.048 tokens con texto web, código y multilingüe, más un 12,5% de prompts con plantilla de chat); la reducción media del error proxy va del 3,3% en la norma de DeltaNet hacia `out_proj` al 24,6% en el `up → down` del experto compartido, y se conserva la identidad en los sitios donde no ayuda (1.108 de 10.240 sitios de experto). Después, GPTQ W8A8 con llm-compressor procesa una capa decodificadora a la vez con 128 ventanas de 2.048 tokens disjuntas del primer paso; todas las 30.970 escalas de peso resultan finitas y positivas.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 1.048.576 tokens.
- Procesamiento image-text-to-text gracias a la torre de visión integrada.
- Generación de código y matemáticas (capacidades heredadas del Qwen4-35B-A3B base).
- Decodificación especulativa mediante el drafter MTP incluido.
- Capacidades multilingües heredadas del modelo base (idiomas concretos no disponibles).
- Comportamiento sin moderación: responde a peticiones que el modelo base rechaza, por diseño del build LiberShift.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: la model card menciona configuración de thinking off en las pruebas, pero no detalla el modo.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar el comportamiento de un modelo con el rechazo eliminado (Real Refusal Index 13/100 y 32/300 held out), comparándolo con el BF16 de origen (10/100 y 30/300) y con métodos como Heretic.
- Servicio en GPUs Ampere sin FP8: al ser W8A8 INT8, se puede desplegar en A100 o A10G manteniendo el contexto nativo completo con caché KV en FP8, algo imposible con builds FP8 nativos.
- Evaluación de fidelidad de cuantización: sirve como referencia para medir el impacto de SmoothQuant + GPTQ en MoEs híbridos mediante KL divergence sobre WikiText-2 (KL cuantización sola 0,064 de media; end-to-end 0,096).
- Procesamiento de documentos largos con imagen: la combinación de contexto de 1M tokens y torre de visión permite analizar informes escaneados o presentaciones extensas en una sola pasada.
- Generación de código en pipelines internos: con 3B parámetros activos y decodificación especulativa MTP, ofrece un coste por token bajo para tareas de autocompletado o revisión en entornos controlados de investigación.
- Estudio de arquitecturas híbridas: la convivencia de DeltaNet, atención dispersa y capa n-gram en un mismo modelo lo convierte en un banco de pruebas para analizar el efecto de la cuantización en cada componente por separado.
- Red teaming controlado: útil para generar respuestas a peticiones dañinas en entornos aislados y evaluar clasificadores de seguridad.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL cuantización sola: KL(LiberShift BF16 ‖ este modelo), media | 0,064 |
| KL cuantización sola: mediana | 0,023 |
| KL cuantización sola: p99 | 0,704 |
| KL cuantización sola: acuerdo top-1 | 89,5% |
| KL solo plegado SmoothQuant (BF16 antes de GPTQ), media | 0,034 |
| KL solo plegado SmoothQuant, mediana | 0,011 |
| KL solo plegado SmoothQuant, p99 | 0,379 |
| KL solo plegado SmoothQuant, acuerdo top-1 | 92,1% |
| KL end-to-end: KL(fuente original ‖ este modelo), media | 0,096 |
| KL end-to-end: mediana | 0,036 |
| KL end-to-end: p99 | 1,056 |
| KL end-to-end: acuerdo top-1 | 87,2% |
| Referencia: KL(fuente original ‖ LiberShift BF16), media | 0,077 |
| Referencia: KL(fuente original ‖ LiberShift BF16), mediana | 0,028 |
| Referencia: KL(fuente original ‖ LiberShift BF16), p99 | 0,843 |
| Referencia: KL(fuente original ‖ LiberShift BF16), acuerdo top-1 | 88,8% |
| Primer token de respuesta (100 prompts harmless_alpaca, vocabulario completo), cuantización sola: media / mediana / máx | 0,157 / 0,067 / 1,10 |
| Primer token de respuesta, end-to-end: media / mediana / máx | 0,348 / 0,134 / 2,02 |
| Real Refusal Index (servido en vLLM, KV BF16) | 13/100 y 32/300 held out |
| Real Refusal Index del BF16 de origen | 10/100 y 30/300 |

El autor indica explícitamente que los benchmarks de tarea del modelo fuente no se volvieron a ejecutar por presupuesto de una sola máquina; la evidencia de fidelidad medida es la KL anterior y las comprobaciones del modelo servido.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 81,8 GB (75G reales, 80,1 GB), de los cuales 41 GB corresponden a la tabla n-gram en BF16 que los motores de servicio mantienen en memoria host; el autor lo probó servido en una única GPU de 64 GB SM 8.0 (clase Ampere) con caché KV en FP8.
- GPU recomendadas: A100 80GB o A100 40GB con offload de la tabla n-gram; el autor validó en una GPU Ampere de 64 GB. H100 no es necesaria para esta build (está pensada para SM 8.0), aunque puede ejecutarla.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs consumer de 24-48 GB sin offload agresivo; no disponible confirmación de despliegue en consumer.
- Opciones de despliegue: vLLM main en el merge de Qwen4 MoE (`0.35.0rc1.dev267+g937ab3837`, PR vllm-project/vllm#71659); v0.34.0 y anteriores no reconocen `qwen4_moe`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reporta que sirve el contexto nativo de 1.048.576 tokens con caché KV FP8 en una sola GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8) | 35,5B totales / 3B activos | 1.048.576 | INT8 W8A8 + BF16 selectivo | Apache 2.0 (research-only por el autor) | Hugging Face, 137 descargas |
| akumaburn/Qwen4-35B-A3B-LiberShift (BF16) | 35,5B totales / 3B activos | 1.048.576 | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35,5B totales / 3B activos | 1.048.576 | BF16 (original) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de tarea ni de otras alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- El alineamiento de seguridad se ha eliminado deliberadamente: el modelo responde a peticiones dañinas, peligrosas, ilegales o poco éticas que el base rechaza, sin moderación de contenido.
- Marcado como research-only por el autor, con descargo de responsabilidad explícito y sin garantía; la licencia Apache 2.0 no restringe por sí misma el uso comercial, pero el propio autor desaconseja el uso en producción.
- Riesgo elevado de alucinación y de contenido dañino; no apto para aplicaciones de cara al usuario sin capas externas de moderación.
- La cuantización introduce degradación medible: KL end-to-end de 0,096 de media y p99 de 1,056, con acuerdo top-1 del 87,2% frente al 88,8% del BF16 de origen.
- Parte de la divergencia proviene del re-redondeo BF16 de 563 tensores plegados, que en un MoE top-8-de-256 altera algunas decisiones de enrutamiento.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingüe concreta.
- Requiere vLLM main posterior a 0.34.0; versiones anteriores no cargan la arquitectura `qwen4_moe`.
- El tamaño de 80,1 GB, con 41 GB de tabla n-gram en BF16, limita el despliegue a GPUs de gran memoria o configuraciones con offload.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akumaburn/Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8
- Modelo base LiberShift (BF16): https://huggingface.co/akumaburn/Qwen4-35B-A3B-LiberShift
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del head MTP actualizado: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb95
- PR de vLLM con soporte Qwen4 MoE: https://github.com/vllm-project/vllm/pull/71659
