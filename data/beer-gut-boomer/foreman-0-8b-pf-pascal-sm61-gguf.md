# Beer-Gut-Boomer/Foreman-0.8B-PF-Pascal-sm61-GGUF

## Resumen
Foreman-0.8B-PF-Pascal-sm61-GGUF es una cuantizacion GGUF de Qwen/Qwen3.5-0.8B (0,8B parametros) publicada por el usuario Beer-Gut-Boomer dentro de su coleccion "Pascal Factory", orientada especificamente a hardware NVIDIA Pascal (compute capability sm_61: GT 1030, GTX 1050 Ti, GTX 1060/1070/1080, GTX 1080 Ti, Tesla P40, Quadro P6000) y a CPUs x86 heredadas con AVX1/F16C.

El modelo se presenta como un "safety interlock" determinista pensado para ejecutarse en CPU (0 MiB de VRAM), supervisando comprobaciones de enrutamiento, guardas termicas y de VRAM en despliegues locales. Su relevancia radica en la compatibilidad con tarjetas sin Tensor Cores mediante cuantizacion lineal (Q4_K, Q6_K, Q8_0 y normas/routers en F32) y en el uso de imatrix calibrado sobre el maestro BF16, todo ello manteniendo formato GGUF v3 estandar compatible con Ollama, llama.cpp y LM Studio.

La ficha se basa en la model card del autor y en los metadatos del Hub; el pipeline concreto y los idiomas no estan declarados en esos metadatos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-0.8B); no se detalla en la informacion disponible si el base es denso o hibrido |
| Parametros totales | ~0,8B (segun el identificador del modelo base; el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (0,52 GiB), Q8_0 (0,76 GiB); el proceso tambien habilita Q6_K y fallback automatico Q4_1/Q8_0; sin Q5_K, IQ*, Q3_K |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (pesos base); tooling del autor: GNU AGPL-3.0-or-later |
| Formato de pesos | GGUF v3 (safetensors/BF16 solo como maestro intermedio del pipeline de cuantizacion) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-0.8B y se somete a un pipeline de requantizacion y optimizacion en cuatro fases descrito por el autor: (1) upcast sin perdida a maestros BF16 con escalas en FP64 y sin intermedios F16; (2) adaptacion QAT-LoRA con Straight-Through Estimator sobre grupos Q4_K (estrategia "full_bf16_sft_grpo", con merge en FP64 y fallback a imatrix puro en BF16 si no hay VRAM para gradientes); (3) calibracion imatrix en la maxima precision BF16/F32 sobre un corpus de tres dominios (codigo estilo Pascal Factory, Python y general); y (4) cuantizacion lineal en una sola pasada para sm_61, con normas, routers, SSM y PLE en F32 y sin tensores BF16/F16 en el tronco.

La cuantizacion prioriza precision numerica en arquitecturas sin Tensor Cores que penalizan cuantizaciones no lineales con tablas LUT y planos divididos; el autor cita como motivacion el uso nativo de INT8 `__dp4a` en Pascal. Las tareas de calibracion y cuantizacion se realizaron en un Xeon a 2,20 GHz (AVX2/AVX512/AVX512_VNNI) y en GPU sm_80 (Ampere). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni que tecnicas de alineamiento (RLHF/DPO) se aplicaron al modelo base.

## Capacidades
- Generacion de conversacion multi-turno en modo "conversational" (tag declarado en el Hub).
- Uso como "safety interlock" determinista en CPU: comprobaciones de enrutamiento, guardas termicas y supervision de VRAM (0 MiB de VRAM).
- Ejecucion en hardware Pascal sm_61 y CPUs x86 legacy (AVX1/F16C).
- Compatible con los formatos y pipelines de Ollama, llama.cpp y LM Studio como GGUF v3 estandar.
- Soporte de tensor-split en multi-GPU (por ejemplo, doble GTX 1080 Ti).
- No se documentan capacidades especificas de tool calling, agentes, vision, audio, modo de razonamiento ni etiquetas think en la informacion disponible.

## Casos de uso
- Guarda de seguridad en CPU para generacion local: el modelo puede ejecutarse en CPU con 0 MiB de VRAM como interlock determinista que valida decisiones de enrutamiento antes de que un modelo mayor las ejecute.
- Supervision termica y de VRAM en homelabs: integrado en un pipeline de gestion de recursos, comprueba estados de temperatura y presupuesto de memoria de forma reproducible sin competir por la GPU.
- Comprobaciones en entornos legacy sm_61: para equipos con GT 1030, GTX 1060 o Tesla P40 que no soportan los cuantizados modernos con Tensor Cores, el GGUF lineal Q4_K/Q8_0 ofrece una via de ejecucion compatible con llama.cpp.
- Servicio de conversacion ligero en servidores sin GPU: gracias al tamano reducido (0,52 GiB en Q4_K_M y 0,76 GiB en Q8_0), puede alojarse en un contenedor con Ollama o llama-cli para tareas de asistencia simple.
- Despliegue en doble GTX 1080 Ti: mediante tensor-split (`-ngl 99 -sm row -ts 1,1`) se distribuye la carga entre dos tarjetas de 11 GB sin requerir arquitecturas mas modernas.
- Verificacion de integridad en produccion: los ficheros incluyen sumas SHA-256 (SHA256SUMS.txt) para auditar la cuantizacion en despliegues reproducibles.
- Evaluacion y auditoria de cuantizaciones: el pipeline documentado y el archivo .audit.json sirven como referencia para comparar el impacto de Q4_K frente a Q8_0 en hardware sin Tensor Cores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: 0 MiB en modo CPU-only (caso de uso recomendado por el autor); en GPU, los ficheros ocupan 0,52 GiB (Q4_K_M) y 0,76 GiB (Q8_0) mas el headroom de KV cache.
- GPU recomendadas por el autor: familia NVIDIA Pascal sm_61, incluidas GT 1030, GTX 1050 Ti, GTX 1060, GTX 1070, GTX 1080, GTX 1080 Ti (simple o doble), Tesla P40 y Quadro P6000; el rango de la coleccion abarca desde 2 GB hasta 48 GB+.
- CPUs: x86 legacy con AVX1 y F16C (por ejemplo Ivy Bridge); el pipeline se calibro en Xeon con AVX2/AVX512/AVX512_VNNI.
- Opciones de despliegue: pf-engine/strata-poly del autor (`--cpu-only`), Ollama (`ollama run hf.co/Beer-Gut-Boomer/Foreman-0.8B-PF-Pascal-sm61-GGUF`), llama.cpp (`llama-cli`, `-ngl 99`, tensor-split con `-ts 1,1`) y LM Studio como GGUF v3 estandar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| Foreman-0.8B-PF-Pascal-sm61-GGUF | ~0,8B | no disponible | Q4_K_M / Q8_0 (GGUF) | apache-2.0 | Cuantizacion optimizada para sm_61 y CPU legacy |
| Qwen/Qwen3.5-0.8B (modelo base) | ~0,8B | no disponible | BF16 y cuantizaciones estandar | apache-2.0 | Modelo base generalista de Qwen |
| Otras cuantizaciones GGUF de Qwen3.5-0.8B (p. ej., Q4_K_M estandar) | ~0,8B | no disponible | Q4_K_M, K-quants, IQ* | apache-2.0 | Uso general en GPU modernas con Tensor Cores |

La diferencia principal frente a cuantizaciones genericas es la eleccion deliberada de quants lineales (sin IQ*, Q3_K ni Q5_K) y normas/routers en F32 para hardware Pascal; el autor argumenta mejor precision numerica en sm_61 y CPUs AVX1, aunque no aporta cifras comparativas en la informacion disponible.

## Limitaciones y advertencias
- El toldo de uso recomendado es la ejecucion CPU-only como safety interlock; no hay datos publicados de calidad conversacional, razonamiento o codigo.
- El recuento de parametros del repo no esta verificado; el tamano nominal de 0,8B procede del identificador del modelo base.
- No se declaran idiomas soportados ni longitud de contexto; el comportamiento multilingue y con contextos largos no esta documentado.
- Riesgo de alucinacion y sesgos: no hay evaluaciones ni documentacion sobre alineamiento o sesgos en la informacion disponible.
- Licencia: los pesos base son apache-2.0 (permisiva para uso comercial), pero el tooling del autor se distribuye bajo GNU AGPL-3.0-or-later, lo que puede afectar a despliegues que integren ese tooling.
- El pipeline de cuantizacion se justifica con criterios tecnicos del autor (precision en sm_61, `__dp4a`) sin benchmarks publicados que lo respalden frente a otras cuantizaciones.
- El nombre de fichero Q4_K_M usa etiquetas estandar para autodeteccion en Ollama/llama.cpp, aunque el autor aclara que todos los tensores en disco son Q4_K/Q6_K/Q8_0 con normas F32 y cero Q5_K.
- No hay pipeline declarado en el Hub, lo que puede limitar el uso con herramientas de transformers/inference endpoints.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Foreman-0.8B-PF-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Hub Space de arquitectura sm_61: https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
- Coleccion completa Pascal Factory: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Coleccion Starter HomeLab (2-6 GB): https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-starter-homelab-tier-26-gb-6b28a1ba8bb41edf8ce0929f
- Estudio economico: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/economics.html
- Paper de filosofia: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/philosophy.html
- Monitor de nube en vivo: https://hypo30285.github.io/pascal-factory-monitor/
