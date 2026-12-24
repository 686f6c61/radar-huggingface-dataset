# Beer-Gut-Boomer/Qwen3.5-4B-Pascal-sm61-GGUF

## Resumen

Qwen3.5-4B-Pascal-sm61-GGUF es una redistribución cuantizada en GGUF del modelo base Qwen/Qwen3.5-4B, publicada por el usuario Beer-Gut-Boomer dentro del proyecto «Pascal Factory». Su objetivo no es proponer una arquitectura nueva, sino ofrecer pesos optimizados específicamente para GPUs NVIDIA Pascal (sm_61, desde GT 1030 hasta Tesla P40) y hosts antiguos con AVX1, donde las cuantizaciones habituales rinden peor por la ausencia de Tensor Cores y la tasa nativa FP16 de 1:64.

El paquete aplica un LoRA de ajuste supervisado orientado a código y tool calling sobre las proyecciones de atención (120 pasos, r=16, lora_alpha=32, lr=2e-5 sobre 3.783 ejemplos verificados por ejecución), calibra con `llama-imatrix` sobre un corpus de unos 630.000 tokens con predominio de código y JSON, y restringe la cuantización a formatos lineales Q4_K, Q6_K y Q8_0, con normas y routers en F32.

Está pensado para inferencia en Ravenna/Tier 1-2 de 4-6 GB de VRAM (GTX 1050 Ti, Quadro P2000/P2200). El repo ocupa 10.5 GB y acumula 4.644 descargas desde su creación el 14 de diciembre de 2026, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-4B; detalles de capas no disponibles) |
| Parametros totales | 4B (denominación del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0 (solo pesos lineales de bits pares; normas y routers en F32; sin BF16, F16, IQ*, Q3_K, Q5_K ni MXFP4) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de 4.000 millones de parámetros, y no modifica su arquitectura. Sobre esa base se aplica un LoRA de ajuste supervisado para código y tool calling (120 pasos, r=16, lora_alpha=32, learning rate 2e-5 con schedule coseno) entrenado sobre 3.783 ejemplos ejecutables y etiquetas de tool call, verificados sin solapamiento con el conjunto de evaluación `coding_eval_v1`. El adaptador se fusiona en BF16 antes de cuantizar.

A continuación, los pesos fusionados se calibran con `llama-imatrix` sobre un corpus de aproximadamente 630.000 tokens compuesto por un 40 % de Python/C++17/CUDA para sm_61, un 25 % de tool call y JSON, un 20 % de matemáticas/razonamiento y un 15 % de prosa. La cuantización final se limita a bloques lineales Q4_K, Q6_K y Q8_0, y se verifica con `pascal_gguf_audit.py` (más sumas SHA256) que no queda ningún tensor prohibido. La motivación técnica es que `block_q4_K` (144 bytes, qs[128]) se alinea con líneas de caché GPU de 128 bytes y se desempaqueta en dos operaciones ALU antes de `__dp4a`, evitando tablas de búsqueda como las de IQ4_XS y el tráfico extra de máscaras de Q5_K.

## Capacidades

- Generación de texto conversacional (el repo está etiquetado como conversational).
- Generación de código en Python, C++17 y CUDA (refuerzo específico por el LoRA y la calibración imatrix).
- Tool calling y function calling con formato estructurado JSON.
- Razonamiento matemático básico (parte del corpus de calibración).
- Capacidades de agente y razonamiento multi-paso inferidas del soporte de tool calling; no se detallan modos de pensamiento concretos en la model card.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión o audio: no disponibles.

## Casos de uso

- Asistentes de código en estaciones de trabajo antiguas: el modelo cabe en 4-6 GB de VRAM en Q4_K y puede ejecutarse en GTX 1050 Ti o Quadro P2000/P2200 sin Tensor Cores, sirviendo como autocompletado o generador de funciones en entornos domésticos o de laboratorio.
- Pipelines de CI/CD con tool calling: el formato JSON reforzado permite integrar el modelo como agente que invoca herramientas de compilación, ejecución de tests o consulta de repositorios.
- Prototipado de agentes en un Homelab: la compatibilidad con llama.cpp y motores sm_61 (llama.cpp personalizado, `Pascal-GP102-sFNX-Port`, PolyStrata) permite levantar un agente local sin depender de APIs remotas.
- Enseñanza y experimentación con cuantización: el paquete sirve como referencia auditable de cómo LoRA + imatrix + cuantización lineal afectan a un modelo de 4B en hardware antiguo.
- Generación de scripts CUDA/Python para GPUs Pascal: el corpus de calibración incluye un 40 % de código orientado a sm_61, lo que favorece respuestas alineadas con ese ecosistema.
- Evaluación de licencia abierta: Apache 2.0 permite uso comercial y modificación, útil para equipos que necesitan un modelo de código ajustable sin restricciones de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas comparativas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: con 4.000 millones de parámetros y cuantización Q4_K, los pesos rondan los 2,2-2,5 GB; Q6_K se aproxima a 3,3 GB; Q8_0 a 4,3 GB (estimación basada en el tamaño del modelo, no verificada por el autor en la información disponible). El repo completo ocupa 10,5 GB.
- GPU recomendadas: GTX 1050 Ti (4 GB) con Q4_K/Q6_K; Quadro P2000/P2200 (5 GB) con Q8_0; GPUs Pascal mayores (GTX 1070/1080, P40, P6000) admiten cómodamente cualquier variante en VRAM.
- GPU consumer: sí, en cualquier tarjeta de 4 GB o más con soporte sm_61; para GPUs modernas también es utilizable, aunque la optimización está orientada a Pascal.
- Motores de despliegue: llama.cpp (compilación personalizada sm_61), `Pascal-GP102-sFNX-Port`, PolyStrata (`strata-poly`) para descarga fuera de VRAM, `ik_llama.cpp`; Ollama y vLLM deberían poder cargar GGUF, aunque no se documentan en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Pascal-sm61-GGUF | 4B | no disponible | Apache 2.0 | GGUF en Hugging Face | Ajuste LoRA código/tool calling e imatrix para sm_61 |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | no disponible en esta ficha | Hugging Face | Modelo original sin cuantizar; pesos BF16 |
| GGUFs comunitarios de Qwen3.5-4B | 4B | no disponible | según autor | Hugging Face | Orientados a Ampere/Hopper y CPUs AVX2/AVX-512; sin auditoría sm_61 |

## Limitaciones y advertencias

- El ajuste LoRA puede inducir deriva respecto al modelo base en tareas distintas de código y tool calling; la model card afirma «zero base-model drift» para la ruta de cuantización, no para el efecto del LoRA.
- La cuantización Q4_K introduce pérdida de precisión inevitable; no hay benchmarks publicados que cuantifiquen esa degradación.
- Riesgo de alucinación en tool calling y JSON estructurado, inherente a modelos de 4B; conviene validar las llamadas antes de ejecutarlas en producción.
- Idiomas soportados no declarados; el comportamiento fuera de inglés y código no está garantizado.
- El recuento de parámetros no está verificado (lo indica la propia información de Hugging Face).
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-4B, no detalladas aquí.
- El modelo está optimizado para GPUs Pascal; en hardware moderno el rendimiento no está contrastado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen3.5-4B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Guía de arquitectura sm_61: https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
- Colección completa: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Colección Starter HomeLab: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-starter-homelab-tier-26-gb-6b28a1ba8bb41edf8ce0929f
- Estudio económico: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/economics.html
- Artículo de filosofía: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/philosophy.html
- Monitor de nube en vivo: https://hypo30285.github.io/pascal-factory-monitor/
- Motor Pascal-GP102-sFNX-Port: https://github.com/Hypo30285/Pascal-GP102-sFNX-Port
- PolyStrata: https://github.com/Hypo30285/PolyStrata-on-13-year-old-Z420-with-RTX-1050Ti-4GB
