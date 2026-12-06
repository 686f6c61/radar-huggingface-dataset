# Maxrio/Inkling-2-Mini-exl3

## Resumen

Inkling-2-Mini-exl3 es una familia de cuantizaciones EXL3 del modelo thinkingmachines/Inkling-2-Mini, publicada por el usuario Maxrio. El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado por Thinking Machines, con torre de visión integrada y un drafter MTP (multi-token prediction) incorporado para decodificación especulativa. Esta publicación no contiene pesos originales: ofrece tres ramas de cuantización (4.75, 4.0 y 3.3 bits por peso) pensadas para ejecutarse con el motor TensorFold mediante la librería exllamav3.

La relevancia de esta ficha está en que permite ejecutar un modelo MoE con capacidades multimodales y de razonamiento en GPUs de consumo, algo que el checkpoint oficial en NVFP4/MXFP8 servido por vLLM no facilita. Las cuantizaciones van de 12,4 GB a 16,9 GB de pesos de texto, con una degradación medida en KL y acuerdo top-1 frente al modelo oficial, lo que permite elegir el equilibrio entre tamaño y fidelidad.

El repositorio tiene 45,4 GB en total (incluye todas las ramas), licencia Apache-2.0 heredada del modelo base y 92 descargas en el momento de la consulta. La documentación del autor incluye tablas de planificación de memoria por GPU, resultados de benchmarks de tareas y comparaciones con cuantizaciones GGUF de Unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de vision y drafter MTP integrados; cuantizacion EXL3 sobre exllamav3 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base es MoE, pero no se publica el numero de expertos activos) |
| Longitud de contexto | Hasta 1.048.576 tokens en DGX Spark con 4.0bpw; 76.800 tokens en 16 GB con rama 3.3bpw de contexto largo; 340.992 tokens en 24 GB con 4.0bpw |
| Tipos de cuantizacion | EXL3 a 4.75 bpw, 4.0 bpw y 3.3 bpw (pesos de texto); vision y drafter anaden ~0,64 GB cada uno |
| Idiomas soportados | No disponibles en la model card; las pruebas de KL incluyen aleman y otros seis idiomas ademas del ingles |
| Licencia | Apache-2.0 (con Model Acceptable Use Policy del modelo base) |
| Formato de pesos | EXL3 (exllamav3), organizados en ramas separadas por bpw; `main` solo contiene la model card |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer con arquitectura de mezcla de expertos (MoE) que incorpora una torre de visión para entrada de imágenes y un drafter MTP (multi-token prediction) para decodificación especulativa. El checkpoint oficial se distribuye en formato mixto NVFP4/MXFP8 y se sirve con vLLM o SGLang. Esta publicación cuantiza únicamente los pesos de texto a EXL3, manteniendo la torre de visión y el drafter originales en cada rama.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La model card de la cuantización tampoco detalla estos aspectos. La innovación técnica destacable de esta publicación es el uso del motor TensorFold con decodificación especulativa mediante el drafter DFlash2 de Inco AI (versión de 8 bits para Blackwell, 16 bits para RTX 30/40), KV en FP8, un pool de KV compartido entre peticiones y prefix caching dentro de ese pool. El autor reporta que las cuantizaciones EXL3 no reproducen el comportamiento W4A4 de las activaciones de expertos del modelo oficial, ya que son formatos weight-only.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable y niveles de esfuerzo (la model card menciona "thinking on" y "high effort").
- Capacidades de código: la model card reporta velocidades de decodificación específicas para código y pruebas de KL sobre conversaciones de código.
- Matemáticas: incluido en el conjunto de evaluación de KL (228 conversaciones, ~378K tokens).
- Visión: entrada de imágenes disponible con el flag `--vision`; la torre de visión se incluye en cada rama.
- Tool calling y function calling: evaluado con BFCL multi-turn (58/100 en referencia, 51/100 en 3.3bpw).
- Razonamiento multi-paso y agentes: el modo thinking y el soporte de herramientas permiten flujos agénticos.
- Multilingüe: las pruebas de KL cubren alemán y otros seis idiomas además del inglés.
- Decodificación especulativa integrada mediante drafter MTP/DFlash2.
- Servidor compatible con la API de OpenAI a través del motor TensorFold.

## Casos de uso

- Asistente de código en estación de trabajo local: con la rama 4.0bpw en una RTX 4090 (24 GB) se obtienen ~310.000 tokens de pool KV, suficiente para mantener varios archivos abiertos y conversaciones multi-turno sobre un repositorio mediano, con una velocidad reportada de ~175 tok/s en código en una RTX PRO 4500 a 3.3bpw.
- Agente autónomo con tool calling: el soporte de BFCL multi-turn y el servidor compatible con OpenAI permiten integrar el modelo en frameworks de agentes que encadenan llamadas a funciones, con un pool KV compartido que evita reasignar memoria entre pasos.
- Procesamiento de documentos largos con visión: la rama 4.0bpw en 32 GB ofrece 683.776 tokens de pool KV con visión, adecuado para extraer información de PDFs escaneados o capturas y responder preguntas sobre ellos en una sola sesión.
- Atención al cliente multilingüe: las pruebas de KL cubren siete idiomas además del inglés, y el contexto largo permite arrastrar historiales de conversación extensos sin truncar.
- Razonamiento matemático y analítico por lotes: el modo thinking con esfuerzo alto y la decodificación especulativa permiten procesar problemas de matemáticas y reasoning en local, sin depender de APIs externas.
- Despliegue en DGX Spark para equipos pequeños: la configuración de 4.0bpw en DGX Spark soporta 8 peticiones paralelas y hasta 1.048.576 tokens en una sola petición, útil para servir a un equipo de investigación con un único nodo.
- Evaluación e investigación de cuantizaciones: las métricas de KL y acuerdo top-1 publicadas permiten comparar el impacto de distintas cuantizaciones sobre el mismo modelo base antes de comprometerse con un despliegue.

## Benchmarks y rendimiento

Resultados de tareas reportados por el autor (una semilla, thinking on, esfuerzo medio; referencia = exportación de pesos oficiales con activaciones BF16 servida por SGLang):

| Benchmark | Referencia | 3.3bpw |
|---|---:|---:|
| IFBench, prompt-loose (200) | 143/200 (71,5%) | 147/200 (73,5%) |
| BFCL multi-turn (100) | 58/100 | 51/100 |

Métricas de fidelidad frente al checkpoint oficial (vLLM, NVFP4/MXFP8, una secuencia):

| Rama | bpw medio | Tamano texto | KL vs oficial | Acuerdo top-1 |
|---|---:|---:|---:|---:|
| 4.75bpw | 4,75 | 16,9 GB | 0,0079 | 96,7% |
| 4.0bpw | 4,0 | 14,7 GB | 0,0084 | 96,7% |
| 3.3bpw | 3,3 | 12,4 GB | 0,0121 | 95,9% |

Comparación con cuantizaciones GGUF de Unsloth:

| GGUF Unsloth | Tamano texto | KL vs oficial | Acuerdo top-1 |
|---|---:|---:|---:|
| UD-Q4_K_XL | 17,6 GB | 0,0089 | 96,5% |
| UD-Q3_K_XL | 13,6 GB | 0,0120 | 96,0% |
| UD-IQ3_XXS | 11,7 GB | 0,0179 | 95,1% |
| UD-Q2_K_XL | 9,1 GB | 0,0409 | 92,6% |

Velocidad con DFlash2, una petición y prompt de 8k: ~175 tok/s en código y ~98 tok/s en prosa en RTX PRO 4500 (3.3bpw); ~85 tok/s en código en DGX Spark (4.0bpw). No se han publicado resultados de benchmarks del modelo base en la información disponible.

## Requisitos de hardware

- 12 GB de VRAM: ninguna rama actual cabe.
- 16 GB: rama 3.3bpw, 1 petición paralela, 40.192 tokens de pool KV de texto (77.056 en variante de contexto largo).
- 24 GB: rama 4.0bpw, 2 peticiones paralelas, 342.272 tokens de pool KV de texto (263.936 con visión); en RTX 4090 se obtienen ~310.000 tokens por el drafter de 16 bits.
- 32 GB: rama 4.0bpw, 4 peticiones paralelas, 762.880 tokens de pool KV de texto.
- DGX Spark: rama 4.0bpw, 8 peticiones paralelas, 5.348.608 tokens de pool KV, hasta 1.048.576 tokens en una sola petición.
- GPU recomendadas: RTX 4090, RTX PRO 4500, DGX Spark; las series RTX 30 y 40 usan el drafter de 16 bits, las Blackwell el de 8 bits.
- Despliegue: motor TensorFold (release `inkling2-mini-exl3-v2`) con scripts `./start.sh` que descargan motor, pesos y drafter, verifican archivos y arrancan un servidor compatible con OpenAI. Requiere exllamav3.
- KV en FP8, pool compartido entre peticiones y prefix caching dentro del pool.
- Throughput estimado: ~175 tok/s en código y ~98 tok/s en prosa en RTX PRO 4500 (3.3bpw); ~85 tok/s en código en DGX Spark (4.0bpw), con una petición y prompt de 8k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-exl3 4.0bpw | no disponible (MoE) | hasta 340.992 tokens en 24 GB | Apache-2.0 | EXL3 | Cuantizacion de Maxrio; ~175 tok/s en código en RTX PRO 4500 |
| Inkling-2-Mini-exl3 3.3bpw | no disponible (MoE) | 76.800 tokens en 16 GB | Apache-2.0 | EXL3 | Mas pequena; KL 0,0121 |
| Inkling-2-Mini oficial (NVFP4/MXFP8) | no disponible (MoE) | no disponible | Apache-2.0 | NVFP4/MXFP8 | Referencia de fidelidad; servido con vLLM/SGLang |
| Inkling-2-Mini UD-Q4_K_XL (Unsloth) | no disponible (MoE) | no disponible | Apache-2.0 | GGUF | 17,6 GB; KL 0,0089; acuerdo top-1 96,5% |
| Inkling-2-Mini UD-Q3_K_XL (Unsloth) | no disponible (MoE) | no disponible | Apache-2.0 | GGUF | 13,6 GB; KL 0,0120; acuerdo top-1 96,0% |

No se dispone de datos de benchmarks del modelo base ni de comparaciones con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El KL mide cercanía al checkpoint oficial, no precisión en tareas; una KL baja no garantiza el mismo rendimiento en benchmarks.
- La calidad de imagen no ha sido evaluada con benchmarks, aunque la entrada de imágenes pasó el conjunto de comprobación del autor.
- El modelo oficial usa activaciones W4A4 en los expertos; los formatos weight-only de EXL3 no reproducen ese comportamiento.
- El modelo base está sujeto a la Model Acceptable Use Policy de Thinking Machines, que se aplica también a estas cuantizaciones.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas en la model card.
- Sesgos conocidos del modelo base no documentados en la información disponible.
- El repositorio completo ocupa 45,4 GB; cada rama debe descargarse por separado desde su branch.
- La rama 3.3bpw no cabe en GPUs de 12 GB y requiere al menos 16 GB.
- El rendimiento en RTX 30/40 es inferior al de Blackwell por el drafter de 16 bits.
- La fecha de creación del repositorio (2026-11-22) es posterior a la fecha habitual de consulta; verificar la vigencia de los enlaces del motor y las recetas antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Maxrio/Inkling-2-Mini-exl3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Release del motor TensorFold: https://github.com/Maxrio9/TensorFold/releases/tag/inkling2-mini-exl3-v2
- Recetas de despliegue: https://github.com/Maxrio9/inkling-2-mini-exl3-recipes
- Drafter DFlash2 FP8 para Blackwell: https://huggingface.co/Maxrio/Inkling-2-Mini-DFlash2-FP8
- Drafter DFlash2 original de Inco AI: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Blog de Inco AI sobre DFlash2: https://inco.ai/blog/dflash2/
- Repositorio DFlash de z-lab: https://github.com/z-lab/dflash
- Model Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
