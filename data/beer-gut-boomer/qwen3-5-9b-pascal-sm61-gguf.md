# Beer-Gut-Boomer/Qwen3.5-9B-Pascal-sm61-GGUF

## Resumen

Qwen3.5-9B-Pascal-sm61-GGUF es una redistribución cuantizada en GGUF del modelo base Qwen/Qwen3.5-9B, publicada por el usuario Beer-Gut-Boomer dentro de un proyecto denominado Pascal sm_61 18-Model LLM Training & Audited K-Quant Factory. El objetivo no es crear un modelo nuevo, sino adaptar el modelo base al hardware NVIDIA Pascal (sm_61, GP108 a GP102) y a hosts antiguos con AVX1 sin AVX2, donde las cuantizaciones comunitarias habituales (orientadas a Tensor Cores Ampere/Hopper y a instrucciones AVX2/AVX-512) rinden peor o directamente no son óptimas.

El pipeline aplica tres pasos: un ajuste fino LoRA específico de codigo y tool calling (120 pasos, r=16, lora_alpha=32, sobre 3.783 ejemplos verificados de codigo y tool calls), una calibración con llama-imatrix sobre un corpus de aproximadamente 630.000 tokens (40 % Python/C++17/CUDA sm_61, 25 % tool calls/JSON, 20 % matematicas/razonamiento, 15 % prosa) y una cuantización K-quant estricta limitada a Q4_K, Q6_K y Q8_0 con normas y routers en F32. La relevancia actual radica en que permite ejecutar un modelo de 9B en GPU Pascal de gama media (GTX 1070/1080, P4, P5000) con un perfil de cuantización auditado y sin tensores problemáticos para esa arquitectura.

El repositorio ocupa 22,7 GB e incluye ficheros GGUF individuales, entre ellos `qwen35_9b-pascal_q4k.gguf` de 5,19 GiB. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 9B (según el identificador del modelo base; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la model card menciona KV de 131K en recetas multi-GPU, pero no se confirma como contexto oficial) |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0 (pesos lineales); normas y routers en F32; sin BF16, F16, IQ*, Q3_K, Q5_K ni MXFP4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / ik_llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-9B, un transformer de aproximadamente 9.000 millones de parámetros. Sobre él se aplicó un ajuste fino LoRA dirigido a las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) con rango 16, `lora_alpha=32`, tasa de aprendizaje 2e-5 y planificación coseno, durante 120 pasos sobre 3.783 ejemplos de código y tool calls verificados por ejecución, con solapamiento nulo respecto a los holdouts de `coding_eval_v1`. El adaptador se fusionó en BF16 antes de cuantizar.

La cuantización se realizó con llama-imatrix usando el corpus `imatrix_pascal_coding.txt` (~630K tokens) para proteger los pesos sensibles a sintaxis, esquemas de herramientas y salidas estructuradas. El perfil resultante es deliberadamente restrictivo: solo Q4_K, Q6_K y Q8_0 lineales, con normas y routers en F32, auditado con `pascal_gguf_audit.py` y verificado con SHA256SUMS. La justificación técnica es que Pascal sm_61 carece de Tensor Cores y tiene una tasa FP16 nativa de 1:64, pero dispone de INT8 `__dp4a` rápido; los bloques `block_q4_K` (144 bytes, `qs[128]`) se alinean con líneas de caché de 128 bytes y se desempaquetan en dos operaciones ALU antes del `__dp4a`, evitando las tablas de búsqueda de IQ4_XS y el tráfico extra de máscaras de Q5_K.

## Capacidades

- Generación de texto conversacional y de propósito general (pipeline `text-generation`, etiqueta `conversational`).
- Generación de código, reforzada mediante el LoRA SFT sobre ejemplos verificados por ejecución.
- Tool calling / function calling con formato JSON estricto, reforzado tanto en el LoRA como en la calibración imatrix.
- Razonamiento matemático y de varios pasos (incluido en el corpus de calibración y en el ajuste del modelo base).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: la model card menciona etiquetas think en el contexto de RL para flagships MoE del pipeline, pero no se confirma su disponibilidad en este modelo concreto.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente de código en estaciones de trabajo con GPU Pascal: el modelo puede integrarse en editores o CLIs locales (por ejemplo, mediante llama.cpp) en equipos con GTX 1070/1080 o Quadro P5000, aprovechando la cuantización Q4_K/Q6_K/Q8_0 y el ajuste específico en código para autocompletado y generación de funciones.
- Agentes con tool calling en entornos con recursos limitados: el LoRA sobre tool calls y la calibración imatrix sobre JSON reducen los errores de formato, lo que permite usar el modelo como planificador de herramientas en pipelines de automatización ejecutados en hardware antiguo.
- Generación de código para CUDA sm_61 y C++17: el corpus de calibración incluye un 40 % de Python/C++17/CUDA sm_61, lo que lo hace adecuado para tareas de mantenimiento de código legado orientado a Pascal.
- Despliegue en infraestructura heredada (Ivy Bridge AVX1, Z420, RTX 1050 Ti): combinado con PolyStrata (`strata-poly`) para descarga fuera de VRAM, permite servir el modelo en máquinas de más de una década con 4-16 GB de VRAM más RAM de host.
- Evaluación y benchmarking de cuantizaciones en Pascal: el repositorio incluye auditoría y sumas SHA256, por lo que sirve como referencia reproducible para comparar K-quants lineales frente a IQ-quants en sm_61.
- Fine-tuning posterior o LoRA adicional: al estar el adaptador fusionado y el modelo en GGUF, puede usarse como base cuantizada para experimentos de QAT-LoRA (fake Q4_K STE) siguiendo la metodología del pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero `qwen35_9b-pascal_q4k.gguf` ocupa 5,19 GiB; los ficheros Q6_K y Q8_0 son mayores (el repositorio completo suma 22,7 GB, incluyendo múltiples variantes). No se proporcionan cifras exactas de VRAM para Q6_K y Q8_0.
- GPU recomendadas según la model card: GTX 1070/1080/P4 (8 GB) con Q4_K, GTX 1080 Ti (11 GB) con Q6_K y Quadro P5000 (16 GB) con Q8_0. También se mencionan GT 1030, GTX 1050 Ti, Quadro P2000/P2200, Tesla P40 y Quadro P6000 como objetivos del pipeline.
- Cabe en GPU de consumo: sí, en GTX 1070/1080 (8 GB) con Q4_K y en GTX 1080 Ti (11 GB) con Q6_K.
- Opciones de despliegue: ik_llama.cpp (sm_61), llama.cpp, Pascal-GP102-sFNX-Port, y PolyStrata (`strata-poly`) cuando los pesos exceden la VRAM de una sola tarjeta. Para configuraciones dual-GPU se mencionan Q4R sFNX Race, Qwen3.8-27B sFNX e ik_llama.cpp con TP=2.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Pascal-sm61-GGUF (este) | 9B (sin verificar) | No disponible | Sin benchmarks publicados | Apache 2.0 | GGUF en Hugging Face (1.762 descargas, 1 like) |
| Qwen/Qwen3.5-9B (base) | 9B (sin verificar) | No disponible | No disponible en esta ficha | Apache 2.0 | Pesos originales en Hugging Face |
| GGUFs comunitarios de Qwen3.5-9B | 9B (sin verificar) | No disponible | No disponible | Apache 2.0 | Múltiples repositorios; no auditados para sm_61 según la model card |

La diferencia principal frente al modelo base y a otras cuantizaciones comunitarias es el perfil K-quant lineal auditado (sin IQ*, Q3_K, Q5_K ni MXFP4) y el ajuste LoRA específico en código y tool calling. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El recuento de parámetros de 9B procede del identificador del modelo base y no está verificado; no debe inferirse VRAM ni tamaño de pesos a partir de él.
- No hay benchmarks publicados que respalden las mejoras declaradas del LoRA y de la calibración imatrix.
- El ajuste LoRA se centró en código y tool calling; el comportamiento en otros dominios (prosa creativa, idiomas distintos del inglés, matemáticas avanzadas) puede degradarse respecto al modelo base.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe.
- El modelo está pensado para Pascal sm_61 y hosts AVX1; en GPUs Ampere/Hopper o CPUs AVX2/AVX-512 puede no ser la opción óptima frente a cuantizaciones IQ o perfiles estándar.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B y de los datasets de entrenamiento del LoRA (no documentados).
- Riesgo de alucinación y sesgos propios del modelo base, no evaluados en esta ficha.
- Los ficheros Q6_K y Q8_0 no tienen tamaños ni requisitos de VRAM detallados en la información disponible; el repositorio completo (22,7 GB) incluye variantes adicionales no descritas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen3.5-9B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Pipeline de entrenamiento y cuantización: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory
- Script de auditoría GGUF: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/scripts/pascal_gguf_audit.py
- Matriz de motores de inferencia: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/ENGINE_MODEL_MATRIX.md
- Motor sFNX para GP102: https://github.com/Hypo30285/Pascal-GP102-sFNX-Port
- PolyStrata (inferencia fuera de VRAM): https://github.com/Hypo30285/PolyStrata-on-13-year-old-Z420-with-RTX-1050Ti-4GB
- Q4R sFNX Race: https://github.com/Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race
- Qwen3.8-27B sFNX: https://github.com/Hypo30285/Qwen-3.8-27B-Dense-sFNX-DFlash2-Inference-Engine
