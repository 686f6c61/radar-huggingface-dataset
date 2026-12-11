# hletrd/Qwen3.8-27B-Tensix-BFP4

## Resumen

Qwen3.8-27B-Tensix-BFP4 es una cuantización del modelo Qwen/Qwen3.8-27B, un transformer multimodal de 27.781 millones de parámetros desarrollado por Alibaba Qwen. Esta variante la publica el usuario hletrd y la produce Xylolabs mediante su herramienta tensix-bfp-gptq, y está específicamente optimizada para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole) usando formatos de bloque en coma flotante bfloat4_b y bfloat8_b propios de tt-metal y ttnn.

El problema que resuelve es la falta de pesos empaquetados para aceleradores Tensix: los formatos BFP4/BFP8 reducen el peso de 150,4 GB del repositorio completo a 17,6 GB (BFP4) o 31,0 GB (BFP8) en sus carpetas correspondientes, permitiendo ejecutar un modelo de 27B en hardware Tensix con una degradación de calidad medida y documentada (KL medio de 0,02894 para BFP4 y 0,00074 para BFP8 frente a BF16).

Es relevante ahora porque el ecosistema Tenstorrent está creciendo y este repositorio ofrece una ruta reproducible (scripts pack_tensix.py y verify_grid.py, demo con tt-metal v0.81.1) para desplegar un modelo multimodal de gran tamaño en NPU en lugar de GPU. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con capas DeltaNet; pesos cuantizados para Tensix |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atención, DeltaNet y MLP; LM head en bfloat8_b para BFP4; resto en bf16; variantes empaquetadas en tiles Tensix |
| Idiomas soportados | no disponible (la model card evalúa inglés y coreano, pero no declara lista oficial) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (indexado con model.safetensors.index.json), con carpetas bfp4/, bfp4-packed/, bfp8/, bfp8-packed/ |
| Tamano del repo | 150,4 GB (todas las carpetas); bfp4/ 17,596 GB; bfp4-packed/ 19,414 GB; bfp8/ 30,963 GB; bfp8-packed/ 32,770 GB |
| Modelo base | Qwen/Qwen3.8-27B |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) |
| Descargas | 234 |
| Fecha de creacion | 2026-11-11 |

## Arquitectura y entrenamiento

El modelo base es un transformer de 27,78 mil millones de parámetros con capas DeltaNet, según se deduce de la model card, que menciona explícitamente atención, DeltaNet y MLP como los bloques cuantizados. Esta variante no se ha reentrenado: es una cuantización post-entrenamiento (GPTQ sobre formatos de bloque) realizada con tensix-bfp-gptq, que convierte los pesos a bfloat4_b o bfloat8_b y los empaqueta en tiles Tensix para su carga directa en tt-metal/ttnn.

La innovación técnica está en el formato: cada carpeta incluye un fichero quant4.json que describe el formato por capa y un índice de safetensors; las carpetas *-packed contienen los mismos valores almacenados como bytes de tiles Tensix, verificados tensor a tensor contra las carpetas sin empaquetar (idénticos salvo el signo del cero). La calidad se mide con divergencia KL frente a BF16: 0,02894 para BFP4 sobre 16.240 posiciones (cuatro textos en inglés y coreano, secuencias de hasta 1.024 tokens) y 0,00074 para BFP8 sobre 4.094 posiciones (WikiText-2 y Wikipedia en coreano). No se detalla la composición del dataset de entrenamiento del modelo base ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento conversacional, con plantilla de chat propia (apply_chat_template).
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que permite entrada multimodal.
- Cuantización selectiva: atención, DeltaNet y MLP en BFP4/BFP8, LM head en BFP8 (en la variante BFP4) y resto en bf16 para preservar precisión.
- Ejecución en NPU Tensix mediante ttnn.as_tensor con layouts TILE_LAYOUT y memoria DRAM.
- Compatibilidad con transformers para inferencia en GPU/CPU usando dtype bfloat16 y device_map auto.
- Soporte de tool calling, agentes o modo thinking: no disponible en la información proporcionada.
- Idiomas: la evaluación cubre inglés y coreano; no hay lista oficial de idiomas soportados.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar la carpeta bfp4-packed/ en una NPU Wormhole o Blackhole con tensix-runner o tt-metal para servir un modelo de 27B con solo 17,6 GB de pesos, liberando DRAM y permitiendo mayor batch.
- Investigación en cuantización de bloque: comparar la degradación de BFP4 (KL 0,02894) frente a BFP8 (KL 0,00074) y frente a referencias Q4_K_M usando los scripts verify_grid.py y pack_tensix.py.
- Prototipado multimodal en entornos con NPU: usar el pipeline image-text-to-text para tareas de descripción de imágenes o respuesta a preguntas visuales en hardware de bajo consumo.
- Evaluación de calidad de cuantización en producción: el fichero quant4.json por capa permite auditar qué módulos están en BFP4 y cuáles en bf16, útil para decidir si la pérdida de KL es aceptable para una tarea concreta.
- Servicio de chat multilingüe inglés-coreano: la model card valida la calidad KL sobre textos en ambos idiomas, lo que respalda su uso en asistentes bilingües.
- Reproducibilidad de pipelines de compresión: el repositorio documenta comandos de descarga, empaquetado y verificación, lo que sirve como plantilla para cuantizar otros modelos Qwen para Tensix.
- Inferencia en GPU como referencia: cargar bfp4/ con transformers en bfloat16 y device_map auto para comparar contra la ejecución en NPU antes de migrar.

## Benchmarks y rendimiento

| Formato | Tamano empaquetado (GB) | KL medio vs BF16 | Posiciones evaluadas | Referencia |
|---|---|---|---|---|
| BFP4 (bfp4/) | 17,596 | 0,02894 | 16.240 | 1,39 veces Q4_K_M |
| BFP4 packed (bfp4-packed/) | 19,414 | 0,02894 (idéntico a bfp4/) | 16.240 | 1,39 veces Q4_K_M |
| BFP8 (bfp8/) | 30,963 | 0,00074 | 4.094 | 1,5 veces Q4_K_M (límite) |
| BFP8 packed (bfp8-packed/) | 32,770 | 0,00074 (idéntico a bfp8/) | 4.094 | 1,5 veces Q4_K_M (límite) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible; el autor remite a BENCHMARKS.md para la comparación completa con rivales.

## Requisitos de hardware

- VRAM/RAM estimada: BFP4 requiere al menos 17,6 GB de pesos más overhead de activaciones y caché KV; BFP8, al menos 31,0 GB; las variantes packed añaden ~1,8 GB por el almacenamiento en tiles.
- Hardware objetivo: NPU Tenstorrent Tensix Wormhole y Blackhole, con tt-metal v0.81.1 y ttnn; la demo text_demo.py del repositorio models/demos/qwen38_27b_qb2 está preparada para ello.
- GPU: no se especifican modelos concretos; en GPU la carga se hace con transformers en bfloat16, lo que requiere memoria suficiente para 27,78B parámetros en bf16 (no cuantizado en esa ruta).
- Consumer GPU: no disponible; no hay datos que confirmen que quepa en RTX 4090 u otras GPU de consumo en su formato nativo.
- Opciones de despliegue: tensix-runner (commit 1cd8d64 o posterior), tt-metal/ttnn, transformers con device_map auto; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Tensix-BFP4 (este) | 27,78B | no disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face, 234 descargas |
| Qwen/Qwen3.8-27B (base) | 27,78B | no disponible | safetensors bf16 | Apache 2.0 | Hugging Face (modelo oficial) |
| Referencia Q4_K_M citada en la model card | no disponible | no disponible | cuantización de 4 bits para GPU/CPU | no disponible | usada solo como baseline de KL |

No se dispone de datos de benchmarks de tareas para comparar rendimiento con alternativas de la misma categoría; la comparación disponible se limita a la divergencia KL frente a BF16 y a la referencia Q4_K_M.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,02894 frente a BF16, 1,39 veces la de Q4_K_M; puede degradar tareas sensibles a precisión.
- Los pesos están pensados para Tensix; en GPU/CPU la ruta con transformers carga en bfloat16 y no aprovecha la compresión, por lo que el requisito de memoria es mucho mayor.
- No hay lista oficial de idiomas soportados; la evaluación solo cubre inglés y coreano.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el fichero NOTICE con los cambios y la atribución a Xylolabs y al modelo base.
- El repositorio mezcla varias carpetas (150,4 GB en total); descargar solo la variante necesaria con --include para evitar transferencias innecesarias.
- Las carpetas packed requieren tensix-runner 1cd8d64 o posterior; versiones anteriores pueden no cargarlas.
- El modelo base Qwen3.8-27B no está descrito en detalle en esta información (contexto, dataset, RLHF), lo que limita la evaluación de su comportamiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tensix runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/hletrd/Qwen3.8-27B-Tensix-BFP4/blob/main/BENCHMARKS.md
- Paper de referencia citado en los tags: https://arxiv.org/abs/2505.09388
