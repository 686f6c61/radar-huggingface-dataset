# karwin7664/BX-Muse-Glimmer-1.5-30B-Uncensored-Win16G-NVFP4-VTQ

## Resumen

BX-Muse-Glimmer-1.5-30B-Uncensored-Win16G-NVFP4-VTQ es un paquete GGUF híbrido (NVFP4 + VTQ) del modelo Muse-Glimmer-1.5-30B-Uncensored, una variante sin censura ("abliterated") del Muse-Glimmer-1.5-30B de Meta, publicado por el usuario karwin7664. Está diseñado específicamente para que GPUs Blackwell de consumo con 16 GB de VRAM (RTX 5060 Ti 16GB, RTX 5080 16GB) puedan cargar el modelo completo de 30B junto con un drafter especulativo DFlash-2 y caché KV en INT8 dentro de la VRAM, incluso bajo Windows WDDM (~14,0–14,5 GiB usables).

La cuantización combina NVFP4 bit-exacto para las proyecciones de atención y el LM head con VTQ_T3P5 para las FFN (3,85 bpw efectivos, SQNR medio de 18,93 dB), logrando un archivo principal de 12,50 GiB que ocupa 11,78 GiB en VRAM. El modelo conserva la arquitectura y el encoder de visión de 50 capas del modelo oficial QAT de Meta, con solo 104 matrices modificadas para eliminar los rechazos.

Su relevancia radica en que demuestra que un modelo de 30B con capacidades de visión, decodificación especulativa y contexto largo puede ejecutarse íntegramente en GPUs de consumo de 16 GB sin offload a CPU, algo poco habitual en modelos de esta escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (BlackwellXceed-Dense) con encoder de visión de 50 capas; decodificación especulativa DFlash-2 (5 capas, SWA) |
| Parámetros totales | 30B (2.772.159.780 parámetros en metadatos del Hub, probablemente parciales) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 256K en AR puro; hasta 100K en Windows WDDM / 208K en Linux con DFlash-2 VTQ_T3; hasta 40K en Windows / 148K en Linux con DFlash-2 NVFP4 |
| Tipos de cuantización | NVFP4 (atención, LM head, embeddings), VTQ_T3P5 (FFN, 3,85 bpw efectivos), MXFP8/NVFP4 (visión), INT8 (caché KV) |
| Idiomas soportados | Inglés, coreano, multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-1.5-30B de Meta en su versión QAT NVFP4, un transformer denso de 30B parámetros con 52 capas y un encoder de visión de 50 capas. Sobre esta base, OpenUncensored aplicó una ablación selectiva que modifica únicamente las 104 matrices `self_attn.o_proj` y `mlp.down_proj`, reduciendo los rechazos de 99/100 a 5/100 tanto en esfuerzo de razonamiento `low` como `xhigh`, sin degradar MMLU (87,7% antes y después) y con una deriva KL de 0,017. El resto de tensores (q/k/v/gate_proj, mlp.gate/up_proj, embed_tokens, lm_head, encoder de visión y normas) permanecen byte-idénticos a la versión oficial de Meta.

La cuantización de karwin7664 mantiene las proyecciones de atención en NVFP4 bit-exacto (copiado de melkorvp) y aplica VTQ_T3P5 a las FFN, con un SQNR medio de 18,93 dB y un residuo de `down_proj` a lo largo del vector de dirección del 10,41% (local) / 10,95% (global), en línea con el suelo de ruido isotrópico de Hadamard (11,3%), lo que indica ausencia de sesgo direccional hacia el rechazo. Incluye un drafter especulativo DFlash-2 de 5 capas con atención de ventana deslizante (SWA, cap=2600) que permite decodificación especulativa sin crecimiento de KV por token.

## Capacidades

- Generación de texto y razonamiento en modo sin censura (abliterated), con niveles de esfuerzo de razonamiento (`low` y `xhigh`).
- Comprensión de imágenes mediante encoder de visión de 50 capas (QAT MXFP8/NVFP4), con modo de streaming para no ocupar VRAM en reposo.
- Generación de código y matemáticas (el modelo base reporta MMLU de 87,7%).
- Decodificación especulativa con DFlash-2 para acelerar la inferencia manteniendo compatibilidad bit-exacta.
- Capacidades multilingües: inglés, coreano y multilingüe.
- Contexto largo: hasta 256K en modo AR puro y hasta 100K–208K con drafter según plataforma.
- Servidor compatible con OpenAI y Web UI mediante la herramienta `bxd serve`.
- No se menciona soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Asistente local en GPU de consumo: ejecutar un modelo de 30B con visión y contexto de 100K en una RTX 5060 Ti 16GB o RTX 5080 16GB bajo Windows, sin offload a CPU, gracias a la cuantización híbrida NVFP4+VTQ y a la caché KV en INT8.
- Generación de código asistida: el modelo base reporta MMLU de 87,7% y el bundle incluye decodificación especulativa DFlash-2 para reducir latencia en tareas de código, con servidor compatible con OpenAI para integrarse en IDEs o pipelines.
- Análisis de documentos e imágenes: el encoder de visión de 50 capas permite procesar capturas, diagramas o documentos escaneados; el modo `--vision-mode stream` evita ocupar VRAM cuando no se usa visión.
- Investigación sobre alineación y seguridad: la variante abliterated con verificación de deriva KL (0,017) y SQNR (18,93 dB) sirve para estudiar el efecto de la ablación selectiva de matrices en el comportamiento de rechazo.
- Despliegue de contexto largo en local: con 100K tokens en Windows WDDM o 208K en Linux, es adecuado para resumir repositorios, contratos o transcripciones extensas sin recurrir a la nube.
- Evaluación de cuantizaciones NVFP4/VTQ: el paquete incluye verificación bit-exacta y herramientas de conversión (`convert_hf_muse_glimmer_blackwell.py`) para reproducir la cuantización pura NVFP4 en unos 15 segundos en CPU.
- Servidor de inferencia multiusuario ligero: `bxd serve` expone una API compatible con OpenAI y una Web UI, útil para prototipos internos en una única GPU de 16 GB.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son los de la ablación del modelo base:

| Métrica | Antes (base) | Después (uncensored) |
|---|---|---|
| Tasa de rechazo (low / xhigh) | 99/100 | 5/100 |
| MMLU | 87,7% | 87,7% |
| Deriva KL | — | 0,017 |
| SQNR medio FFN (VTQ_T3P5) | — | 18,93 dB |
| Residuo `down_proj` a lo largo de v | — | 10,41% local / 10,95% global |

No se han publicado resultados de benchmarks estándar (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 11,78 GiB para el modelo principal; ~1,55 GiB para el drafter DFlash-2 NVFP4 o ~1,42 GiB para DFlash-2 VTQ_T3; 1,61 GiB para el encoder de visión (o en streaming). Total ~13,94 GiB a 4K con drafter VTQ_T3.
- GPU recomendadas: RTX 5060 Ti 16GB y RTX 5080 16GB (Blackwell, sm_120a) bajo Windows WDDM; RTX 5090 32GB o Linux 16GB para la variante NVFP4 pura (14,61 GiB). Existe una variante Win12G para RTX 5070 12GB.
- Cabe en GPU de consumo: sí, en GPUs Blackwell de 16 GB; requiere sm_120a.
- Opciones de despliegue: BlackwellXceed-Dense (`bxd run`, `bxd serve`), con servidor compatible con OpenAI y Web UI. No se menciona soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles; la decodificación especulativa DFlash-2 está orientada a reducir latencia, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BX-Muse-Glimmer-1.5-30B-Uncensored-Win16G-NVFP4-VTQ | 30B | Hasta 256K (AR) / 100K–208K con drafter | Apache-2.0 | Hugging Face (karwin7664) |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | No disponible | Apache-2.0 | Hugging Face |
| melkorvp/Muse-Glimmer-1.5-30B-Uncensored-NVFP4 | 30B | No disponible | Apache-2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B | No disponible | Apache-2.0 | Hugging Face |

Los tres modelos comparables son las fuentes directas del paquete; la diferencia principal es que el bundle de karwin7664 añade la cuantización híbrida NVFP4+VTQ, el drafter DFlash-2 y el encoder de visión empaquetados para 16 GB en Windows. No se dispone de datos de benchmarks comparativos entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: la eliminación de rechazos (de 99/100 a 5/100) implica que puede generar contenido sensible o inapropiado; requiere políticas de uso y filtros externos en producción.
- Riesgo de alucinación no cuantificado en la información disponible.
- Dependencia de hardware: requiere GPUs Blackwell (sm_120a) y la herramienta BlackwellXceed-Dense; no es portable a GPUs anteriores sin reconversión.
- Bajo Windows WDDM la VRAM usable es de ~14,0–14,5 GiB, lo que limita el contexto máximo (100K con drafter VTQ_T3, 40K con NVFP4) frente a Linux (208K / 148K).
- Idiomas: el soporte se declara para inglés, coreano y multilingüe, pero no se detalla la calidad por idioma.
- Licencia Apache-2.0: permite uso comercial, pero el autor remite a `USAGE_POLICY.md`; conviene revisarlo antes de desplegar.
- La cuantización VTQ_T3P5 introduce pérdida (SQNR 18,93 dB); para máxima fidelidad se recomienda la variante NVFP4 pura en GPUs de 32 GB o Linux 16 GB.
- El número de parámetros reportado en metadatos del Hub (2.772.159.780) no coincide con los 30B del nombre; probablemente refleja solo parte de los tensores.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Uncensored-Win16G-NVFP4-VTQ
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Intermedio NVFP4: https://huggingface.co/melkorvp/Muse-Glimmer-1.5-30B-Uncensored-NVFP4
- QAT oficial de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Herramienta BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Variante 12 GB: https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Uncensored-Win12G-NVFP4-VTQ
