# karwin7664/VX-Hy4.1-flash-VTQ-3.1bpw

## Resumen
VX-Hy4.1-flash-VTQ-3.1bpw es una conversión cuantizada en formato GGUF v3 del modelo tencent/Hy4.1-flash, publicada por el usuario karwin7664. El modelo base es un transformer MoE de 220,26B de parámetros totales con 12B activos, 42 capas (41 de ellas MoE con 512 expertos enrutados, 16 activos y 1 compartido), atención MLA con Multi-head Latent Attention, mecanismo Engram y una ventana de contexto de 1M tokens. La conversión aplica la cuantización VTQ 1.0 (Volta Tensor-Core Lattice Quantization) sin calibración, reduciendo el núcleo de pesos a 61,84 GiB (66,40 GB) con una tasa efectiva de 3,414 bits por parámetro.

La relevancia de esta ficha radica en que comprime un modelo de 155,58B de parámetros del núcleo en un tamaño desplegable sobre GPU NVIDIA Volta (sm_70: V100 y Titan V), un objetivo poco habitual en los modelos de este tamaño, mediante tipos de tensor GGML nativos de VTQ (tipos 66, 68 y 69). El modelo base es multimodal (pipeline image-text-to-text), conversacional y multilingüe (en, zh, ko, ja), aunque la model card de la conversión no detalla las capacidades específicas de visión más allá del pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA, iHC y Engram; arquitectura GGUF `hy_v4_flash` |
| Parametros totales | 220,26B en el modelo base; 155,58B en el núcleo de pesos del Hub (155.577.737.805 parámetros) |
| Parametros activos | 12B (MoE: 512 expertos enrutados, 16 activos + 1 compartido) |
| Longitud de contexto | 1M tokens (según el modelo base) |
| Tipos de cuantizacion | VTQ_T3 (GGML tipo 66) en expertos MoE enrutados; Q8_0 en proyecciones densas; BF16 sin pérdida en embeddings y LM head; F32 sin pérdida en control, routing, indexado e iHC |
| Idiomas soportados | en, zh, ko, ja, multilingual |
| Licencia | tencent-hy-license (licencia `other` con `license_name: tencent-hy-license`) |
| Formato de pesos | GGUF v3 (4 shards principales; 61,84 GiB / 66,40 GB; 3,414 bpw efectivos; requiere sidecars compartidos VX-Hy4.1-flash-Shared de 64,52 GiB) |

## Arquitectura y entrenamiento
La arquitectura del modelo base es un transformer feed-forward con Mixture of Experts: 42 capas, de las que 41 son MoE con 512 expertos enrutados, 16 activos por token y un experto compartido, sumando 220,26B de parámetros totales y 12B activos. Incorpora Multi-head Latent Attention (MLA), atención de tipo iHC (según la nomenclatura de la model card, sin más detalle técnico disponible) y mecanismo Engram, con tablas de búsqueda de 120.832 entradas. La ventana de contexto es de 1M tokens.

La conversión de karwin7664 aplica VTQ 1.0 sin calibración sobre 1.379 tensores del núcleo. Los expertos MoE enrutados (148,579B de parámetros, 123 tensores) se cuantizan a VTQ_T3 con superbloques canónicos de 128 elementos; el SQNR medido frente al original en BF16 es de 16,172 dB (mínimo por capa de 16,171 dB). Las proyecciones densas (6,182B de parámetros, 530 tensores) se cuantizan a Q8_0 con un SQNR medio de 45,30 dB (mínimo 43,67 dB). Embeddings y LM head (0,742B de parámetros) se conservan en BF16 sin pérdida, y los 724 tensores de control, enrutamiento, indexado e iHC (0,075B de parámetros) se mantienen en F32 sin pérdida. La model card no proporciona datos de entrenamiento del modelo base (volumen de tokens, composición del dataset, RLHF/DPO). Sí se menciona decodificación especulativa como capacidad asociada al ecosistema CUDAXceed.

## Capacidades
- Generacion de texto y conversacion en formato multimodal image-text-to-text según el pipeline declarado.
- Razonamiento, codigo y matematicas: no se especifican detalles en la model card de la conversión; se hereda lo disponible en el modelo base tencent/Hy4.1-flash.
- Soporte multilingue: en, zh, ko, ja y multilingual.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidad multimodal: el pipeline es image-text-to-text, pero la model card no detalla la arquitectura de vision ni los tipos de entrada admitidos.
- Decodificacion especulativa: mencionada en las etiquetas y en el ecosistema CUDAXceed.
- Compatible con endpoints (etiqueta endpoints_compatible).

## Casos de uso
- Inferencia de un modelo de 220B sobre hardware Volta heredado: la cuantización a 3,414 bpw permite ejecutar el núcleo de 155,58B en 5× V100 de 16 GB o 3× V100 de 32 GB, algo imposible con pesos BF16; encaja en entornos con V100 disponibles y presupuesto de VRAM limitado.
- Atención al cliente multilingüe: el modelo cubre inglés, chino, coreano y japonés con una ventana de contexto de 1M tokens, adecuada para conversaciones multi-turno con historiales extensos y documentos adjuntos.
- Procesamiento de documentos largos: la ventana de 1M tokens permite analizar informes, expedientes o bases de código completas en una sola pasada, reduciendo la necesidad de troceado y recuperación.
- Generación de código asistida en entornos de investigación: el modelo base es un MoE de gran escala con 12B activos, por lo que la latencia por token es menor que la de un modelo denso de 220B; sin confirmación de tool calling en la model card, su uso quedaría limitado a generación de texto y código sin integración de funciones.
- Investigación sobre cuantización de vectores en GGUF: la ficha documenta SQNR medido por bloques (16,17 dB en MoE, 45,30 dB en densas), lo que permite reproducir y comparar el impacto de VTQ_T3 frente a Q8_0 y BF16 en cada tipo de tensor.
- Despliegue multimodal experimental: el pipeline image-text-to-text permite pruebas de aplicaciones visión-lenguaje sobre hardware Volta, siempre que el motor CUDAXceed implemente el camino multimodal correspondiente.
- Evaluación comparativa de licencias: útil para equipos que evalúan modelos chinos de gran escala bajo licencia tencent-hy-license frente a alternativas permisivas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos cuantitativos de rendimiento son las métricas de fidelidad de la cuantización:

| Componente | Formato | Parametros | SQNR medio vs BF16 | SQNR minimo |
|---|---|---|---|---|
| Expertos MoE enrutados (41L × 512E) | VTQ_T3 (GGML 66) | 148,579B | 16,172 dB | 16,171 dB (por capa) |
| Proyecciones densas (MLA, FFN, expertos compartidos, Engram) | Q8_0 | 6,182B | 45,30 dB | 43,67 dB |
| Embeddings y LM head | BF16 | 0,742B | sin pérdida | sin pérdida |
| Control, routing, iHC, indexado | F32 | 0,075B | sin pérdida | sin pérdida |

## Requisitos de hardware
- VRAM estimada: 80 GiB o más recomendada (5× V100-16GB o 3× V100-32GB; 4× V100-16GB como configuración ajustada). Los pesos del núcleo ocupan 61,84 GiB y los sidecars compartidos VX-Hy4.1-flash-Shared otros 64,52 GiB, por lo que el total del modelo en memoria ronda los 126 GiB si no se optimiza el offload.
- RAM de host: 64 GiB o más, necesaria para el mecanismo Engram.
- GPU objetivo: NVIDIA Volta sm_70 (Tesla V100, Titan V) con VoltaXceed como build nativo principal. También se indica compatibilidad nativa con Turing (sm_75), Ampere (sm_80/86), Ada (sm_89) y Blackwell (sm_100a/120a/121a) a través de los forks TuringXceed, AmpereXceed, AdaXceed y BlackwellXceed de CUDAXceed.
- GPU de consumo: no cabe en GPUs de consumo habituales (RTX 4090 con 24 GB); sí en configuraciones multipunto de V100, T4 o RTX 2080 Ti mediante agregación de VRAM, siempre que el motor lo soporte.
- Opciones de despliegue: CUDAXceed (hub unificado, sm_61..sm_121a, MoE + Dense) y VoltaXceed (sm_70). El `llama.cpp` estándar no decodifica los tipos de tensor VTQ (tipos 66, 68 y 69). No se indica soporte de vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tencent/Hy4.1-flash (base) | 220,26B totales / 12B activos | 1M | Original sin cuantizar | tencent-hy-license | Hub de Hugging Face |
| VX-Hy4.1-flash-VTQ-3.1bpw | 155,58B en el nucleo | 1M | GGUF v3, VTQ_T3 / Q8_0 / BF16 / F32, 3,414 bpw | tencent-hy-license | Hub de Hugging Face, 552 descargas |
| Alternativas de otros MoE de gran escala | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos publicados en la información proporcionada; la única comparación objetiva disponible es la cuantización de este repositorio frente al modelo base en BF16, con los SQNR indicados en la tabla anterior.

## Limitaciones y advertencias
- Compatibilidad de motor restringida: los tipos de tensor VTQ_T3..VTQ_T5 (GGML 66, 68, 69) solo los decodifica el ecosistema Xceed (CUDAXceed, VoltaXceed y forks); no funcionan en `llama.cpp` estándar ni, presumiblemente, en vLLM, Ollama o TGI, lo que limita la portabilidad.
- Dependencia de sidecars: el repositorio no es autosuficiente; requiere descargar karwin7664/VX-Hy4.1-flash-Shared (64,52 GiB) adicionales.
- Licencia: tencent-hy-license, marcada como `other`; el uso comercial está sujeto a los términos del archivo LICENSE del modelo base, que no se detallan en la información disponible. Es imprescindible revisarlos antes de producción.
- Pérdida de calidad cuantitativa: los expertos MoE, que constituyen el 95,5% de los parámetros del núcleo, tienen un SQNR de solo 16,17 dB frente a BF16; se desconoce su impacto real en benchmarks porque no se han publicado.
- Riesgo de alucinación: no se documentan evaluaciones de fiabilidad ni tasas de alucinación; en un modelo de este tamaño con contexto de 1M tokens, la degradación por posición en ventanas largas no está verificada.
- Sesgos: no se ha publicado información sobre sesgos del modelo base ni de la conversión.
- Idiomas: la model card declara en, zh, ko, ja y multilingual; no se confirma el nivel de competencia en español.
- Capacidades no documentadas: no hay confirmación de tool calling, uso de agentes ni arquitectura de visión, a pesar de que el pipeline es image-text-to-text.
- Estado del repositorio: publicado el 24 de diciembre de 2026, con 552 descargas y 0 «likes»; no es un modelo oficial de Tencent sino una conversión de terceros, por lo que no cuenta con validación del equipo original.
- Aviso de la model card: recomienda explícitamente hardware de 80 GiB o más; ejecutar con 4× V100-16GB se presenta como configuración «ajustada» y puede provocar fallos de memoria.

## Enlaces
- Repositorio del modelo: https://huggingface.co/karwin7664/VX-Hy4.1-flash-VTQ-3.1bpw
- Sidecars compartidos: https://huggingface.co/karwin7664/VX-Hy4.1-flash-Shared
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- VoltaXceed (sm_70): https://github.com/wjsghk7664/VoltaXceed
- TuringXceed (sm_75): https://github.com/wjsghk7664/TuringXceed
- AmpereXceed (sm_80/86): https://github.com/wjsghk7664/AmpereXceed
- AdaXceed (sm_89): https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed (sm_100a/120a/121a): https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantización VTQ: https://github.com/wjsghk7664/VTQ
- Perfil en X: https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
