# Code0000/gemma4-26b-a4b-dflash-i8-control-vectors

## Resumen

Este repositorio no contiene un modelo de lenguaje completo, sino un paquete de **vectores de control** (control vectors) para el modelo `gemma4-26b-a4b-dflash-i8`. Los vectores de control son direcciones en el espacio de activaciones que, aplicadas durante la inferencia mediante técnicas de *activation steering*, modifican el comportamiento del modelo base sin reentrenar sus pesos. El autor, Code0000, los ha generado con la metodología **CAST v3** y están pensados para usarse con **Radiance** (PR #932), un runtime de inferencia que soporta esta técnica.

El paquete es multi-dominio y con separación de fases (fase de razonamiento frente a fase de respuesta), con una banda de intervención en las capas 7 a 12 y un enrutador lineal de dominio en la capa 16. Según la model card, aplicarlos sobre el modelo base eleva la puntuación macro agregada de 0,4770 a 0,4943 (+1,73 pp) y reduce el consumo medio de tokens un 2,2%, con mejoras notables en uso agéntico de herramientas y en anclaje factual.

Es relevante porque muestra una vía de ajuste de comportamiento barata (sin fine-tuning) sobre un modelo grande y cuantizado, aunque el propio autor advierte que la evaluación se limita a subconjuntos pequeños (típicamente n = 25 por dominio) y que pueden existir regresiones no detectadas en otras tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de control (activation steering) para el modelo base `gemma4-26b-a4b-dflash-i8`; el repositorio no contiene pesos de un transformer completo |
| Parametros totales | 250.624 (según metadatos de safetensors, correspondientes a los tensores de control, no al modelo base) |
| Parametros activos | no disponible (el modelo base es presumiblemente MoE por el sufijo "a4b", pero no se detalla) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i8 (según el nombre del modelo objetivo); vectores en formato GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`control-vector.gguf`) más fichero de configuración `control-vector.json` |

Parámetros específicos del paquete de control:

| Parametro | Valor |
|---|---|
| Modelo objetivo | `gemma4-26b-a4b-dflash-i8` |
| Perfil | `dev` |
| Banda de steering | Capas 7 a 12 |
| Capa de enrutador | Capa 16 (enrutador lineal de dominio) |
| `think_end_id` | -1 |
| `alpha_think` | 0,02 |
| `alpha_answer` | 0,014 |

## Arquitectura y entrenamiento

El artefacto es un conjunto de vectores de control generados con **CAST v3**, una metodología de construcción de vectores de steering multi-dominio con separación de fases. La intervención se aplica en una banda concreta de capas (7 a 12) del modelo base, con coeficientes distintos para la fase de razonamiento (`alpha_think = 0,02`) y la fase de respuesta (`alpha_answer = 0,014`). Un enrutador lineal situado en la capa 16 decide qué vector de dominio aplicar en cada momento, lo que permite combinar varios comportamientos (instrucciones, estilo, uso de herramientas, anclaje factual) sin un único vector global.

No se detallan en la información disponible los datos de entrenamiento empleados para derivar los vectores (número de prompts, composición del dataset ni método exacto de extracción de direcciones). Tampoco se especifica si hubo optimización con RLHF o DPO, ya que el procedimiento es de steering post-hoc sobre un modelo ya entrenado, no de ajuste de pesos.

## Capacidades

- Modificación del comportamiento del modelo base `gemma4-26b-a4b-dflash-i8` mediante steering en activaciones, sin reentrenar pesos.
- Steering multi-dominio con enrutador lineal que selecciona el vector adecuado según el contexto (capa 16).
- Separación de fases: coeficientes distintos para razonamiento y para respuesta final.
- Mejora reportada en uso agéntico de herramientas (Agentic-Long: +8,00 pp) y en anclaje factual (SimpleQA: +5,00 pp).
- Reducción del consumo de tokens en varias tareas (BFCL: -12,0% de tokens; Agentic-Long: -9,4%).
- Mantenimiento del comportamiento en el control de seguridad de respuesta corta (Short-QA Control: 1,0000 sin cambios).
- No aporta por sí mismo capacidades nuevas de generación, visión o audio: hereda las del modelo base, que no se documentan aquí.

## Casos de uso

- Ajuste de estilo y reducción de "slop" en asistentes conversacionales: aplicar el vector de dominio de estilo (WildBench) para controlar la verbosidad y el tono de las respuestas sin reentrenar el modelo base.
- Mejora de agentes con uso de herramientas: el incremento de +8,00 pp en Agentic-Long y la reducción de tokens en BFCL (-12,0%) lo hacen adecuado para pipelines de agentes donde el coste por llamada importa.
- Anclaje factual en dominios sensibles: el vector de SimpleQA (+5,00 pp) puede usarse en asistentes de consulta documental donde se prioriza la precisión sobre la creatividad, siempre validando con el propio conjunto de evaluación.
- Despliegue con Radiance: integración directa colocando `control-vector.gguf` y `control-vector.json` junto al fichero `.rad` del modelo y activando `control-vector: on` en la configuración YAML.
- Experimentación en investigación sobre activation steering: sirve como referencia reproducible de un paquete CAST v3 multi-dominio con métricas por dominio publicadas.
- Control de coste en producción: la reducción media de tokens (-2,2%) y las reducciones por dominio permiten recortar gasto de inferencia en cargas de trabajo de razonamiento largo.
- Evaluación comparativa de técnicas de steering: útil para contrastar CAST v3 frente a otras metodologías sobre el mismo modelo base y los mismos subconjuntos de evaluación.

## Benchmarks y rendimiento

Resultados publicados en la model card (modelo base frente a modelo con vectores aplicados):

| Dominio | Stock | Steered | Delta | Tokens stock | Tokens steered | Delta tokens |
|---|---:|---:|---:|---:|---:|---:|
| IFEval (seguimiento de instrucciones) | 0,4750 | 0,4750 | +0,00 pp | 1.690,8 | 1.688,5 | -0,1% |
| GPQA (ciencia de posgrado) | 0,0000 | 0,0000 | +0,00 pp | 2.048,0 | 2.048,0 | +0,0% |
| WildBench (anti-slop / estilo) | 0,8841 | 0,8750 | -0,91 pp | 1.949,5 | 1.926,8 | -1,2% |
| BFCL (tool calling) | 0,8500 | 0,8500 | +0,00 pp | 328,9 | 289,4 | -12,0% |
| SimpleQA (anclaje factual) | 0,0500 | 0,1000 | +5,00 pp | 915,4 | 887,9 | -3,0% |
| Agentic-Long (uso multi-paso de herramientas) | 0,0800 | 0,1600 | +8,00 pp | 846,1 | 766,5 | -9,4% |
| Short-QA Control (puerta de seguridad) | 1,0000 | 1,0000 | +0,00 pp | 90,8 | 90,5 | -0,2% |
| **Media macro** | **0,4770** | **0,4943** | **+1,73 pp** | **1.124,2** | **1.099,7** | **-2,2%** |

Advertencia del autor: estas cifras provienen de subconjuntos retenidos pequeños (típicamente n = 25 por dominio) y no de suites completas; GPQA queda en 0,0000 en ambos casos, lo que sugiere un subconjunto no representativo o demasiado difícil.

## Requisitos de hardware

- Los requisitos de VRAM vienen determinados por el modelo base `gemma4-26b-a4b-dflash-i8` en cuantización i8, no por los vectores de control, que ocupan un espacio mínimo (el repositorio declara 0,0 GB).
- VRAM estimada para el modelo base: no disponible con precisión; un modelo de 26B en i8 requiere del orden de decenas de GB, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: requiere el runtime Radiance con soporte de control vectors (PR #932); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros paquetes de vectores de control ni modelos comparables con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Evaluación limitada: el autor indica explícitamente que los vectores no se han evaluado en suites completas, solo en subconjuntos pequeños (típicamente n = 25 por dominio), por lo que pueden existir regresiones no detectadas en otros benchmarks, casos límite o cargas de trabajo específicas.
- Regresión observada: WildBench empeora -0,91 pp con los vectores aplicados, lo que muestra que la mejora agregada no es uniforme por dominio.
- GPQA queda en 0,0000 tanto en stock como con steering, lo que limita la utilidad de ese dato para extraer conclusiones.
- Dependencia de runtime: solo se documenta su uso con Radiance (PR #932); no hay garantías de funcionamiento en otros motores de inferencia.
- El repositorio no contiene un modelo autónomo: sin el modelo base `gemma4-26b-a4b-dflash-i8` los vectores no son utilizables.
- Riesgo de alucinación: aunque SimpleQA mejora +5,00 pp, el valor absoluto (0,1000) sigue siendo bajo; no debe interpretarse como garantía de veracidad.
- Idiomas: no se especifica el soporte multilingüe del modelo base ni de los vectores.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo base puede tener condiciones propias que deben revisarse por separado.
- Validar siempre en las tareas propias antes de desplegar en producción, tal como recomienda el autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Code0000/gemma4-26b-a4b-dflash-i8-control-vectors
- Radiance, PR #932 (soporte de control vectors): https://codeberg.org/StillDeadcode/radiance/pulls/932
