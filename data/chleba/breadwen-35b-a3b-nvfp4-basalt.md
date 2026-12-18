# chleba/breadwen-35b-a3b-NVFP4-basalt

## Resumen

Breadwen-35B-A3B-NVFP4-Basalt (`v5.1`) es un ajuste fino post-entrenamiento del modelo MoE Qwen/Qwen4-35B-A3B, publicado por el usuario chleba. Se distribuye como un unico fichero standalone de 34,4 GB en formato propietario `.basalt` (pesos NVFP4 `dense_i8`), pensado para ejecutarse en una unica GPU NVIDIA Blackwell (RTX 5090, `sm_120`, 32 GiB) mediante el motor Basalt `>= v0.7.0`.

El modelo conserva la arquitectura del base: 35B parametros totales en un MoE con 3B parametros activos y una tabla PLE n-gram de capa 2 de 20B. El ajuste se realizo con SFT 100% on-policy y GRPO con verificador (576 rollouts en 6 ciclos), con fusion quirurgica de LoRA de experto compartido (`r=8`) y proyecciones QSA (`r=24`) sobre 160 tensores `dense_i8`, verificada bit-exacta frente al base.

Su relevancia radica en que demuestra un pipeline de post-entrenamiento completo ejecutable en una sola GPU de consumo, con mejoras notables en codigo y herramientas (BFCL 100%, MBPP+ +20 puntos) manteniendo practicamente intacto el rendimiento general del modelo base y conservando vision multimodal y contexto de 262k tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con tabla PLE n-gram de capa 2 |
| Parametros totales | 35B (mas 20B de tabla PLE) |
| Parametros activos | 3B |
| Longitud de contexto | 262.144 tokens (262k) |
| Tipos de cuantizacion | NVFP4 (`dense_i8`), KV cache INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (standalone, 34,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con 35B parametros totales, 3B activos y una tabla PLE n-gram de capa 2 de 20B parametros. El ajuste se realizo en tres fases sobre una unica RTX 5090: (1) SFT 100% on-policy con 1.387 filas en 6 dominios equilibrados (codigo Python y Rust, matematicas olimpiadas, escenas Three.js 3D + GLSL renderizadas en Chromium y criticadas por vision, escritura creativa anti-slop autodestilada del base, anclas IFEval y contexto largo, y auto-reparacion concisa), con `kl_coef=0.18`, `lr=1.0e-5` y 140 pasos; (2) GRPO on-policy de doble esfuerzo acelerado con Basalt (6 ciclos x 24 tareas x 4 rollouts = 576 rollouts) con `kl_coef=0.15`, `max_rollout_kl=1.5` y KL medio observado entre 0,0197 y 0,0554, usando un JEPA de tangente contrastiva desacoplado mas verificador; (3) fusion quirurgica bit-exacta de 160 tensores `dense_i8` (120 MLP de experto compartido a `r=8, alpha=16` y 40 proyecciones QSA a `r=24, alpha=48`), copiando en streaming los expertos enrutados NVFP4, la tabla PLE FP8 y el encoder de vision sin tocar.

La innovacion tecnica destacable es el uso de JEPA (inspirado en INTACT-JEPA, arXiv:2607.26056) como verificador desacoplado durante el RL, junto con la verificacion de paridad bit-exacta de los 160 tensores fusionados frente al modelo base intacto.

## Capacidades

- Generacion de texto, razonamiento y codigo (Python, Rust) con modo de razonamiento.
- Tool calling y function calling (BFCL 100% en tareas no vistas).
- Razonamiento 3D y generacion de escenas Three.js con verificacion por nodos y critica visual.
- Vision multimodal intacta (`--vision dynamic`).
- Contexto largo de 262k tokens (RULER 100%).
- Capacidades multilingues: Belebele 100% en el conjunto evaluado.
- Auto-reparacion concisa y seguimiento de instrucciones (IFEval).
- Despliegue con API compatible OpenAI y Anthropic mediante el motor Basalt.

## Casos de uso

- Generacion de codigo en produccion: el modelo mantiene HumanEval+ en 93,3% y MBPP+ en 86,7%, con tool calling fiable (BFCL 100%), por lo que puede integrarse en pipelines de CI/CD para generacion y reparacion automatica de codigo.
- Agentes con uso de herramientas: la combinacion de BFCL 100% y contexto de 262k permite construir agentes multi-paso que encadenan llamadas a funciones sobre documentos extensos sin truncar.
- Generacion de escenas 3D y Three.js: mejora de 13,3 puntos en verificacion por nodos (53,3% a 66,7%) y 93,3% en geometria solida, adecuado para asistencia en prototipado de escenas web 3D.
- Razonamiento matematico de competicion: AIME 2025 73,3%, MATH-500 93,3% y MGSM 100%, util para tutoria matematica y resolucion de problemas con verificacion.
- Analisis de documentos largos con vision: la ventana de 262k junto con vision permite procesar informes extensos con imagenes y extraer conclusiones estructuradas.
- Atendimiento de codigo sobre repositorios: CRUXEval y LiveCodeBench al 93,3% y 60% respectivamente, con contexto suficiente para razonar sobre ficheros completos.
- Servicio local en una sola GPU: a ~260 tok/s con `--spec 8` en RTX 5090, es viable para prototipos y despliegues on-premise de un solo usuario o equipo pequeno.

## Benchmarks y rendimiento

Evaluaciones head-to-head en el mismo harness Basalt NVFP4, con correccion determinista (sin juez LLM). Suite Matilda-24 (360 tareas emparejadas):

| Categoria / Benchmark | Base Qwen4-35B-A3B | Breadwen v5.1 | Delta local |
|---|---|---|---|
| Media 24 benchmarks (360 tareas) | 83,06% | 82,50% | -0,56% (IC 95% [-3,61, +2,50]) |
| Codigo y herramientas (media 5) | 80,0% | 86,7% | +6,7% |
| BFCL (n=15) | 93,3% | 100,0% | +6,7% |
| MBPP+ (n=15) | 66,7% | 86,7% | +20,0% |
| HumanEval+ (n=15) | 86,7% | 93,3% | +6,7% |
| CRUXEval / LiveCodeBench | 93,3% / 60,0% | 93,3% / 60,0% | 0,0% / 0,0% |
| Razonamiento (media 2) | 63,3% | 70,0% | +6,7% |
| Ciencia y conocimiento general (media 5) | 82,7% | 82,7% | 0,0% |
| Matematicas (media 5) | 88,0% | 84,0% | -4,0% |
| RULER / Belebele / MedQA | 100% / 100% / 100% | 100% / 100% / 100% | 0,0% |

Suites held-out adicionales:

| Suite | Base | Breadwen v5.1 | Destacado |
|---|---|---|---|
| General-60 no-codigo (GPQA-D, MMLU-Pro, BBH) | 75,00% | 76,67% (+1,67%) | GPQA-D +5%, MMLU-Pro +5% |
| Benchmark 3D fijo de 55 tareas | 60,00% | 60,00% | Three.js verificado por nodos 53,3% a 66,7% |

## Requisitos de hardware

- VRAM: 34,4 GB de pesos; requiere GPU Blackwell `sm_120` con 24-32 GiB de VRAM (RTX 5090 de 32 GiB con `--vram-reserve-mib 700` y KV cache INT8).
- GPU recomendadas: NVIDIA RTX 5090 (Blackwell) es el objetivo declarado; no se mencionan otras GPU compatibles, dado que NVFP4 y `sm_120` son requisitos del motor.
- No cabe en GPU consumer anterior (Ampere/Ada) segun los requisitos explicitos (driver R580+, CUDA 13).
- Despliegue: motor Basalt `>= v0.7.0` con `basalt serve`, API compatible OpenAI y Anthropic; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: ~260 tok/s con `--spec 8` (decodificacion especulativa) y contexto de 262k.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Breadwen-35B-A3B-NVFP4-Basalt | 35B (+20B PLE) | 3B | 262k | Apache 2.0 | `.basalt` | Ajuste sobre Qwen4-35B-A3B, solo Basalt/Blackwell |
| Qwen/Qwen4-35B-A3B (base) | 35B (+20B PLE) | 3B | no disponible | Apache 2.0 | no disponible | Base sin ajuste; mismo harness: media 83,06% vs 82,50% |
| chleba/breadwen4-35b-a3b-lora | 35B | 3B | no disponible | no disponible | LoRA | Bundle companion con verificador INTACT-JEPA desacoplado |

No hay datos disponibles de otros modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere hardware muy especifico: GPU NVIDIA Blackwell `sm_120`, driver R580+, CUDA 13 y motor Basalt `>= v0.7.0`; no es portable a otros runtimes sin conversion.
- El formato `.basalt` es propietario; no se ofrecen pesos en safetensors ni GGUF.
- Ligera perdida en matematicas (-4,0 puntos en la media de 5 benchmarks) y en la media general (-0,56%), aunque dentro del intervalo de confianza.
- Los benchmarks son autoinformados por el autor, con muestras pequenas (n=15 en varios benchmarks) y sin juez LLM; la varianza es alta.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Idiomas soportados no declarados explicitamente; solo Belebele al 100% en el conjunto evaluado.
- El ajuste se realizo en una sola GPU con 1.387 filas de SFT y 576 rollouts de RL, volumen reducido que puede limitar la generalizacion fuera de los dominios entrenados.
- Licencia Apache 2.0 heredada del base, permisiva para uso comercial, pero el formato y el motor condicionan el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/chleba/breadwen-35b-a3b-NVFP4-basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Bundle LoRA companion: https://huggingface.co/chleba/breadwen4-35b-a3b-lora
- Codigo de entrenamiento y fusion: https://github.com/chleba/jepa_rsi_llm
- Motor Basalt: https://github.com/jesdga95/basalt
- INTACT-JEPA: https://github.com/zju3dv/INTACT-JEPA
- Paper INTACT-JEPA: https://arxiv.org/abs/2607.26056
- open_solved_jepa: https://github.com/vanwayplus/open_solved_jepa
