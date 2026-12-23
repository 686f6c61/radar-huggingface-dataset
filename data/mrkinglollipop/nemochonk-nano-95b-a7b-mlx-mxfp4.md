# MrKingLollipop/NemoChonk-Nano-95B-A7B-MLX-MXFP4

## Resumen

NemoChonk-Nano-95B-A7B-MLX-MXFP4 es un port nativo para Apple Silicon (MLX) del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario MrKingLollipop. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 95,2 mil millones de parámetros totales y 6,7 mil millones activos, ventana de contexto de 1 millón de tokens y licencia Mistral 5 Ecosystem Open-Weight. El checkpoint está cuantizado en MXFP4 para los expertos enrutados y 4 bits MLX para el tronco compartido, con un tamaño total de 49,0 GiB.

Su relevancia radica en que permite ejecutar en memoria unificada de un Mac de 64 GB o más un modelo de 95B con calidad 4-bit y contexto de 1M tokens. La arquitectura combina atención lineal GDP (Gated DeltaProduct) con atención dispersa SparseMQA, un indexador DSA top-2048 y un cabezal de decodificación especulativa MTP de profundidad 3, lo que reduce drásticamente el uso de caché KV y mantiene velocidades de generación altas incluso en contextos muy largos.

El modelo está orientado a tareas de programación y agentes (tags coding y agentic), con soporte de tool calling, razonamiento multi-paso y modos de esfuerzo de razonamiento configurables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (MistralLarge5) con atención lineal GDP y SparseMQA + DSA, WideResidual de 3 flujos, MistralLatentMoE de 512 expertos top-10 |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP4 (E2M1 + escalas E8M0 bloque-32) en expertos enrutados; 4-bit MLX (group_size=64) en tronco compartido; routers, gates WideResidual, GDP y normas en FP32/BF16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors (MLX), tamaño del repo 52,6 GB, checkpoint 49,0 GiB |
| Libreria | mlx / mlx-lm |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Decodificacion especulativa | MTP depth=3 integrado |

## Arquitectura y entrenamiento

La arquitectura se basa en MistralLarge5ForCausalLM con un diseño MoE de 512 expertos y top-10 activos (MistralLatentMoE), lo que da lugar a 6,7B parámetros activos sobre 95,2B totales. Incorpora tres innovaciones estructurales: WideResidual de 3 flujos, atención lineal Gated DeltaProduct (GDP) con tres transformadas de Householder en más del 75% de las capas de atención, y atención SparseMQA sin positional encoding (NoPE) con un indexador DSA top-2048 de tipo lightning. Además, incluye un cabezal MTP (Multi-Token Prediction) de profundidad 3 para decodificación especulativa.

El port MLX preserva los expertos enrutados MXFP4 bit a bit en slabs QuantizedSwitchLinear apilados [512, out, in] con mode="mxfp4" (group_size=32, bits=4), sin pérdida por re-cuantización. El tronco compartido BF16 se cuantiza a 4 bits MLX manteniendo precisión FP32/BF16 en routers, gates de WideResidual, decay/beta/conv1d de GDP, normas y pesos del indexador DSA. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto con modo de razonamiento configurable mediante reasoning_effort ("low", "high", "max").
- Programación y generación de código (tag coding), con ejemplos de Rust y Python en la model card.
- Comportamiento agéntico y razonamiento multi-paso (tag agentic).
- Ventana de contexto de 1M tokens con caché KV reducida (aproximadamente 0,25 GiB para 106.000 tokens).
- Decodificación especulativa integrada (MTP depth=3) para acelerar la generación.
- Muestreo recomendado: temperature=1.0, top_p=1.0, min_p=0.005.
- Soporte de chat template mediante apply_chat_template.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no se menciona explícitamente en la información disponible.

## Casos de uso

- Asistente de programación en local para desarrolladores en Mac: el modelo puede generar código (Rust, Python) y razonar sobre algoritmos complejos con reasoning_effort configurable, ejecutándose íntegramente en memoria unificada de 64 GB o más sin depender de la nube.
- Análisis de repositorios completos: gracias a la ventana de 1M tokens y a una caché KV de aproximadamente 0,25 GiB para 106.000 tokens, permite cargar repositorios enteros y responder preguntas sobre ellos manteniendo velocidades de aproximadamente 70,5 tok/s incluso a 106K tokens.
- Agentes autónomos de múltiples pasos: el tag agentic y el razonamiento multi-paso lo hacen adecuado para pipelines de agentes que requieren planificación y ejecución iterativa de tareas.
- Generación de código en pipelines de desarrollo: puede integrarse mediante la API de Python de mlx-lm (load_nemochonk + generate) en scripts de automatización local.
- Prototipado de investigación en IA: investigadores con hardware Apple Silicon pueden experimentar con un modelo MoE de 95B y contexto de 1M sin infraestructura de GPU dedicada.
- Inferencia privada y offline: al ejecutarse localmente en Mac, es apto para entornos con requisitos de privacidad donde el envío de datos a APIs externas no es viable.
- Evaluación de arquitecturas de atención lineal y decodificación especulativa: el checkpoint sirve como referencia práctica para estudiar GDP, SparseMQA y MTP en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

Los únicos datos de rendimiento medidos que aparecen en la model card son de velocidad de inferencia: aproximadamente 72-81 tok/s en contexto corto y aproximadamente 70,5 tok/s a 106K tokens con MTP depth=3, medidos en un M5 Max de 128 GB.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 47,5 GiB para ejecución completa en memoria unificada; el checkpoint ocupa 49,0 GiB.
- Hardware objetivo: Apple Silicon con 64 GB o 128 GB de memoria unificada (los datos de velocidad se midieron en un M5 Max de 128 GB).
- Con el offloader SlotCache incluido (os.preadv sobre NVMe con 24 hilos), la model card indica que incluso el modelo Flash de 422B puede ejecutarse en aproximadamente 47-52 GiB de memoria unificada en un Mac de 64 GB o 128 GB.
- No es compatible con GPUs NVIDIA/AMD: el formato es MLX nativo para Metal.
- Opciones de despliegue: runner incluido nemochonk_mlx_runner.py, API compatible con mlx-lm, y oMLX 0.8.8 con un parche reversible incluido (omlx_088_patch_compact_oqh2.py) para corregir el error KeyError: 'n_layers' en configuraciones planas de MistralLarge5ForCausalLM.
- Dependencias: mlx-lm, transformers, mistral-common, huggingface_hub.
- Throughput estimado: 72-81 tok/s en contexto corto, 70,5 tok/s a 106K tokens (M5 Max 128 GB, MTP depth=3).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-MLX-MXFP4 | 95,2B totales / 6,7B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight | Hugging Face (MLX) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B totales / 6,7B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es con el modelo base del que deriva; no se dispone de información sobre otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El alcance del recuento de parámetros está sin verificar según la información de Hugging Face.
- No se dispone de información sobre idiomas soportados ni sobre sesgos conocidos.
- Riesgo de alucinación: no se documenta en la información disponible, pero es inherente a los modelos de lenguaje de este tipo.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License ("other") puede imponer condiciones para uso comercial; es necesario consultar LICENSE.md antes de usarlo en producción.
- Exclusivo de Apple Silicon: no puede ejecutarse en GPUs NVIDIA o AMD; requiere MLX y Metal.
- Requiere al menos 64 GB de memoria unificada para ejecución completa sin offloading.
- En oMLX 0.8.8 se produce KeyError: 'n_layers' con configuraciones planas de MistralLarge5ForCausalLM; es necesario aplicar el parche incluido.
- El modelo es un port de terceros (MrKingLollipop), no una publicación oficial de Mistral; la atribución indicada es "2026 - Mistral".
- El rendimiento medido (72-81 tok/s) corresponde a un M5 Max de 128 GB; en hardware inferior será menor.
- No se menciona explícitamente soporte de tool calling ni de visión/audio en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/MrKingLollipop/NemoChonk-Nano-95B-A7B-MLX-MXFP4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runner incluido: nemochonk_mlx_runner.py (en el repositorio)
- Parche oMLX 0.8.8: omlx_088_patch_compact_oqh2.py (en el repositorio)
- Licencia: LICENSE.md (en el repositorio)
