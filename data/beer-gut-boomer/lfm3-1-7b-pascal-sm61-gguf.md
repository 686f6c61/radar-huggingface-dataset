# Beer-Gut-Boomer/LFM3-1.7B-Pascal-sm61-GGUF

## Resumen

LFM3-1.7B-Pascal-sm61-GGUF es una redistribución cuantizada en formato GGUF del modelo base LiquidAI/LFM3-1.7B, publicada por el usuario Beer-Gut-Boomer. Su particularidad no está en la arquitectura del modelo (heredada íntegramente del original de LiquidAI), sino en el pipeline de cuantización y ajuste aplicado: un LoRA de SFT orientado a código y tool calling, calibración con `llama-imatrix` sobre un corpus de aproximadamente 630.000 tokens, y una cuantización K-quant estricta (Q4_K, Q6_K, Q8_0) auditada para hardware NVIDIA Pascal `sm_61` (GT 1030, GTX 1050 Ti, GTX 1070/1080, Tesla P40, Quadro P6000).

El objetivo declarado es cubrir un nicho concreto: GPUs Pascal sin Tensor Cores y con tasa FP16 nativa de 1:64, donde las cuantizaciones comunitarias estándar (orientadas a Ampere/Hopper o a CPUs con AVX2/AVX-512) rinden peor. El autor impone un perfil de cuantización lineal par (Q4_K/Q6_K/Q8_0 con normas y routers en F32) que evita tensores BF16, F16, IQ*, Q3_K, Q5_K y MXFP4, y verifica la ausencia de esos formatos mediante un script de auditoría propio (`pascal_gguf_audit.py`) más sumas SHA256.

El repositorio ocupa 2,9 GB e incluye varias tallas GGUF; el fichero Q4_K más pequeño pesa 0,98 GiB y está pensado para caber en una GT 1030 de 2 GB. La licencia es "other", remitiendo a la LFM Open License del modelo base de LiquidAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de LiquidAI/LFM3-1.7B; el repo solo documenta el pipeline de cuantizacion GGUF) |
| Parametros totales | aproximadamente 1,7B (segun el nombre del modelo base; el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona KV de 131K en el contexto de planificacion de VRAM multi-GPU, sin confirmar el contexto nativo del modelo) |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0 (perfil lineal estricto; sin BF16, F16, IQ*, Q3_K, Q5_K ni MXFP4) |
| Idiomas soportados | no disponible |
| Licencia | other (LFM Open License del modelo base LiquidAI/LFM3-1.7B) |
| Formato de pesos | GGUF (llama.cpp / ik_llama.cpp / sFNX / PolyStrata) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo LiquidAI/LFM3-1.7B, que no se detalla en la información disponible. Lo que sí documenta la model card es el proceso aplicado sobre ese base:

1. **LoRA de SFT para código y tool calling**: 100 pasos sobre las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`), con r=16, `lora_alpha=32`, `lr=2e-5` y schedule coseno. El dataset son 3.783 ejemplos de código y etiquetas de tool call verificados por ejecución (`train_sft.jsonl`), con solapamiento cero respecto a los holdouts de `coding_eval_v1`. El adaptador se fusiona después en BF16.
2. **Calibración con `llama-imatrix`**: corpus de aproximadamente 630.000 tokens con 40% Python/C++17/CUDA `sm_61`, 25% tool call/JSON, 20% matemáticas y razonamiento, y 15% prosa. Se usa para calcular pesos de importancia de activaciones (tipo Fisher) que guían el redondeo de Q4_K/Q6_K.
3. **Cuantización K-quant lineal y auditoría**: solo Q4_K/Q6_K/Q8_0 más normas y routers en F32, verificado con `pascal_gguf_audit.py` (0 tensores prohibidos) y SHA256SUMS.

La justificación técnica del perfil es explícita: Pascal `sm_61` no tiene Tensor Cores, su tasa FP16 nativa es 1:64 y sí dispone de INT8 `__dp4a` rápido. El bloque `block_q4_K` (144 B, `qs[128]`) se alinea a líneas de caché de 128 B y desempaqueta nibbles de 4 bits en dos operaciones ALU antes del `__dp4a`, evitando las tablas de búsqueda de 9 operaciones de `IQ4_XS` y el tráfico extra de máscaras de `Q5_K`.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Generación de código, reforzada por el LoRA de SFT sobre ejemplos Python/C++17/CUDA verificados por ejecución.
- Tool calling / function calling con formato JSON, reforzado explícitamente durante el SFT y la calibración imatrix.
- Razonamiento matemático y de varios pasos (20% del corpus de calibración).
- Capacidades multilingües: no disponibles en la información del repo.
- Modo thinking: la model card menciona etiquetas think en el contexto de RL sobre tool call, pero no se documenta un modo thinking específico de este modelo.
- Visión y audio: no disponibles.

## Casos de uso

- **Inferencia en GPUs Pascal de gama baja (GT 1030 2 GB, P400, P620)**: el fichero Q4_K de 0,98 GiB es la talla recomendada para el tier de 2 GB. El perfil K-quant lineal y la alineación a 128 B reducen el coste de desempaquetado en `sm_61` sin Tensor Cores, donde otras cuantizaciones comunitarias penalizan más.
- **Estaciones de trabajo antiguas con CPU AVX1 (Ivy Bridge, sin AVX2/FMA/BMI2)**: la model card cita explícitamente este escenario (por ejemplo, un Z420 con RTX 1050 Ti de 4 GB) y recomienda `PolyStrata` (`strata-poly`) cuando los pesos exceden la VRAM de una sola tarjeta.
- **Asistente de código en local para entornos sin GPU moderna**: el LoRA de SFT sobre 3.783 ejemplos verificados por ejecución y la calibración imatrix con 40% de Python/C++17/CUDA están orientados a preservar sintaxis y estructuras de código tras la cuantización a 4 bits.
- **Generación de tool calls y JSON estructurado**: el 25% del corpus de calibración son tool call/JSON, y el SFT refuerza el formato. Es adecuado para pipelines donde el modelo debe emitir llamadas a funciones en JSON con esquema fijo.
- **Despliegue con `llama.cpp` / `ik_llama.cpp` / `sFNX` en una sola GPU**: la matriz de motores del repo cubre cuatro cuadrantes (una GPU en VRAM, una GPU con offload, multi-GPU en VRAM y multi-GPU con offload), lo que facilita elegir motor según la VRAM disponible.
- **Pruebas de cuantización y auditoría reproducibles**: el repo incluye `pascal_gguf_audit.py` y SHA256SUMS, útil para equipos que necesitan verificar que un GGUF no contiene tensores incompatibles con `sm_61` antes de desplegarlo.
- **Prototipado de agentes multi-paso en hardware legacy**: el modelo base de 1,7B y las etiquetas de tool call permiten montar bucles de razonamiento con llamadas a herramientas en máquinas que no pueden ejecutar modelos de mayor tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el pipeline de entrenamiento y auditoría, pero no incluye tablas de MMLU, HumanEval, GSM8K ni métricas comparativas.

## Requisitos de hardware

- **VRAM estimada**: el fichero Q4_K más pequeño ocupa 0,98 GiB en disco, por lo que cabe holgadamente en 2 GB de VRAM con margen para el contexto. Las tallas Q6_K y Q8_0 son mayores (el repo completo ocupa 2,9 GB), pero no se detalla el tamaño exacto de cada fichero en la información disponible.
- **GPU recomendadas (Pascal `sm_61`)**: GT 1030 2 GB (Q4_K), GTX 1050 Ti 4 GB (Q8_0), Quadro P2000/P2200, GTX 1070/1080, Quadro P5000, GTX 1080 Ti, Tesla P40, Quadro P6000.
- **Cabe en GPU de consumo**: sí, en GT 1030, GTX 1050 Ti y superiores de la generación Pascal. La model card no menciona GPUs no Pascal, aunque el formato GGUF es portable a otros backends.
- **Opciones de despliegue**: `llama.cpp` (custom `sm_61`), `ik_llama.cpp`, `sFNX` (`Pascal-GP102-sFNX-Port`), y `PolyStrata` (`strata-poly`) para escenarios con offload a RAM de sistema. El repo también menciona `llama-cpp` como etiqueta.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| LFM3-1.7B-Pascal-sm61-GGUF | ~1,7B | no disponible | GGUF (Q4_K/Q6_K/Q8_0) | other (LFM Open License) | Cuantizacion auditada para Pascal `sm_61` con LoRA de codigo/tool call |
| LiquidAI/LFM3-1.7B | ~1,7B | no disponible | safetensors (formato original) | LFM Open License | Modelo base sin cuantizar ni ajuste adicional |
| Cuantizaciones GGUF comunitarias de LFM3-1.7B | ~1,7B | no disponible | GGUF (perfil variable) | segun autor | Sin auditoria especifica para `sm_61`; pueden incluir IQ*, Q3_K, Q5_K o F16 |

La diferencia principal frente al modelo base es el LoRA de código/tool call y la calibración imatrix; frente a otras cuantizaciones GGUF comunitarias, el perfil lineal estricto y la auditoría de tensores orientados a hardware Pascal sin Tensor Cores.

## Limitaciones y advertencias

- **Licencia**: "other", sujeta a la LFM Open License del modelo base LiquidAI/LFM3-1.7B. No se detallan en la información disponible las restricciones concretas para uso comercial; es necesario consultar la licencia upstream antes de desplegar en producción.
- **Modelo de nicho**: el pipeline está optimizado para Pascal `sm_61` y CPUs AVX1. En hardware moderno (Ampere, Hopper, CPUs AVX2/AVX-512) el perfil K-quant lineal puede no ser óptimo frente a cuantizaciones con IQ* o formatos nativos de Tensor Cores.
- **Alcance del ajuste**: el LoRA de SFT se aplicó solo sobre las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) durante 100 pasos. No hay evidencia en la información disponible de mejoras en otras capacidades (razonamiento general, matemáticas, multilingüismo).
- **Idiomas**: no se documentan los idiomas soportados; no se puede asumir un rendimiento multilingüe sin verificación.
- **Riesgo de alucinación**: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación para esta versión ajustada.
- **Contexto**: la model card menciona KV de 131K solo en el contexto de planificación de VRAM multi-GPU; no confirma el contexto nativo del modelo, por lo que no debe asumirse esa cifra como ventana efectiva.
- **Reproducibilidad**: el autor proporciona SHA256SUMS y un script de auditoría, pero no se detalla la versión exacta de `llama.cpp`/`ik_llama.cpp` usada para generar los GGUF.
- **Recuento de parámetros no verificado**: la información de Hugging Face advierte explícitamente de que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/LFM3-1.7B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio del pipeline: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory
- Script de auditoría: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/scripts/pascal_gguf_audit.py
- Matriz de motores: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/ENGINE_MODEL_MATRIX.md
- Motor sFNX para GP102: https://github.com/Hypo30285/Pascal-GP102-sFNX-Port
- PolyStrata: https://github.com/Hypo30285/PolyStrata-on-13-year-old-Z420-with-RTX-1050Ti-4GB
- Q4R sFNX Race: https://github.com/Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race
- Qwen3.8-27B sFNX: https://github.com/Hypo30285/Qwen-3.8-27B-Dense-sFNX-DFlash2-Inference-Engine
