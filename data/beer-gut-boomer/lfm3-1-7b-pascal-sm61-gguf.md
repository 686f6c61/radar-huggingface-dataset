# Beer-Gut-Boomer/LFM3-1.7B-Pascal-sm61-GGUF

## Resumen

LFM3-1.7B-Pascal-sm61-GGUF es una distribucion cuantizada en GGUF del modelo LiquidAI/LFM3-1.7B, publicada por el usuario Beer-Gut-Boomer bajo el paraguas de su proyecto "Pascal Factory". No se trata de un modelo nuevo: es una re-cuantizacion especifica para GPUs NVIDIA de arquitectura Pascal (compute capability sm_61, desde GT 1030/GP108 hasta Tesla P40 y Quadro P6000), que carecen de Tensor Cores y tienen una tasa nativa de FP16 de 1:64, pero si soportan la instruccion INT8 dp4a.

El objetivo es ofrecer pesos lineales en formatos K-quant de ancho de bit par (Q4_K, Q6_K, Q8_0) mas normas/router en F32, evitando BF16, F16, IQ, Q3_K, Q5_K y MXFP4 que degradan el rendimiento o directamente no estan optimizados en sm_61. El repositorio ocupa 2,9 GB e incluye dos archivos: una cuantizacion Q4_K_M de 0,98 GiB y una Q8_0 de 1,72 GiB, ambos verificados mediante un script de auditoria (pascal_gguf_audit.py) y con sumas SHA256.

La relevancia de esta ficha es practica: permite ejecutar un modelo de ~1.700 millones de parametros en hardware legacy con 2-6 GB de VRAM, algo que las cuantizaciones comunitarias estandar (orientadas a Ampere/Hopper y a CPUs modernas con AVX2/AVX-512) dejan desatendido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de LiquidAI/LFM3-1.7B (con tensiones SSM y routers segun la model card); no disponible en detalle al no estar publicada la arquitectura del base en esta informacion |
| Parametros totales | 1.7 mil millones (según el identificador y el modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (0,98 GiB) y Q8_0 (1,72 GiB); normas y routers en F32; auditoria sin BF16, F16, IQ, Q3_K, Q5_K ni MXFP4 |
| Idiomas soportados | no disponible |
| Licencia | other (licencia del modelo base: LFM Open License de LiquidAI) |
| Formato de pesos | GGUF v3 (compatible con llama.cpp) |
| Pipeline | text-generation |
| Modelo base | LiquidAI/LFM3-1.7B |
| Repositorio | 2,9 GB |
| Descargas | 2.664 |
| Creado / actualizado | 2026-12-14 / 2026-12-28 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de LiquidAI/LFM3-1.7B, un transformer (la model card menciona explicitamente routers y modulos SSM en el perfil de cuantizacion, lo que sugiere un diseno hibrido o con componentes de espacio de estados, aunque la descripcion completa de la arquitectura no se encuentra en la informacion disponible). El autor de la re-cuantizacion documenta un proceso de tres pasos:

1. **LoRA SFT especifico para codigo y tool calling:** 100 pasos sobre las proyecciones de atencion (q_proj, k_proj, v_proj, o_proj) con rango r=16, lora_alpha=32 y learning rate 2e-5 con schedule coseno, sobre 3.783 ejemplos de codigo y etiquetas `<tool_call>` verificados por ejecucion, sin solapamiento con el conjunto de evaluacion coding_eval_v1. El adaptador se fusiono en BF16.
2. **Calibracion imatrix con llama-imatrix:** sobre un corpus de ~630.000 tokens (40% Python/C++17/CUDA sm_61, 25% tool calling y JSON, 20% matematicas y razonamiento, 15% prosa), para proteger los pesos criticos de codigo frente a la perdida de 4 bits.
3. **Cuantizacion lineal K-quant y auditoria:** conversion a Q4_K/Q6_K/Q8_0 con F32 en normas y routers, verificando cero tensores prohibidos con pascal_gguf_audit.py y publicando SHA256SUMS.

El repositorio se clasifica como "Tier-1 · Pascal Requant Only", es decir, la capa de optimizacion mas baja de las cuatro definidas por el proyecto (las superiores anaden imatrix en FP64, ajuste DoRA/LoRA con merge en FP64 y poda REAP). Este detalle es importante: la model card declara Tier-1 en la tabla de procedencia, pero describe tambien el LoRA y la calibracion imatrix; la informacion disponible no aclara esa aparente contradiccion y conviene tratarla con cautela.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Generacion de codigo en Python, C++17 y CUDA para sm_61, reforzada por el LoRA SFT y la calibracion imatrix orientados a codigo.
- Tool calling / function calling mediante etiquetas tool_call y salida JSON, con 25% del corpus de calibracion dedicado a ello.
- Razonamiento matematico en la calibracion (20% del corpus), aunque no se documentan capacidades de modo "thinking".
- Ejecucion local en GPUs Pascal mediante llama.cpp (backend principal declarado).
- Multilingue: no disponible.
- Vision, audio o modalidades adicionales: no disponibles.

## Casos de uso

- **Asistente de codigo en estaciones de trabajo legacy:** con 0,98 GiB en Q4_K_M puede cargarse completo en una GT 1030 o P400 de 2 GB y generar codigo C++ o CUDA sin depender de la nube, gracias al ajuste LoRA sobre 3.783 ejemplos verificados.
- **Automatizacion de tool calling en entornos embebidos:** el formato JSON y las etiquetas tool_call en la calibracion lo hacen adecuado para pipelines de agentes sencillos que llaman a funciones locales en hardware sin Tensor Cores.
- **Prototipado de agentes multi-paso en portatiles con GTX 1050 Ti o 1060:** con 4-6 GB de VRAM, la Q8_0 (1,72 GiB) deja margen para el contexto y el estado de la aplicacion, permitiendo ciclos de razonamiento cortos.
- **Generacion de codigo CUDA para tarjetas antiguas:** el corpus de calibracion incluye un 40% de codigo CUDA sm_61, lo que resulta diferencial frente a cuantizaciones genericas para tareas de ajuste fino y depuracion de kernels en equipos con Tesla P40 o GTX 1080 Ti.
- **Evaluacion comparativa de cuantizaciones en Falcon/Pascal:** util como referencia reproducible para medir el impacto de Q4_K_M frente a Q8_0 con imatrix en un modelo de 1,7B antes de escalar a modelos mayores.
- **Servidor de inferencia domestico con Tesla P40:** los 24 GB de VRAM permiten ejecutar Q8_0 con contextos largos y multiples peticiones concurrentes mediante llama.cpp, aunque el throughput estara limitado por la ausencia de Tensor Cores.
- **Formacion o docencia en laboratorios sin GPUs modernas:** permite desplegar un modelo conversacional con tool calling en aulas con equipos Ivy Bridge (AVX1) y Pascal, hardware que las cuantizaciones orientadas a AVX2/AVX-512 penalizan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de coding_eval_v1, pese a mencionar que existe ese conjunto de evaluacion. Tampoco se aportan cifras de latencia o throughput.

## Requisitos de hardware

- **VRAM estimada:** Q4_K_M ocupa 0,98 GiB en disco, por lo que cabe holgadamente en GPUs de 2 GB (GT 1030, P400, P620); Q8_0 ocupa 1,72 GiB y requiere al menos 2 GB libres, siendo recomendable 4 GB para margen de contexto.
- **GPU recomendadas por el autor (tier "Starter HomeLab", 2-6 GB):** GT 1030, GTX 1050 Ti, GTX 1060 y Quadro P2200. El proyecto menciona tambien Quadro P2000/P5000/P6000, GTX 1070/1080, GTX 1080 Ti, Tesla P40 y portatiles con Ivy Bridge (AVX1+F16C).
- **Cabe en GPU de consumo:** si, en GTX 1050 Ti, 1060, 1070, 1080 y 1080 Ti; no en GPUs sin soporte sm_61 (Ampere/Hopper podrian ejecutarlo pero no es el objetivo).
- **Requisitos de software:** Driver 580 LTS (o nvdriver P2P), CUDA 12.6-12.9 (explicitamente anterior a 13.0), GGUF v3 estandar.
- **Opciones de despliegue:** llama.cpp (principal), Ollama, cualquier runtime compatible con GGUF v3 (vLLM y TGI no se citan en la informacion disponible).
- **Latencia y throughput:** no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Pascal-sm61-GGUF | 1,7B (sin verificar) | no disponible | Q4_K_M, Q8_0 optimizadas para sm_61 | other (LFM Open License) | Hugging Face, 2.664 descargas |
| LiquidAI/LFM3-1.7B (base) | 1,7B | no disponible | safetensors y cuantizaciones comunitarias | LFM Open License | Hugging Face |
| Cuantizaciones GGUF comunitarias genericas de LFM3-1.7B | 1,7B | no disponible | Q4_K_M, Q5_K_M, Q8_0 sin auditoria para sm_61 | LFM Open License | Hugging Face |
| Otros modelos de ~1-2B para hardware legacy (p. ej. TinyLlama, Qwen2.5-1.5B en GGUF) | 1-2B | no disponible | GGUF variado | Apache 2.0 en la mayoria | Hugging Face |

La diferencia principal frente a las cuantizaciones genericas no es la arquitectura ni el rendimiento medido, sino el perfil de formatos: este repositorio excluye explicitamente tipos de tensor que penalizan a Pascal y aplica una calibracion imatrix orientada a codigo y tool calling.

## Limitaciones y advertencias

- **Datos de evaluacion ausentes:** no hay benchmarks publicados ni metricas de coding_eval_v1, por lo que no es posible verificar cuantitativamente la mejora frente a otras cuantizaciones.
- **Recuento de parametros sin verificar:** Hugging Face advierte de que el conteo no esta verificado; el tamano de 1,7B procede del identificador del modelo base.
- **Inconsistencia en la documacion:** la model card clasifica el repositorio como "Tier-1 · Pascal Requant Only" (sin FP64 imatrix ni LoRA/DoRA), pero a continuacion describe un LoRA SFT y una calibracion imatrix. Conviene tratar esas afirmaciones con reserva hasta que el autor lo aclare.
- **Licencia restrictiva:** la licencia "other" remite a la LFM Open License de LiquidAI; es necesario revisar sus terminos (incluidos posibles umbrales de ingresos y restricciones de uso comercial) antes de desplegar en produccion.
- **Alcance hardware limitado:** el paquete esta disenado para sm_61 con CUDA 12.6-12.9 y driver 580 LTS; puede no funcionar en CUDA 13.0 o en GPUs sin soporte dp4a.
- **Riesgo de alucinacion:** inherente a un modelo de 1,7B; no se documenta ningun ajuste RLHF/DPO ni evaluacion de seguridad.
- **Idiomas y contexto:** no disponibles, lo que impide garantizar un rendimiento adecuado en castellano o en contextos largos.
- **Publicacion por un tercero:** el modelo base no ha sido validado por LiquidAI; los cambios (LoRA, imatrix, cuantizacion) son responsabilidad del publicador.

## Enlaces

- Hugging Face: https://huggingface.co/Beer-Gut-Boomer/LFM3-1.7B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Guia de arquitectura Pascal sm_61: https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
- Buscador visual sm_61 Hub & GPU Finder: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
- Pipeline FP64: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/training.html
- Coleccion Pascal Factory Starter HomeLab (2-6 GB): https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-starter-homelab-tier-26-gb-6b28a1ba8bb41edf8ce0929f
- Coleccion completa sm_61 Suite: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
