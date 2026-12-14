# Brooooooklyn/Clef-2-NVFP4-MXFP8

## Resumen

Clef-2-NVFP4-MXFP8 es un checkpoint cuantizado del modelo multimodal Cloudflare/clef-2, publicado por el usuario Brooooooklyn. Se trata de una versión de 8 bits (combinación de NVFP4 y MXFP8) construida específicamente para mlx-node sobre GPUs NVIDIA Blackwell (RTX y DGX Spark), lo que la hace inutilizable en otros entornos de inferencia sin reconversión. El modelo base es un MoE multimodal de tipo image-text-to-text orientado a decisiones estructuradas y clasificación, con arquitectura identificada como qwen4_moe y 35B de parámetros totales con 3B activos según la nomenclatura del autor.

La relevancia de esta ficha es doble: por un lado documenta un proceso de cuantización agresivo que reduce el peso de 113,9 GB en BF16 a 45,3 GB, y por otro ejemplifica un patrón de distribución muy específico de hardware (Blackwell con sm_121a), donde el rendimiento medido en el propio repositorio alcanza 5.247–6.847 tok/s en decisiones multimodales. No obstante, la información pública es escasa: no hay datos de entrenamiento, benchmarks académicos ni especificaciones detalladas del modelo base en la model card, por lo que muchas filas de esta ficha quedan como "no disponible".

Es importante señalar que el recuento de parámetros no está verificado por Hugging Face y que el tamaño del repo (45,2 GB) corresponde al checkpoint cuantizado, no al modelo original. Cualquier estimación de VRAM debe partir de ese tamaño de pesos y no de los 35B nominales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (MoE multimodal, image-text-to-text) |
| Parametros totales | 35B (nomenclatura del autor, no verificada) |
| Parametros activos | 3B (nomenclatura "35B-A3B" del autor, no verificada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos MoE enrutados), MXFP8 (atención densa, GDN, experto compartido, lm_head), FP8 (tablas PLE/Engram), BF16 (hyper-connections, routers, embeddings, encoder visual) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería mlx) |
| Tamano del repo | 45,2 GB |
| Modelo base | Cloudflare/clef-2 (BF16, 113,9 GB) |
| Hardware objetivo | NVIDIA Blackwell (RTX / DGX Spark, sm_121a) |
| Runtime | mlx-node |

## Arquitectura y entrenamiento

La model card identifica el modelo base como "qwen4_moe", lo que sugiere una arquitectura de mezcla de expertos con atención transformer y componentes multimodales (encoder visual incluido en BF16). El checkpoint cuantizado conserva en BF16 las proyecciones de hyper-connections, routers, in_proj_a/b, embeddings y el encoder visual, mientras que los 40 layers de expertos MoE enrutados (256 expertos por capa, 3 proyecciones) se comprimen a NVFP4 con escalas E4M3 y FP32. Las proyecciones densas de atención, GDN, experto compartido y lm_head (251 tensores) pasan a MXFP8 con escalas E8M0, y las tablas n-gram PLE/Engram de la capa 1 (128 shards) se almacenan en FP8 con streaming desde SSD.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. La model card del checkpoint cuantizado no documenta innovaciones de decodificación ni mecanismos de atención específicos más allá de la mención a GDN (probablemente Gated DeltaNet u operador similar) y a las "hyper-connections" como componentes preservados en BF16. El proceso de cuantización se realizó con la herramienta mlx-core mediante el ejemplo quantize_qwen4_mxfp8, usando ModelOpt NVFP4 para expertos y MLX MXFP8 para el resto.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline image-text-to-text indica entrada conjunta de imagen y texto.
- Clasificación y decisiones estructuradas: el autor etiqueta el modelo como "decision-model" y "structured-output", orientado a producir salidas clasificatorias o estructuradas.
- Procesamiento de imágenes: encoder visual preservado en BF16, con soporte declarado de 1 a 4 imágenes por decisión en las pruebas de rendimiento.
- Salidas estructuradas: capacidad declarada de generar output clasificatorio o con formato definido.
- MoE con 3B parámetros activos: inferencia eficiente en cómputo pese al tamaño total de 35B.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, audio ni modo de razonamiento extendido en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Clasificación multimodal de documentos: el modelo puede recibir imágenes de documentos junto con una instrucción textual y devolver una categoría o etiqueta estructurada, aprovechando su naturaleza de decision-model y su encoder visual.
- Moderación de contenido visual: integrado en un pipeline que envía 1–4 imágenes por petición, el modelo puede clasificar contenido en categorías predefinidas con salida estructurada, y su throughput de miles de tokens por segundo en Blackwell permite procesar lotes grandes.
- Enrutamiento de tickets de soporte: dado un texto e imágenes adjuntas, el modelo puede asignar el ticket a una cola o categoría concreta, usando el formato estructurado como contrato de salida.
- Verificación de calidad en líneas de producción: clasificación de imágenes industriales (defectos, conformidad) con instrucciones textuales específicas, beneficiándose de la cuantización NVFP4 para reducir el coste de VRAM frente al BF16.
- Extracción de campos estructurados: combinación de OCR y clasificación para devolver JSON con campos identificados, apoyándose en la etiqueta "structured-output" del autor.
- Prototipado local en estaciones DGX Spark o RTX Blackwell: desarrolladores que quieran evaluar el modelo base sin descargar los 113,9 GB de BF16 pueden usar este checkpoint de 45,3 GB con carga en 5,4 s.
- Investigación sobre cuantización: como referencia de receta híbrida NVFP4+MXFP8+FP8 para modelos MoE multimodales, útil para estudiar el impacto de la cuantización por grupos de capas.

## Benchmarks y rendimiento

La model card solo reporta métricas de sistema, no benchmarks de calidad de modelo:

| Metrica | Valor |
|---|---|
| Carga del modelo | 5,4 s (frente a 30,6 s en GGUF) |
| Throughput extremo a extremo | 5.247–6.847 tok/s en texto corto/largo y decisiones multimodales de 1–4 imágenes |
| Aceleración frente a UD-Q4_K_XL | 1,34×–1,65× |
| Aceleración frente a BF16 con streaming desde SSD | 90× |
| Hardware de medida | RTX Spark N1X (sm_121a) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni equivalentes) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 45,2 GB en disco; en inferencia, con overhead de runtime y caché KV, se debe prever un mínimo de ~48 GB de VRAM, aunque el autor no publica cifras exactas.
- GPU recomendadas: NVIDIA Blackwell con sm_121a, es decir, RTX de gama alta de dicha generación y DGX Spark. No hay soporte documentado para generaciones anteriores.
- Cabe en GPU de consumo: solo en modelos Blackwell con suficiente VRAM; no se documenta funcionamiento en GPUs de 24 GB o menos.
- Opciones de despliegue: mlx-node (runtime recomendado y único soportado de forma nativa). No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato NVFP4+MXFP8 no es estándar en esos motores.
- Latencia y throughput: carga en 5,4 s y 5.247–6.847 tok/s medidos en RTX Spark N1X.
- Almacenamiento: las tablas PLE/Engram en FP8 se transmiten desde SSD, por lo que se recomienda almacenamiento NVMe rápido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Clef-2-NVFP4-MXFP8 (este) | 35B-A3B (no verificado) | no disponible | Apache 2.0 | Hugging Face, mlx-node, Blackwell | Cuantización híbrida NVFP4/MXFP8, 45,2 GB |
| Cloudflare/clef-2 (BF16) | 35B-A3B (no verificado) | no disponible | Apache 2.0 | Hugging Face | Modelo base, 113,9 GB, mismo pipeline image-text-to-text |
| UD-Q4_K_XL (referencia del autor) | no disponible | no disponible | no disponible | no disponible | Baseline GGUF citado por el autor; 1,34×–1,65× más lento según la model card |

No se dispone de información suficiente para comparar con alternativas de la misma categoría (por ejemplo, otros MoE multimodales de 30–40B) en parámetros, contexto o rendimiento de calidad.

## Limitaciones y advertencias

- Información muy limitada: la model card no documenta datos de entrenamiento, idiomas, contexto ni benchmarks de calidad, lo que impide evaluar el modelo con rigor.
- Recuento de parámetros no verificado: Hugging Face advierte explícitamente que el conteo de 35B-A3B no está comprobado; no debe usarse para estimar VRAM.
- Dependencia de hardware: solo funciona de forma nativa en GPUs NVIDIA Blackwell con sm_121a y runtime mlx-node; no es portable a otros motores sin reconversión.
- Riesgo de alucinación: no cuantificado ni documentado por el autor; como modelo de decisión y clasificación, conviene validar las salidas estructuradas en producción.
- Sesgos: no documentados; al no conocerse la composición del dataset, no se pueden evaluar sesgos de género, raza, idioma o dominio.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base Cloudflare/clef-2 y los términos de ModelOpt y mlx-node.
- Ausencia de soporte multilingüe declarado: no hay lista de idiomas, por lo que el rendimiento fuera del inglés es incierto.
- Throughput reportado por el autor en hardware concreto: las cifras de 5.247–6.847 tok/s no son extrapolables a otras GPUs.
- El checkpoint cuantizado puede degradar la precisión del modelo base; no se publican comparativas de calidad BF16 vs NVFP4/MXFP8.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/Brooooooklyn/Clef-2-NVFP4-MXFP8
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Runtime mlx-node: https://github.com/mlx-node/mlx-node
- Perfil del autor: https://huggingface.co/Brooooooklyn
