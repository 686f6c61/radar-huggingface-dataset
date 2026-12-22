# kutup-project/Muse-Glimmer-1.5-30B-Quark-MXFP4-FP8Attn

## Resumen

Muse-Glimmer-1.5-30B-Quark-MXFP4-FP8Attn es una cuantizacion mixta de precision realizada con AMD Quark sobre el modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario kutup-project. Reduce el peso en BF16 de 59,6 GB a aproximadamente 23,0 GB combinando MXFP4 en las capas MLP del modelo de lenguaje y FP8 E4M3 en las proyecciones de atencion, manteniendo en BF16 exacto el `lm_head`, los embeddings y todo el bloque de vision.

La cuantizacion esta orientada a GPUs AMD Radeon RDNA 4 (`gfx1201`), en concreto la Radeon AI PRO R9700 de 32 GB, y se sirve mediante ROCm vLLM (`vllm/vllm-openai-rocm:v0.35.0`) junto con el repositorio `kutup-inference`, que aporta kernels nativos para MXFP4 y FP8. El modelo base tiene 52 capas y una ventana de contexto de hasta 1M tokens, lo que convierte a esta variante en una opcion practica para desplegar un modelo multimodal de gran contexto en hardware de consumo profesional AMD.

Su relevancia actual radica en que demuestra una receta de cuantizacion reproducible y verificada con numeros concretos de latencia y throughput en una unica GPU de 32 GB, un escenario poco cubierto por las cuantizaciones habituales orientadas a NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con 52 capas; arquitectura interna exacta no disponible |
| Parametros totales | 18.701.042.688 (~18,7B segun metadatos del Hub; el nombre comercial indica 30B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 1M tokens (segun la model card); 153K tokens de KV cache en 1x R9700 |
| Tipos de cuantizacion | MXFP4 (MLP, group_size=32, escalas E8M0), FP8 E4M3 (atencion), BF16 exacto (lm_head, embeddings, vision) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria vllm) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal que procesa texto e imagen, con un tower de vision (`vision_tower`), un adaptador (`vision_adapter`) y una proyeccion (`vision_projection`) que se mantienen en BF16 sin cuantizar. El modelo de lenguaje consta de 52 capas; en 156 capas lineales de MLP se aplica MXFP4 con escalas E8M0 y grupo de 32, mientras que las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) usan FP8 E4M3 con pesos estaticos por canal y activaciones dinamicas por token, una eleccion explicitamente orientada a preservar la fidelidad de la atencion en contextos de 1M tokens.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card tampoco detalla innovaciones de arquitectura del modelo original. Si documenta el soporte de decodificacion especulativa DFlash-2 con K=15 mediante un modelo drafter separado (`kutup-project/Muse-Glimmer-1.5-30B-assistant-FP8`), asi como soporte de razonamiento y tool calling ATEM.

## Capacidades

- Generacion de texto conversacional en formato multimodal image-text-to-text.
- Comprension de imagenes mediante el tower de vision y el adaptador, conservados en BF16.
- Soporte de video segun la model card (verificado en configuracion de 2x R9700).
- Razonamiento: la model card indica que el modo de razonamiento esta verificado (etiquetas think).
- Tool calling: soporte de ATEM tool calling verificado.
- Contexto largo de hasta 1M tokens, con 153K tokens de KV cache en una unica R9700.
- Decodificacion especulativa DFlash-2 con K=15 cuando se usa el drafter FP8.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas, facturas, fotos de producto) gracias a su pipeline image-text-to-text y a una ventana de hasta 1M tokens que permite mantener historiales largos sin truncar.
- Analisis de documentos extensos con imagenes: procesar informes, manuales tecnicos o contratos de cientos de paginas combinando texto y figuras, aprovechando el contexto de 1M tokens y el tower de vision en BF16.
- Agentes con tool calling: integrar el modelo en flujos de agentes que invocan APIs o funciones mediante ATEM tool calling, con razonamiento multi-paso habilitado.
- Despliegue en infraestructura AMD on-premise: servir el modelo en estaciones de trabajo con Radeon AI PRO R9700 usando ROCm vLLM y kutup-inference, evitando dependencias de CUDA.
- Analisis de video en configuracion de dos GPUs: con 2x R9700 y el drafter FP8, el modelo soporta video y contexto completo de 1M tokens, adecuado para revision de grabaciones o vigilancia.
- Prototipado de asistentes de codigo y matematicas con razonamiento: usar el modo de razonamiento para tareas de resolucion de problemas donde el modelo debe explicar su cadena de pensamiento antes de responder.
- Evaluacion de tecnicas de cuantizacion: el repositorio sirve como referencia reproducible para comparar MXFP4 frente a FP8 en atencion y medir el impacto en calidad y throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si incluye mediciones de rendimiento de inferencia verificadas en AMD Radeon AI PRO R9700 (`gfx1201`):

| Configuracion | Pesos | KV cache | Decode | Prefill | Notas |
|---|---|---|---|---|---|
| 1x R9700 (32 GB, TP=1) | 22,99 GiB | 5,0 GiB (153K tokens) | 15,4 tok/s | 1.975 tok/s (8,5K) | Sin drafter; razonamiento, tool calling y vision verificados |
| 2x R9700 (64 GB, TP=2) | No disponible | No disponible | No disponible | No disponible | Contexto completo de 1M + DFlash-2 K=15 + video |

## Requisitos de hardware

- VRAM estimada: aproximadamente 23,0 GB de pesos (22,99 GiB medidos) mas KV cache; con 5,0 GiB de KV cache caben 153K tokens en una R9700 de 32 GB.
- GPU recomendadas: AMD Radeon AI PRO R9700 (32 GB, `gfx1201`) en configuracion TP=1 o TP=2. No hay datos de soporte en GPUs NVIDIA ni en Radeon de generaciones anteriores.
- Uso en GPU de consumo: no hay informacion sobre Radeon RX 9000 de consumo; los 23 GB de pesos no caben en GPUs de 16 GB o menos.
- Opciones de despliegue: `vllm/vllm-openai-rocm:v0.35.0` con `kutup-inference` y kernels nativos `radiance_mxfp4_fp8.so` y `radiance_fp8_gemm.so`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 15,4 tok/s de decode y 1.975 tok/s de prefill con 8,5K tokens en 1x R9700 sin drafter; con 2x R9700 y DFlash-2 K=15 no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Quark-MXFP4-FP8Attn | ~18,7B (metadatos) | Hasta 1M | Apache 2.0 | AMD RDNA 4 / ROCm | Hugging Face, 20 descargas |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | ~18,7B | Hasta 1M | No disponible en la informacion | GPU generica | Hugging Face |
| kutup-project/Muse-Glimmer-1.5-30B-assistant-FP8 | Drafter | No disponible | No disponible | AMD RDNA 4 / ROCm | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar la calidad de esta cuantizacion frente al modelo base BF16 ni frente a otras cuantizaciones del mismo modelo.

## Limitaciones y advertencias

- La cuantizacion MXFP4 en las MLP y FP8 en la atencion puede degradar la calidad respecto al modelo BF16; no se han publicado evaluaciones de calidad que cuantifiquen esa perdida.
- El soporte esta verificado unicamente en AMD Radeon AI PRO R9700 (`gfx1201`) con ROCm vLLM v0.35.0 y kutup-inference; otros backends o GPUs no estan documentados.
- En 1x R9700 el contexto practico se limita a unos 153K tokens por la KV cache; el contexto de 1M requiere 2x R9700.
- El modelo tiene 20 descargas y 0 likes, por lo que la validacion comunitaria es practicamente inexistente.
- No se dispone de informacion sobre idiomas soportados, sesgos conocidos ni tasas de alucinacion.
- Aunque la licencia es Apache 2.0, el modelo base tiene su propia licencia que no se detalla en la informacion disponible; conviene verificarla antes de uso comercial.
- El nombre indica 30B pero los metadatos del Hub reportan 18,7B parametros; no se aclara la discrepancia.

## Enlaces

- Hugging Face: https://huggingface.co/kutup-project/Muse-Glimmer-1.5-30B-Quark-MXFP4-FP8Attn
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter FP8: https://huggingface.co/kutup-project/Muse-Glimmer-1.5-30B-assistant-FP8
- Repositorio kutup-inference: https://github.com/kutup-project/kutup-inference
- Recetas y benchmarks: https://inference.kutup.dev
