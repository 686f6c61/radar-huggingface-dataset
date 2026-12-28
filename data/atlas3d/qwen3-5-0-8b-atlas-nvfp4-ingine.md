# Atlas3D/Qwen3.5-0.8B-atlas-nvfp4-ingine

## Resumen

Qwen3.5-0.8B-atlas-nvfp4-ingine es una requantizacion NVFP4 monotona de Qwen/Qwen3.5-0.8B, publicada por Atlas3D el 28 de diciembre de 2026. Se trata de un checkpoint de 0,8 B de parametros (~691 M segun los metadatos del Hub) cuyo objetivo es reducir el tamano de pesos y las necesidades de memoria para inferencia en GPUs con soporte de FP4, manteniendo los tensores sensibles en BF16/FP32.

La pieza central del paquete es el metodo de cuantizacion propietario "atlas-ingine", aplicado mediante `atlas-ingine/tools/quantize_monotonic_catalog.py`, que combina formato NVFP4 (pesos FP4 E2M1, escalas de bloque FP8 E4M3 de 16 elementos y escala tensorial FP32) con una compuerta monotona de tres etapas que solo acepta cambios que no empeoran el error cuadratico medio respecto a la linea base RTN.

Resulta relevante porque demuestra una receta reproducible y verificable de cuantizacion de bajo bit en modelos de la familia Qwen3.5, con metrica de error reportada por bloque, hash SHA-256 del checkpoint y un recibo de cuantizacion adjunto, y porque aprovecha un modelo pequeno con arquitectura hibrida Gated DeltaNet + transformer para validar la preservacion de tensores criticos de atencion recurrente durante la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer hibrido con Gated DeltaNet; herencia del modelo base) |
| Parametros totales | 691.314.240 (metadatos del Hub); ~0,8 B nominales |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4: pesos FP4 E2M1, escalas de bloque FP8 E4M3 (16 elementos), escala tensorial FP32; tensores sensibles en BF16/FP32 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint de 1.0697 GiB / 1.148.565.400 bytes) |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es una requantizacion del checkpoint oficial Qwen/Qwen3.5-0.8B. La arquitectura hereda del base, que combina capas transformer con atencion recurrente Gated DeltaNet; la model card menciona explicitamente las proyecciones de decaimiento/beta de GDN (`in_proj_a`, `in_proj_b`, `A_log`, `dt_bias`), lo que confirma que el modelo contiene esas capas. El proceso de cuantizacion afecta a 126 tensores lineales y protege en BF16/FP32 362 tensores (puertas de decaimiento GDN, normalizaciones, embeddings y `lm_head`).

El metodo de cuantizacion aplica una compuerta monotona de tres etapas: linea base RTN, busqueda de redondeo en fronteras (`boundary_n=2`) y pulido de escalas E4M3 con cero inversiones de signo. Los resultados medidos el 2026-12-28 (`att-ea126d76`) son: MSE medio baseline RTN de 1,773927e-06 frente a MSE medio monotono de 1,694193e-06 (reduccion relativa del 4,4948 %), 4.619.727 de 26.017.792 bloques estrictamente mejorados (17,7560 %), 0 flips enteros en la etapa 3, 0 grupos con escala nula y 0 valores no finitos. La auditoria de 24 tensores reporta coseno de pesos medio de 0,995647 (minimo 0,995227) frente a la referencia BF16. No hay informacion sobre datos de entrenamiento, RLHF o DPO del modelo base en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva propia de la familia Qwen3.5, con el modelo base como referencia de capacidades.
- Razonamiento y resolucion de problemas de complejidad limitada dado el tamano de 0,8 B de parametros.
- Soporte de tool calling y function calling: heredado del modelo base, no verificable en la model card de esta requantizacion.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente para este checkpoint.
- Capacidades multilingues: no documentadas; los idiomas soportados figuran como "no disponibles".
- Modo de razonamiento con etiquetas think: no documentado en la informacion disponible.
- Vision y audio: no disponibles.

## Casos de uso

- Inferencia en nodos edge con GPU Blackwell: el checkpoint NVFP4 de 1,0697 GiB reduce la huella de pesos frente al modelo base en precision completa, permitiendo ejecutarlo en GPUs de consumo con soporte FP4 nativo.
- Servidores de bajo coste con alto batching: al ocupar ~1 GiB de pesos, cabe holgadamente en GPUs de 8 GB y deja memoria para el KV cache y el batching, lo que resulta adecuado para endpoints de generacion con muchos usuarios concurrentes.
- Clasificacion y etiquetado de texto a gran escala: un modelo de 0,8 B cuantizado a FP4 ofrece latencia baja por peticion y permite procesar corpus extensos con coste reducido en lugar de depender de modelos mucho mayores.
- Prototipado de pipelines de agentes en local: su tamano permite cargar el modelo en portatiles con GPU NVIDIA de gama alta y validar bucles de tool calling antes de escalar a modelos mayores.
- Evaluacion comparativa de cuantizacion: al publicarse junto a un recibo de cuantizacion y metricas detalladas por bloque, sirve como referencia reproducible para validar metodologias de cuantizacion FP4 frente a RTN, GPTQ o AWQ.
- Investigacion sobre tensores sensibles en arquitecturas hibridas: la preservacion explicita de las puertas Gated DeltaNet en BF16 permite estudiar el impacto de la cuantizacion en atencion recurrente con el resto de la red ya cuantizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas metricas son las de la propia cuantizacion, incluidas en la tabla siguiente.

| Metrica | Valor |
|---|---|
| Tamano del checkpoint | 1,0697 GiB (1.148.565.400 bytes) |
| SHA-256 de model.safetensors | 08cde5e21793761fe8f712c3aa6c466d4702313c1c272ea1617b4bb4b34c14aa |
| Tensores lineales cuantizados | 126 |
| Tensores BF16/FP32 protegidos | 362 |
| MSE medio baseline RTN | 1,773927e-06 |
| MSE medio monotono | 1,694193e-06 (-4,4948 % relativo) |
| Bloques estrictamente mejorados | 4.619.727 / 26.017.792 (17,7560 %) |
| Flips enteros en etapa 3 | 0 |
| Coseno de pesos frente a BF16 (24 tensores) | medio 0,995647, minimo 0,995227 |
| Grupos con escala nula / valores no finitos | 0 / 0 |

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,1 GiB de pesos en NVFP4, mas el KV cache y buffers de activacion; con contexto moderado el modelo cabe en GPUs de 4-8 GB.
- GPU recomendadas: NVIDIA Blackwell (por soporte nativo de FP4) para obtener las ventajas reales del formato NVFP4; en GPUs sin soporte FP4 la dequantizacion es necesaria y el ahorro de memoria se reduce.
- GPU de consumo: si cabe en GPUs consumer, aunque el rendimiento optimo depende de soporte NVFP4 de la generacion correspondiente; no hay datos publicados de latencia.
- Opciones de despliegue: no se detalla en la informacion disponible si vLLM, TensorRT-LLM, llama.cpp u Ollama soportan este NVFP4; al ser safetensors con escalas FP8/FP32, ninguno de los runtimes populates publica soporte documentado en esta ficha.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-atlas-nvfp4-ingine | 691.314.240 | no disponible | NVFP4 (checkpoint publicado) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | BF16/FP16 (según repo base) | Apache 2.0 | Hugging Face |
| Qwen3-0.6B | ~0,6 B | 32.768 (referencia de familia Qwen3) | disponible en formatos GGUF y cuantizaciones comunitarias | Apache 2.0 | Hugging Face |
| Llama 3.2 1B | ~1,2 B | 131.072 | disponible en GGUF y FP8 | Llama 3.2 Community License | Hugging Face |

## Limitaciones y advertencias

- Modelo de 0,8 B: capacidad de razonamiento y conocimiento muy limitada en comparacion con modelos de 7 B o mas; no es adecuada para tareas que requieran conocimiento factual extenso sin recuperacion externa.
- Riesgo de alucinacion alto en tareas abiertas: la cuantizacion FP4 anade error, aunque el coseno medio de 0,995647 sugiere degradacion moderada en los 24 tensores auditados.
- El recibo de cuantizacion declara `certifies_zero_unknowns: false`, por lo que no se certifica ausencia total de incertidumbres en la verificacion.
- El modelo no documenta idiomas soportados, lo que dificulta planificar despliegues multilingues en produccion.
- No se proporcionan resultados de benchmarks evaluados (MMLU, HumanEval, GSM8K), por lo que el rendimiento real tras la cuantizacion no esta medido publicamente.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan terminos adicionales especificos del proceso de cuantizacion.
- El formato NVFP4 es propietario de NVIDIA y depende de hardware con soporte FP4; la portabilidad a otros aceleradores no esta documentada.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Atlas3D/Qwen3.5-0.8B-atlas-nvfp4-ingine
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio/registro de la herramienta de cuantizacion: atlas-ingine/tools/quantize_monotonic_catalog.py (referenciado en la model card, sin URL directa en la informacion disponible)
- Recibo de cuantizacion: quant_redo_receipt.json (almacenado junto a los pesos en el repo, `schema: atlas.quant_redo_checkpoint_receipt.v1`)
- Referencias citadas en la model card (sin URL en la informacion disponible): Unsloth Dynamic Quantization, Nagel et al. (2020) AdaRound, Dettmers et al. (2022) LLM.int8(), Frantar et al. (2022) GPTQ, Lin et al. (2023) AWQ, Xiao et al. (2023) SmoothQuant
