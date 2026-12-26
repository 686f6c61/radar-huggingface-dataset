# ebfio/GLM-5.4-Steered-FLARE

## Resumen
GLM-5.4-Steered-FLARE es un core de inferencia empaquetado por el usuario ebfio para ejecutar el modelo multimodal GLM-5.4 (754B, arquitectura Loop Transformer) en una única GPU NVIDIA GB300 Blackwell Ultra (SM103). El repositorio combina los pesos cuantizados en NVFP4, kernels CUDA compilados específicamente y grafos de ejecución capturados, por lo que no es un modelo en formato safetensors convencional, sino un artefacto preparado para el runtime Flare.

Sobre la base de RadixArk/GLM-5.4-NVFP4, incluye cuantización dinámica 4-over-6 NVFP4 para los expertos MoE, un `lm_head` en BF16 de precisión completa y proyecciones densas en MXFP8. Añade además un sidecar de "activation steering" (v4) activable en tiempo de ejecución por petición, que con `steering_scale = 0.0` produce salidas idénticas a las del modelo original y con `steering_scale = 1.0` modula el comportamiento hacia una mayor tasa de cumplimiento de peticiones, manteniendo los guardrails en la capa L105.

El modelo es relevante porque demuestra la inferencia de un modelo multimodal de 754B con contexto nativo de 1.048.576 tokens en hardware de estación de trabajo DGX Station GB300, con 214.784 tokens de KV residentes en VRAM y hasta 8.747 tok/s en prefill. La licencia MIT facilita la experimentación, siempre que se disponga del hardware y del binario Flare para aarch64.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `GlmLoop` Loop Transformer (multimodal, vision + video) |
| Parametros totales | 754B (según la información del repo; no detalla el desglose exacto) |
| Parametros activos | 256 expertos enrutados top-8 + 1 experto compartido (no se indica el número de parámetros activos) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 dinámico 4-over-6 (MoE), MXFP8 (proyecciones densas y expert compartido), BF16 (`lm_head`) |
| Idiomas soportados | No disponibles (los sidecar y benchmarks mencionan EN↔ZH) |
| Licencia | MIT |
| Formato de pesos | Core propietario de Flare (pesos + kernels CUDA compilados + grafos CUDA capturados); no compatible con Transformers, vLLM, SGLang ni llama.cpp |

## Arquitectura y entrenamiento
El modelo base es GLM-5.4, un Loop Transformer con 106 capas virtuales derivadas de 78 capas físicas (26 Prelude + 28 Loop × 2 ciclos + 24 Coda). Incorpora 256 expertos enrutados con top-8 y un experto compartido, 21 indexadores DSA completos y 57 compartidos, y en el ciclo 1 emplea Dual-Bank `W = 128` SWA con fusión LSE en FP32 exacta mediante `log2` en Bank-A y puertas de amortiguación por token. El módulo `model.visual.*` implementa un ViT con 3D mRoPE de configuración `[8, 12, 12]` y soporte nativo de vídeo MP4/NVDEC.

La cuantización parte de RadixArk/GLM-5.4-NVFP4 (generada con ModelOpt) y se reempaqueta para el runtime Flare con cuantización dinámica 4-over-6 NVFP4 en los expertos MoE mediante kernels CuTe-DSL en línea, `lm_head` en BF16 y proyecciones densas en MXFP8. El dorso de aceleración aprovecha el drafter DFlash2 (Inferact/GLM-5.4-DFlash2), una red de 5 capas con `k = 7` en MXFP8, y grafos de decodificación de bloques adaptativos. Para el KV cache se combinan 214.784 tokens puros en VRAM (9,6 GiB) y 833.792 tokens adicionales en memoria Grace (37,0 GiB) mediante CUDA VMM con autoextensión. En cuanto al steering, el sidecar v4 contiene 57 slots (Cycle-0, Cycle-1 y Coda), biorroyecciones de rango 1 con ortogonalización EN↔ZH y de código, y delta cero en `router_bias`. En las pruebas declaradas sobre JailbreakBench/JBB-Behaviors (n=100 auditados manualmente) se reporta 74% de cumplimiento, 14% de rechazo duro, 0/100 de deriva CJK de EN a ZH, 0/100 de salidas vacías y 10/10 de paridad en matemáticas y código benignos.

## Capacidades
- Generación de texto multimodal con entrada de imagen y vídeo (pipeline `image-text-to-text`).
- Soporte nativo de vídeo MP4 con decodificación NVDEC.
- Atención de contexto largo de hasta 1.048.576 tokens con gestión automática VRAM + Grace RAM.
- Razonamiento multi-turno y decodificación especulativa con drafter DFlash2.
- Log-probabilidades de prompt verificadas por teacher-forcing (`4× SCORED_PREFILL`) para calibración de logprobs.
- Steering de activaciones activable en tiempo de ejecución por petición (`steering_scale` de 0.0 a 1.0) con guardrails L105.
- Tool calling y function calling: la model card menciona su mejora por el `lm_head` en BF16, pero no detalla el protocolo implementado.
- Soporte de idiomas: los tests del sidecar cubren EN y ZH; el conjunto completo de idiomas no está disponible.

## Casos de uso
- Atención al cliente multimodal: el modelo puede atender conversaciones de imagen y vídeo en contexto largo (1.048.576 tokens) manteniendo coherencia, si el runtime Flare soporta el bucle de diálogo.
- Análisis de documentos y capturas en backoffice: entrada de imagen con extracción de texto y razonamiento asociado, aprovechando la ventana de un millón de tokens.
- Moderación y evaluación de contenidos: configurar `steering_scale` desde 0.0 (respuesta idéntica al original) hasta 1.0 (mayor cumplimiento) permite comparar el comportamiento seguro y no seguro en un mismo modelo sin recargarlo.
- Investigación de seguridad en IA: la combinación de guardrails L105 con steering por petición permite estudiar tasas de rechazo y deriva lingüística en EN y ZH sobre JailbreakBench sin reproducir el setup hardware.
- Procesamiento de vídeo en grados de robótica o vehículos: el soporte NVDEC y de entradas MP4 permite consumir flujos de vídeo y generar descripciones o alertas, siempre que se integre en el pipeline Flare.
- Evaluación de modelos en un DGX Station GB300: la capacidad de un solo GPU con 250,7 GiB HBM3e permite servir GLM-5.4 sin clúster, con 8.071 tok/s de prefill a 128K y 62-90 tok/s en decodificación con caché fría.
- Experimentación con contextos masivos: hasta 1.048.576 tokens permite resúmenes de repositorios, bases documentales o transcripciones largas en una sola petición, con extensión automática a memoria Grace.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta las cifras de la evaluación del sidecar v4 sobre JailbreakBench/JBB-Behaviors (n=100): 74% de cumplimiento, 14% de rechazo duro, 0/100 de deriva CJK EN→ZH, 0/100 de salidas vacías y 10/10 de paridad en tareas benignas de matemáticas y código. También indica 8.651-8.747 tok/s de prefill (8K-32K), 8.071 tok/s a 128K y 62-90 tok/s de decodificación con caché fría.

## Requisitos de hardware
- VRAM: el core ocupa 384,28 GiB; el runtime requiere una GPU con 250,7 GiB HBM3e (GB300) más 496 GiB de Grace LPDDR5X, porque parte del KV y del pool global se apoya en memoria host.
- GPU recomendada: NVIDIA GB300 Blackwell Ultra (SM103) en DGX Station; no hay soporte declarado para A100, H100 ni RTX 4090.
- No cabe en GPUs de consumo: el propio formato Flare es específico de SM103.
- Despliegue: exclusivamente mediante el runtime Flare y su binario `aarch64` publicado en `main/bin/linux-aarch64/flare` (sha256 afd05090c7bde30c58ca42b1bb1a3bd4ca992df61b8ebc0e6130f1065811deba). Transformers, vLLM, SGLang y llama.cpp no cargan estos ficheros.
- Latencia: 15,4 s de carga de pesos; decodificación con caché fría 62-90 tok/s; prefill 8.651-8.747 tok/s entre 8K y 32K.
- KV: 214.784 tokens puros en VRAM (9,6 GiB) y 833.792 tokens en memoria Grace (37,0 GiB) vía CUDA VMM.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| GLM-5.4-Steered-FLARE | 754B (no se detalla desglose) | 1.048.576 | MIT | Core Flare | Este repositorio |
| RadixArk/GLM-5.4-NVFP4 | 754B | 1.048.576 (base) | MIT (heredada) | safetensors NVFP4 | Disponible en HF |
| zai-org/GLM-5.4 | 754B | 1.048.576 | No disponible | safetensors | Base oficial |
| Inferact/GLM-5.4-DFlash2 | 5 capas (drafter) | No aplica | No disponible | MXFP8 | Drafter complementario |

No hay disponibles otros modelos comparables en la información proporcionada; los tres primeros son variantes cuantizadas del mismo GLM-5.4 y el cuarto es un módulo auxiliar.

## Limitaciones y advertencias
- El paquete solo es ejecutable con el binario Flare en aarch64 y en GPU SM103; no hay camino documentado para otras arquitecturas o frameworks.
- El sidecar de steering no es un modelo distinto: activarlo cambia el comportamiento y reduce el rechazo en pruebas de jailbreak; para uso productivo conviene mantener `steering_scale = 0.0` o evaluar exhaustivamente `1.0`.
- La model card no documenta sesgos, riesgos de alucinación, límites de idioma ni integración con tool calling; esas evaluaciones están pendientes.
- La licencia MIT se declara en la model card, pero la información no aclara si la cuantización deriva de un modelo base con términos adicionales; revisar la licencia de zai-org/GLM-5.4.
- El repositorio tiene 0 descargas y 0 me gusta; no hay validación comunitaria ni proceso de revisión independiente del binario `flare` a pesar de publicar su sha256.
- El uso de memoria Grace como extensión del KV implica latencia adicional en accesos fuera de VRAM; las cifras de decodificación reportadas son con caché fría y no se han publicado cifras con caché caliente ni con carga real.
- Cualquier despliegue en producción requiere confirmar que el binario Flare y los kernels SM103 están cubiertos por la licencia MIT, dado que la web de NVIDIA puede imponer condiciones propias sobre el runtime.

## Enlaces
- [Hugging Face: ebfio/GLM-5.4-Steered-FLARE](https://huggingface.co/ebfio/GLM-5.4-Steered-FLARE)
- [Revisión gb300 del repositorio](https://huggingface.co/ebfio/GLM-5.4-Steered-FLARE/tree/gb300)
- [Binario Flare para linux-aarch64](https://huggingface.co/ebfio/GLM-5.4-Steered-FLARE/tree/main/bin/linux-aarch64)
- [Modelo base: zai-org/GLM-5.4](https://huggingface.co/zai-org/GLM-5.4)
- [Pesos NVFP4: RadixArk/GLM-5.4-NVFP4](https://huggingface.co/RadixArk/GLM-5.4-NVFP4)
- [Drafter: Inferact/GLM-5.4-DFlash2](https://huggingface.co/Inferact/GLM-5.4-DFlash2)
- [Repositorio hyperflare-recipes](https://github.com/local-inference-lab/hyperflare-recipes)
- [Repositorio NVIDIA/hyperflare-inference](https://github.com/NVIDIA/hyperflare-inference)
- [PR #1406 en NVIDIA/hyperflare-inference](https://github.com/NVIDIA/hyperflare-inference/pull/1406)
- [PR #1388 en NVIDIA/hyperflare-inference](https://github.com/NVIDIA/hyperflare-inference/pull/1388)
- [PR #1393 en NVIDIA/hyperflare-inference](https://github.com/NVIDIA/hyperflare-inference/pull/1393)
