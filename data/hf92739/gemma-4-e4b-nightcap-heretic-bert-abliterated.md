# hf92739/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated

## Resumen

Este modelo es una variante "abliterated" (con la capa de rechazo eliminada mediante ablación de direcciones en el espacio de activaciones) de `andyoneal/Gemma-4-E4B-Nightcap`, un fine-tune de la familia Gemma 4 en su variante E4B. Lo publica el usuario `hf92739` y se ha generado con la herramienta Heretic v2.2.0.dev0 aplicando una técnica de ablación de rango arbitrario (Arbitrary-Rank Ablation, ARA) sobre las capas 21 a 37 del modelo base.

El objetivo declarado es reducir drásticamente las negativas del modelo (refusals) ante peticiones consideradas dañinas, manteniendo al mismo tiempo el comportamiento general del modelo original. Según la model card, el número de rechazos medidos por clasificador pasa de 99/100 en el original a 0/100 en esta versión, con una divergencia KL de 0,0093, lo que sugiere una alteración moderada de la distribución de salida.

El interés práctico de esta ficha es limitado: el repositorio tiene 0 descargas y 0 "likes", no incluye información sobre idiomas ni pipeline, y el modelo base es a su vez un fine-tune de terceros. Se trata, por tanto, de un experimento de investigación más que de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E4B); detalles exactos no disponibles |
| Parametros totales | No disponible (el recuento de parámetros no está verificado en el repositorio) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | Gemma (términos de la licencia Gemma de Google) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 16,1 GB |
| Modelo base | andyoneal/Gemma-4-E4B-Nightcap |
| Metodo de ablacion | Heretic v2.2.0.dev0, Arbitrary-Rank Ablation (ARA) |

Parámetros ARA declarados en la model card:

| Parametro | Valor |
|---|---|
| start_layer_index | 21 |
| end_layer_index | 37 |
| preserve_good_behavior_weight | 0,7282 |
| steer_bad_behavior_weight | 0,0001 |
| overcorrect_relative_weight | 0,8640 |
| neighbor_count | 2 |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la familia Gemma 4 en su variante E4B, es decir, un transformer denso (o de arquitectura Gemma 4, sin que la información disponible permita confirmar si incorpora componentes MoE o híbridos). No se dispone de datos sobre el número de capas, dimensión de los estados ocultos, cabezas de atención ni longitud de contexto del modelo base.

El proceso de creación de esta variante no es un entrenamiento clásico, sino una ablación post-entrenamiento. Heretic identifica direcciones en el espacio de activaciones asociadas al comportamiento de rechazo y las elimina o atenúa mediante una proyección de rango arbitrario aplicada entre las capas 21 y 37. Los pesos `preserve_good_behavior_weight` (0,7282), `steer_bad_behavior_weight` (0,0001) y `overcorrect_relative_weight` (0,8640) controlan el equilibrio entre suprimir el rechazo y preservar el comportamiento deseado. Los datasets citados (`mlabonne/harmful_behaviors`, `mlabonne/harmless_alpaca`, `heretic-org/Semantic-Harmful`, `heretic-org/Semantic-Harmless`) se emplean presumiblemente para calibrar las direcciones de ablación y evaluar el resultado, no para un fine-tune adicional.

No se documenta si el modelo base `andyoneal/Gemma-4-E4B-Nightcap` recibió RLHF, DPO u otro tipo de alineamiento, ni el volumen de tokens de entrenamiento.

## Capacidades

- Generación de texto en el estilo y capacidades heredadas del modelo base Gemma 4 E4B; no se detallan capacidades específicas.
- Se espera que conserve las capacidades del modelo base (razonamiento, código, matemáticas, multilingüismo), pero no hay evaluación publicada que lo confirme.
- Reducción drástica de rechazos: 0/100 según el clasificador de la model card, frente a 99/100 del original.
- No se documenta soporte de tool calling, function calling ni modo agente.
- No se documenta modo de razonamiento explícito (etiquetas think) ni capacidades de visión o audio.
- No se documenta comportamiento multilingüe específico.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo sirve como caso de estudio para medir el efecto de la ablación de direcciones de rechazo sobre el comportamiento del modelo, comparando las métricas de refusals y KL divergence frente al original.
- Evaluación de robustez de clasificadores de seguridad: al producir 0/100 rechazos, puede emplearse como entrada adversaria para probar la eficacia de filtros y clasificadores de contenido en pipelines de moderación.
- Experimentos de interpretabilidad: las capas 21 a 37 identificadas como rango de ablación permiten estudiar qué representaciones internas codifican el comportamiento de rechazo en la familia Gemma 4.
- Generación de texto sin restricciones en entornos de investigación controlados: útil para estudiar la distribución de salidas del modelo cuando se elimina la capa de negativa, siempre dentro de un marco ético y legal.
- Benchmarking de técnicas de ablación: comparar ARA con otras técnicas (por ejemplo, abliteration clásica de rango 1) usando este modelo como referencia reproducible.
- No se recomienda su uso en aplicaciones de cara al usuario, atención al cliente ni generación de código en producción, dado que no hay evaluaciones de calidad ni de seguridad publicadas.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original (andyoneal/Gemma-4-E4B-Nightcap) |
|---|---|---|
| Refusals (clasificador) | 0/100 | 99/100 |
| KL divergence | 0,0093 | 0 (por definición) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio es de 16,1 GB en safetensors, lo que sugiere pesos en precisión alta (probablemente bf16 o fp16) para un modelo de varios miles de millones de parámetros, pero no se confirma el número de parámetros ni la VRAM necesaria.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no confirmado; si los pesos son de ~8B en bf16, cabrían en GPUs de 24 GB (RTX 3090/4090) solo con cuantización, pero este dato no está verificado.
- Opciones de despliegue: no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI. Al publicarse solo en safetensors, sería necesario convertirlo a GGUF para su uso con llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusals | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hf92739/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated | No disponible | No disponible | 0/100 | Gemma | Hugging Face, 0 descargas |
| andyoneal/Gemma-4-E4B-Nightcap | No disponible | No disponible | 99/100 | Gemma (heredada) | Hugging Face |
| Otras variantes abliterated de Gemma | No disponible | No disponible | No disponible | Gemma | No disponible |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría (mismo tamaño o misma tarea de ablación).

## Limitaciones y advertencias

- La ablación elimina la capa de rechazo, por lo que el modelo puede generar contenido dañino, ilegal o inseguro sin negarse; su uso en producción con usuarios finales es desaconsejado.
- La divergencia KL de 0,0093 indica que la distribución de salida se altera de forma no trivial; pueden aparecer degradaciones en tareas generales no medidas.
- No hay evaluaciones de calidad, seguridad ni sesgos publicadas más allá de la métrica de refusals.
- La licencia Gemma impone restricciones de uso (política de uso prohibido de Google); es necesario revisar los términos antes de cualquier uso comercial.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado ni idiomas especificados; la reproducibilidad y el mantenimiento no están garantizados.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño ni la VRAM a partir de él.
- El modelo base es un fine-tune de terceros (`andyoneal/Gemma-4-E4B-Nightcap`) cuyas características y calidad no están documentadas en la información disponible.
- No se documentan limitaciones de contexto ni de idioma, pero tampoco se confirman capacidades multilingües.

## Enlaces

- Hugging Face: https://huggingface.co/hf92739/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated
- Modelo base: https://huggingface.co/andyoneal/Gemma-4-E4B-Nightcap
- Heretic (herramienta de ablación): https://heretic-project.org
- Dataset mlabonne/harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset mlabonne/harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset heretic-org/Semantic-Harmful: https://huggingface.co/datasets/heretic-org/Semantic-Harmful
- Dataset heretic-org/Semantic-Harmless: https://huggingface.co/datasets/heretic-org/Semantic-Harmless
