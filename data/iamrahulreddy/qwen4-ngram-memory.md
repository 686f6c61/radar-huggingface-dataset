# iamrahulreddy/qwen4-ngram-memory

## Resumen

Este repositorio no contiene un modelo entrenado, sino el material reproducible de un estudio de interpretabilidad mecanicista sobre la memoria n-gram de Qwen4-35B-A3B, un modelo de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos. El autor, Muskula Rahul, investiga qué función cumple una tabla de aproximadamente 160 millones de vectores aprendidos (20.500 millones de parámetros) que se consulta mediante hashing de los dos y tres últimos tokens y cuyo resultado se suma al flujo residual en la segunda capa.

El problema que aborda es metodológico: los trabajos previos eliminan memorias de este tipo y miden la caída en benchmarks, lo que demuestra que la tabla importa pero no para qué sirve. Aquí se interviene en posiciones concretas (principalmente el sujeto de una pregunta factual) y se mide la pérdida en nats, con reglas de decisión fijadas de antemano y validación en datos reservados.

El repositorio, de 0,2 GB, incluye código, resultados, registros de ejecución, datos de trabajo y figuras, pero no pesos del modelo. Su relevancia es doble: documenta el comportamiento de un componente poco habitual en la arquitectura de Qwen4 y replica parte del análisis en LongCat-Flash-Lite, lo que permite separar hallazgos específicos del modelo de patrones generales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de estudio); el sujeto de análisis es Qwen4-35B-A3B, transformer de mezcla de expertos con memoria n-gram hasheada |
| Parámetros totales | No disponible para el repositorio; el modelo estudiado tiene 35.000 millones (35B) |
| Parámetros activos | No disponible para el repositorio; el modelo estudiado activa 3.000 millones (3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (no se distribuyen pesos) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT y CC-BY-4.0 (license: other, license_name: mit-and-cc-by-4.0) |
| Formato de pesos | No disponible; el repositorio no incluye pesos, solo código, resultados, datos y figuras |

## Arquitectura y entrenamiento

El objeto de estudio es la memoria n-gram de Qwen4-35B-A3B: una tabla de unos 160 millones de vectores aprendidos, 20.500 millones de parámetros en total, situada junto a los embeddings de tokens ordinarios. En cada posición el modelo hashea los dos y tres últimos tokens, recupera 16 vectores de la tabla y suma lo leído al flujo residual en la segunda capa (capa 1 con indexación desde cero), a través de una compuerta que también atiende al contexto. El repositorio no documenta el entrenamiento del modelo, los datos utilizados ni si hubo RLHF o DPO.

La metodología del estudio sustituye o elimina la salida de la memoria en posiciones elegidas y mide la pérdida en nats. Emplea tres corpus: pares de intercambio de CounterFact (dos prompts que solo difieren en el sujeto), preguntas de PopQA con visitas de Wikipedia como covariable, y texto web de FineWeb-Edu con entidades nombradas etiquetadas. Cada prueba confirmatoria tiene su regla de decisión escrita en el código antes de ejecutarse, calibrada en un conjunto piloto o en un 10% de exploración y evaluada en datos reservados. Los tests principales se repiten en LongCat-Flash-Lite, cuya memoria n-gram está integrada en el embedding de entrada, para distinguir resultados idiosincrásicos de Qwen4.

## Capacidades

- El repositorio no expone un modelo ejecutable: no hay pesos, pipeline ni inferencia disponible.
- Proporciona código de intervención sobre activaciones internas (eliminación y sustitución de la salida de la memoria, congelación de expertos, daño controlado a embeddings de tokens).
- Incluye resultados de recuperación factual medidos en nats sobre CounterFact, PopQA y FineWeb-Edu.
- Permite reproducir el análisis de localización por capas (rango 2 a 24) y por expertos enrutados.
- Incorpora pruebas de lectura directa de hechos desde la memoria y de steering, con resultado negativo en la lectura directa.
- Incluye replicación en LongCat-Flash-Lite con sus propios ficheros de resultados.
- No ofrece soporte de tool calling, agentes, visión, audio ni modo de razonamiento, al no tratarse de un modelo desplegable.

## Casos de uso

- Investigación en interpretabilidad mecanicista: el código y los ficheros de resultados permiten replicar el protocolo de intervención sobre la memoria n-gram y adaptarlo a otros modelos con componentes similares.
- Auditoría de arquitecturas con memoria externa: los scripts de sustitución y congelación sirven para caracterizar qué aporta una tabla de embeddings n-gram antes de adoptarla en un diseño propio.
- Estudio de recuperación factual de entidades: los datos de PopQA con visitas de Wikipedia y las métricas en nats permiten analizar cómo se codifican entidades de cola larga y nombres raros o multitoken.
- Análisis de mezcla de expertos: los resultados sobre la capa 14 y la contribución de los expertos enrutados (los ocho mejores concentran justo por debajo de un tercio del efecto) ofrecen un punto de partida para estudiar enrutamiento.
- Validación cruzada entre arquitecturas: la replicación en LongCat-Flash-Lite permite comprobar si una hipótesis sobre memorias n-gram es general o depende de cómo se integre el componente (capa aparte frente a embedding de entrada).
- Docencia y formación: el repositorio incluye reglas de decisión preinscritas, intervalos bootstrap agrupados por relación y resultados negativos declarados, lo que lo convierte en material útil para enseñar diseño experimental en interpretabilidad.
- Revisión de resultados antes de publicación: al estar el paper en preparación, los ficheros de resultados y los registros de ejecución permiten auditar las cifras citadas en el texto.

## Benchmarks y rendimiento

El repositorio no publica puntuaciones de benchmarks convencionales (MMLU, HumanEval, GSM8K). Los resultados son métricas de intervención en nats y logits:

| Prueba | Resultado | Ficheros |
|---|---|---|
| Señal del sujeto en pares CounterFact | La memoria restaura 0,51 de la brecha; los embeddings de tokens, 0,48 | `channel_swap.json`, `subject_freeze_large.json` |
| Congelación de expertos en capas 12-16 | Brecha replicada de 0,32, positiva en 31 de 31 relaciones; la regla sobre capas 2-24 resultó ambigua | `subject_freeze_large.json`, `large_run_robustness.json` |
| Necesidad de la capa 14 sin memoria | +0,51 logits, máximo de las capas 2-24; 0,137 de la brecha frente a umbral de 0,15; el control de daño resultó específico de la memoria | `substitution_large.json`, `channel_damage_summary.json`, `substitution_filter_check.json` |
| Reconstrucción en capa 14 | No reconstruye lo aportado por la memoria; localización parcial (0,32 del aumento por eliminación de expertos, 0,30 por intercambio de contenido) | `expert_summary.json`, `expert_swap_summary.json` |
| PopQA, dependencia del sujeto | 6,5 nats de pérdida en el sujeto frente a 0,3 nats en las palabras previas, sobre 3.980 hechos; 6,9 nats con emparejamiento por frecuencia de claves n-gram | `popqa_confirmation_summary.json`, `popqa_control_summary.json`, `popqa_linear_confirmation_summary.json`, `ngram_frequency_summary.json` |
| Texto web (1.804 documentos) | Las entidades dependen 0,22 nats por token más que tramos emparejados, pero el 73% del efecto total recae en palabras ordinarias | `natural_text_confirmation_summary.json`, `natural_text_full_context_summary.json` |
| Lectura directa de hechos | Falla; el steering funciona pero sobre todo a través de los expertos, y el embedding de tokens se comporta igual | `fact_store_test_summary.json`, `fact_store_layers_test_summary.json` |
| Replicación en LongCat-Flash-Lite | La dependencia específica de entidades se repite (6,2 nats en el sujeto frente a 0,7 justo antes); no aparece una capa destacada equivalente a la 14 | `longcat_confirmation_summary.json`, `longcat_mlp_side_summary.json`, `longcat_popqa_layers_summary.json` |

Los intervalos de confianza del 95% son bootstrap agrupados por relación; la model card no incluye sus valores numéricos en el texto disponible.

## Requisitos de hardware

- El repositorio no requiere GPU: no contiene pesos ni inferencia, solo código, resultados y datos (0,2 GB).
- Para ejecutar los scripts de intervención sobre Qwen4-35B-A3B haría falta el modelo completo, cuyos requisitos no se documentan en la información disponible.
- Como referencia del modelo estudiado (35B totales, 3B activos), la inferencia en precisión completa exigiría del orden de 70 GB de VRAM, y en cuantización de 4 bits alrededor de 20-25 GB; son estimaciones a partir del tamaño de parámetros, no datos publicados en el repositorio.
- Opciones de despliegue del modelo estudiado (vLLM, llama.cpp, Ollama, TGI): no disponibles en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | iamrahulreddy/qwen4-ngram-memory | Qwen4-35B-A3B (modelo estudiado) | LongCat-Flash-Lite (replicación) |
|---|---|---|---|
| Tipo | Repositorio de estudio de interpretabilidad | Modelo de lenguaje MoE | Modelo de lenguaje con memoria n-gram en el embedding de entrada |
| Parámetros | No aplica (0,2 GB de artefactos) | 35B totales, 3B activos | No disponible |
| Memoria n-gram | Analizada, no incluida | Tabla de ~160M vectores, 20,5B parámetros, capa 1 | Integrada en el embedding de entrada |
| Contexto | No disponible | No disponible | No disponible |
| Licencia | MIT y CC-BY-4.0 | No disponible | No disponible |
| Pesos incluidos | No | Fuera de este repositorio | Fuera de este repositorio |
| Uso previsto | Replicar y auditar el estudio | Inferencia (no cubierta aquí) | Réplica de los tests principales |

## Limitaciones y advertencias

- No es un modelo desplegable: no hay pesos, pipeline ni demo; no puede usarse para generación, código ni atención al cliente.
- Los resultados son específicos del sujeto analizado: la dependencia de entidades se replica en LongCat-Flash-Lite, pero el protagonismo de la capa 14 no, lo que limita la generalización del hallazgo principal.
- La prueba 3 es parcial: el aumento de 0,51 logits es el máximo de las capas 2-24, pero 0,137 de la brecha queda por debajo del umbral preinscrito de 0,15; la regla de la prueba 2 sobre capas 2-24 resultó ambigua.
- El efecto de la memoria no es exclusivo de entidades: en texto web, el 73% del efecto total recae en palabras ordinarias.
- La lectura directa de hechos desde la memoria falla, de modo que no puede tratarse la tabla como un almacén consultable.
- El paper está en preparación y no se enlaza todavía; las cifras deben citarse desde los ficheros de resultados, no desde una publicación revisada.
- La licencia combina MIT y CC-BY-4.0 con la etiqueta "other"; conviene revisar `LICENSE.md` antes de reutilizar código, datos o figuras, especialmente en productos comerciales.
- Solo se documenta inglés; no hay evidencia sobre otros idiomas.
- El repositorio se creó y actualizó en diciembre de 2026, con 0 descargas y 0 likes: no hay validación externa de la comunidad.
- Los requisitos de hardware, la cuantización y el contexto del modelo estudiado no están documentados en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/iamrahulreddy/qwen4-ngram-memory
- Modelo estudiado, Qwen4-35B-A3B: no disponible en la información proporcionada
- Modelo de replicación, LongCat-Flash-Lite: https://huggingface.co/meituan-longcat/LongCat-Flash-Lite
- Paper: en preparación, sin enlace disponible
- Conjuntos de datos citados: CounterFact, PopQA y FineWeb-Edu (sin enlaces en la información proporcionada)
