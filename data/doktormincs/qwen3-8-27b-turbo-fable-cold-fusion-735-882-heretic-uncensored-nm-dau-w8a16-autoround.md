# DoktorMincs/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU-W8A16-AutoRound

## Resumen

Qwen3.8-27B TURBO W8A16 es una cuantización de precisión mixta en int8 del modelo DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU, publicada por el usuario DoktorMincs. Se trata de un derivado de la familia Qwen3.5 con 27.781 millones de parámetros, orientado a inferencia eficiente en GPUs de consumo mediante pesos int8 con grupos de 128 elementos y kernels Marlin. El objetivo declarado es reducir el peso en disco y VRAM manteniendo una degradación de perplejidad mínima medida sobre wikitext-103.

La relevancia de esta ficha no está en el modelo base, sino en la metodología de cuantización: el autor documenta una frontera completa de configuraciones medidas bajo un protocolo reproducible (50 textos de wikitext-103, 16.007 tokens de evaluación, decodificación greedy, vLLM 0.30 con tensor parallelism 2). El resultado es un checkpoint de 30,86 GB que ocupa dos RTX 3090 con 15,4 GB por GPU y activa decodificación especulativa MTP-3.

El modelo conserva la arquitectura híbrida del base (atención estándar más GatedDeltaNet) y capacidades de visión, aunque la model card solo declara inglés como idioma. La licencia es Apache 2.0, lo que facilita su uso comercial, si bien el etiquetado "uncensored" y "heretic" del modelo base introduce caveats de alineación que conviene evaluar antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención estándar y GatedDeltaNet (familia Qwen3.5), con torre de visión y módulo MTP |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16 mixta: int8 g128 simétrico en MLP, GatedDeltaNet, q/k/v y lm_head; BF16 en o_proj, embeddings, normas, in_proj_a/b, visión y MTP |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, kernels Marlin uint8b128) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de la familia Qwen3.5 que combina capas de atención clásica con capas GatedDeltaNet, un mecanismo de atención lineal recurrente que reduce el coste de contexto largo. Incluye además una torre de visión (333 tensores en BF16) y un módulo de decodificación especulativa MTP con 15 tensores, lo que explica que el pipeline declarado sea image-text-to-text. El checkpoint cuantizado mantiene intactos en BF16 los componentes sensibles: o_proj, embeddings, normas, proyecciones in_proj_a/b de la atención lineal, visión y MTP.

El proceso de cuantización es el núcleo técnico de esta publicación. Los tensores de MLP (192) y de GatedDeltaNet (144) se injertan bit-exactos desde una ejecución AutoRound previa del propio autor, mientras que q/k/v (48 tensores) y lm_head se cuantizan por RTN desde BF16. El autor documenta dos hallazgos: primero, que injertar tensores AutoRound afinados en un contexto de anchura distinta (por ejemplo, GDN afinado con MLP int8) cuesta más que un RTN simple desde BF16 (+0,047 en GDN int8, +0,026 en qkv int8); segundo, que subir q/k/v por encima de int8 aporta solo +0,002 de perplejidad, dentro del ruido del protocolo (±0,0011). No se dispone de información sobre el dataset de entrenamiento original, número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en inglés, heredados del modelo base Qwen3.5 de 27B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con la torre de visión conservada en BF16.
- Decodificación especulativa mediante el módulo MTP, validada con MTP-3 en vLLM.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: limitadas a inglés según la etiqueta de idioma declarada.
- Modo "uncensored" y "heretic" heredado del base, orientado a reducir rechazos en la generación.

## Casos de uso

- Despliegue en dos RTX 3090: con 15,4 GB de pesos por GPU y tensor parallelism 2, el modelo cabe en un par de GPUs de consumo, lo que permite montar un servidor de inferencia local para prototipado y pruebas de producto sin hardware de datacenter.
- Evaluación de cuantizaciones: el protocolo documentado (wikitext-103, 50 textos, perplejidad comparada contra BF16) sirve como referencia reproducible para equipos que investigan técnicas de cuantización mixta y quieren comparar sus propias recetas.
- Procesamiento de documentos con imagen: al conservar la torre de visión en BF16, puede emplearse en tareas de image-text-to-text como descripción de capturas, extracción de información de formularios escaneados o respuesta a preguntas sobre figuras.
- Generación de texto en inglés con contexto largo: la combinación de atención estándar y GatedDeltaNet está pensada para reducir el coste computacional en secuencias largas, útil en resumen de documentos y análisis de conversaciones extensas.
- Experimentación con decodificación especulativa: el módulo MTP permite medir ganancias de throughput en vLLM con MTP-3, un escenario relevante para equipos que optimizan latencia en producción.
- Investigación sobre alineación y censura: al ser un derivado "uncensored" y "heretic", resulta útil para estudiar el comportamiento de modelos con rechazos reducidos, siempre con las salvaguardas adecuadas y revisión humana.
- Fine-tuning ligero sobre la base cuantizada: aunque el checkpoint es de inferencia, sirve como referencia para comparar el impacto de distintas recetas de cuantización antes de decidir una versión para producción.

## Benchmarks y rendimiento

| Build | Pesos (GB) | Perplejidad wikitext-103 | Delta vs BF16 |
|---|---|---|---|
| BF16 (base) | 51,95 | 8,0880 | referencia |
| Mix + qkv BF16 (familia mixta) | 23,727 | 8,1922 | +1,29 % |
| W4A16 mix + qkv int8 (óptimo mixto) | 22,571 | 8,1944 | +1,32 % |
| W8A16 revisión previa | 33,268 | 8,1991 | +1,37 % |
| Esta build (int8 lean) | 30,860 | 8,2029 | +1,42 % |
| Mix + qkv int8, GDN int8 AR (contexto W8) | 22,571 | 8,2417 | +1,90 % |
| Mix + GDN int6 RTN (qkv int4) | 20,600 | 8,2475 | +1,97 % |
| Mix + qkv int8 AR donor | 22,571 | 8,2675 | +2,22 % |
| W6A16 revisión previa | 27,605 | 8,2823 | +2,40 % |
| W6A16 lean (repo hermano) | 24,904 | 8,2838 | +2,42 % |
| Mix + GDN int8 AR donor | 21,984 | 8,2853 | +2,44 % |
| Mix + GDN int6 AR + qkv int8 | 21,187 | 8,2886 | +2,48 % |
| W4A16 mix (repo hermano) | 21,984 | 8,2371 | +1,84 % |
| Mix + GDN int6 AR | 20,600 | 8,3364 | +3,07 % |
| W4A16 sin exclusiones | 19,453 | 8,7945 | +8,74 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible; todas las cifras anteriores son de perplejidad bajo un único protocolo.

## Requisitos de hardware

- VRAM estimada: 15,4 GB por GPU en configuración de dos GPUs con tensor parallelism 2 (30,86 GB de pesos totales). El espacio adicional para caché KV depende de la longitud de contexto y del dtype de caché.
- GPUs validadas: 2× RTX 3090 (sm86) con vLLM ≥ 0,28. Los kernels Marlin uint8b128 requieren sm86 o superior; en GPUs sin soporte Marlin la ruta de ejecución no está validada.
- Cabe en GPU de consumo: sí, en un par de RTX 3090. No se documenta una configuración de una sola GPU.
- Opciones de despliegue: vLLM con `--tensor-parallel-size 2 --kv-cache-dtype fp8_e4m3 --max-num-seqs 32 --gpu-memory-utilization 0.95` y decodificación especulativa MTP-3. No se mencionan llama.cpp, Ollama ni TGI; el formato compressed-tensors con Marlin está orientado a vLLM.
- Latencia y throughput: no disponibles. Solo se indica que MTP-3 está activado en la configuración validada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad wikitext-103 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (W8A16 lean) | 27,78 B | no disponible | 8,2029 | Apache 2.0 | Hugging Face |
| W4A16 mix (repo hermano) | 27,78 B (base) | no disponible | 8,2371 | Apache 2.0 | Hugging Face |
| W6A16 lean (repo hermano) | 27,78 B (base) | no disponible | 8,2838 | Apache 2.0 | Hugging Face |
| BF16 base (DavidAU) | 27,78 B | no disponible | 8,0880 | Apache 2.0 | Hugging Face |

La comparación se limita a las variantes del mismo modelo base publicadas por el mismo autor, ya que no se dispone de datos de benchmarks de tareas que permitan contrastar con modelos de otros desarrolladores.

## Limitaciones y advertencias

- Solo se declara inglés como idioma; el rendimiento en castellano u otros idiomas no está verificado.
- El modelo base está etiquetado como "uncensored" y "heretic", lo que implica rechazos reducidos y mayor riesgo de generar contenido inapropiado; requiere filtros y revisión humana en producción.
- Riesgo de alucinación no cuantificado: no hay benchmarks de veracidad en la información disponible.
- La evaluación se basa únicamente en perplejidad sobre wikitext-103; no hay datos de MMLU, HumanEval, GSM8K ni de calidad en tareas generativas.
- Los kernels Marlin uint8b128 están validados en sm86 (RTX 3090); en otras arquitecturas el soporte no está confirmado.
- El repositorio ocupa 90,5 GB, muy por encima de los 30,86 GB de pesos, por lo que la descarga completa requiere espacio de disco considerable.
- El modelo tiene 78 descargas y 0 likes, con fecha de creación en 2026; es un artefacto de investigación sin validación comunitaria amplia.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base y de los datasets de entrenamiento originales antes de un uso comercial.
- La longitud de contexto no está documentada en la información disponible, lo que impide planificar despliegues con secuencias largas.

## Enlaces

- Hugging Face: https://huggingface.co/DoktorMincs/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU-W8A16-AutoRound
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Repositorio hermano W4A16: no disponible (enlace no incluido en la información proporcionada)
- Paper, blog o demo: no disponibles en la información proporcionada.
