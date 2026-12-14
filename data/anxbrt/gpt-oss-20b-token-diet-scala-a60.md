# anxbrt/gpt-oss-20b-token-diet-scala-a60

## Resumen

`anxbrt/gpt-oss-20b-token-diet-scala-a60` es un adaptador LoRA de atención (rank 4, alpha 8, dropout 0,05) entrenado sobre el modelo base `unsloth/gpt-oss-20b-BF16` de OpenAI, publicado por el usuario anxbrt para la competición White Circle Halo (pista `ft-gpt-oss`). Su objetivo no es mejorar la precisión bruta del modelo, sino reducir drásticamente el número de tokens de razonamiento que el modelo gasta en problemas de programación en Scala 3, enseñándole a "pensar breve" en problemas que ya domina y "pensar largo" solo en los difíciles.

El adaptador se entrena con SFT mediante el toolkit Halo sobre problemas de AtCoder, Codeforces, LeetCode y el dataset TACO (2023), todos con soluciones en Scala 3. Cada fila de entrenamiento usa `Reasoning: high` como etiqueta, pero el contenido de la respuesta se selecciona para minimizar longitud: en problemas que el base resuelve con facilidad se usa su propia respuesta corta a bajo esfuerzo; en los difíciles, la respuesta corta a alto esfuerzo del modelo mayor `gpt-oss-120b`.

Es relevante porque demuestra una técnica de "dieta de tokens" aplicable a modelos con modo de razonamiento: reducir el coste de inferencia (tokens generados) sin degradar la precisión, un problema práctico para despliegues de agentes de código en producción. El checkpoint liberado es el paso 60 de SFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer MoE gpt-oss-20b; LoRA de atención en `q_proj`, `k_proj`, `v_proj`, `o_proj`, rank 4, alpha 8, dropout 0,05 |
| Parametros totales | No disponible (adaptador LoRA; el base gpt-oss-20b es ~21B totales) |
| Parametros activos | No disponible (el base gpt-oss-20b activa ~3,6B por token) |
| Longitud de contexto | No disponible (heredada del base; no se especifica en la model card) |
| Tipos de cuantizacion | No disponible para el adaptador; el base admite BF16 y cuantizaciones estándar (GGUF, AWQ, etc.) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base en BF16 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de atención de bajo rango (rank 4, alpha 8, dropout 0,05) aplicado a las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` del modelo base `unsloth/gpt-oss-20b-BF16` en la revisión `5a6fe4c0c1a86147cb9dc1bb99486e61d12a3c9e`. No modifica los expertos del MoE ni otras capas. Se entrena con SFT del toolkit Halo, con learning rate 1e-4 (cosine), batch 16, todas las filas a `Reasoning: high`, y los attention sinks permanecen activos. El checkpoint liberado es el paso 60.

Los datos de entrenamiento son problemas de Scala 3 con una única respuesta que pasa los tests. La construcción de cada fila es la clave de la "dieta": en problemas que el base resuelve con al menos 3 de 8 intentos a bajo esfuerzo, se usa su propia respuesta corta a bajo esfuerzo; en problemas que resuelve 0 a 2 de 8 veces, se usa la respuesta corta a alto esfuerzo de `openai/gpt-oss-120b` (vía Baseten Model API). Las fuentes son AtCoder, Codeforces y LeetCode con fechas hasta 2025-01-26, más el dataset TACO de 2023. El conjunto de evaluación (LiveCodeBench, 2025-02-01 a 2025-04-06) no comparte IDs con el de entrenamiento. Las filas de entrenamiento no se publican; el código está en el fork público `competition/token_diet_scala_sft` con la config `sft-adaptive-scala-lora.yaml`.

## Capacidades

- Generación de código en Scala 3 (foco principal del adaptador) y, por herencia del base, en otros lenguajes.
- Razonamiento adaptativo: ajusta la longitud del razonamiento según la dificultad percibida del problema, con etiquetas think internas.
- Modo de razonamiento a alto esfuerzo con menor gasto de tokens que el base (77% menos por intento según la model card).
- Generación de texto y conversación (pipeline `text-generation`, tag `conversational`).
- Soporte de tool calling y function calling heredado del base gpt-oss-20b.
- Capacidades multilingües heredadas del base (no documentadas específicamente para el adaptador).
- Capacidad de resolver problemas de programación competitiva con compilación y ejecución contra tests ocultos.

## Casos de uso

- Agentes de resolución de problemas de programación: el adaptador reduce el consumo de tokens de razonamiento en un 77% por intento a alto esfuerzo, lo que abarata pipelines de generación de código con verificación automática.
- Evaluación de modelos de código en Scala 3: sirve como referencia de ajuste fino sobre LiveCodeBench con compilación real (Scala 3.4.2) y tests ocultos.
- Generación de soluciones en entornos con límite de tokens de salida: al bajar la mediana de tokens de 25.065 a 1.060 en alto esfuerzo, encaja en APIs con topes de salida ajustados.
- Investigación sobre "dieta de tokens" y razonamiento adaptativo: el adaptador y su código de construcción de datos son reproducibles y sirven de base para experimentos similares en otros lenguajes.
- Asistentes de código con coste controlado: al reducir la longitud media de razonamiento, disminuye el coste por consulta en despliegues con facturación por token.
- Fine-tuning incremental sobre gpt-oss-20b: el LoRA de bajo rango (rank 4) se puede fusionar en BF16 y servir con vLLM, integrándose en infraestructura existente del base.

## Benchmarks y rendimiento

Evaluación en Multi-LCB Scala, 131 problemas de LiveCodeBench (febrero a abril de 2025), compilados con Scala 3.4.2 y ejecutados contra tests ocultos. Una respuesta por problema en cada semilla de decodificación 101, 202 y 303 (393 intentos), temperatura y top-p 1, 28.672 tokens de salida máximos.

| Métrica | Base, bajo esfuerzo | Base, alto esfuerzo | Adaptador, alto esfuerzo |
|---|---:|---:|---:|
| pass@1 | 30,8% | 36,9% | 39,2% |
| pass@1, rango entre semillas | 26,7% a 32,8% | 35,9% a 38,2% | 35,9% a 43,5% |
| Tokens de salida medios | 967 | 18.192 | 4.174 |
| Tokens de salida medianos | 699 | 25.065 | 1.060 |
| Intentos cortados por límite de tokens | 0 | 179 | 32 |
| Errores de compilación | 94 | 9 | 79 |

A alto esfuerzo el adaptador usa un 77% menos de tokens por intento que el base con precisión equivalente (los rangos entre semillas se solapan; la mejora de 2,3 puntos no se reclama como mejora de precisión). Una ablación (B60, rank 8 con LoRA también en los expertos del MoE) alcanzó 39,4% con 7.071 tokens medios; se libera el adaptador más pequeño y corto.

## Requisitos de hardware

- El adaptador LoRA es de tamaño despreciable (repo de 0,0 GB); el coste de hardware lo determina el modelo base gpt-oss-20b.
- VRAM estimada para el base en BF16: en torno a 40-45 GB, por lo que requiere GPU de 48 GB o más (A100 80GB, H100, L40S 48GB) o varias GPU.
- En cuantización de 4 bits el base cabe en GPUs consumer de 24 GB (RTX 3090, RTX 4090) y en 16 GB con cuantizaciones más agresivas, con pérdida de calidad.
- Despliegue: PEFT para cargar el adaptador sobre el base en la revisión indicada, o fusión del LoRA en los pesos BF16 y servicio con vLLM.
- Latencia y throughput: no disponibles de forma directa; la reducción de tokens de salida (77% menos por intento a alto esfuerzo) reduce el tiempo de generación y el coste por consulta de forma proporcional.
- El adaptador no altera el footprint de memoria del base; solo añade un pequeño overhead de pesos LoRA.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | pass@1 Multi-LCB Scala (alto esfuerzo) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| gpt-oss-20b base (bajo esfuerzo) | ~21B (MoE, ~3,6B activos) | No disponible | 30,8% | Apache 2.0 | Pública |
| gpt-oss-20b base (alto esfuerzo) | ~21B (MoE, ~3,6B activos) | No disponible | 36,9% | Apache 2.0 | Pública |
| Este adaptador (a60, alto esfuerzo) | LoRA sobre base | No disponible | 39,2% | Apache 2.0 | Pública |
| Ablación B60 (rank 8, LoRA en expertos) | LoRA sobre base | No disponible | 39,4% | No publicada | No liberada |

No se dispone de comparación con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los errores de compilación aumentan de 9 a 79 de 393 intentos respecto al base a alto esfuerzo, lo que exige verificación y reintentos en producción.
- La mejora de precisión (2,3 puntos) no es estadísticamente concluyente: los rangos entre semillas se solapan.
- 32 intentos se cortan por el límite de tokens frente a 179 del base, pero siguen existiendo truncamientos.
- El adaptador está especializado en Scala 3; su comportamiento en otros lenguajes no está evaluado y puede degradarse.
- Las filas de entrenamiento no se publican, lo que limita la reproducibilidad completa del dataset.
- El adaptador depende de la revisión exacta del base (`5a6fe4c0...`); cargarlo sobre otra revisión puede dar resultados distintos.
- Licencia Apache 2.0 permite uso comercial, pero se heredan los sesgos y riesgos de alucinación del base gpt-oss-20b.
- No hay datos publicados sobre sesgos, idiomas soportados ni rendimiento fuera del dominio de programación competitiva.

## Enlaces

- Hugging Face: https://huggingface.co/anxbrt/gpt-oss-20b-token-diet-scala-a60
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Writeup de resultados: https://token-diet-results-review.lovable.app/
- Toolkit Halo: https://github.com/whitecircle/halo
- Fork con código de entrenamiento: https://github.com/anxbt/halo/tree/work/competition/token_diet_scala_sft
- Fork con código de evaluación: https://github.com/anxbt/halo/tree/work/competition/token_diet_scala
