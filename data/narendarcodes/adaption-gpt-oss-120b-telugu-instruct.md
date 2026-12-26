# narendarcodes/adaption-gpt-oss-120b-telugu-instruct

## Resumen

Adaption AutoScientist Telugu General Capabilities es un adaptador LoRA sobre el modelo de código abierto `openai/gpt-oss-120b` de OpenAI, entrenado por Golla Narendar (usuario `narendarcodes`) en el marco del 2026 Adaption AutoScientist Challenge. Su objetivo es dotar de competencia lingüística en télugu (más de 80 millones de hablantes) a un modelo base predominantemente entrenado en inglés, un idioma escasamente representado en los corpus habituales de LLM.

El adaptador se entrenó con ajuste supervisado (SFT) sobre un conjunto de 77.653 filas que combina instrucciones generales, pares pregunta-respuesta, resúmenes periodísticos, poesía, traducción inglés-télugu y QA sobre hechos regionales de Andhra Pradesh. El repositorio pesa 0,2 GB, lo que corresponde únicamente a los pesos LoRA, ya que el modelo base (117.000 millones de parámetros en BF16/MXFP4) se carga por separado.

Su relevancia radica en que demuestra un caso realista de adaptación de bajo coste: un adaptador de rango 64 sobre un modelo de 120B consigue, según la evaluación LLM-as-a-Judge del autor, una tasa de victoria del 66% frente al 34% del modelo base en prompts de télugu no vistos. El modelo está pensado para experimentación e investigación; su licencia CC-BY-SA-3.0 impone condiciones de compartición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `gpt-oss-120b` de OpenAI); adaptador LoRA con PEFT |
| Parametros totales | 117B en el modelo base; repositorio del adaptador de 0,2 GB |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el modelo base se referencia en BF16 y MXFP4) |
| Idiomas soportados | Télugu (te); el modelo base soporta multilingüe |
| Licencia | CC-BY-SA-3.0 |
| Formato de pesos | Safetensors (via PEFT); requiere modelo base separado |

Otros detalles relevantes:

| Parametro | Valor |
|---|---|
| Modelo base | openai/gpt-oss-120b (referenciado como togethercomputer/gpt-oss-120b-bf16) |
| Metodo de entrenamiento | SFT con LoRA (PEFT 0.15.1) |
| LoRA Rank (r) | 64 |
| LoRA Alpha | 128 |
| LoRA Dropout | 0 |
| Modulos objetivo LoRA | q_proj, k_proj, v_proj, o_proj |
| Epochs | 3 |
| Learning rate | 3e-4, scheduler coseno (0,5 ciclos), warmup 0,05 |
| Dataset | narendarcodes/Telugu-MultiTask-Instruct-77K (77.653 filas) |
| Pipeline | text-generation |
| Descargas / likes | 10 descargas, 2 likes |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura del transformer `gpt-oss-120b` de OpenAI, sobre el que se añade un adaptador LoRA de rango 64 con alpha 128 sobre las proyecciones de atención (q, k, v, o). El adaptador fue entrenado mediante la plataforma AutoScientist de Adaption Labs, que incluyó un pipeline de datos adaptativo (limpieza de codificación Unicode y normalización de escritura télugu), deduplicación y reformulación semántica de prompts, generación de trazas de razonamiento en télugu, y búsqueda de hiperparámetros.

El conjunto de datos de entrenamiento (77.653 filas) combina siete fuentes bajo licencias dispares: instrucciones generales (Telugu Alpaca Cleaned, CC-BY-4.0), pares instrucción-respuesta (Dolci SFT Telugu, Apache-2.0), QA de noticias (TyDi QA Telugu, Apache-2.0), poemas y noticias (Aya Telugu, Apache-2.0), resúmenes de noticias (MIT), pares de traducción EN-TE (Samanantar / Dolly 15K, CC-0 / CC-BY-SA-3.0) y QA sobre Andhra Pradesh (Mixed Open). La licencia resultante del adaptador se fija en CC-BY-SA-3.0, la más restrictiva de las fuentes.

El autor no documenta el número de tokens de entrenamiento, el cómputo empleado, la composición porcentual de cada fuente en el dataset ni si hubo etapas de RLHF o DPO tras el SFT. Tampoco se describen innovaciones técnicas propias del adaptador más allá del pipeline AutoScientist.

## Capacidades

- Generación de texto en télugu con mejora notoria frente al modelo base en gramática, vocabulario y naturalidad.
- Seguimiento de instrucciones generales en télugu.
- Pregunta-respuesta sobre noticias en télugu y hechos regionales de Andhra Pradesh.
- Resumen de artículos periodísticos.
- Poesía creativa y completado de poemas en télugu.
- Traducción de inglés a télugu.
- Capacidad de generar trazas de razonamiento (cadena de pensamiento) en télugu antes de la respuesta final, inducida explícitamente durante el entrenamiento.
- Hereda las capacidades del modelo base `gpt-oss-120b` en otros idiomas, así como su soporte de tool calling y generación de código, aunque el adaptador no fue entrenado para mejorar estas áreas y no se evalúan en la model card.

## Casos de uso

- Atención al cliente en télugu: el modelo puede atender conversaciones multi-turno con un asistente que responda en télugu nativo, reduciendo la brecha digital para hablantes no anglófonos.
- Resumen de noticias regionales: flujo de ingesta de artículos periodísticos en télugu seguido de resúmenes generados por el modelo, que puede integrarse en pipelines de agregadores de noticias o boletines automáticos.
- QA sobre información pública india: responder preguntas sobre hechos de Andhra Pradesh y noticias locales, útil para herramientas cívicas o educativas.
- Traducción EN→TE en producción editorial: traducción de contenidos de marketing, documentación o artículos que hayan de publicarse en télugu, con revisión humana.
- Generación de contenido creativo: poemas, textos de redes sociales y material literario en télugu para medios o editoriales.
- Educación y tutoría: asistente de aprendizaje para estudiantes de télugu que necesite explicaciones y respuestas en su lengua materna.
- Investigación de adaptación de bajo coste: base experimental para estudios sobre técnicas de adaptación de LLM a idiomas de bajos recursos (LoRA sobre modelos grandes, pipelines de datos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única evaluación documentada es una comparativa LLM-as-a-Judge realizada por el autor sobre prompts de télugu no vistos:

| Metrica | Modelo adaptado | Modelo base |
|---|---|---|
| Tasa de victoria (LLM-as-a-Judge) | 66% | 34% |

El autor reporta además una mejora de calidad del dataset de entrenamiento (evaluación adaptativa) de Grade C (6,0) a Grade B (8,14), +35,6% en puntuación, con percentil 18,23.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB; el requisito real es el del modelo base `gpt-oss-120b` (117B parámetros), que no cabe en GPU de consumo razonable.
- VRAM estimada para inferencia del modelo base en BF16: del orden de 234 GB en pesos; con cuantización MXFP4 podría reducirse significativamente, pero no se especifica la configuración utilizada.
- GPU recomendadas: H100/H200 (80-141 GB) en configuraciones multi-GPU; A100 80 GB en varias unidades para BF16; las cuantizaciones o pesos MXFP4 podrían permitir una o dos GPU profesionales de mayor capacidad, dato no confirmado.
- Cabe en GPU de consumo (RTX 4090, RTX 3090) únicamente si se utiliza una versión cuantizada del modelo base a baja precisión y se acepta degradación; el repositorio del adaptador por sí solo no lo permite.
- Opciones de despliegue: `transformers` con PEFT (carga indicada en la model card), y presumiblemente vLLM, TGI o llama.cpp si se exporta el modelo base fusionado, aunque estos flujos no están documentados por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Adaption GPT-OSS 120B Telugu Instruct (este) | 117B (base) + LoRA 0,2 GB | No disponible | CC-BY-SA-3.0 | Adaptador LoRA para télugu |
| Modelo base `openai/gpt-oss-120b` | 117B | No disponible | Licencia del base (no disponible) | Referencia; sin adaptación a télugu |
| Modelos instructivos multilingües de télugu (p. ej. IndicBERT/IndicT5, no confirmados) | No disponible | No disponible | No disponible | Alternativas habituales para idiomas indios; datos no disponibles en la información |

No se dispone de comparaciones cuantitativas con modelos comparables en la información proporcionada. El único contraste publicado es contra el modelo base (66% vs 34% de victorias en télugu).

## Limitaciones y advertencias

- El adaptador solo ha sido evaluado por el autor con una métrica LLM-as-a-Judge, sin benchmarks estandarizados ni evaluación humana exhaustiva.
- Tamaño del dataset de entrenamiento relativamente pequeño (77.653 filas): la cobertura temática es limitada a las tareas incluidas (QA, resumen, poesía, traducción, instrucciones generales).
- Riesgo de alucinación heredado del modelo base `gpt-oss-120b`; el autor no cuantifica reducciones en este aspecto.
- No hay datos sobre longitud de contexto, cuantización ni licencia del modelo base; usuario debe verificar la licencia de `openai/gpt-oss-120b` antes de uso comercial.
- Licencia CC-BY-SA-3.0 del adaptador: impone atribución y compartición bajo la misma licencia, con posible incompatibilidad para productos propietarios.
- El adaptador no tiene información sobre evaluación en télugu escrito (script Unicode) en entornos de producción o con manejo de errores, ni sobre sesgos culturales.
- Descargas (10) y likes (2) muy bajos: comunidad de validación pequeña y escasa evidencia de uso independiente.
- Es un experimento de hackathon (2026 Adaption AutoScientist Challenge), por lo que puede no tener mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/narendarcodes/adaption-gpt-oss-120b-telugu-instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/narendarcodes/Telugu-MultiTask-Instruct-77K
- Adaption Labs: https://www.adaptionlabs.ai/
- Challenge: https://hackindia.org/2026/adaption-autoscientist-challenge-50000-prize-pool
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
