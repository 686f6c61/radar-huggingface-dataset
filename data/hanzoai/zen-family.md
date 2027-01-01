# hanzoai/zen-family

## Resumen

`hanzoai/zen-family` es una distribución de la lineup canónica Zen (generaciones Zen 1 a Zen 8) publicada por Hanzo AI, Inc. en colaboración con la Zoo Labs Foundation. Se trata de una compilación de modelos de pesos abiertos que abarca desde modelos densos compactos (Nano, 0,8B a 9B) hasta flagships MoE de gran escala (Zen 7 35B-A3B, Zen 4 80B-A3B) y especialistas permanentes de visión, imagen, voz y ciberseguridad. El repositorio actúa como catálogo empresarial y agéntico derivado del maestro canónico `zenlm/zen-family`, orientado a Hanzo Cloud, `api.hanzo.ai` y el motor de inferencia `hanzo-engine`.

La propuesta técnica más distintiva es el soporte de cuantización ternaria verdadera `PTQ1_0` en formato GGUF (tipo GGML 143, 1,75 bits por peso) aplicada a los tiers Mini, junto con distribuciones BF16, NVFP4 (Blackwell, group_size=16) y MLX 4/8 bits para Apple Silicon. La familia Zen 7 introduce un MoE híbrido con 256 expertos (8 activos), un encoder de visión de ~1,3B y una tabla auxiliar de embeddings por capa (PLE) de 20,48B parámetros, lo que explica que un modelo etiquetado como "35B-A3B" tenga en realidad 56,82B parámetros totales.

El interés actual radica en que combina licencia Apache 2.0 con formatos de despliegue que cubren desde GPUs de consumo hasta Blackwell y Apple Silicon, además de un tier de investigación federada en `zoo.network` (Zen 8 Genesis) con evolución opt-in.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia heterogénea: transformers densos (Nano/Flagship), MoE disperso híbrido con encoder de visión (Zen 7: 256 expertos, 8 activos) y modelos especialistas (visión, ASR, coder, cyber) |
| Parametros totales | Variable según generación: 0,8B–9B (Zen 6 Nano), 27B (Zen 6 Flagship), 56,82B (Zen 7 35B-A3B), 80B (Zen 4 80B-A3B), 235B (Zen Designer) |
| Parametros activos | ~3B en Zen 7 35B-A3B (8 de 256 expertos); 22B en Zen Designer 235B-A22B; no aplica en tiers densos |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, NVFP4 (group_size=16), MLX 4-bit/8-bit (group_size=64), MLX 6-bit/3-bit, GGUF Q4_K_M y Q8_0, GGUF ternario `PTQ1_0` (1,75 bpw, GGML type 143) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), GGUF (Q4_K_M, Q8_0, PTQ1_0), MLX, NVFP4 |

## Arquitectura y entrenamiento

La familia Zen agrupa varias arquitecturas según tier. Los modelos Nano y los flagships de generaciones tempranas (Zen 1 7B, Zen 2 7B, Zen 3 8B) son transformers densos. Las generaciones más recientes emplean arquitecturas MoE dispersas: Zen 4 80B-A3B, Zen 7 35B-A3B (256 expertos con 8 activos, más un encoder de visión de ~1,3B) y Zen Designer 235B-A22B. En Zen 7 destaca el uso de Per-Layer Embedding (PLE): una tabla auxiliar de embeddings n-gram de 20,48B parámetros y 0,02B de proyecciones/norms en `ple_layer_ids=[2]`, separada del núcleo MoE+visión de 36,32B parámetros.

El repositorio no documenta el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF, DPO o RL con verificación. Se mencionan LoRA específicos de producto ("Ternary Loop LoRA", "Coder Loop LoRA", "Cyber Loop LoRA") para Zen 7, lo que sugiere un flujo de adaptación post-entrenamiento orientado a bucles agénticos, pero sin detalles técnicos publicados. Zen 8 Genesis se describe como "Public Live Research" con evolución federada opt-in en `zoo.network`, sin más información sobre el mecanismo.

## Capacidades

- Generación de texto y razonamiento general en los tiers flagship (Zen 4, Zen 6, Zen 7, Zen 8).
- Especialización en código mediante las variantes Coder (Zen 5 Coder GGUF, Zen 7 Coder NVFP4 y MLX 4-bit, Coder Loop LoRA).
- Ciberseguridad defensiva mediante las variantes Cyber (Zen 7 Cyber NVFP4 y MLX 4-bit, Cyber Loop LoRA).
- Visión integrada en Zen 7 (encoder de ~1,3B parámetros) y en la familia Zen Image (Image, Image Fast, Image SSD, Image Edit).
- Generación y edición de imagen con Zen Designer (235B-A22B, variantes Instruct y Thinking).
- Reconocimiento de voz con Zen ASR (0,6B y 1,7B).
- Modo "thinking" documentado en Zen Designer 235B-A22B Thinking (etiquetas think en la model card, sin detalle de implementación).
- Capacidades agénticas y de bucle multi-paso inferidas de las distribuciones "Loop LoRA" y del enfoque "enterprise & agentic".
- Soporte de tool calling / function calling: no disponible explícitamente en la información.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Despliegue en dispositivos con memoria limitada: Zen 6 Nano (0,8B–9B) y Zen 5 9B en MLX 4-bit o GGUF `PTQ1_0` permiten inferencia local en Apple Silicon y CPUs con menos de 4 GB de pesos efectivos gracias a la cuantización ternaria de 1,75 bpw.
- Atención al cliente en cloud gestionado: la distribución Hanzo AI Edition está orientada a `api.hanzo.ai` y `hanzo-engine`, por lo que resulta adecuada para servir flagships Zen 7 35B-A3B (3B activos) con coste de cómputo reducido por token en cargas multi-cliente.
- Asistentes de programación en pipelines de CI/CD: las variantes Zen 7 Coder (NVFP4, MLX 4-bit) y Zen 5 Coder GGUF permiten integrar revisión de código y generación de parches en flujos automatizados, con un tamaño de activos (~3B) compatible con GPUs de gama media.
- Analítica de seguridad defensiva: Zen 7 Cyber (NVFP4 y MLX 4-bit) está diseñado para tareas de ciberseguridad defensiva, encajando en SOCs que requieren inferencia local con datos sensibles sin salida a terceros.
- Generación de material gráfico en marketing: Zen Designer 235B-A22B (Instruct y Thinking) y Zen Image/Image Edit cubren generación y edición de imagen con 22B parámetros activos, adecuado para granjas Blackwell con NVFP4.
- Transcripción de audio en tiempo real: Zen ASR 0,6B para streaming de baja latencia en edge y Zen ASR 1,7B para transcripción de mayor precisión en servidor.
- Investigación federada: Zen 8 Genesis (BF16 y MLX 4-bit) permite a equipos externos participar en evolución opt-in sobre `zoo.network`, un escenario poco común en pesos abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por tamaño de pesos, Zen 6 Nano 0,8B en MLX 8-bit ocupa ~0,8–1 GB, los 9B en MLX 4-bit ~5–6 GB, Zen 7 35B-A3B en NVFP4 (pesos): ~15–18 GB considerando los 56,82B totales a FP4 más overhead de PLE, y Zen 7 en `PTQ1_0` (1,75 bpw) reduciría el peso de 56,82B a ~12 GB teóricos.
- GPUs recomendadas: Blackwell (B200/GB200) para NVFP4; A100/H100 para BF16 de Zen 7 o Zen 4 80B-A3B; Apple Silicon (M-series) para MLX 4-bit/8-bit.
- GPTQ/GGUF en consumer: los modelos Nano (0,8B–9B) y `PTQ1_0` de Zen 6/7 caben en RTX 4090 (24 GB) y, en el caso de los 9B MLX 4-bit, en Mac con 16 GB unificados.
- Opciones de despliegue: `hanzo-engine` (CUDA/Metal/ROCm/Vulkan/CPU con soporte nativo de `PTQ1_0`), llama.cpp/GGUF (Q4_K_M, Q8_0, PTQ1_0), MLX en Apple Silicon, vLLM/TGI para BF16 y NVFP4 (no documentado explícitamente).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se proporcionan resultados de benchmarks ni métricas comparativas frente a otras familias (Qwen, Llama, Mistral, DeepSeek), por lo que la comparación se limita a parámetros, formatos y licencia.

| Modelo | Parametros | Activos | Formato destacado | Licencia |
|---|---|---|---|---|
| Zen 7 35B-A3B (hanzoai/zen-family) | 56,82B (35B nominales) | ~3B | BF16, NVFP4, MLX 4-bit, PTQ1_0 | Apache 2.0 |
| Zen 6 Flagship | 27B | Denso | NVFP4, MLX, GGUF | Apache 2.0 |
| Zen 4 80B-A3B | ~80B | ~3B | MLX 4-bit | Apache 2.0 |
| Alternativas externas (Qwen, Llama, DeepSeek) | no disponible en la información | no disponible | no disponible | no disponible |

No se dispone de datos de referencia de modelos comparables en la información suministrada.

## Limitaciones y advertencias

- Ausencia total de benchmarks: el repositorio no publica MMLU, HumanEval, GSM8K ni evaluaciones estándar, por lo que el rendimiento real no puede verificarse.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay señal de uso ni validación externa.
- Idiomas soportados no documentados: no se puede asumir calidad multilingüe.
- Longitud de contexto no declarada: relevante para planificar aplicaciones con documentos largos.
- La etiqueta "35B-A3B" para Zen 7 no coincide con los 56,82B reales (incluye 20,50B de PLE y ~1,3B de visión), lo que puede llevar a infraestimar requisitos de memoria.
- La cuantización `PTQ1_0` (ternaria) requiere `hanzo-engine` para rendimiento nativo; en stacks estándar (llama.cpp sin soporte del tipo GGML 143) puede no funcionar o degradar.
- Zen 8 Genesis ("Public Live Research", evolución federada opt-in) puede cambiar sin aviso; no apto para producción estable.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar avisos específicos de Hanzo AI y de la Zoo Labs Foundation para distribución empaquetada.
- Riesgo de alucinación no cuantificado; sin documentación de RLHF/DPO no se puede estimar alineación.
- El benchmark de seguridad y el uso dual de las variantes Cyber no están descritos.

## Enlaces

- Repositorio principal: https://huggingface.co/hanzoai/zen-family
- Maestro canónico: https://huggingface.co/zenlm/zen-family
- Organización Hanzo AI: https://hanzo.ai
- Organización ZenLM: https://zenlm.io
- Catálogo: https://zenlm.io/models
- Colecciones: https://huggingface.co/zenlm/collections
- Papers: https://papers.hanzo.ai
- Zoo Network: https://zoo.network
- Zoo Labs Foundation: https://zoo.ngo
- Zen 7 35B-A3B: https://huggingface.co/zenlm/zen7-35b-a3b
- Zen 7 Mini PTQ1_0 GGUF: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- Zen 7 Coder NVFP4: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4
- Zen 7 Cyber NVFP4: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4
- Zen 8 Genesis: https://huggingface.co/zenlm/zen8
- Zen Designer 235B-A22B: https://huggingface.co/zenlm/zen-designer-235b-a22b-instruct
- Zen ASR: https://huggingface.co/zenlm/zen-asr
