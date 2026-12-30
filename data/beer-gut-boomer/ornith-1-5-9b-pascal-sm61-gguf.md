# Beer-Gut-Boomer/Ornith-1.5-9B-Pascal-sm61-GGUF

## Resumen
Ornith-1.5-9B-Pascal-sm61-GGUF es una cuantizacion GGUF especializada del modelo ornith-ai/Ornith-1.5-9B, publicada por el usuario Beer-Gut-Boomer dentro de su proyecto "Pascal Factory". El objetivo no es solo reducir el tamano del modelo, sino adaptarlo al hardware NVIDIA Pascal (compute capability sm_61, GP104/GP108/GP102) y a hosts antiguos con AVX1, evitando formatos que esas GPU no ejecutan bien (BF16, F16, IQ*, Q3_K, Q5_K, MXFP4). La implementacion usa exclusivamente K-quants lineales (Q4_K, Q6_K, Q8_0) mas normas y routers en F32, verificados con un script de auditoria que reporta cero tensores prohibidos.

El repositorio incluye seis ficheros GGUF en dos niveles de optimizacion: una rama "Tier-1" con requantizacion directa (Q4_K_M de 5,19 GiB, Q6_K de 7,08 GiB y Q8_0 de 8,87 GiB) y una rama "Tier-3" con I-Matrix acumulada en FP64, ajuste QDoRA y fusion exacta en FP64 (Q4_K_M de 11,70 GiB, Q6_K de 13,06 GiB y Q8_0 de 14,68 GiB). El modelo base es un modelo de 9B orientado a generacion de texto y conversacion, con ventana de contexto anunciada de 49.152 tokens y un maximo de agente de 131.072; el modelo cuantizado hereda la licencia MIT.

La relevancia practica es doble: por un lado permite ejecutar un modelo de 9B en GPU consumer antiguas (GTX 1070/1080, P4, P5000) de 8 a 16 GB; por otro, documenta una pipeline reproducible de cuantizacion con auditoria de formatos, algo poco frecuente en las publicaciones comunitarias de GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo base Ornith-1.5-9B; se mencionan normas, routers y componentes SSM en la descripcion de la pipeline, sin especificar el balance transformer/SSM) |
| Parametros totales | 9B (denominacion del modelo base; el recuento de parametros del repo figura como no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 49.152 tokens (32.768 tokens de "presupuesto de razonamiento"; 131.072 como maximo de agente segun la model card) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (K-quants lineales; sin BF16, F16, IQ*, Q3_K, Q5_K ni MXFP4) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (v3 estandar); tensor norms/routers/SSM en F32 |

## Arquitectura y entrenamiento
La arquitectura fina (ratio de capas, tipo de atencion, presencia de SSM o MoE) no se detalla en la informacion disponible. La model card indica que la requantizacion trata de forma especial "normas/routers/SSM" en F32, lo que sugiere que el modelo base combina bloque transformer con algun componente de secuencia y enrutadores internos; no se especifica mas.

El proceso de generacion del GGUF consta de tres etapas declaradas. Primero, un ajuste LoRA de SFT especifico para codigo y tool calling: 120 pasos sobre las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) con r=16, lora_alpha=32 y lr=2e-5, sobre 3.783 ejemplos de codigo y etiquetas "tool_call" verificados por ejecucion, sin solapamiento con el conjunto de evaluacion `coding_eval_v1`. Segundo, calibracion con `llama-imatrix` sobre un corpus de aproximadamente 630.000 tokens (`imatrix_pascal_coding.txt`) compuesto por un 40 % Python/C++17/CUDA sm_61, 25 % tool calling/JSON, 20 % matematicas y razonamiento y 15 % prosa. Tercero, cuantizacion K-quant lineal y auditoria con `pascal_gguf_audit.py` y sumas SHA256.

Para la rama Tier-3 se aplica ademas I-Matrix acumulada en FP64 sobre pesos de alta precision, ajuste DoRA/QDoRA con normas y SSM sin congelar, fusion exacta en FP64 y requantizacion en una sola pasada a formato Pascal sm_61. No se proporcionan datos sobre preentrenamiento del modelo base, composicion de su dataset, RLHF o DPO.

## Capacidades
- Generacion de texto y conversacion en ingles (unico idioma con ejemplos de entrenamiento descritos; el soporte multilingue no se documenta).
- Generacion de codigo reforzada mediante LoRA especifica en Python, C++17 y CUDA sm_61.
- Tool calling / function calling: la LoRA se entrenó sobre 3.783 ejemplos con etiquetas "tool_call" y la I-Matrix reserva un 25 % al formato JSON y tool calling.
- Razonamiento y matematicas: la I-Matrix incluye un 20 % de ejemplos de matematicas y razonamiento; la model card menciona un presupuesto de 32.768 tokens para razonamiento.
- Uso en modo agente con contexto extendido de hasta 131.072 tokens segun la tabla de presupuesto oficial del repositorio.
- Ejecucion en hardware Pascal (sm_61) y CPU AVX1 mediante llama.cpp, con formatos K-quant compatibles con DP4A.
- No se documentan capacidades de vision, audio ni modos multimodales.

## Casos de uso
- Asistente de codigo en estaciones de trabajo antiguas: con el Q4_K_M Tier-1 (5,19 GiB) puede ejecutarse en una GTX 1070 de 8 GB y generar codigo Python o C++, aprovechando la LoRA de codigo y la calibracion I-Matrix sobre ese dominio.
- Agentes con herramientas en produccion interna: las etiquetas "tool_call" y el 25 % de datos JSON de la I-Matrix permiten usar el modelo como planificador de llamadas a API en pipelines de automatizacion, con contexto de hasta 49.152 tokens.
- Analisis de repositorios medianos: el contexto declarado de 131.072 tokens como maximo de agente permite cargar varios ficheros en una sola pasada para revisiones de codigo o resumenes de documentacion.
- Despliegue en servidores sin Tensor Cores: la variante Q8_0 Tier-1 (8,87 GiB) permite ejecutar el modelo en un Tesla P4 o Quadro P5000 con CUDA 12.6-12.9 y driver 580 LTS, evitando kernels incompatibles presentes en GGUFs comunitarios estandar.
- Prototipado de razonamiento con presupuesto de thinking: el limite de 32.768 tokens permite tareas de razonamiento largo (analisis de trazas, diagnostico de errores en logs) en hardware de 16 GB con la variante Tier-3 Q8_0.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece tres niveles por rama (Q4_K_M, Q6_K, Q8_0) y dos pipelines, lo que facilita medir la perdida de precision de 4 bits frente a 8 bits en un mismo hardware sm_61.
- Chat conversacional de bajo coste: con Q4_K_M Tier-1 cabe en 8 GB y puede servirse con llama.cpp u Ollama para chatbots internos de baja concurrencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un conjunto de evaluacion `coding_eval_v1`, pero no incluye puntuaciones.

| Benchmark | Ornith-1.5-9B-Pascal-sm61 | Modelos similares |
|---|---|---|
| MMLU | No disponible | No disponible |
| HumanEval | No disponible | No disponible |
| GSM8K | No disponible | No disponible |

## Requisitos de hardware
- VRAM aproximada para inferencia (peso del fichero mas overhead de contexto KV): Tier-1 Q4_K_M 5,19 GiB; Tier-1 Q6_K 7,08 GiB; Tier-1 Q8_0 8,87 GiB; Tier-3 Q4_K_M 11,70 GiB; Tier-3 Q6_K 13,06 GiB; Tier-3 Q8_0 14,68 GiB.
- GPU objetivo declaradas: GTX 1070 y 1080 (8 GB), Tesla P4 (8 GB) y Quadro P5000 (16 GB), todas GP104 sm_61.
- Cabe en GPU consumer: si, en GTX 1070/1080 de 8 GB con las variantes Tier-1 (Q4_K_M, Q6_K y Q8_0 con overhead muy justo); las variantes Tier-3 requieren 12-16 GB (P5000 o GPUs modernas).
- Requisitos de entorno: driver NVIDIA 580 LTS (o nvdriver P2P), CUDA 12.6 a 12.9 (inferior a 13.0) y GGUF v3.
- Opciones de despliegue: llama.cpp (referencia para sm_61 y DP4A), Ollama y otros frontends compatibles GGUF; vLLM y TGI no se mencionan en la informacion disponible y su soporte para q4_k/q6_k de llama.cpp no esta confirmado en este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos | Licencia | Observaciones |
|---|---|---|---|---|---|
| Ornith-1.5-9B-Pascal-sm61-GGUF | 9B | 49.152 (131.072 max agente) | GGUF Q4_K_M/Q6_K/Q8_0, sin BF16/F16/IQ* | MIT | Cuantizacion auditada para sm_61 con LoRA de codigo y tool calling |
| ornith-ai/Ornith-1.5-9B (base) | 9B | 49.152 segun el derivado | Safetensors u otros (no disponible) | No disponible en esta ficha | Modelo original; el repositorio derivado declara la arquitectura y el contexto heredados |
| GGUFs comunitarios estandar de modelos 9B | 9B | Variable | GGUF con BF16/F16/IQ*/Q3_K/Q5_K | Variable | No garantizan cero tensores incompatibles en Pascal; no se dispone de datos comparativos concretos |
| No disponible | - | - | - | - | No se han identificado otras alternativas especificas para sm_61 en la informacion disponible |

## Limitaciones y advertencias
- El recuento de parametros del repositorio no esta verificado; el tamano de 9B procede del nombre del modelo base.
- Los idiomas soportados no estan documentados; el entrenamiento adicional descrito es en ingles, por lo que el rendimiento en castellano no esta garantizado.
- La LoRA se entrenó sobre 3.783 ejemplos, un volumen pequeno; puede haber sobreajuste al estilo de tool calling y de codigo de ese conjunto.
- Riesgo de alucinacion en tool calling y codigo no evaluado: no se han publicado resultados de `coding_eval_v1` ni de otros benchmarks.
- La auditoria garantiza formatos de tensor, no calidad de inferencia; no se documentan evaluaciones de perplejidad ni de precision entre Tier-1 y Tier-3.
- Los Tier-3 (11,70-14,68 GiB) exceden la VRAM de las GPU GP104 de 8 GB, por lo que no cumplen el objetivo "8-16 GB" en las dos GPU mas comunes.
- El modelo base y los ficheros no incluyen metadatos de sesgos, seguridad ni filtros de contenido.
- Licencia MIT declarada en el repositorio; conviene verificar la licencia del modelo base ornith-ai/Ornith-1.5-9B antes de uso comercial, ya que no se muestra en la informacion disponible.
- Requiere driver 580 LTS y CUDA 12.6-12.9; entornos con CUDA 13 o drivers antiguos pueden encontrarse problemas de ejecucion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Ornith-1.5-9B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Guia de arquitectura Pascal sm_61 (Space): https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
- Buscador de GPU sm_61: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
- Pipeline FP64: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/training.html
- Coleccion Tier GP104: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-gp104-mid-range-tier-816-gb-6b28a1b99c724b64abd44f47
- Suite completa sm_61: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Apoyo al autor (opcional): https://buy.stripe.com/6oU28r4U30UCfmmd4G2Nq00 y https://buy.stripe.com/fZueVd3PZavceii9Su2Nq01
