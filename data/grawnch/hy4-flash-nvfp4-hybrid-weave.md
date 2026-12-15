# Grawnch/Hy4-Flash-NVFP4-Hybrid-Weave

## Resumen

Hy4-Flash-NVFP4-Hybrid-Weave es una cuantización híbrida publicada por Grawnch sobre el modelo base tencent/Hy4-flash, un modelo multimodal de tipo image-text-to-text de la familia Hunyuan. La ficha combina cuantización NVFP4 rotada de dos niveles con un esquema propietario denominado WV-v6.7 (Weave), orientado específicamente a GPUs NVIDIA Blackwell con arquitectura SM120a (SASS-only). El paquete incluye además un drafter especulativo DFly2 de 0,85B recalibrado en bucle cerrado, una torre de visión SigLIP2 ViT en BF16 exacto y un componente Engram en fp8_exact mapeado en memoria del host.

El modelo resuelve un problema concreto de despliegue: comprimir un modelo MoE de gran tamaño (220,25B parámetros activos según la model card) hasta que quepa en una única GPU de 96 GB (RTX PRO 6000) con margen para KV cache y drafter, manteniendo la fidelidad numérica frente a la referencia BF16. Según las métricas declaradas por el autor, el esquema híbrido reduce el error de salida de la MoE a 0,0329% de Rel-MSE frente al 0,9023% de las cuantizaciones NVFP4 data-free comparadas, con un Top-1 del 95,09% en matemáticas/código de validación ciega.

Es relevante ahora porque demuestra una ruta práctica de cuantización consciente de la arquitectura para modelos MoE multimodales en hardware Blackwell, con servidores OpenAI y Open-WebUI empaquetados y un runtime universal (wv_runtime v1.5.24) que cubre desde sm_70 hasta sm_120a en Linux y Windows. El repositorio ocupa 147,8 GB y acumula 412 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según model card: "220.25B active model" + drafter DFly2 0.85B + torre de visión SigLIP2 ViT + componente Engram); arquitectura interna del base no detallada |
| Parametros totales | no disponible (la model card cita 220,25B como "active model") |
| Parametros activos | 220,25B (según model card) |
| Longitud de contexto | 8.192 tokens verificados en throughput; prefill medido hasta 32.768 tokens; ventana máxima no declarada |
| Tipos de cuantizacion | Híbrida: NVFP4 rotada de dos niveles (4,5000 bpw) + 4D VQ-4096 MODE3 (3,3125 bpw) + SWZ8_G32 (8,50 bpw) en capas densas MLA, shared-expert, embed_tokens y lm_head; BF16 exacto en ViT; fp8_exact en Engram |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (license: other) |
| Formato de pesos | Pesos propietarios del runtime Weave (wv_runtime v1.5.24); no se declara safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es tencent/Hy4-flash, un modelo multimodal image-text-to-text de la familia Hunyuan. La model card de esta ficha no detalla la arquitectura interna del base (número de capas, dimensión, configuración MoE exacta ni datos de entrenamiento), por lo que esos datos deben consultarse en la ficha del modelo original. Lo que sí se documenta es la arquitectura de la cuantización: el backbone en GPU ocupa 83,15 GB (77,44 GiB) e incluye el drafter DFly2 y la torre ViT, con un total en disco de 147,83 GB incluyendo Engram.

La innovación técnica principal es el esquema híbrido NVFP4 + WV-v6.7. Los expertos calientes y las proyecciones de alto jacobiano usan NVFP4 rotada de dos niveles con escalas de bloque UE4M3/16 óptimas en MSE, escala FP32 exacta de potencia de dos en dominio FWHT-128 y transformación Snake P_pi segura para SwiGLU, con el objetivo declarado de 0,0% de subnormales UE4M3 y un error de activación 27,4 veces menor que NVFP4 data-free. Los expertos restantes usan cuantización vectorial 4D VQ-4096 (3,3125 bpw) con 16 KB de SMEM, Hessians secuenciales Gate/Up -> Down, parches SVD de rango 8 Top-32 en down_proj y SWZ8_G32 (8,50 bpw) en capas densas. En ejecución, la model card indica uso de TensorCore MMA QMMA.16832.F32.E4M3.E2M1 nativo de sm_120a para prefill y verificación especulativa con M >= 16, y __dp4a de registro sin SMEM para buckets de decodificación con M < 16. No se documenta en esta ficha si el base recibió RLHF o DPO.

## Capacidades

- Generación de texto conversacional multimodal (pipeline image-text-to-text).
- Procesamiento de imágenes mediante torre SigLIP2 ViT en BF16 exacto.
- Razonamiento y generación de código y matemáticas, con métricas específicas publicadas para estos dominios.
- Decodificación especulativa con drafter DFly2 de 0,85B y verificación híbrida en árbol (DFly2 + SAM).
- Servidores compatibles con API OpenAI y Open-WebUI empaquetados (qfn_sm120_unified v22.7.0, Linux x86_64 y Windows amd64).
- Runtime universal wv_runtime v1.5.24 con binario nativo wv-serve sin Python.
- Recuperación de agujas múltiples en contexto largo: 3/3 (100%) en prueba de 21.606 tokens.
- Soporte de tool calling, function calling o modo agente: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente multimodal: el modelo acepta imagen y texto en la misma conversación y mantiene recuperación exacta en contextos de más de 21.000 tokens, lo que permite adjuntar capturas, documentos escaneados o historiales extensos sin perder información relevante.
- Generación de código en producción: la model card reporta 55,26 tok/s en decodificación especulativa para código y 95,09% de Top-1 en matemáticas/código de validación ciega, adecuado para asistentes de programación con verificación especulativa en servidores OpenAI-compatibles.
- Razonamiento matemático asistido: 65,44 tok/s en decodificación especulativa para matemáticas y 99,402% de Top-5 en el split de matemáticas/código, útil en pipelines de resolución de problemas con verificación paso a paso.
- Procesamiento de documentos largos con imágenes: el prefill medido de 1.700,9 tok/s a 8.192 tokens y 1.327,5 tok/s a 32.768 tokens permite analizar contratos, informes o expedientes con figuras en una sola pasada.
- Despliegue en una única GPU de 96 GB: el backbone de 83,15 GB con 16+ GiB de margen para KV cache y drafter hace viable servir el modelo en una RTX PRO 6000 sin clúster, un caso típico de equipos de investigación con presupuesto de una GPU.
- Servicio multi-usuario con batching: 233,8 tok/s a B=16 con contexto de 2K permite atender cargas concurrentes moderadas en API interna o demo pública con Open-WebUI.
- Evaluación de fidelidad de cuantizaciones: el repositorio de logits de referencia BF16 (Grawnch/Hy4-Flash-BF16-Reference-Logits) permite reproducir las métricas KLD y Top-1 declaradas, útil para equipos que auditan esquemas de cuantización.

## Benchmarks y rendimiento

Rendimiento medido en RTX PRO 6000 (sm_120a), runtime v1.5.2:

| Metrica | Contexto / batch | Resultado |
|---|---|---|
| Paridad greedy (DFly2 + SAM) | B=1 | 96/96 (100%) + 64/64 CUDA Graph exacto |
| Decodificación M=1 simple | B=1 | 47,93 tok/s |
| Decodificación especulativa | B=1 | código 55,26; matemáticas 65,44; JSON 63,79; prosa 55,16 tok/s |
| Decodificación por lotes | B=4 / B=8 / B=16 (2K) | 111,0 / 165,4 / 233,8 tok/s |
| Prefill S=512 | 512 tokens | 1.983,1 tok/s (258,18 ms) |
| Prefill S=2048 | 2.048 tokens | 1.915,4 tok/s (1.069,23 ms) |
| Prefill S=8192 | 8.192 tokens | 1.700,9 tok/s (4.816,28 ms) |
| Prefill S=32768 | 32.768 tokens | 1.327,5 tok/s (24.684,10 ms) |
| Recuerdo multi-aguja | 21.606 tokens | 3/3 (100%), prefill 37,6369 s, decode 49,3 tok/s, tau medio 5,222 |

Calidad frente a referencia BF16 fp8_exact (Blind-Val 2K, 16.376 tokens): PPL 11,9456 frente a 13,4214 del BF16; KLD 0,22712; Top-1 90,413%; Top-5 97,869%. En código retenido: PPL 34,3671, KLD 0,53013, Top-1 83,317%, Top-5 94,797%. En matemáticas/código autogenerado: PPL 4,8883, KLD 0,07413, Top-1 95,09%, Top-5 99,402%. En Blind-Val 8K: PPL 30,8164, KLD 0,34514, Top-1 84,538%, Top-5 97,168%.

Comparación de cuantizaciones declarada: frente a NVFP4 de AngelSlim/Avifenesh/atakans (4,5000 bpw, ~95-100 GB de backbone, 159,6-164,7 GB en disco, Rel-MSE 0,9023%, Top-1 <94%), esta versión usa 3,9650 bpw, 83,15 GB de backbone, 147,83 GB en disco, Rel-MSE 0,0329% (27,4 veces menor) y Top-1 95,09% (KLD 0,07413).

## Requisitos de hardware

- GPU objetivo principal: NVIDIA Blackwell sm_120a (RTX PRO 6000 de 96 GB), con backbone de 83,15 GB y margen de ~16+ GiB para KV cache y drafter.
- El runtime wv_runtime v1.5.24 declara soporte desde sm_70 y sm_75 hasta sm_120a, en Linux y Windows, pero la cuantización NVFP4/SM120a está marcada como SASS-only para sm_120a; no se indica soporte funcional de esta cuantización en GPUs anteriores.
- Comando de despliegue documentado: wv-serve --model Grawnch/Hy4-Flash-NVFP4-Hybrid-Weave --max-seq 8192 --offload-cold --vram-budget-gb 12.0.
- Instalación mediante pip con requirements.txt del repositorio Grawnch/wv-runtime-binaries.
- Servidores incluidos: OpenAI y Open-WebUI (qfn_sm120_unified v22.7.0).
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el formato de pesos es propietario del runtime Weave.
- VRAM mínima no declarada; el parámetro --vram-budget-gb 12.0 sugiere un modo con offload a host, pero no se especifican requisitos de RAM del sistema.
- Throughput y latencia: ver tabla de benchmarks (47,93 tok/s en decodificación simple, hasta 233,8 tok/s en batch 16).

## Comparativa con modelos similares

| Modelo | Parametros activos | Backbone GPU | Disco total | Rel-MSE MoE | Top-1 math/code | Licencia |
|---|---|---|---|---|---|---|
| Hy4-Flash-NVFP4-Hybrid-Weave (esta ficha) | 220,25B (declarado) | 83,15 GB | 147,83 GB | 0,0329% | 95,09% | tencent-hy-license |
| NVFP4 de AngelSlim/Avifenesh/atakans | no disponible | ~95-100 GB | 159,6-164,7 GB | 0,9023% | <94% | no disponible |
| tencent/Hy4-flash (base) | no disponible en esta ficha | no disponible | no disponible | referencia BF16 | referencia | tencent-hy-license |

La comparativa se limita a las alternativas citadas en la model card; no se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización está marcada como SASS-only para sm_120a; no se garantiza funcionamiento correcto en GPUs anteriores pese al soporte declarado del runtime desde sm_70.
- El formato de pesos es propietario (runtime Weave); no hay conversión documentada a safetensors, GGUF ni otros formatos estándar, lo que limita la portabilidad.
- La licencia tencent-hy-license es "other"; deben revisarse los términos del archivo LICENSE antes de cualquier uso comercial.
- No se declaran los idiomas soportados ni evaluaciones multilingües.
- Las métricas de calidad son autoinformadas por el autor sobre splits de validación propios (Blind-Val); no hay evaluación independiente publicada en la información disponible.
- El modelo tiene 412 descargas y 0 likes en el momento de la consulta, con fecha de creación en noviembre de 2026: es un artefacto reciente con poca validación comunitaria.
- El repositorio ocupa 147,8 GB, lo que exige almacenamiento considerable además de la GPU.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; deben evaluarse en el modelo base tencent/Hy4-flash.
- El prefill a 32.768 tokens tarda 24,68 s, lo que puede ser limitante en aplicaciones interactivas con contextos muy largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grawnch/Hy4-Flash-NVFP4-Hybrid-Weave
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Logits de referencia BF16: https://huggingface.co/Grawnch/Hy4-Flash-BF16-Reference-Logits
- Binarios y runtime Weave: https://huggingface.co/Grawnch/wv-runtime-binaries
