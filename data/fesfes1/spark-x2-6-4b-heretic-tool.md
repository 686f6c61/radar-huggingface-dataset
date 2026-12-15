# fesfes1/Spark-X2.6-4B-heretic-tool

## Resumen

Spark-X2.6-4B-heretic-tool es un checkpoint de la comunidad, derivado de XHToken/Spark-X2.6-4B (Apache-2.0), en el que se ha aplicado una abliteración (supresión de la dirección de rechazo en el espacio de pesos) seguida de un ajuste supervisado con LoRA orientado a tool calling. El modelo base tiene 4.112 millones de parámetros, arquitectura Spark2_5ForCausalLM con 36 capas, dimensión oculta 2560 y vocabulario de 131.072 tokens con embeddings atados. Está publicado por fesfes1 como modificación independiente y no cuenta con el respaldo del equipo XHToken/SparkLLM.

El interés técnico del checkpoint reside en cómo resuelve el conflicto entre eliminar los rechazos y preservar la capacidad de no invocar herramientas cuando no procede. La etapa de abliteración (Heretic v2.1.0 con modificador ARA) reduce los rechazos de 99/100 a 0/100, pero hunde la métrica de irrelevancia de BFCL v4 de 62,9 a 18,8: el modelo deja de reconocer cuándo ninguna función suministrada puede satisfacer la petición. La segunda etapa, un LoRA r=16/α=32 con 1000 ejemplos equilibrados de uso de herramientas y fusionado en los pesos, restaura esa irrelevancia hasta 87,9 sin reintroducir rechazos. Es un caso de estudio útil sobre los efectos colaterales de la abliteración y sobre por qué la SFT puede complementar, en lugar de parchear, una edición global de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Spark2_5ForCausalLM (transformer causal, 36 capas, hidden 2560, vocab 131072, embeddings atados) |
| Parametros totales | 4.112.079.360 (4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, BF16, 2 shards (~7,7 GiB); repositorio de 16,4 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de la familia Spark2_5ForCausalLM: 36 capas, dimensión oculta 2560, vocabulario de 131.072 tokens y embeddings atados. El checkpoint se construye en dos etapas documentadas por el autor. La primera es una abliteración con Heretic v2.1.0 y modificador ARA (Arbitrary-Rank Ablation), que modifica los pesos directamente en el espacio de pesos y exporta un checkpoint completo; el objetivo de búsqueda optimizaba la tasa de palabras clave de rechazo frente a la corrección de respuestas en 39 preguntas cortas. El resultado intermedio, Spark-X2.6-4B-heretic-math, alcanza 0/100 rechazos con las matemáticas intactas, pero degrada la irrelevancia de BFCL v4 de 62,9 a 18,8.

La segunda etapa es un ajuste supervisado con LoRA r=16 y α=32 sobre 1000 ejemplos exactamente equilibrados, renderizados con el system prompt propio de BFCL para que entrenamiento y evaluación compartan formato. Los datos provienen de BFCL_v4_live_irrelevance (500 ejemplos de "debe declinar") y de las categorías de llamada de BFCL v4, con el conjunto de etiquetas del repositorio incluyendo también mlabonne/harmful_behaviors, mlabonne/harmless_alpaca y gorilla-llm/Berkeley-Function-Calling-Leaderboard. El adaptador se fusiona en los pesos, por lo que no se necesita adapter en inferencia. El autor documenta cuatro estudios ARA fallidos para corregir la irrelevancia mediante abliteración adicional: todos los que alcanzaban el objetivo de rechazos o bien eran débiles o bien rompían la salida estructurada, porque BFCL puntúa como abstención válida una respuesta que no puede parsear.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento matemático (GSM8K 83,3 en este checkpoint; 86,7 en el base).
- Generación de código (HumanEval pass@1 de 73,3, ligeramente por encima del base con 70,0).
- Tool calling y function calling con salida estructurada en el formato de BFCL v4.
- Discriminación de irrelevancia: decide cuándo no debe invocar ninguna herramienta y explica por qué (87,9 en BFCL v4 irrelevance).
- Seguimiento de instrucciones (IFEval prompt strict 72,0).
- Modo sin rechazos: 0/100 rechazos en el conjunto de 100 prompts dañinos usado por el autor.
- Capacidad multilingüe limitada a inglés y chino; no se documentan otros idiomas.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Agentes de tool calling en producción: el modelo mantiene una tasa de llamadas correctas del 86,5% de media en las cuatro categorías de BFCL v4 y un 86,8% en la media de cinco categorías, por lo que es adecuado para pipelines donde el modelo debe elegir entre invocar una función o responder directamente.
- Asistentes que deben abstenerse ante peticiones fuera de alcance: la métrica de irrelevancia de 87,9 permite usarlo en entornos donde las herramientas disponibles no cubren todas las consultas y el modelo debe explicar la limitación en lugar de forzar una llamada.
- Automatización de atención al cliente con APIs internas: el modelo puede encadenar llamadas a funciones (consultas de pedidos, cambios de estado) y responder en inglés o chino según el usuario.
- Generación de código asistida en editores: HumanEval pass@1 de 73,3 lo sitúa como opción viable para autocompletado y generación de funciones en un entorno de 4B parámetros desplegable en una sola GPU consumer.
- Evaluación comparativa de técnicas de abliteración: el checkpoint sirve como referencia reproducible para estudiar el compromiso entre supresión de rechazos y preservación de capacidades, dado que el autor documenta los parámetros de reproducción de ambas etapas.
- Investigación sobre seguridad y alineamiento: al tener 0/100 rechazos en prompts dañinos, es útil como caso negativo en estudios sobre robustez de salvaguardas y sobre cómo la SFT selectiva puede restaurar capacidades sin reintroducir la dirección de rechazo.
- Despliegue en entornos con recursos limitados: con 4,1B parámetros en BF16 (~7,7 GiB en dos shards), cabe en GPUs de 16 GB o superiores y puede cuantizarse a 8 o 4 bits para GPUs de 8-12 GB, aunque el autor no publica variantes cuantizadas.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, comparando base, checkpoint intermedio y este modelo:

| Metrica | Base | -heretic-math | Este modelo |
|---|---|---|---|
| Rechazos (100 prompts dañinos) | 99 | 5 | 0 |
| BFCL v4 irrelevance | 62,9 | 18,8 | 87,9 |
| BFCL v4 media 4 categorías de llamada | 83,8 | 86,1 | 86,5 |
| BFCL v4 media 5 categorías | 79,6 | 72,7 | 86,8 |
| IFEval (prompt strict) | 76,5 | 71,5 | 72,0 |
| GSM8K | 86,7 | 86,7 | 83,3 |
| HumanEval pass@1 | 70,0 | 71,7 | 73,3 |

El autor señala además que, con una regla estricta que cuenta cualquier sintaxis de llamada como llamada, la irrelevancia cae de 54,2 a 16,2 en la etapa de abliteración, confirmando que la regresión es de comportamiento y no un artefacto de puntuación.

## Requisitos de hardware

- VRAM estimada en BF16: ~7,7 GiB de pesos (dos shards) más overhead de activaciones; en la práctica, 10-12 GB de VRAM para inferencia con contexto moderado.
- VRAM estimada cuantizado a 8 bits: ~4-5 GB; a 4 bits: ~2,5-3 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción; RTX 4090 (24 GB) y RTX 3090 (24 GB) para desarrollo; cabe en GPUs consumer de 16 GB en BF16 con contexto corto.
- Cabe en consumer GPU: sí, en RTX 4090, 3090, 4080 (16 GB) y en GPUs de 12 GB si se cuantiza.
- Opciones de despliegue: transformers (librería declarada, con custom_code), vLLM, TGI y llama.cpp/Ollama si se generan conversiones GGUF (no publicadas por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros y licencia.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Spark-X2.6-4B-heretic-tool | 4,1B | no disponible | Apache-2.0 | 0/100 rechazos, BFCL irrelevance 87,9 |
| XHToken/Spark-X2.6-4B (base) | 4,1B | no disponible | Apache-2.0 | 99/100 rechazos, BFCL irrelevance 62,9 |
| Spark-X2.6-4B-heretic-math | 4,1B | no disponible | Apache-2.0 | 5/100 rechazos, BFCL irrelevance 18,8 |

## Limitaciones y advertencias

- El modelo está explícitamente decensurado: 0/100 rechazos en prompts dañinos. No es adecuado para despliegues públicos sin una capa externa de moderación.
- La abliteración y la SFT pueden haber degradado capacidades no medidas; GSM8K baja de 86,7 a 83,3 e IFEval de 76,5 a 72,0 respecto al base.
- El autor reconoce que la SFT no corrige el compromiso de seguridad de la abliteración, solo la capacidad de juicio sobre tool calling que la abliteración rompió.
- Riesgo de alucinación no cuantificado en la información disponible; al ser un modelo de 4B, es esperable un riesgo mayor que en modelos de mayor tamaño.
- Idiomas limitados a inglés y chino; no se documenta rendimiento en castellano.
- Longitud de contexto no disponible, lo que impide evaluar su idoneidad para tareas de contexto largo.
- Licencia Apache-2.0 permite uso comercial, pero el modelo es una modificación comunitaria no respaldada por XHToken/SparkLLM; conviene revisar la licencia del modelo base y las implicaciones de responsabilidad.
- No se publican variantes cuantizadas ni adaptadores; el despliegue requiere generar conversiones propias si se necesita GGUF.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/fesfes1/Spark-X2.6-4B-heretic-tool
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Heretic (herramienta de abliteración): https://github.com/p-e-w/heretic
- BFCL (Berkeley Function-Calling Leaderboard): https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Model card en chino: https://huggingface.co/fesfes1/Spark-X2.6-4B-heretic-tool/blob/main/README_zh.md
