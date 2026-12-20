# Jugan1996/GLM-5.3-Flash-WarpBit-v0.7-T2.0

## Resumen

GLM-5.3-Flash-WarpBit-v0.7-T2.0 es una cuantización de 2 bits por peso (2.006 b/w) del modelo MoE GLM-5.3-Flash (328B) de zai-org, publicada por el usuario Jugan1996 mediante el runtime WarpBit v0.7 de Lishu-Technologies. El objetivo es reducir un checkpoint que en FP8 ocupa 305,8 GiB (y unos 611 GiB en BF16) a 77,92 GiB en disco y 76,37 GiB cargados en VRAM, de modo que quepa en una única GPU de 96 GiB como la RTX PRO 6000 o una H200 de 141 GiB.

La cuantización es data-free: no emplea conjunto de calibración ni destilación posterior al entrenamiento, y el cuantizador es de código cerrado. Frente a la versión anterior v0.6 T1.5 (1,75 b/w), elimina 0,246 b/w de información lateral por grupo mediante Rand-Sign H_128 de una sola pasada, zero-s0 y escalas por fila en FP16 (sc_row), lo que según el autor reduce la perplejidad en WikiText-2 un 40,9 % (de 9,1973 a 5,4342).

Es relevante porque demuestra inferencia de un MoE de 328B en una sola tarjeta de 96 GiB con 46,76 tok/s (B=1, mediana de 5 ejecuciones), y porque el mismo checkpoint funciona sin recuantizar en aceleradores nacionales chinos (Hygon DCU, Huawei Ascend, MetaX, Iluvatar, Moore Threads, Enflame).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (GLM-5.3-Flash, tag glm5_next), transformer con expertos dispersos |
| Parametros totales | 328B (según la model card: "GLM-5.3-Flash 328B") |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | WarpBit v0.7 T2.0, 2.006 bits por peso (2-bit); checkpoint cuantizado, no se ofrecen otras variantes |
| Idiomas soportados | no disponible (la model card muestra muestras en inglés y chino) |
| Licencia | MIT (pesos); runtime WarpBit: AGPL-3.0 o licencia comercial |
| Formato de pesos | safetensors (tags: safetensors, fp8 en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es GLM-5.3-Flash de zai-org, un transformer de tipo mixture-of-experts con 328B parámetros totales. La model card de esta cuantización no detalla el número de capas, la dimensión oculta, el número de expertos ni los parámetros activos por token; solo se menciona que el runtime escala el EP (expert parallelism) para un MoE de 288 expertos en los backends comerciales. Tampoco se documentan los datos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO), por lo que esos datos quedan como no disponibles en esta ficha.

La innovación técnica está en la cuantización WarpBit v0.7 T2.0: es data-free (sin calibración ni destilación post-hoc), usa una pre-rotación ortogonal que reparte los valores atípicos y las activaciones de cola pesada entre canales para acercar la distribución a una gaussiana, y aplica Rand-Sign H_128 en una sola pasada junto con zero-s0 y escalas por fila en FP16 (sc_row). Esto elimina 0,246 b/w de side-info por grupo respecto a v0.6 T1.5. El runtime incluye kernels CUDA/HIP (RandSign-H128 y zero-s0), un planificador EP (warpbit.v7_ep) y una librería libwarpbit_ep.so para multi-GPU. El cuantizador en sí es de código cerrado; el runtime de inferencia es abierto bajo AGPL-3.0.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y generación técnica: las muestras verificadas incluyen explicaciones sobre pre-rotación ortogonal y sobre activación dispersa en MoE, en inglés y chino.
- Capacidad multilingüe: se demuestran inglés y chino; el resto de idiomas no está documentado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Visión o audio: no disponible; el pipeline declarado es solo text-generation.
- Ejecución multi-GPU con expert parallelism (EP) y co-servicio junto a otros modelos (se cita co-servicio con DeepSeek 763B en 8x Hygon DCU).
- Portabilidad entre aceleradores: el mismo checkpoint corre en CUDA, ROCm/HIP, Hygon DCU y, en edición comercial, en Ascend 910B2, MetaX C550, Iluvatar BI-V150, Moore Threads MTT S4000 y Enflame S60.

## Casos de uso

- Inferencia de un MoE de 328B en una sola GPU de 96 GiB: con 76,37 GiB cargados y 80,57 GiB de pico, el modelo cabe en una RTX PRO 6000 96 GB o una H200 141 GB, lo que permite servir un modelo de esta escala sin clúster multi-nodo.
- Despliegue en clústeres de aceleradores nacionales: en 8x Hygon DCU BW (64 GiB cada una) con topología DP4xEP2 se sirven 4 instancias de 328B (1,312T parámetros totales) a 247,21 tok/s con 256 usuarios, útil para proveedores de servicio en entornos con restricciones de exportación de GPU.
- Co-servicio de modelos heterogéneos: la model card reporta co-servicio de GLM-5.3-Flash junto a DeepSeek 763B en 8x DCU con 23,13 GiB por DCU (EP=4) y 16,62 tok/s a B=1, un escenario realista para plataformas que quieren ofrecer varios modelos en el mismo hardware.
- Generación de texto conversacional en inglés y chino: el checkpoint produce salidas coherentes en ambos idiomas (muestras verificadas de 95 tokens en modo greedy sin NaN), adecuado para asistentes bilingües.
- Evaluación e investigación de cuantización de bajo bit: al ser data-free y con telemetría JSON pública (verify_blackwell_g4_glm53_v7_t20.json), sirve como referencia reproducible para estudiar el impacto de 2 bits por peso en modelos MoE grandes.
- Prototipado en un solo nodo de 2 GPU: con 2x H100/A100 80 GiB o 2x AMD de 48 GiB o más se puede usar el planificador EP abierto (warpbit.v7_ep) para pruebas de escalado antes de pasar a producción.

## Benchmarks y rendimiento

| Metrica | Upstream FP8 / BF16 | WarpBit v0.6 T1.5 (1,75 b/w) | WarpBit v0.7 T2.0 (2,006 b/w) |
|---|---|---|---|
| VRAM en disco / cargada | 305,8 GiB FP8 / ~611 GiB BF16 | 67,33 GiB cargada | 77,92 GiB disco / 76,37 GiB cargada (80,57 GiB pico) |
| WikiText-2 PPL (no estándar: 16.352 tokens, ctx=512) | no medido localmente (>310 GiB requeridos) | 9,1973 | 5,4342 (-40,9 % frente a v0.6 T1.5, 0 NaN) |
| 1x RTX PRO 6000 96 GB (B=1, mediana de 5) | OOM | 49,51 tok/s (IQR 0,35) | 46,76 tok/s (IQR 0,22) |
| 8x Hygon DCU DP4xEP2 (4x328B = 1,312T) | no disponible | no disponible | B=1: 17,87 tok/s (IQR 0,04); 128 usuarios: 228,00 tok/s; 256 usuarios: 247,21 tok/s |
| 8x Hygon DCU co-servicio (1,091T) | no disponible | no disponible | 23,13 GiB/DCU (EP=4), 16,62 tok/s a B=1 junto a DeepSeek 763B |

La model card no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) para este checkpoint. La perplejidad de WikiText-2 se midió con una configuración no estándar (16.352 tokens, contexto de 512), por lo que no es directamente comparable con cifras publicadas de otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: 76,37 GiB cargados y 80,57 GiB de pico en WarpBit v0.7 T2.0 (77,92 GiB en disco). El modelo base en FP8 requiere 305,8 GiB y en BF16 unos 611 GiB.
- GPU recomendadas: 1x NVIDIA RTX PRO 6000 96 GB o 1x H200 141 GB (verificado en RTX PRO 6000 con 46,76 tok/s). Alternativa multi-GPU: 2x H100/A100 80 GiB o 2x AMD de 48 GiB o más mediante el planificador EP abierto.
- Aceleradores domésticos: 8x Hygon DCU BW de 64 GiB (edición comercial, verificado); Ascend 910B2, MetaX C550, Iluvatar BI-V150, Moore Threads MTT S4000 y Enflame S60 con backends nativos comerciales.
- ¿Cabe en GPU de consumo? No: el checkpoint cargado (76,37 GiB) excede la VRAM de cualquier GPU de consumo actual (máximo 32 GB en RTX 5090). No se documenta ninguna variante de menor tamaño.
- Opciones de despliegue: runtime WarpBit v0.7 (clonar el repositorio, pip install -e ., warpbit build y warpbit doctor); kernels CUDA y HIP; planificador EP warpbit.v7_ep y libwarpbit_ep.so para multi-GPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 46,76 tok/s a B=1 en una RTX PRO 6000 96 GB (IQR 0,22, mediana de 5); 247,21 tok/s con 256 usuarios en 8x Hygon DCU DP4xEP2; 17,87 tok/s a B=1 en el mismo clúster.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-WarpBit-v0.7-T2.0 | 328B (MoE) | no disponible | WikiText-2 PPL 5,4342 (no estándar); 46,76 tok/s en RTX PRO 6000 96 GB | MIT (pesos); runtime AGPL-3.0 o comercial | Hugging Face y ModelScope |
| GLM-5.3-Flash (base, FP8/BF16) | 328B (MoE) | no disponible | no medido localmente (>310 GiB requeridos) | MIT (según el badge de la model card) | Hugging Face (zai-org) |
| GLM-5.3-Flash WarpBit v0.6 T1.5 | 328B (MoE) | no disponible | WikiText-2 PPL 9,1973; 49,51 tok/s en RTX PRO 6000 96 GB; 67,33 GiB cargada | MIT (pesos); runtime AGPL-3.0 | Repositorio WarpBit |
| DeepSeek 763B (citado en co-servicio) | 763B | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a variantes del mismo modelo base y a la referencia de co-servicio mencionada en la model card; no se dispone de datos de benchmarks ni de especificaciones de contexto para establecer comparaciones con otros MoE de escala similar.

## Limitaciones y advertencias

- La cuantización es data-free y el cuantizador es de código cerrado, por lo que no se puede reproducir el proceso de cuantización ni auditar cómo se generaron los pesos; solo se publica el runtime de inferencia.
- No hay benchmarks estándar (MMLU, HumanEval, GSM8K) publicados; la única métrica de calidad es una perplejidad de WikiText-2 medida con una configuración no estándar (16.352 tokens, contexto de 512), no comparable con cifras de terceros.
- La perplejidad de 5,4342 en WikiText-2 indica una degradación de calidad respecto al modelo base, que no se ha medido localmente por requisitos de memoria; el impacto real en tareas generativas no está cuantificado.
- Riesgo de alucinación: no evaluado en la información disponible.
- Idiomas: solo se demuestran inglés y chino; el soporte para español u otros idiomas no está documentado.
- Licencia: los pesos son MIT, pero el runtime WarpBit es AGPL-3.0 o requiere licencia comercial; las ediciones para aceleradores domésticos (Ascend, MetaX, Iluvatar, Moore Threads, Enflame) y el clúster de 8x Hygon DCU son de paquete comercial, lo que condiciona el uso en producción.
- Requisitos de hardware muy altos: 76,37 GiB de VRAM cargada impiden el despliegue en GPU de consumo; el modelo no cabe en tarjetas de 80 GiB en una sola unidad (pico de 80,57 GiB), por lo que requiere 96 GiB o más, o configuración multi-GPU.
- El soporte multi-GPU abierto (2x H100/A100) está descrito como "unit-tested" para el planificador EP y con runner completo vía libwarpbit_ep.so, no como verificado de extremo a extremo en la model card.
- El repositorio tiene 91 descargas y 0 likes, y se creó en diciembre de 2026; la validación por parte de la comunidad es mínima.
- No se documentan parámetros activos, longitud de contexto, datos de entrenamiento ni proceso de alineación (RLHF/DPO) del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jugan1996/GLM-5.3-Flash-WarpBit-v0.7-T2.0
- Modelo base GLM-5.3-Flash: https://huggingface.co/zai-org/GLM-5.3-Flash
- Espejo en ModelScope: https://modelscope.cn/models/jugan96/GLM-5.3-Flash-WarpBit-v0.7-T2.0
- Repositorio del runtime WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Licencia comercial del runtime: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Telemetría de verificación (JSON): https://github.com/Lishu-Technologies/WarpBit/blob/main/results/v0.7/verify_blackwell_g4_glm53_v7_t20.json
- Planificador EP: https://github.com/Lishu-Technologies/WarpBit/blob/main/warpbit/v7_ep.py
- Documentación multi-GPU EP: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/MULTI_GPU_EP.md
- Matriz de hardware: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/HARDWARE.md
