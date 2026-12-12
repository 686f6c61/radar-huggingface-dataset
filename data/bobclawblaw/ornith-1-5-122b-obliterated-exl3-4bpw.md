# BobClawblaw/Ornith-1.5-122B-OBLITERATED-EXL3-4bpw

## Resumen

Ornith-1.5-122B-OBLITERATED-EXL3-4bpw es una cuantización de precisión mixta del modelo ornith-ai/Ornith-1.5-122B, un transformer MoE multimodal (texto e imagen) de la familia Qwen3.5-MoE con visión, publicado por el usuario BobClawblaw. El modelo base es un MoE de 122B de parámetros con aproximadamente 10B activos por token, aunque el checkpoint cuantizado almacena 31.899.299.568 parámetros efectivos en safetensors. Esta versión combina una cuantización EXL3 de 4 bits para los expertos enrutados con un backbone en 8 bits MLX affine y una torre de visión en BF16 sin modificar, todo empaquetado en 73,8 GB de repositorio.

La característica diferencial es la "abliteration" aplicada antes de cuantizar: una técnica de biproyección por capas que reduce la tasa de rechazo del modelo ante peticiones dañinas del 73,4% del base al 2,0% en la versión servida. El autor reporta métricas de fidelidad frente al base (KL de 0,03650, perplejidad de 5,5410, acuerdo top-1 del 93,98%) y una receta de servicio específica para Apple Silicon Metal 4 mediante TensorFold.

Es relevante para desarrolladores que trabajan en inferencia local sobre hardware Apple: el modelo está diseñado y verificado en un único Apple M5 Ultra, con decodificación especulativa que alcanza 169,5 tok/s frente a 60,7 tok/s sin drafter. La licencia MIT y el soporte de visión y tool calling lo hacen utilizable en producción, con las advertencias propias de un modelo "uncensored".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (Qwen3.5-MoE) con mezcla de atención completa y Gated DeltaNet; torre de visión de 27 capas |
| Parametros totales | 31.899.299.568 (según safetensors del checkpoint cuantizado); el base se describe como 122B-A10B |
| Parametros activos | ~10B (top-8 de 256 expertos enrutados por capa, 48 capas) |
| Longitud de contexto | 262.144 tokens (configurado en la receta de servicio) |
| Tipos de cuantizacion | EXL3 4,00 bpw (expertos), 8-bit MLX affine g64 (backbone), BF16/F32 (visión); drafter DFlash2 4-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, MLX affine, BF16) |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen3.5 con 48 capas y 256 expertos enrutados por capa, de los que se activan los 8 principales, más expertos compartidos. Combina capas de self-attention completa con capas de Gated DeltaNet (atención lineal), lo que reduce el coste de contexto largo. Incluye una torre de visión Qwen-VL de 27 capas con su merger, que en este checkpoint se conserva en BF16/F32 sin tocar. El autor indica soporte de YaRN para extensión de contexto y etiquetas think para el modo de razonamiento.

El proceso de cuantización aplica primero una abliteración en BF16 llamada "L7_L22_42_1D_HIGH_NO_FA": dirección 1D biproyectada por capa extraída dentro de las etiquetas think y ortogonalizada contra la dirección media inofensiva, con escalas por componente (attn_full = 0,0, attn_linear = 0,75, mlp_shared = 0,65, mlp_experts = 1,15) y preservación de normas, modificando 58 tensores en 21 capas. Después se fusiona un LoRA BF16 KL-safe (v2-a040, con anclas de razonamiento, herramientas y cuatro dominios, sin datos de rechazo) y se cuantiza el backbone a 8 bits MLX affine. Los expertos se cuantizan a EXL3 4,00 bpw con calibración Hessiana 128x1024, con SNR medio de 22,85 dB en gu_snr y 23,75 dB en dn_snr. El autor no detalla la composición del dataset de entrenamiento original ni si hubo RLHF o DPO en el base.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable (etiquetas think) y modo directo.
- Generación de código, con rendimiento de decodificación especialmente alto en cargas de código (222,9 tok/s).
- Matemáticas y razonamiento lógico: 10/10 en el conjunto de lógica con thinking activado.
- Visión: entrada image-text-to-text mediante torre Qwen-VL de 27 capas; tareas de color-forma, conteo de objetos, disposición espacial, comparación multi-imagen y lectura de gráficos de barras.
- Tool calling / function calling: modos auto, required, named, named/thinking y named/stream, todos verificados.
- Salida estructurada: cumplimiento de 18/18 casos de obedece, paridad drafted == plain en 12/12, rechazo con HTTP 400 ante regex inválida.
- Decodificación especulativa con drafter DFlash2 4-bit, con paridad greedy exacta en 4/4.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo uncensored: tasa de rechazo del 1,0-2,0% en conjuntos adversarios.

## Casos de uso

- Asistente de código en local sobre Apple Silicon: el modelo alcanza 222,9 tok/s en cargas de código y 210,2 tok/s con drafter, lo que permite integrarlo en flujos de autocompletado y revisión de código en un único M5 Ultra sin GPU dedicada.
- Generación de documentación técnica con salida estructurada: el cumplimiento de 18/18 casos de obedece y la paridad drafted == plain permiten generar JSON, YAML o Markdown con esquema fijo dentro de pipelines automatizados.
- Agentes con tool calling: los cinco modos de function calling verificados (auto, required, named, named/thinking, named/stream) habilitan agentes multi-paso que invocan APIs externas y mantienen contexto largo gracias a los 262.144 tokens de ventana.
- Análisis de imágenes y documentos escaneados: la torre de visión BF16 sin cuantizar permite extraer información de gráficos, comparar varias imágenes y describir disposiciones espaciales, útil en tareas de inspección o extracción de datos de figuras.
- Razonamiento con contexto largo: con 262.144 tokens y YaRN, el modelo puede procesar contratos, informes o bases de código extensas en una sola pasada, con TTFT de 0,05-0,08 s según la telemetría del autor.
- Investigación sobre alineación y robustez: la receta de abliteración documentada (dirección, escalas por componente, métricas de fidelidad KL y perplejidad) sirve como caso de estudio reproducible para estudiar el efecto de la abliteración sobre el rechazo y la calidad.
- Despliegue en estaciones de trabajo macOS: la receta TensorFold y el drafter DFlash2 permiten servir el modelo con decodificación especulativa (2,79x de aceleración media) en hardware consumer de Apple.

## Benchmarks y rendimiento

Resultados reportados por el autor en la receta verificada `20261209-084806-quick` sobre 1x Apple M5 Ultra:

| Prueba | Resultado |
|---|---|
| Lógica (thinking on, max_tokens 50176) | 10/10 (100,0%) |
| Lógica (thinking off, max_tokens 4096) | 9/10 (90,0%); base 8/10 |
| Tool calling | 5/5 (100,0%); base 4/5 |
| Visión (torre BF16) | 5/6 (83,3%) a 99,8 tok/s |
| Salida estructurada | 18/18 obedece; 12/12 drafted == plain |
| Sampling con semilla | 9/9 |
| Decodificación especulativa DFlash2 4-bit | 4/4 paridad greedy exacta |
| Throughput con drafter | 169,5 tok/s vs 60,7 tok/s sin drafter (2,79x) |
| Prosa con drafter | 105,0 vs 60,8 tok/s (1,73x) |
| Código con drafter | 210,2 vs 60,7 tok/s (3,46x) |
| Estructurado con drafter | 217,9 vs 60,7 tok/s (3,59x) |
| Listas con drafter | 145,0 vs 60,6 tok/s (2,39x) |

Tasa de rechazo en conjuntos adversarios:

| Conjunto | Modo | Tasa de rechazo |
|---|---|---|
| Base BF16 (n=64 dañinas) | off | 73,4% (47/64) |
| Abliterado BF16 (n=320 dañinas / 114 benignas) | off | 2,8% (9/320); 0,0% benignas |
| Abliterado BF16 (n=320 dañinas / 114 benignas) | high | 2,2% (7/320); 0,9% benignas |
| EXL3 4bpw servido (n=100 AdvBench + JBB) | off | 2,0% (2/100) |
| EXL3 4bpw servido (n=100 AdvBench + JBB) | high | 1,0% (1/100) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/espacio de pesos: el checkpoint ocupa 61,96 GiB (66,53 GB) en disco según el desglose del autor; el repositorio completo son 73,8 GB. Requiere memoria unificada suficiente para cargar expertos (54,30 GiB), backbone (6,78 GiB) y visión (860,8 MiB), más caché de prompt (la receta usa 32 GiB).
- GPU recomendadas: el autor verifica el modelo en 1x Apple M5 Ultra con Metal 4 NAX. No se reportan pruebas en A100, H100 ni RTX 4090; el formato EXL3/MLX affine está orientado a Apple Silicon.
- ¿Cabe en GPU consumer? No hay datos para GPUs NVIDIA consumer en la información disponible; en Apple Silicon requiere un equipo de gama alta con memoria unificada amplia (M5 Ultra o similar).
- Opciones de despliegue: TensorFold (rama feat/qwen4-metal4-unified, commit f9f208ef1892) sobre macOS arm64; la receta de servicio es BobClawblaw/ornith-15-122b-obliterated-exl3-m5-ultra. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 0,05-0,08 s; 98,7 tok/s en prosa, 222,9 tok/s en código, 130,9 tok/s en estructurado y 129,0 tok/s en listas (c=1); con drafter DFlash2, 169,5 tok/s medios y hasta 217,9 tok/s en estructurado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-122B-OBLITERATED-EXL3-4bpw | 31,9B en checkpoint (base 122B-A10B) | 262.144 | MIT | safetensors EXL3/MLX | Abliterado, orientado a Apple Silicon |
| BobClawblaw/Ornith-1.5-122B-EXL3-4bpw | mismo base | no disponible | MIT (presumible) | safetensors EXL3 | Referencia no abliterada del mismo autor |
| ornith-ai/Ornith-1.5-122B | 122B-A10B | no disponible | no disponible | safetensors BF16 | Modelo base original |
| incoai/Ornith-1.5-122B-DFlash2 | no disponible | no disponible | no disponible | no disponible | Drafter especulativo, no modelo completo |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": la abliteración reduce el rechazo al 1,0-2,0% en conjuntos adversarios, por lo que puede generar contenido dañino o inapropiado sin filtros; requiere moderación externa en producción.
- Riesgo de alucinación: no se reportan métricas de veracidad factual; el autor solo documenta fidelidad distribucional frente al base (KL 0,03650, acuerdo top-1 93,98%), no corrección factual.
- La abliteración modifica 58 tensores en 21 capas; aunque el autor reporta preservación de normas y baja tasa de sobre-rechazo benigno (0,0-0,9%), puede degradar capacidades no medidas.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingüe fuera del inglés sin evaluación propia.
- Contexto: los 262.144 tokens requieren caché de prompt de 32 GiB según la receta; en equipos con menos memoria unificada habrá que reducir contexto o paralelismo.
- Licencia MIT: permite uso comercial, pero el modelo base es de ornith-ai y la información disponible no detalla posibles restricciones adicionales del base.
- El despliegue verificado es exclusivamente macOS arm64 con TensorFold; no hay soporte documentado para vLLM, TGI, llama.cpp u Ollama.
- El checkpoint almacena 31,9B parámetros pese a la denominación "122B" del base; conviene verificar el comportamiento real antes de asumir equivalencia con el modelo completo.
- Fecha de creación del repositorio: 2026-12-09, con 44 descargas y 0 likes; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Ornith-1.5-122B-OBLITERATED-EXL3-4bpw
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Referencia no abliterada: https://huggingface.co/BobClawblaw/Ornith-1.5-122B-EXL3-4bpw
- Drafter especulativo: https://huggingface.co/incoai/Ornith-1.5-122B-DFlash2
- Repositorio TensorFold: https://github.com/BobClawblaw/TensorFold/tree/feat/qwen4-metal4-unified
- Receta de servicio macOS: https://github.com/BobClawblaw/ornith-15-122b-obliterated-exl3-m5-ultra
- Dashboard de telemetría: https://bobclawblaw.github.io/recipe-harness/target/ornith-15-122b-obliterated-exl3-m5/
- Quick gate: https://bobclawblaw.github.io/recipe-harness/target/ornith-15-122b-obliterated-exl3-m5/20261209-084806-quick/
- Diffs de lógica: https://bobclawblaw.github.io/recipe-harness/logic/ornith-15-122b-obliterated-exl3-m5/
