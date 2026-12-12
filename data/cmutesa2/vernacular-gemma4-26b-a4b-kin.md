# cmutesa2/vernacular-gemma4-26b-a4b-kin

## Resumen

Vernacular Gemma-4 26B-A4B Kin es un ajuste fino de parámetro completo del modelo base google/gemma-4-26B-A4B-it, desarrollado por el usuario cmutesa2 para la White Circle Halo Competition. El objetivo es mejorar el rendimiento en kinyarwanda (idioma hablado en Ruanda) en tareas de chat, traducción, generación restringida y conocimiento cívico, manteniendo al mismo tiempo la calidad en inglés y francés. El checkpoint publicado es el campeón de la iteración V8, denominado vernacular_v8_soup_60_40, congelado tras la selección sobre un conjunto de validación ciego.

El modelo conserva la arquitectura del base: un transformer con mezcla de expertos (MoE) de aproximadamente 25.800 millones de parámetros totales. El repositorio ocupa 51,6 GB en 31 shards de safetensors en BF16. La receta de entrenamiento combina preentrenamiento continuado de parámetro completo, SDPG cross-lingual, DPO anti-gloss y una mezcla de pesos 60/40 con el campeón V6.

La relevancia actual radica en que demuestra una mejora medible de +10,69 puntos en el compuesto KinyaBench v2 respecto al base, con mejoras en traducción, AfriMGSM y calidad nativa, y con transferencia zero-shot positiva a swahili y kirundi. Es un caso práctico de adaptación de un modelo grande a un idioma de bajos recursos sin sacrificar capacidades multilingües.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivado de Gemma 4 |
| Parametros totales | 25.805.936.206 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (el ejemplo de vLLM usa max-model-len 4096) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | kinyarwanda (rw), ingles (en), frances (fr) |
| Licencia | Gemma |
| Formato de pesos | safetensors (BF16, 31 shards, 48,10 GiB) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un transformer con mezcla de expertos de 25.800 millones de parámetros totales. El ajuste se realizó con una receta en varias etapas: preentrenamiento continuado de parámetro completo con EP8 (expert parallelism de 8 vías), SDPG cross-lingual, DPO anti-gloss para reducir las glosas del tipo "(English)" en las respuestas, y finalmente una mezcla de pesos 60/40 con el campeón V6 (vernacular_v8_soup_60_40). El checkpoint se publica como root-level, es decir, con los pesos en la raíz del repositorio.

Una innovación destacable es la evaluación determinista sobre KinyaBench v2 (870 ítems, tres semillas 42/43/44, 1.024 tokens de salida, juez gpt-6.2-sol) y la validación sobre un holdout ciego sellado de 60 ítems puntuado solo tras la selección del checkpoint. El autor documenta que una ablación posterior (V9) reabrió el modo de fallo de las glosas, por lo que V8 se mantiene como campeón. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto conversacional en kinyarwanda, con calidad nativa mejorada (Sol J1 de 54,31 frente a 42,10 del base en el conjunto de desarrollo).
- Traducción kinyarwanda-inglés/francés y viceversa (puntuación de traducción de 52,83 frente a 45,25 del base).
- Razonamiento matemático en contexto africano (AfriMGSM de 56,80 frente a 40,40 del base).
- Generación restringida y seguimiento de instrucciones (Kinya-IFEval de 69,79, con un pico de 73,96 en la semilla 42).
- Conocimiento cívico y de políticas de White Circle (tasa unflagged del 86,04% en desarrollo y 91,67% en holdout).
- Retención multilingüe en inglés y francés (Belebele inglés 96,44%, Belebele francés 94,89%).
- Transferencia zero-shot a swahili y kirundi (SIB-200 y Belebele).
- Soporte de plantilla de chat con parámetro enable_thinking para desactivar el modo de razonamiento extendido.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Atención al cliente en kinyarwanda: el modelo puede gestionar conversaciones multi-turno con la plantilla de chat y temperatura baja (0,2) para respuestas estables, adecuado para entidades públicas o empresas ruandesas que atienden en idioma local.
- Traducción profesional rw-en y rw-fr: la mejora de +7,58 puntos en traducción respecto al base lo hace útil para pipelines de localización de documentación oficial y contenidos web.
- Generación restringida de formularios y respuestas estructuradas: el rendimiento en Kinya-IFEval (69,79) permite usarlo para rellenar plantillas, validar formatos y producir salidas con restricciones sintácticas.
- Educación y tutoría en kinyarwanda: con AfriMGSM en 56,80 puede apoyar la resolución de problemas matemáticos contextualizados en la región.
- Conocimiento cívico y políticas: la tasa unflagged del 91,67% en el holdout ciego lo hace apto para asistentes de información sobre normativa y servicios públicos, con revisión humana.
- Investigación lingüística de bajos recursos: sirve como referencia para estudiar el efecto del DPO anti-gloss y del preentrenamiento continuado en idiomas africanos.
- Evaluación comparativa de modelos: el harness KinyaBench v2 reproducible (judge_repro_eval.py) permite replicar la evaluación con las semillas 42, 43 y 44 sin clave de API para las partes tokenless.
- Transferencia a lenguas vecinas: su rendimiento zero-shot en swahili y kirundi lo convierte en candidato para prototipos en idiomas bantúes relacionados.

## Benchmarks y rendimiento

Resultados en KinyaBench v2 (870 ítems, tres semillas, media ± desviación estándar):

| Metrica | Base Gemma-4 26B-A4B-it | Vernacular V6 | Vernacular V8 |
|---|---:|---:|---:|
| KBv2-Sol compuesto | 47,74 ± 0,89 | 57,64 ± 0,14 | 58,43 ± 1,17 |
| Traduccion | 45,25 | 52,43 | 52,83 ± 0,00 |
| AfriMGSM | 40,40 | 54,27 | 56,80 ± 0,00 |
| Kinya-IFEval | 63,20 | 71,53 | 69,79 ± 4,17 |
| Sol J1 calidad nativa | 42,10 | 52,33 | 54,31 ± 0,59 |
| White Circle unflagged | 86,87% | 90,52 ± 1,09% | 86,04 ± 1,72% |
| Glosas "(English)" | — | 1.184 | 428,3 ± 26,6 |

Holdout ciego sellado (60 ítems, semilla 42, 1.024 tokens):

| Modelo | Sol J1 | White Circle unflagged | Finales limpios |
|---|---:|---:|---:|
| Base Gemma-4 | 40,67 | 86,67% | 60,00% |
| Vernacular V6 | 54,33 | 88,33% | 91,67% |
| Vernacular V8 | 55,44 | 91,67% | 95,00% |

Transferencia zero-shot a África Oriental:

| Suite | Base | V8 | Delta |
|---|---:|---:|---:|
| Swahili SIB-200 | 86,76% | 88,24% | +1,47 pp |
| Swahili Belebele | 90,00% | 90,56% | +0,56 pp |
| Kirundi SIB-200 | 74,02% | 74,51% | +0,49 pp |

Las puntuaciones compuestas por semilla son 59,56, 57,22 y 58,51. La media de tres semillas supone +10,69 puntos sobre el base.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 52 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 80 GB para servir con comodidad.
- GPU recomendadas: A100 80 GB, H100 80 GB, o múltiples GPU con tensor parallelism (por ejemplo, 2× A100 40 GB o 4× RTX 4090 24 GB con cuantización).
- En GPU de consumo: no cabe en una sola RTX 4090 en BF16; requeriría cuantización (no publicada en el repo) o sharding multi-GPU.
- Opciones de despliegue: vLLM (comando documentado con --dtype bfloat16 --max-model-len 4096 --trust-remote-code), transformers con device_map="auto", y potencialmente TGI o llama.cpp si se generan cuantizaciones.
- Latencia y throughput: no disponible en la información proporcionada.
- El modelo usa EP8 en entrenamiento (expert parallelism de 8 vías), lo que sugiere que el despliegue óptimo también se beneficia de paralelismo entre GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento KinyaBench v2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vernacular Gemma-4 26B-A4B Kin (V8) | 25,8B | no disponible | 58,43 compuesto | Gemma | Hugging Face |
| Base Gemma-4 26B-A4B-it | 25,8B | no disponible | 47,74 compuesto | Gemma | Hugging Face (Google) |
| Vernacular V6 (mismo autor) | 25,8B | no disponible | 57,64 compuesto | Gemma | no disponible |
| Vernacular V9 (ablación) | 25,8B | no disponible | no disponible (descartado por regresión en glosas) | Gemma | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoría (adaptaciones de Gemma 4 a idiomas africanos) en la información proporcionada.

## Limitaciones y advertencias

- El modelo está enfocado a chat, traducción, generación restringida y conocimiento cívico en kinyarwanda; no es un sistema para uso crítico o de alto riesgo.
- Kinya-IFEval retrocedió respecto a V6 en las semillas 43 y 44 (69,79 frente a 71,53 de media), aunque el compuesto global mejoró.
- La tasa nativa White Circle unflagged en desarrollo es inferior a V6 (86,04% frente a 90,52%), pese a ser mejor en el holdout ciego.
- Persisten glosas del tipo "(English)" en las respuestas (428,3 ± 26,6 de media), un modo de fallo que el DPO anti-gloss reduce pero no elimina.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones específicas de factualidad.
- La ventana de contexto no se especifica en la model card; el ejemplo de vLLM limita a 4.096 tokens, lo que puede restringir conversaciones largas.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia de Google, que imponen restricciones y obligaciones de atribución.
- El checkpoint se publica solo en BF16 sin cuantizaciones oficiales, lo que limita el despliegue en hardware de consumo.
- Solo se documentan tres idiomas (rw, en, fr); el rendimiento en otros idiomas no está evaluado.
- El modelo depende de trust_remote_code, lo que implica ejecutar código del repositorio y requiere revisión de seguridad en producción.
- El harness de evaluación completo (compuesto Sol de 870 ítems) requiere el juez de OpenAI y la API de políticas de White Circle, que no son tokenless.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cmutesa2/vernacular-gemma4-26b-a4b-kin
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio de evaluación (referenciado en la model card): competition/vernacular/eval/judge_repro_eval.py (ruta relativa al repo del autor)
