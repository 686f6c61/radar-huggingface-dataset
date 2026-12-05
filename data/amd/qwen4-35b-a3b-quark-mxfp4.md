# amd/Qwen4-35B-A3B-Quark-MXFP4

## Resumen

amd/Qwen4-35B-A3B-Quark-MXFP4 es una version cuantizada del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por AMD. El modelo original es un transformer de tipo mixture-of-experts (MoE) con 40.717.134.483 parametros totales (el nombre comercial indica 35B y unos 3B activos por token) que acepta texto, imagen y video como entrada y produce texto. Esta variante aplica cuantizacion MXFP4 (formato de coma flotante de 4 bits definido por el Open Compute Project) exclusivamente a los expertos MoE enrutados del modelo de lenguaje, manteniendo el resto de pesos en su precision original (bf16).

La relevancia de esta ficha radica en que es una publicacion de AMD orientada a su propio hardware (microarquitecturas MI350 y MI355) y a su stack de optimizacion AMD-Quark, con un motor de inferencia basado en vLLM sobre ROCm. La model card reporta una perdida de precision muy contenida frente al modelo base en benchmarks como GSM8K, GPQA Diamond, AIME26 y MMMU Pro, lo que la convierte en una opcion atractiva para desplegar un modelo multimodal de gran contexto en infraestructura AMD sin renunciar practicamente a calidad.

El contexto maximo configurado en los comandos de reproduccion es de 393.216 tokens, y la licencia es Apache 2.0, lo que permite uso comercial. El modelo esta pensado para cargas de razonamiento multimodal, matematicas, vision y generacion de texto, con soporte de modo de razonamiento (reasoning_effort) y parser especifico qwen4 en vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (transformer MoE multimodal, texto + imagen + video) |
| Parametros totales | 40.717.134.483 |
| Parametros activos | no disponible (el nombre indica ~3B activos, sin confirmacion en la model card) |
| Longitud de contexto | 393.216 tokens (configurado en el comando de servicio de vLLM) |
| Tipos de cuantizacion | MXFP4 estatico en pesos de expertos MoE enrutados; MXFP4 dinamico en activaciones de expertos MoE; resto en bf16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con capacidades multimodales: procesa texto, imagen y video y genera texto. La clase de implementacion es Qwen4MoeForConditionalGeneration, e incluye componentes como atencion lineal (linear_attn), atencion estandar (self_attn), expertos compartidos (shared_expert), compuertas de enrutamiento (mlp.gate, shared_expert_gate), un modulo de prediccion multi-token (MTP), conexiones hiper (hyper_connection) y un modulo visual. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esa informacion no esta disponible.

La innovacion principal de esta publicacion es la cuantizacion con AMD-Quark v0.15: se cuantizan a MXFP4 unicamente los pesos y activaciones de los expertos MoE enrutados, mientras que se excluyen explicitamente lm_head, el modulo visual, MTP, las compuertas, los expertos compartidos, la atencion lineal y la atencion estandar, que permanecen en bf16. Los pesos MTP se mantienen integramente en bf16, lo que preserva la decodificacion especulativa. El proceso usa SplitFusedExperts para separar los pesos fusionados gate_up_proj y down_proj antes de cuantizar. La inferencia se realiza con vLLM sobre ROCm 10.1.0 y PyTorch 2.13.0, con soporte para AITER (VLLM_ROCM_USE_AITER=1) y un parser de razonamiento qwen4.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con modo de razonamiento configurable mediante reasoning_effort (por ejemplo, "high").
- Razonamiento matematico de nivel competitivo (GSM8K, AIME26) y cientifico (GPQA Diamond).
- Comprension multimodal: entrada de imagen y video, con evaluacion en MMMU Pro en formato estandar de 10 opciones y en formato vision.
- Seguimiento de instrucciones complejas (IFBench) y tareas de contexto largo (AA-LCR).
- Procesamiento de contextos muy largos, hasta 393.216 tokens configurados en vLLM.
- Capacidades multilingues limitadas al ingles segun la model card.
- Soporte de decodificacion especulativa mediante el modulo MTP conservado en bf16.
- Integracion con vLLM y API compatible con OpenAI (endpoints_compatible en los tags).

## Casos de uso

- Razonamiento matematico asistido: el modelo obtiene 96,82 en GSM8K y 93,33 en AIME26 (mean@16), por lo que es adecuado para tutoria de matematicas, verificacion de demostraciones y resolucion de problemas paso a paso con modo de razonamiento alto.
- Analisis de documentos cientificos con figuras: al combinar vision y contexto de 393.216 tokens, puede ingerir papers completos con graficos y tablas y responder preguntas de nivel GPQA Diamond (86,05 en la version cuantizada).
- Procesamiento de video para inspeccion o resumen: la entrada de video permite tareas de descripcion de escenas, extraccion de eventos y respuesta a preguntas sobre contenido audiovisual.
- Evaluacion de calidad multimodal en pipelines internos: su rendimiento en MMMU Pro (75,35 en formato estandar) lo hace util como modelo de referencia para validar sistemas de vision-lenguaje.
- Analisis de contexto largo en dominios regulados: con AA-LCR de 79,88 (mean@16) puede resumir y razonar sobre contratos, expedientes o transcripciones extensas que superan la ventana de modelos convencionales.
- Despliegue en infraestructura AMD: al estar optimizado para MI350/MI355 con Quark y vLLM sobre ROCm, encaja en clusters AMD existentes que necesiten un modelo multimodal de 40B sin recurrir a GPUs NVIDIA.
- Generacion de respuestas con instrucciones estrictas: su 53,87 en IFBench (prompt-level loose) lo hace apto para asistentes que deben respetar formatos y restricciones de salida en produccion.

## Benchmarks y rendimiento

Resultados reportados en la model card, comparando el modelo base con esta version cuantizada:

| Benchmark | Qwen/Qwen4-35B-A3B | amd/Qwen4-35B-A3B-Quark-MXFP4 |
|---|---|---|
| GSM8K (4-shot) | 97,07 | 96,82 |
| GPQA Diamond (mean@8) | 86,55 | 86,05 |
| AIME26 (mean@16) | 94,79 | 93,33 |
| MMMU Pro, standard 10 options (mean@2) | 76,73 | 75,35 |
| MMMU Pro, vision (mean@2) | 74,83 | 74,02 |
| AA-LCR (mean@16) | 80,69 | 79,88 |
| IFBench, prompt-level loose (mean@5) | 53,07 | 53,87 |

La degradacion por cuantizacion es inferior a 1,5 puntos en todos los benchmarks salvo AIME26 (1,46 puntos) y MMMU Pro standard (1,38 puntos), y en IFBench la version cuantizada mejora ligeramente (53,87 frente a 53,07). La model card advierte que los resultados pueden variar entre ejecuciones.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 66,4 GB en safetensors; con cuantizacion MXFP4 en expertos y el resto en bf16, se requiere un acelerador con al menos 80 GB de memoria para cargar los pesos y dejar espacio a la cache KV, especialmente con contexto largo.
- GPU recomendadas: AMD Instinct MI350 y MI355 segun la model card; no se declara soporte para GPUs de consumo.
- Cabe en consumer GPU: no disponible; no se indica compatibilidad con RTX 4090 ni similares.
- Opciones de despliegue: vLLM sobre ROCm (imagen docker vllm/vllm-openai-rocm:qwen4), con VLLM_ROCM_USE_AITER=1, --tensor-parallel-size 1, --max-model-len 393216, --gpu-memory-utilization 0,90, --trust-remote-code y --reasoning-parser qwen4. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| amd/Qwen4-35B-A3B-Quark-MXFP4 | 40,7B totales | 393.216 | Apache 2.0 | AMD MI350/MI355 | Version cuantizada MXFP4 de Qwen4-35B-A3B |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | Apache 2.0 (segun modelo base) | no disponible | Modelo original en bf16; referencia de calidad |
| Otros modelos de la familia Qwen4 | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables adicionales (por ejemplo, alternativas MoE multimodales de otros fabricantes) en la documentacion facilitada.

## Limitaciones y advertencias

- Idiomas: la model card declara unicamente ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada.
- Alucinacion: no se aportan datos especificos; como modelo generativo de gran tamano, existe riesgo de alucinacion, especialmente en tareas de contexto largo o vision.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de las dependencias (vLLM, Quark, ROCm).
- Hardware: el modelo esta optimizado y validado solo para AMD MI350/MI355 con ROCm 10.1.0 y PyTorch 2.13.0; no se garantiza funcionamiento en otras plataformas.
- Cuantizacion: la perdida de precision es pequena pero medible (hasta 1,46 puntos en AIME26); en cargas sensibles a la precision conviene validar con el modelo base.
- Contexto: aunque se configura en 393.216 tokens, el consumo de memoria de la cache KV a esa longitud puede ser prohibitivo en configuraciones de una sola GPU.
- Reproducibilidad: la propia model card advierte que los resultados pueden variar entre ejecuciones.
- Fecha de publicacion: el modelo figura creado el 2026-12-04, con 0 descargas y 0 likes en el momento de la consulta, por lo que su adopcion y validacion por la comunidad es aun incipiente.

## Enlaces

- Hugging Face: https://huggingface.co/amd/Qwen4-35B-A3B-Quark-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Documentacion de vLLM: https://docs.vllm.ai/en/latest/
- Documentacion de AMD-Quark: https://quark.docs.amd.com/latest/index.html
- Documentacion de EvalScope: https://evalscope.readthedocs.io/en/latest/
