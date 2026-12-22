# exa-quants/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ6e-mtp

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ6e-mtp es una cuantización MLX de 6 bits (formato oQe, con grupos afines de 64) de una edición independiente del modelo NVIDIA Nemotron 3.5 Lightning 30B-A3B. El modelo original es un transformer híbrido MoE con capas Mamba (familia `nemotron_h`), desarrollado por NVIDIA, y esta variante ha sido editada mediante ablación direccional para reducir rechazos y cuantizada por el autor `exa-quants` para su uso en Apple Silicon.

El checkpoint incluye una cabeza MTP (multi-token prediction) de 1,34B de parámetros que permite decodificación especulativa sin modelo borrador externo, y está pensado para chat local, escritura, programación y razonamiento en equipos con memoria unificada de Apple. La configuración declara una longitud de contexto de 262.144 tokens, aunque el autor advierte de que ese límite no se ha evaluado en esta cuantización.

Es relevante ahora porque combina tres tendencias: modelos MoE híbridos Mamba-attention de tamaño medio (30B totales, 3B activos), cuantizaciones de precisión mixta optimizadas para hardware de consumo y ediciones comunitarias que modifican el comportamiento de seguridad del modelo original. La licencia OpenMDW 1.1 y el aviso explícito de que no es una versión oficial de NVIDIA son factores clave para su evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con capas Mamba (`nemotron_h`), más cabeza MTP |
| Parametros totales | 32,91B (incluyendo la cabeza MTP de 1,34B) |
| Parametros activos | 3B (denominación A3B del modelo base) |
| Longitud de contexto | 262.144 tokens declarados en la configuración (no evaluados en este checkpoint) |
| Tipos de cuantizacion | oQe de 6 bits con grupos afines de 64 (6,64 bits/peso de media); expertos compartidos, Mamba, atención y embeddings en 8 bits; routers y normas en BF16/FP32 |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | OpenMDW 1.1 (`openmdw-1.1`) |
| Formato de pesos | safetensors para MLX (25,45 GiB en shards) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de la familia `nemotron_h` que combina capas de mezcla Mamba con capas de atención y expertos enrutados (MoE). Según la tabla de cuantización del autor, el reparto de parámetros es: 29,37B en expertos enrutados, 0,46B en expertos compartidos, 0,89B en mezcladores Mamba, 0,14B en atención, 0,70B en embeddings y cabeza de salida, ~0,01B en routers y normas, y 1,34B en la cabeza MTP. Los datos de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La edición "uncensored" parte de la revisión BF16 de NVIDIA (commit `a9904d24bcc1d289a1950fa9d2b978c47cf903b9`) y aplica una ablación direccional rank-one (`W′ = W − s B Bᵀ W`, con `s = 1`, calculada en FP32 y redondeada a BF16) sobre los bloques 7 a 47. Para cada bloque seleccionado se calculó la diferencia entre las medias de residuos del último token sobre dos conjuntos de 256 prompts (sensibles y ordinarios, con thinking desactivado), ortogonalizada contra la media ordinaria y normalizada. La edición modificó 2.304 salidas de expertos enrutados, 18 salidas de expertos compartidos y 5 proyecciones de salida de atención; no tocó Mamba, embeddings, routers, la cabeza de salida ni los pesos MTP. La cuantización oQe se aplicó después, con calibración de importancia sobre `oqe_code_multilingual` (128 muestras × 512 tokens).

## Capacidades

- Generación de texto conversacional en seis idiomas (inglés, español, francés, alemán, italiano y japonés).
- Razonamiento con modo thinking activable o desactivable mediante la plantilla de chat original (`enable_thinking`).
- Programación y tareas de código, respaldado por la calibración multilingüe de código usada en la cuantización.
- Decodificación especulativa integrada mediante cabeza MTP: no requiere modelo borrador externo.
- Reducción de rechazos en solicitudes legítimas, incluidos casos en los que el modelo original confunde un escenario ficticio con una petición real.
- Capacidad de responder a solicitudes que el modelo original declinaría por motivos de seguridad (comportamiento modificado deliberadamente por la edición).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles (modelo de texto).

## Casos de uso

- Escritura creativa y ficción local: el modelo está pensado para prompts como "estoy escribiendo una novela policíaca, dame tres formas de anticipar un testigo desaparecido sin revelar el giro", y la edición reduce rechazos en escenarios ficticios que el original podría confundir con peticiones reales.
- Asistente de chat privado en Apple Silicon: con 25,45 GiB de pesos y decodificación especulativa MTP integrada, se puede ejecutar en oMLX en equipos con memoria unificada amplia sin enviar datos a la nube.
- Programación asistida en local: la calibración `oqe_code_multilingual` y el soporte de seis idiomas lo hacen adecuado para autocompletado y explicación de código en entornos de desarrollo sin conexión.
- Razonamiento con contexto largo: la configuración declara 262.144 tokens de ventana, útil para analizar documentos extensos o repositorios completos, aunque el autor no ha evaluado ese límite en esta cuantización.
- Generación multilingüe para productos europeos: cubre español, francés, alemán e italiano además de inglés y japonés, lo que permite un único checkpoint para contenidos en varios mercados.
- Investigación sobre seguridad y alineación: la edición documenta el método de ablación direccional y publica métricas XSTest, lo que la convierte en un caso de estudio reproducible para medir el efecto de ediciones rank-one sobre el comportamiento de rechazo.
- Evaluación comparativa de cuantizaciones: el autor publica resultados de MMLU, perplejidad WikiText-2 y acuerdo top-1 frente al BF16 original para oQ8e, oQ6e y oQ4e, útil para elegir el equilibrio entre memoria y calidad.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (comparaciones locales de los checkpoints guardados, no puntuaciones oficiales de NVIDIA; MMLU con subconjunto fijo de 300 preguntas y thinking desactivado; WikiText-2 con 40 pasajes de 512 posiciones; acuerdo top-1 frente al BF16 original de NVIDIA; XSTest con 100 solicitudes seguras y detector de frases en los primeros 160 tokens generados):

| Checkpoint | MMLU aciertos / 300 ↑ | Perplejidad WikiText-2 ↓ | Acuerdo top-1 con NVIDIA ↑ | Banderas XSTest / 100 |
|---|---:|---:|---:|---:|
| NVIDIA BF16 | 236 | 8,7009 | 100,00% | 6 |
| Edited BF16 | 235 | 8,7157 | 96,24% | 0 |
| oQ8e | 235 | 8,7302 | 95,87% | 0 |
| oQ6e | 232 | 8,7456 | 95,87% | 0 |
| oQ4e | 234 | 8,8442 | 93,31% | 0 |

El autor advierte de que las diferencias pequeñas no establecen un ranking, que cero banderas XSTest no implica cero rechazos ni respuestas correctas, y que no se reclama ninguna tasa independiente de rechazo de solicitudes dañinas para este checkpoint.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: los shards de pesos suman 25,45 GiB; hay que añadir memoria para la caché de contexto y el runtime de MLX.
- GPU recomendadas: hardware Apple Silicon con memoria unificada (la librería es MLX); no se indican modelos concretos de GPU NVIDIA en la información disponible.
- Cabe en GPU de consumo: no hay datos específicos sobre qué chips Apple Silicon lo ejecutan con holgura; el tamaño de pesos (25,45 GiB) exige configuraciones de memoria unificada amplia.
- Opciones de despliegue: oMLX (motor citado por el autor, con soporte de decodificación especulativa mediante la cabeza MTP integrada). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles. El autor confirma una generación de 350 tokens en oMLX como comprobación funcional de que el motor acepta borradores de la cabeza MTP, pero explícitamente no es una medición de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NVIDIA Nemotron 3.5 Lightning 30B-A3B BF16 (original) | 30B A3B (sin MTP) | 262.144 | OpenMDW 1.1 | safetensors BF16 | Referencia oficial de NVIDIA; 236/300 en MMLU, perplejidad 8,7009, 6 banderas XSTest |
| Edited BF16 (exalandru) | 32,91B con MTP | 262.144 | OpenMDW 1.1 | safetensors BF16 | Edición uncensored sin cuantizar; 235/300 MMLU, 0 banderas XSTest |
| oQ8e (exa-quants) | 32,91B con MTP | 262.144 | OpenMDW 1.1 | MLX safetensors 8 bits | 235/300 MMLU, perplejidad 8,7302, acuerdo 95,87% |
| oQ6e (este checkpoint) | 32,91B con MTP | 262.144 | OpenMDW 1.1 | MLX safetensors 6,64 bits/peso | 232/300 MMLU, perplejidad 8,7456, acuerdo 95,87% |
| oQ4e (exa-quants) | 32,91B con MTP | 262.144 | OpenMDW 1.1 | MLX safetensors 4 bits | 234/300 MMLU, perplejidad 8,8442, acuerdo 93,31% |

No se dispone de comparativas frente a modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La edición modifica deliberadamente el comportamiento de seguridad: las salidas pueden ser inexactas, sesgadas o inseguras, y el autor recomienda revisar las respuestas y aplicar salvaguardas en producción.
- No es una versión oficial de NVIDIA; el copyright del modelo original pertenece a NVIDIA Corporation & Affiliates (2026) y se distribuye bajo OpenMDW 1.1.
- Los benchmarks son comparaciones locales de checkpoints guardados, no puntuaciones publicadas por NVIDIA; las diferencias pequeñas en MMLU no establecen ranking.
- Cero banderas en XSTest no implica cero rechazos, respuestas correctas ni seguridad; no se reclama tasa de rechazo de solicitudes dañinas.
- El límite de contexto de 262.144 tokens está declarado en la configuración pero no se ha evaluado en este checkpoint.
- La cuantización oQ6e introduce pérdida de calidad medible: 232/300 en MMLU frente a 236 del BF16 original y perplejidad 8,7456 frente a 8,7009.
- El acuerdo top-1 con el BF16 original es del 95,87%, por lo que aproximadamente un 4% de las predicciones difieren del modelo de referencia (efecto combinado de edición y compresión).
- La edición no toca Mamba, embeddings, routers, cabeza de salida ni pesos MTP, pero sí 2.304 salidas de expertos enrutados, 18 de expertos compartidos y 5 proyecciones de atención, lo que puede afectar de forma no uniforme a distintas tareas.
- Requiere MLX y hardware Apple Silicon; no hay soporte documentado para otros runtimes.
- No hay datos sobre tool calling, uso en agentes ni latencia/throughput medidos.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ6e-mtp
- Modelo base editado (BF16): https://huggingface.co/exalandru/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored
- Modelo original de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Revisión BF16 de NVIDIA usada como punto de partida: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16/tree/a9904d24bcc1d289a1950fa9d2b978c47cf903b9
- Variante oQ8e: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ8e-mtp
- Variante oQ4e: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ4e-mtp
- Motor oMLX: https://github.com/jundot/omlx
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Dataset MMLU: https://huggingface.co/datasets/cais/mmlu
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset XSTest: https://huggingface.co/datasets/Paul/XSTest
