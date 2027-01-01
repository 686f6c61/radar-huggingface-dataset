# karwin7664/vx-p6-ko-dmtp

## Resumen

`vx-p6-ko-dmtp` es un modelo borrador (*drafter*) de decodificación especulativa diseñado por el usuario karwin7664 dentro del ecosistema CUDAXceed/VoltaXceed. No es un modelo generativo autónomo: se trata de un cabezal auxiliar de 5 capas y 616 millones de parámetros que predice en paralelo los tokens T2 a T7 a partir a su vez de una predicción T1 obtenida por el cabezal MTP nativo de Qwen3.8-Flash-Next. Su propósito es acelerar la inferencia del modelo objetivo verificando en bloque las candidatas propuestas.

El modelo emplea una arquitectura DMTP (*Diffusion-MTP*, continuación paralela condicionada por T1) con 84 tensores en BF16, un tamaño de bloque de 8 y taps en las capas 5, 15, 25, 35 y 45 del modelo objetivo. Está especializado en coreano, inglés, código y salidas estructuradas, y se distribuye con los bancos de pruebas y motores de inferencia propios del autor (CUDAXceed y sus forks por arquitectura de GPU).

Su relevancia radica en que permite aplicar decodificación especulativa sobre Qwen3.8-Flash-Next en GPUs Volta (V100), Turing o Ampere, donde el soporte nativo de los motores convencionales es limitado, con mejoras de throughput reportadas por el autor sobre configuraciones sin MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DMTP (Diffusion-MTP), drafter de 5 capas bidireccional condicionado por T1, con `mtp_prefix_conditioner` y `CandidateSelector` de 2 etapas (248K a top-16) |
| Parametros totales | 616.177.920 (84 tensores BF16) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (depende del modelo objetivo Qwen3.8-Flash-Next) |
| Tipos de cuantizacion | BF16 para los pesos del drafter; el motor VoltaXceed aplica GEMV Q8 fusionado con residual para el conditioner en Volta (M=1) |
| Idiomas soportados | Coreano (ko), inglés (en); especializado además en código y salidas estructuradas |
| Licencia | `qwen-community-1.0` (etiqueta `other`, archivo LICENSE en el repo) |
| Formato de pesos | Safetensors (1,2 GB de repo) |

## Arquitectura y entrenamiento

El drafter se apoya en el cabezal MTP nativo (*pass-0*, T1) de Qwen3.8-Flash-Next: VoltaXceed ejecuta ese cabezal de 1 capa (`mtp.vxd`), obtiene el estado oculto post-normalización `h_MTP` y lo transmite de forma asíncrona a la GPU auxiliar mediante `VX_DMTP_P2P`. `vx-p6-ko-dmtp` fusiona `[T1_embedding, h_MTP]` en `mtp_prefix_conditioner` (`norm1`, `norm2`, `linear_fc`) y predice T2..T7 simultáneamente en una única pasada bidireccional de 5 capas con `block_size = 8`. La selección de candidatas se realiza con un `CandidateSelector` de dos etapas que reduce 248K candidatas a un top-16.

El modelo se destila a partir de Qwen3.8-Flash-Next y su variante sin censura de orcarouter, con taps en las capas 5, 15, 25, 35 y 45 del objetivo. El autor describe un modo de prefilling S4 con captura de taps en Tensor Cores (`VX_DFLASH2_S4_PREFILL=1`) que reduce el TTFT de 12K de 26,25 s a 5,89 s (4,46×) en su banco de pruebas. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto en coreano e inglés como borrador especulativo del modelo objetivo Qwen3.8-Flash-Next.
- Predicción paralela de hasta 6 tokens de continuación (T2..T7) por pasada, con verificación exacta contra el objetivo (0 discrepancias reportadas).
- Especialización en código y salidas estructuradas (JSON y formatos similares).
- Concurrencia multi-slot con DMTP por lotes en GPU (`N = 1..8`) y retorno automático sin sobrecoste al MTP nativo a partir de `N >= 4` (`VX_DMTP_BATCH_MIN_CAP=4`).
- Prefilling con captura de taps en Tensor Cores (`VX_DFLASH2_S4_PREFILL=1`) para reducir el TTFT.
- Compatibilidad con los motores CUDAXceed y sus forks por arquitectura: Volta (V100/Titan V, sm_70), Turing (sm_75), Ampere (sm_80/86), Ada (sm_89), Hopper (sm_90a) y Blackwell (sm_100a/103a/120a/121a), para modelos MoE y densos.
- No dispone de capacidades de visión, audio, tool calling ni agentes propias: hereda indirectamente lo que el modelo objetivo genere a partir de sus propuestas.

## Casos de uso

- Aceleración de inferencia local en V100: el drafter permite ejecutar Qwen3.8-Flash-Next con decodificación especulativa en Tesla V100 mediante VoltaXceed, GPUs para las que la mayoría de motores no ofrecen kernels optimizados modernos.
- Servicio de chat en coreano e inglés: al estar entrenado para ambos idiomas, reduce la latencia por token en despliegues multilingües de atención al cliente sobre Qwen3.8-Flash-Next.
- Generación de código asistida en IDE: la especialización en código y salidas estructuradas permite acelerar autocompletado y generación de fragmentos con verificación exacta por bloque.
- Salidas JSON estructuradas: útil en pipelines de extracción de datos donde el objetivo genera JSON y el drafter acelera la emisión sin comprometer la validez (gracias a la verificación exacta del objetivo).
- Prefilling de prompts largos: con `VX_DFLASH2_S4_PREFILL=1`, reduce el TTFT en prompts de hasta 12K tokens (de 26,25 s a 5,89 s según el autor), relevante en cargas de RAG.
- Inferencia multi-cliente en GPU compartida: el modo por lotes (`N = 1..8`) con retorno automático al MTP nativo a partir de 4 solicitudes mantiene el rendimiento en servidores con concurrencia variable.
- Evaluación de decodificación especulativa para investigación: el repo incluye referencias a benchmarks reproducibles en `6× Tesla V100-SXM2-16GB` con el benchmark `#120` (12 prompts, EOS natural, temperatura de relajación 0.30), útil como punto de partida para estudios de aceleración.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (entorno `6× Tesla V100-SXM2-16GB`, `4× NVLink 2.0 TP+EP + 1× PIX Aux`, HBM a 1.053 MHz, `NL3-CNY256`, benchmark `#120` con 12 prompts, EOS natural, `Relax 0.30`, `chain7c0.5`):

| Configuración | Throughput global | Notas |
|---|---|---|
| S1 sin MTP (referencia) | 98,03 tok/s | Base de comparación del autor |

La tabla de la model card aparece truncada en la información disponible, por lo que no se pueden extraer los valores de las configuraciones con DMTP. Otros datos verificados reportados son el TTFT de 12K con `VX_DFLASH2_S4_PREFILL=1` (5,89 s frente a 26,25 s sin él, 4,46×) y la ausencia de discrepancias (0 mismatches) con verificación exacta.

No se han publicado valores de MMLU, HumanEval, GSM8K ni otros benchmarks de calidad, ya que el modelo es un drafter y no un generador evaluado de forma independiente.

## Requisitos de hardware

- VRAM: los pesos del drafter ocupan alrededor de 1,2 GB en BF16; con el modelo objetivo Qwen3.8-Flash-Next cargado, el requisito total depende de ese objetivo y de la cuantización elegida (no disponible en la información proporcionada).
- GPUs probadas por el autor: `6× Tesla V100-SXM2-16GB` en configuración TP+EP con NVLink y una GPU auxiliar PIX (`VX_DMTP_P2P`).
- Compatibilidad declarada: Volta (V100/Titan V, sm_70), Turing (Quadro RTX 6000/8000, 2080 Ti, T4; sm_75), Ampere (A100, CMP 170HX, RTX 30; sm_80/86), Ada (RTX 40, L40S, RTX 6000 Ada; sm_89), Hopper (H100 SXM5/PCIe/NVL, H200, GH200; sm_90a) y Blackwell (B200/B300, RTX PRO 6000, RTX 50, DGX Spark; sm_100a/103a/120a/121a).
- Cabe en GPUs de consumo: sí, en cualquier GPU NVIDIA con al menos 1,2 GB de VRAM libre adicional para el drafter, aunque el modelo objetivo determina el requisito real.
- Motores de despliegue: CUDAXceed (hub unificado) y los forks VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed y BlackwellXceed; VoltaXceed v0.1.7+ es el medio principal. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 98,03 tok/s de referencia sin MTP en el banco del autor; TTFT de 12K reducido a 5,89 s con prefilling S4. No hay datos de throughput completo con DMTP en la información disponible.
- Despliegue en nube: plantillas de un clic en Vast.ai y RunPod referenciadas en la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `karwin7664/vx-p6-ko-dmtp` | Drafter especulativo DMTP para Qwen3.8-Flash-Next | 616 M | No disponible (heredado del objetivo) | qwen-community-1.0 | HF + CUDAXceed/VoltaXceed |
| Cabezal MTP nativo de Qwen3.8-Flash-Next (`mtp.vxd`) | Drafter MTP de 1 capa | No disponible | No disponible | Igual que el objetivo | Integrado en VoltaXceed |
| Drafter especulativo estándar (p. ej. EAGLE/Medusa) para la familia Qwen | Drafter de 1-5 capas | No disponible | No disponible | Varía | Ampliamente disponible en motores convencionales, pero sin kernels V100 verificados en la información disponible |

La comparativa con otro drafter de la misma categoría y con la misma familia objetivo no está disponible en la información proporcionada. Las diferencias clave frente al MTP nativo de 1 capa son el tamaño (5 capas, 616 M), la predicción paralela de T2..T7 en una sola pasada y la especialización en coreano, inglés, código y salidas estructuradas.

## Limitaciones y advertencias

- No es un modelo autónomo: solo funciona acompañado de Qwen3.8-Flash-Next y de los motores CUDAXceed/VoltaXceed; no es utilizable con llama.cpp, vLLM, TGI ni Ollama según la información disponible.
- La licencia `qwen-community-1.0` (etiqueta `other`) impone condiciones de uso comunitario; es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- El modelo está especializado en coreano, inglés, código y salidas estructuradas; su eficacia con otros idiomas no está garantizada más allá de la que herede del objetivo.
- Al ser un drafter, las propuestas incorrectas se descartan en la verificación exacta contra el objetivo, pero un mal drafter reduce la tasa de aceptación y puede degradar la latencia en lugar de mejorarla.
- El modo DMTP solo se activa con lotes pequeños (`N < 4`, `VX_DMTP_BATCH_MIN_CAP=4`); en concurrencia alta vuelve al MTP nativo con rendimiento inferior.
- Los datos de benchmarks disponibles están truncados, provienen de un único entorno (6× V100-SXM2-16GB) y son cifras autopublicadas por el autor, sin replicación independiente.
- Riesgo de alucinación en el objetivo: no evaluado ni mitigado específicamente por este drafter.
- El repositorio pertenece a un autor individual con 0 likes y 867 descargas en la fecha de consulta; conviene auditar los motores y scripts asociados antes de usarlos en producción.
- La model card contiene banners promocionales y enlaces de afiliación (Vast.ai, RunPod) que no forman parte del modelo ni deben tomarse como aval técnico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Simulador y configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plantilla de despliegue en la nube: https://github.com/wjsghk7664/cudaxceed-cloud
- X (Twitter) del autor: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante sin censura del base: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
