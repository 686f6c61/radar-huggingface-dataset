# ebfio/GLM-5.3-Steered-FLARE

## Resumen
GLM-5.3-Steered-FLARE es un núcleo de ejecución ("runtime core") empaquetado por el usuario ebfio para el modelo GLM-5.3 de zai-org, un transformer de mezcla de expertos (MoE) de 753.000 millones de parámetros con arquitectura GlmMoeDsaForCausalLM: 78 capas, 256 expertos enrutados con top-8, un experto compartido, atención MLA pura e indexador compartido DSA, y una ventana de contexto nativa de 202.752 tokens. Sobre esta base, el autor aplica cuantización dinámica NVFP4 4-over-6 a los expertos MoE, mantiene el lm_head en BF16 y compila kernels CUDA específicos para SM103 (Blackwell Ultra).

La particularidad del modelo es que incorpora un mecanismo de "steering" activable en tiempo de ejecución: un mismo fichero .core sirve tanto el modelo sin modificar (steering_scale = 0.0) como una variante "abliterated" con guardrails L77 (steering_scale = 1.0), con cualquier valor continuo intermedio, de forma per-request y sin VRAM adicional. Además, integra el borrador DFlash2 de 6 capas para decodificación especulativa, caché KV de 1.048.576 tokens residente al 100 % en HBM3e (46,7 GiB) y grafos SCORED_PREFILL para capturar logprobs del prompt.

Es relevante para investigadores y equipos de infraestructura que necesitan ejecutar un modelo de 753B en una única GPU GB300 (250,7 GiB HBM3e) sin GPU auxiliar, con control de comportamiento (abliteration + guardrails) sin recargar pesos. Hay que advertir que el formato es propietario del runtime Flare: Transformers, vLLM, SGLang y llama.cpp no pueden cargar estos ficheros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GlmMoeDsaForCausalLM: transformer MoE con MLA (multi-head latent attention), indexador DSA compartido; 78 capas; 256 expertos enrutados top-8 + 1 experto compartido |
| Parámetros totales | 753B (según model card) |
| Parámetros activos | no disponible (top-8 de 256 expertos; el número exacto de parámetros activos no se indica) |
| Longitud de contexto | 202.752 tokens nativos; caché KV configurables hasta 1.048.576 tokens residentes en HBM3e |
| Tipos de cuantización | NVFP4 dinámico 4-over-6 en MoE (csf_tma_v2), MXFP8 en atención y experto compartido, BF16 en lm_head |
| Idiomas soportados | no disponible |
| Licencia | zai-model-license (licencia "other" del modelo base) |
| Formato de pesos | Runtime core propietario de Flare (.core), no cargable por Transformers, vLLM, SGLang ni llama.cpp; pesos base disponibles como safetensors NVFP4 en AxionML/GLM-5.3-NVFP4 |
| Tamaño del repositorio | 411,9 GB |
| Requisito de hardware | GPU NVIDIA GB300 Blackwell Ultra SM103 (250,7 GiB HBM3e) + Grace LPDDR5X (496 GiB) sobre NVLink-C2C |
| Librería / runtime | flare (binario aarch64 incluido, sha256 afd05090...) |
| Herramientas asociadas | DFlash2 (incoai/GLM-5.3-DFlash2), grafos SCORED_PREFILL, prompt logprobs |

## Arquitectura y entrenamiento
El modelo subyacente es GLM-5.3 (zai-org), un transformer MoE con 78 capas, 256 expertos enrutados con activación top-8, un experto compartido, atención MLA y un indexador DSA compartido, con contexto nativo de 202.752 tokens. La ficha no aporta datos sobre tokens de entrenamiento, composición del dataset ni procesos de RLHF o DPO del modelo base.

Sobre ese modelo, ebfio aplica una preparación específica: cuantización NVFP4 dinámica 4-over-6 con kernel CuTe-DSL csf_tma_v2 (TMA v2 inline) para los expertos MoE, MXFP8 para atención y proyecciones del experto compartido, y lm_head en BF16 completo. El runtime Flare gestiona pools elásticos de HBM sin disco con 8.192 slots, lookahead de sombra de 2 capas, 603 slots compartidos de snapshot y un mover de expertos persistente de 8 SM. Según la model card, esta configuración reduce el core de 450,42 GiB (v2) a 383,55 GiB, con una tasa de aciertos en HBM del 83,00 % (scale 0.0) y 82,12 % (scale 1.0) y 0 evicciones de snapshot. Además, empaqueta un borrador DFlash2 de 6 capas en MXFP8 (k = 7, diffusion por bloques adaptativa) con aceptación de profundidad 1 del 83,1 %–83,8 %. El steering de v3.5 y los guardrails L77 están definidos como sidecar en tiempo de exportación, sin coste de HBM persistente.

## Capacidades
- Generación de texto en modo text-to-text con contexto nativo de 202.752 tokens y caché KV configurable hasta 1.048.576 tokens en VRAM.
- Decodificación especulativa mediante el borrador DFlash2, con aceptación declarada de ~83 % a profundidad 1 (70 tok/s con 1 petición concurrente, 105,1 tok/s con 4).
- Captura de logprobs del prompt (teacher-forced, flag --prompt-logprobs) y grafos SCORED_PREFILL para scoring de prompts y evaluación de probabilidades.
- Steering de activación en tiempo de ejecución: un mismo fichero sirve el modelo sin modificar (escala 0.0), la variante abliterated (escala 1.0) o valores continuos intermedios, por petición.
- Guardrails L77 activables bajo demanda, con salida temprana en la capa 77.
- Aislamiento automático de la caché de prefijos por bits de core_parameters.
- Tool calling / function calling y capacidades de agente: no disponibles en la información aportada (la ficha no las menciona).
- Capacidades multilingües o de visión/audio: no disponibles en la información aportada.

## Casos de uso
- Servicio de generación de texto en un solo nodo GB300: el modelo cabe completo en una GB300 con 250,7 GiB de HBM3e y alcanza prefill de 10.567 tok/s en 8K y ~9.268 tok/s en 128K, lo que permite servir un 753B en un único chip sin GPU auxiliar.
- Procesos de evaluación y scoring con logprobs: la captura teacher-forced de logprobs del prompt facilita tareas de filtrado de datos, evaluación de modelos y detección de alucinaciones (comprobación de probabilidad de la respuesta dada).
- Despliegue con modos de política duales: el steering conmutable permite ofrecer versiones más o menos abliteradas según la audiencia o el cliente, sin recargar pesos y sin coste extra de HBM.
- Atención al cliente o asistentes de contexto largo: la ventana de 202.752 tokens nativos con caché KV 100 % en VRAM de hasta 1.048.576 tokens sirve para facturas, historiales y conversaciones multi-turno extensas, siempre que se acepte el formato propietario Flare.
- Escalado a máximo de 4 peticiones concurrentes: con max_concurrency = 4 y 0 derrame a RAM host, el sistema está diseñado para cargas de petición simultánea moderada con latencia de decodificación de 70–105 tok/s.
- Investigación sobre técnicas de control de comportamiento: investigadores que estudien alineación, abliteration y guardrails pueden comparar dinámicamente en inferencia las variantes de escala 0.0 a 1.0 sobre el mismo modelo base.
- Generación de código y razonamiento: el modelo base GLM-5.3 está orientado a tareas generales de texto, pero la ficha no detalla resultados específicos de código o matemáticas; su uso requeriría validación previa en esos dominios.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento aportados por el autor son de sistema:

| Métrica | Valor |
|---|---|
| Prefill (caché fría) | 10.567 tok/s en 8K; 10.205 tok/s en 16K (+69,1 % sobre v2); 9.268 tok/s en 128K |
| Decodificación (DFlash2) | 70,0 tok/s (C=1); 90,3 tok/s (C=2); 105,1 tok/s (C=4) |
| Aceptación profundidad 1 de DFlash2 | 83,1 % (scale 0.0) / 83,8 % (scale 1.0) |
| Tasa de acierto del mover en HBM | 83,00 % (scale 0.0) / 82,12 % (scale 1.0), 0 evicciones |
| Tiempo de carga de pesos | 15,4 s (frente a 30,2 s en v2) |
| Tamaño del core | 383,55 GiB (frente a 450,42 GiB en v2, −66,87 GiB) |
| Caché KV residente | 46,7 GiB HBM3e, 1.048.576 tokens, 16.384 páginas, 603 slots de snapshot |

## Requisitos de hardware
- GPU: una NVIDIA GB300 (Blackwell Ultra, SM103) con 250,7 GiB de HBM3e; la ficha indica explícitamente que no hace falta GPU RTX de acompañamiento.
- Host: CPU Grace con LPDDR5X de 496 GiB conectada por NVLink-C2C; también se menciona la plataforma DGX Station GB300.
- Empuje total del core: 383,55 GiB (66,87 GiB menos que la versión v2), con caché KV de 46,7 GiB.
- Consumo de VRAM: no cabe en ninguna GPU de consumo (las RTX 4090 o 5090 no tienen HBM suficiente); el modelo requiere HBM3e de centro de datos.
- Opciones de despliegue: binario aarch64 de Flare incluido en el repositorio (sha256 afd05090c7bde30c58ca42b1bb1a3bd4ca992df61b8ebc0e6130f1065811deba), compilado con NVIDIA/hyperflare-inference@v0.7.10 más los PRs #1406, #1388 y #1393. No es compatible con vLLM, Transformers, SGLang ni llama.cpp.
- Latencia y throughput: prefill de 10.567 tok/s en 8K, decodificación de 70,0–105,1 tok/s según concurrencia (ver tabla anterior).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / despliegue | Licencia | Rendimiento declarado |
|---|---|---|---|---|---|
| ebfio/GLM-5.3-Steered-FLARE | 753B (MoE, top-8 de 256) | 202.752 nativos; caché hasta 1.048.576 | Core propietario Flare, solo GB300 SM103 | zai-model-license | 10,5K tok/s prefill 8K; 70–105 tok/s decodificación |
| AxionML/GLM-5.3-NVFP4 | 753B (base NVFP4) | 202.752 (según modelo base) | Pesos NVFP4 estándar, cargable por runtimes habituales | zai-model-license | no disponible |
| zai-org/GLM-5.3 | 753B (MoE) | 202.752 | Pesos originales del modelo base | zai-model-license | no disponible en la información aportada |
| incoai/GLM-5.3-DFlash2 | 6 capas (borrador) | no disponible | Borrador MXFP8 para decodificación especulativa | no disponible | 83,1 %–83,8 % de aceptación a profundidad 1 |

Nota: las alternativas listadas son el modelo base y las variantes NVFP4 del mismo linaje GLM-5.3; no se dispone de datos de comparación contra otros modelos de 753B en la información proporcionada.

## Limitaciones y advertencias
- Formato propietario: los ficheros .core solo se cargan con el runtime Flare para aarch64; quedan fuera Transformers, vLLM, SGLang y llama.cpp. Para despliegues estándar hay que usar AxionML/GLM-5.3-NVFP4.
- Hardware muy específico: requiere una NVIDIA GB300 (SM103) y host Grace con NVLink-C2C; no es desplegable en GPUs de consumo ni en A100, H100 u otras.
- La variante abliterated (steering_scale = 1.0) retira restricciones de alineación; su uso en producción exige revisión propia de seguridad y puede no ser conforme con las condiciones de la licencia zai-model-license.
- Licencia "other" (zai-model-license): las condiciones comerciales no se detallan en la información disponible y deben revisarse en el fichero LICENSE del repositorio.
- Idiomas soportados no documentados; las capacidades multilingües, de tool calling o de visión no se confirman en la ficha.
- Riesgo de alucinación inherente al modelo base, no evaluado con benchmarks en la información disponible.
- Los datos de rendimiento proceden del propio autor (model card); no hay benchmarks independientes publicados.
- El modelo tiene 0 descargas y 0 "likes" en el momento de la consulta; la revisión por terceros es aún limitada.

## Enlaces
- Hugging Face (modelo): https://huggingface.co/ebfio/GLM-5.3-Steered-FLARE
- Revisión gb300: https://huggingface.co/ebfio/GLM-5.3-Steered-FLARE/tree/gb300
- Binario Flare: https://huggingface.co/ebfio/GLM-5.3-Steered-FLARE/tree/main/bin/linux-aarch64
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- Variante NVFP4 base: https://huggingface.co/AxionML/GLM-5.3-NVFP4
- Variante NVFP4 alternativa: https://huggingface.co/RadixArk/GLM-5.3-NVFP4
- Borrador especulativo: https://huggingface.co/incoai/GLM-5.3-DFlash2
- Repositorio Flare: https://github.com/NVIDIA/hyperflare-inference
- PR #1406: https://github.com/NVIDIA/hyperflare-inference/pull/1406
- PR #1388: https://github.com/NVIDIA/hyperflare-inference/pull/1388
- PR #1393: https://github.com/NVIDIA/hyperflare-inference/pull/1393
- Recetas SM103: https://github.com/local-inference-lab/hyperflare-recipes
