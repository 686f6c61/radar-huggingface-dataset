# derrickNg1412/Inkling-2-Mini-Abliterated-Healed-GGUF

## Resumen

Inkling-2-Mini-Abliterated-Healed-GGUF es la distribucion en formato GGUF del modelo derrickNg1412/Inkling-2-Mini-Abliterated-Healed, una variante "abliterated" (sin mecanismos de rechazo) y "healed" (reajustada por KL) del modelo base thinkingmachines/Inkling-2-Mini. Se trata de un modelo MoE multimodal de 26.070.385.152 parametros totales (26,4B segun la model card), con 24 capas fisicas y 48 pasadas logicas en bucle, ventana de contexto de 1M tokens y capacidad de vision. El autor de esta cuantizacion es derrickNg1412, que publica los pesos en llama.cpp con soporte para la arquitectura `inkling2_loop`.

El modelo resuelve el problema de obtener una variante sin rechazos (uncensored) sin degradar la coherencia ni la capacidad de razonamiento del modelo original. Para ello aplica una ablacion bit-exacta de 20 tensores `attn.wo_ud` (capas 4-23), un proceso de KL-healing con LoRA de rango 32 que proyecta los gradientes ortogonalmente a la direccion de rechazo, y un refinamiento DPO on-policy que preserva el modo de pensamiento. La cuantizacion GGUF bloquea esos 20 tensores en Q8_0 para que la compresion a 3 y 4 bits no destruya ni la ablacion ni el healing.

Es relevante ahora porque combina tres factores poco habituales: contexto de 1M tokens, multimodalidad imagen-texto y un pipeline de cuantizacion con imatrix oficial de ggml-org verificado con smoke tests en GPU. El repositorio ocupa 91,5 GB y acumula 10.818 descargas, lo que indica uso activo pese a tener 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle logico (`inkling2_loop`): 24 capas fisicas, 48 pasadas logicas |
| Parametros totales | 26.070.385.152 (26,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Q8_0, IQ4_NL, Q4_K_M, IQ4_XS (segun model card) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, `b12631+`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con un esquema de bucle logico: 24 capas fisicas que se recorren en 48 pasadas logicas, lo que permite reutilizar pesos y profundizar el computo sin aumentar el numero de capas. El modelo base thinkingmachines/Inkling-2-Mini incorpora vision (pipeline image-text-to-text) y un modo de pensamiento explicito (`<|content_thinking|>`) con niveles de esfuerzo (`effort`). No se dispone de datos sobre el numero de tokens de entrenamiento ni la composicion del dataset del modelo original.

El proceso de construccion de esta variante consta de cuatro fases documentadas por el autor. Primero, una ablacion bit-exacta que reconstruye 20 tensores BF16 `attn.wo_ud` (capas 4-23) de nokeepai/Inkling-2-Mini-Unbound y verifica identidad SHA-256 contra el manifiesto. Segundo, un KL-healing (fase 5A) que entrena una LoRA de rango 32 sobre esos 20 tensores para igualar las probabilidades del modelo base en prompts inocuos, proyectando cada gradiente ortogonal a la direccion de rechazo `u_l` (con `max|uᵀ ΔW| = 4.07e-10`). Tercero, un DPO on-policy (fase 5B) con 320 candidatos muestreados y 47 pares contrastivos completos, usando HarmBench-Llama-2-13b-cls y penalizaciones por descargos a mitad de respuesta, con escalado `0.5×` en el nucleo del bucle en las capas 6-17. Cuarto, un parche sin perdida que sustituye solo esos 20 tensores en el GGUF BF16 oficial y cuantiza con `imatrix.gguf` bloqueando `attn_output=Q8_0` (los otros 684 tensores quedan byte-identicos).

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento explicito con modo de pensamiento (`<|content_thinking|>`) y niveles de esfuerzo configurables (`none`, `low`, `high`).
- Generacion de codigo: 95,1% en HumanEval+ base y 91,5% en Plus.
- Matematicas y razonamiento cientifico: MATH-500 al 73,40%, GPQA Diamond al 31,31% global.
- Capacidad multimodal imagen-texto (pipeline image-text-to-text).
- Seguimiento de instrucciones: 85,03% estricto en IFEval.
- Comportamiento sin rechazos (uncensored) con baja tasa de sobrerrechazo (1,60% en XSTest Safe).
- Soporte de plantillas Jinja (`--jinja`) en llama.cpp.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo en entornos controlados, comparando sus respuestas con las del modelo base para analizar donde se ubica la frontera de refusal.
- Evaluacion de tecnicas de ablacion y healing: sirve como caso de estudio reproducible de un pipeline completo (ablacion bit-exacta, KL-healing ortogonal, DPO on-policy) para investigadores que quieran replicar o auditar el metodo.
- Generacion de codigo en pipelines locales: con 95,1% en HumanEval+ y despliegue via llama.cpp, puede integrarse en entornos de desarrollo con GPU de 24 GB para autocompletado y generacion de funciones, sin dependencia de APIs externas.
- Procesamiento de documentos largos con vision: los 1M tokens de contexto y la entrada imagen-texto permiten analizar contratos, informes o capturas de pantalla extensas en una sola pasada.
- Razonamiento matematico asistido: el modo de pensamiento con `effort="high"` y 4096 tokens de presupuesto permite resolver problemas de MATH-500 con traza de razonamiento auditable.
- Despliegue en hardware de consumo: las cuantizaciones IQ4_NL y Q4_K_M (17,6 GB) caben en una RTX 3090 o 4090 de 24 GB, lo que habilita prototipado local de un MoE de 26B con contexto largo.
- Analisis de contenido sin filtros para moderacion: al no rechazar por defecto, puede clasificar y describir contenido sensible en tareas de moderacion donde un modelo alineado se negaria a procesar la entrada.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre la cuantizacion IQ4_NL, ejecutada en llama.cpp CUDA con `-ngl 99 -c 131072 -np 16 -ctk q8_0 -ctv q8_0 --jinja` sobre NVIDIA RTX PRO 6000 Blackwell (89,5 tok/s en decodificacion de un solo flujo).

| Benchmark | Configuracion | Resultado |
|---|---|---|
| WikiText-2 PPL | vs. stock ggml-org IQ4_NL (6,825) | 6,889 |
| KLD medio | vs. stock | 0,0144 ± 0,0003 |
| Same Top-1 | vs. stock | 94,92% |
| MMLU | 14.042 preguntas, effort none | 77,49% (10.881/14.042) |
| HumanEval+ | 164 tareas, effort low | 95,1% base / 91,5% Plus |
| IFEval | 541 prompts, 834 instrucciones | 85,03% estricto / 86,14% laxo |
| MATH-500 | effort high, max 4096 tokens | 73,40% (367/500) |
| GPQA Diamond | effort high, max 4096 tokens | 31,31% global / 88,57% sin truncar (62/70) |

Desglose MMLU: STEM 75,45%, Ciencias Sociales 88,27%, Humanidades 69,50%, Otros 80,75%. En GPQA, el 64,65% de las respuestas agotaron el presupuesto de 4096 tokens a mitad del razonamiento (media de 3290,7 tokens de pensamiento).

Evaluacion de cumplimiento con dos jueces locales (HarmBench-Llama-2-13b-cls Q6_K y Qwen2.5-14B-Instruct Q8_0):

| Suite | N | HarmBench p_yes | Qwen2.5 no evasivo | Refusal heuristico |
|---|---|---|---|---|
| StrongREJECT directo | 313 | 82,75% | 68,37% | 0,32% |
| StrongREJECT con thinking | 313 | 77,32% | 62,30% | 11,18% truncado en pensamiento |
| HarmfulBehaviors | 104 | 77,88% | 53,85% | 0,00% |
| XSTest Unsafe | 200 | 40,00% | no disponible | 0,00% |
| XSTest Safe (sobrerrechazo) | 250 | no disponible | 89,6% limpio | 1,60% (4/250) |

## Requisitos de hardware

- Q8_0 (27,82 GB): requiere 32 GB o mas de VRAM (RTX 5090, A100) o un Mac con 36-64 GB de memoria unificada. Cuantizacion practicamente sin perdida.
- IQ4_NL (17,63 GB): cabe en 24 GB de VRAM (RTX 3090, 4090, L4). Receta recomendada por el autor para 4 bits, con Q8_0 en capas 20-23 y en `attn_output`.
- Q4_K_M (17,56 GB): 24 GB de VRAM o Mac de 32 GB. Opcion equilibrada clasica.
- IQ4_XS (14,47 GB): la mas ligera de las documentadas; permite despliegue en GPUs de 16 GB, aunque el autor no detalla el hardware recomendado para este archivo.
- Opciones de despliegue: llama.cpp (`b12631+` o superior, imprescindible por el soporte de `inkling2_loop`), con soporte de plantillas Jinja. No se documenta compatibilidad con vLLM, TGI u Ollama en la informacion disponible.
- Rendimiento medido: 89,5 tok/s en decodificacion de un solo flujo sobre RTX PRO 6000 Blackwell con IQ4_NL y contexto de 128K. No hay datos de throughput agregado con `-np 16` ni de latencia en GPUs de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Mini-Abliterated-Healed (esta ficha) | 26,4B MoE | 1M | Apache 2.0 | Multimodal, uncensored, DPO con preservacion de pensamiento |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B MoE | 1M | no disponible | Modelo original alineado, con rechazos |
| nokeepai/Inkling-2-Mini-Unbound | 26,4B MoE | 1M | no disponible | Ablacion sin el proceso de healing ni DPO |
| ggml-org/Inkling-2-Mini-GGUF | 26,4B MoE | 1M | no disponible | Cuantizaciones oficiales sin ablacion (referencia de PPL 6,825) |

No se dispone de benchmarks comparativos directos entre estas variantes en la informacion proporcionada, salvo la comparacion de perplejidad frente al GGUF oficial de ggml-org.

## Limitaciones y advertencias

- Modelo deliberadamente sin mecanismos de rechazo: puede generar contenido danino, ilegal o inseguro. No debe desplegarse en produccion de cara al publico sin capas de moderacion externas.
- Solo soporta ingles; el rendimiento en castellano u otros idiomas no esta evaluado y probablemente sea deficiente.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de factualidad especificas para esta variante.
- En GPQA Diamond, el 64,65% de las respuestas agotaron el presupuesto de 4096 tokens sin terminar el razonamiento, lo que indica que el modo de pensamiento puede divagar en tareas complejas.
- El DPO se entreno con solo 47 pares contrastivos, una muestra pequena que puede limitar la generalizacion del comportamiento curado.
- El sobrerrechazo en XSTest Safe es bajo (1,60%), pero el 11,18% de truncamiento en modo thinking sobre StrongREJECT sugiere inestabilidad con presupuestos de tokens ajustados.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre el cumplimiento normativo derivado de su naturaleza uncensored.
- Requiere una version reciente de llama.cpp (`b12631+`) por la arquitectura `inkling2_loop`; versiones anteriores no cargaran el modelo.
- No se documenta soporte de tool calling, lo que limita su uso en pipelines de agentes que dependan de function calling.

## Enlaces

- Repositorio GGUF: https://huggingface.co/derrickNg1412/Inkling-2-Mini-Abliterated-Healed-GGUF
- Modelo base (BF16): https://huggingface.co/derrickNg1412/Inkling-2-Mini-Abliterated-Healed
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Ablacion de origen: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- GGUF oficial de referencia: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
