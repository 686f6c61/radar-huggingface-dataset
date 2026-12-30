# Beer-Gut-Boomer/Qwen3.5-4B-Pascal-sm61-GGUF

## Resumen
Qwen3.5-4B-Pascal-sm61-GGUF es una recuantizacion auditada en formato GGUF del modelo base Qwen/Qwen3.5-4B, publicada por el usuario Beer-Gut-Boomer dentro de su proyecto Pascal Factory. Su objetivo no es ofrecer un modelo nuevo, sino adaptar los pesos a GPUs NVIDIA de arquitectura Pascal (compute capability sm_61, de GP108 a GP102: GT 1030, GTX 1050 Ti, GTX 1060, Quadro P2000/P2200) y a equipos anfitriones antiguos con AVX1, evitando formatos que esas tarjetas no soportan (BF16, F16, IQ*, Q3_K, Q5_K, MXFP4).

El repositorio combina dos linajes de fichero: recuantizaciones directas limpias (Tier-1) y variantes con calibracion imatrix acumulada en FP64, ajuste de adaptadores QDoRA/LoRA fusionados en FP64 y posterior requantizacion (Tier-3). Segun la model card, se aplico un LoRA SFT de 120 pasos sobre 3.783 ejemplos de codigo y etiquetas tool_call verificados por ejecucion, y una calibracion imatrix con un corpus de aproximadamente 630.000 tokens orientado a codigo (40 % Python/C++17/CUDA sm_61, 25 % tool_call/JSON, 20 % matematicas y razonamiento, 15 % prosa).

La relevancia actual reside en que cubre un hueco de despliegue real: estaciones de trabajo y homelabs con GPUs Pascal y 4-6 GB de VRAM necesitan artefactos GGUF lineales especificos porque los cuantizados comunitarios habituales se optimizan para Tensor Cores de Ampere/Hopper y CPUs AVX2/AVX-512. El modelo se presenta para generacion de texto, conversacion, razonamiento, codigo y uso de herramientas, con licencia Apache 2.0.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo con atencion DeltaNet recurrente (segun la model card, recomienda Q6_K/Q8_0 para la parte recurrente DeltaNet); no se detalla mas |
| Parametros totales | No disponible de forma verificada: el identificador comercial indica 4B, pero el recuento de parametros no esta verificado y no debe inferirse de los pesos |
| Parametros activos | No aplica / no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | 32.768 tokens de presupuesto de razonamiento (think) y 81.920 tokens de contexto, segun la model card |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (lineales K-quant) con normas, routers y SSM en F32; auditoria declarada con 0 BF16, 0 F16, 0 IQ*, 0 Q3_K, 0 Q5_K y 0 MXFP4 |
| Idiomas soportados | No disponibles en la model card; hereda los del modelo base Qwen/Qwen3.5-4B |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (safetensors no ofrecido en este repositorio); tamano total del repo 27,4 GB |
| Ficheros y tamanos | qwen35_4b-pascal-Q4_K_M.gguf (2,37 GiB); qwen35_4b-pascal-Q6_K.gguf (3,23 GiB); qwen35_4b-pascal_q8_0.gguf (4,17 GiB); qwen3.5-4b-PF-FP64Master-QDORA-Q4_K_M.gguf (4,51 GiB); qwen3.5-4b-PF-FP64Master-QDORA-Q6_K.gguf (5,20 GiB); qwen3.5-4b-PF-FP64Master-QDORA-Q8_0.gguf (6,03 GiB) |
| Driver y CUDA recomendados | Driver 580 LTS (o nvdriver P2P) y CUDA 12.6-12.9, siempre anterior a 13.0 |
| Compatibilidad de endpoints | Marcado como endpoints_compatible, region us |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de Qwen/Qwen3.5-4B, un transformer con atencion recurrente DeltaNet segun las referencias de la model card a componentes SSM y routers en F32. El autor no publica detalles adicionales sobre capas, dimensiones, cabezas de atencion ni composicion del preentrenamiento original de Qwen; esos datos no estan disponibles en la informacion proporcionada.

El trabajo de Beer-Gut-Boomer es exclusivamente de postajuste y cuantizacion, organizado en cuatro niveles de optimizacion. El Tier-1 consiste en requantizacion directa a formatos lineales sm_61. El Tier-2 anade calibracion imatrix acumulada en FP64. El Tier-3 (el nivel mas alto presente en este repositorio) acumula imatrix en FP64, aplica ajuste de adaptadores QDoRA/LoRA/QLoRA con fusion exacta en FP64 y despues requantiza en una sola pasada. El Tier-4, descrito en la model card pero no presente en este repositorio, incorpora poda REAP y recuperacion KL-DoRA.

En concreto, para esta publicacion se describe un LoRA SFT de 120 pasos sobre las proyecciones de atencion (q_proj, k_proj, v_proj, o_proj) con r=16, lora_alpha=32 y tasa 2e-5 con planificador coseno, entrenado sobre 3.783 ejemplos de codigo y de etiquetas tool_call verificados por ejecucion y sin solapamiento con el conjunto de evaluacion coding_eval_v1. La fusion se realizo en BF16 y la calibracion imatrix posterior empleo un corpus de unos 630.000 tokens. No se menciona RLHF, DPO ni entrenamiento por refuerzo en la informacion disponible. La auditoria se apoya en el script pascal_gguf_audit.py y en sumas SHA256.

## Capacidades
- Generacion de texto conversacional y de tipo instructivo, heredada del modelo base Qwen3.5-4B; la etiqueta de pipeline es text-generation y el repositorio esta marcado como conversacional.
- Razonamiento con un presupuesto de hasta 32.768 tokens segun la model card; los detalles de la implementacion de modo de razonamiento no se especifican.
- Generacion de codigo reforzada mediante el LoRA SFT de 120 pasos sobre 3.783 ejemplos verificados por ejecucion, con enfasis en Python, C++17 y CUDA sm_61 en la calibracion.
- Soporte de tool calling / function calling con etiquetas tool_call, presente en el conjunto de entrenamiento y en el 25 % del corpus de calibracion imatrix.
- Uso en flujos de agentes y razonamiento en varios pasos: la combinacion de contexto largo y tool calling lo hace adecuado, aunque no se publican evaluaciones especificas de agentes.
- Capacidades multilingues: no disponibles de forma explicita; se asumen las del modelo base.
- Capacidades de vision y audio: no disponibles; no se declaran en la model card.
- Optimizacion de compatibilidad con GPUs Pascal (sm_61) y soporte DP4A, con pesos lineales Q4_K/Q6_K/Q8_0 y componentes sensibles en F32.

## Casos de uso
- Autocompletado y generacion de codigo en estaciones de trabajo con GPU Pascal: la variante Tier-3 Q6_K (5,20 GiB) o Tier-1 Q6_K (3,23 GiB) cabe en tarjetas de 6 GB como GTX 1060 y aprovecha el LoRA de codigo y la calibracion sobre Python, C++17 y CUDA.
- Asistentes de programacion en IDE sobre homelabs con Quadro P2200 o GTX 1050 Ti: con la variante Q4_K_M (2,37 GiB en Tier-1) el modelo puede cargarse integramente en 4 GB de VRAM y mantenerse residente en llama.cpp.
- Automatizacion de agentes con llamadas a herramientas: el soporte de etiquetas tool_call y los 81.920 tokens de contexto permiten conversaciones multi-turno con historial extenso y encadenamiento de funciones en scripts de automatizacion local.
- Atencion al cliente o asistentes conversacionales internos sin conexion: los modelos de 4B con contexto largo permiten mantener hilos conversacionales extensos en equipos sin acceso a la nube ni a GPUs modernas.
- Procesamiento de documentacion tecnica y codigo de repositorios en lotes: con Q8_0 (4,17 GiB en Tier-1 o 6,03 GiB en Tier-3) el modelo puede resumir ficheros de codigo, generar documentacion y responder preguntas sobre bases de codigo en una estacion Pascal con 8 GB.
- Educacion y prototipado con presupuesto de VRAM reducido: la variante Q4_K_M de 2,37 GiB permite ejecutar un modelo de calidad razonable en GT 1030 o Quadro P2000 sobrado de VRAM, util en laboratorios docentes.
- Inferencia en servidores CPU con AVX1: la model card orienta el pipeline a anfitriones antiguos con AVX1, por lo que estas variantes sirven para despliegues en CPU mediante llama.cpp sin recurrir a formatos no soportados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un conjunto de evaluacion denominado coding_eval_v1 separado por solapamiento del SFT, pero no incluye cifras de MMLU, HumanEval, GSM8K ni de calidad comparativa. Tampoco se informan latencias ni throughput medidos.

## Requisitos de hardware
- VRAM estimada de inferencia: aproximadamente 2,4-2,9 GiB para qwen35_4b-pascal-Q4_K_M.gguf (2,37 GiB de pesos); 3,2-3,9 GiB para Q6_K (3,23 GiB); 4,2-4,9 GiB para Q8_0 (4,17 GiB); 4,5-5,2 GiB para la variante FP64Master-QDORA-Q4_K_M (4,51 GiB); 5,2-5,9 GiB para QDORA-Q6_K (5,20 GiB); 6,0-6,9 GiB para QDORA-Q8_0 (6,03 GiB). El espacio restante lo consume la cache KV y los buffers de contexto, cuyo tamano depende de la longitud de contexto elegida.
- GPUs objetivo segun la model card: Pascal sm_61, tier Starter HomeLab de 2-6 GB (GT 1030, GTX 1050 Ti, GTX 1060, Quadro P2200); la seccion de compatibilidad cita tambien Tier 1/Tier 2 de 4-6 GB (GTX 1050 Ti, P2000/P2200).
- Caben en GPU de consumo: si, las variantes Tier-1 Q4_K_M y Q6_K en GTX 1050 Ti, GTX 1060 y GT 1030; la Q8_0 Tier-1 en GTX 1060 de 6 GB; las variantes Tier-3 requieren 6 GB o mas.
- Opciones de despliegue: llama.cpp (etiqueta declarada llama-cpp) y Ollama, ambos con soporte GGUF; los endpoints compatibles permiten exponer el modelo a traves de servidores de inferencia compatibles con la API de endpoints. No se mencionan vLLM ni TGI en la informacion disponible.
- Restricciones de pila: driver NVIDIA 580 LTS (o nvdriver P2P) y CUDA 12.6-12.9, sin llegar a CUDA 13.0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Pascal-sm61-GGUF (este) | 4B nominal, no verificado | 81.920 tokens de contexto (32.768 de presupuesto think) | GGUF Q4_K_M/Q6_K/Q8_0 con auditoria sm_61 | Apache 2.0 | LoRA de codigo y tool calling, imatrix en FP64, ficheros Tier-1 y Tier-3 |
| Qwen/Qwen3.5-4B (base) | 4B nominal | Identico, heredado | Safetensors (no disponible en este repo) | Apache 2.0 | Sin adaptacion para Pascal ni audtiro lineal K-quant |
| Cuantizados GGUF comunitarios estandar de Qwen3.5-4B | 4B nominal | Identico | GGUF con BF16/F16/IQ*/Q3_K/Q5_K segun el publicador | Apache 2.0 | Pueden incluir formatos no soportados por sm_61 y no aportan LoRA de codigo especifico |
| Otras recuantizaciones de terceros para GTX 1050 Ti/Q4 | Variable | Segun el modelo de partida | GGUF | Depende del publicador | No se han identificado alternativas concretas en la informacion proporcionada |

La comparativa se limita a lo declarado en la model card; no hay datos de rendimiento que permitan comparar calidad frente a los cuantizados estandar del mismo modelo base.

## Limitaciones y advertencias
- El recuento de parametros no esta verificado y no debe inferirse de los tamanos de fichero; el nombre 4B es comercial y puede no corresponderse exactamente con el conteo real.
- No hay resultados de benchmarks publicados: la calidad del LoRA de codigo y tool calling sobre el modelo base no se cuantifica en la informacion disponible.
- La adaptacion esta especializada en codigo (Python, C++17, CUDA) y etiquetas tool_call, por lo que puede degradar tareas de prosa, razonamiento general o idiomas no cubiertos por el corpus de calibracion.
- El soporte de idiomas no se declara de forma explicita; para castellano u otros idiomas distintos del ingles y del chino conviene validar el comportamiento antes de produccion.
- El ajuste con LoRA de 120 pasos sobre 3.783 ejemplos es reducido y puede introducir sesgos hacia los estilos de prompt y de herramienta empleados en el entrenamiento.
- Riesgo de alucinacion no documentado, comun a modelos de 4B y a la cuantizacion de 4 bits.
- La combinacion de driver 580 LTS y CUDA 12.6-12.9 limitada a versiones anteriores a 13.0 es un caveat operativo importante: con CUDA 13 o drivers distintos el comportamiento no esta garantizado.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo base Qwen3.5-4B y las dependencias de llama.cpp deben cumplir sus propias condiciones; la model card no incluye una declaracion legal adicional.
- La model card incluye enlaces de financiacion del autor (compras por Stripe), que no forman parte tecnica del modelo.
- El repositorio pesa 27,4 GB porque agrupa seis ficheros GGUF de distintos tamanos y niveles de optimizacion; descargar el repositorio completo no es necesario para usar una sola variante.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen3.5-4B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Guia de arquitectura Pascal sm_61 y auditoria: https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
- Hub y buscador de GPU sm_61: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
- Pipeline FP64: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/training.html
- Coleccion Starter HomeLab Tier (2-6 GB): https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-starter-homelab-tier-26-gb-6b28a1ba8bb41edf8ce0929f
- Suite completa sm_61: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Enlaces de financiacion del autor (no tecnico): https://buy.stripe.com/6oU28r4U30UCfmmd4G2Nq00 y https://buy.stripe.com/fZueVd3PZavceii9Su2Nq01
