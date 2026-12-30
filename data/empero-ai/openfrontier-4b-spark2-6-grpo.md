# empero-ai/OpenFrontier-4B-Spark2.6-GRPO

## Resumen

OpenFrontier-4B-Spark2.6-GRPO es un modelo de lenguaje causal de 4.112 millones de parametros desarrollado por Empero, obtenido mediante ajuste fino completo (SFT, DPO y GRPO offline) sobre el modelo base FrostWolfAI/Spark-X2.6-4B-abliterated, que a su vez deriva de XHToken/Spark-X2.6-4B. El modelo se entrena con el dataset de razonamiento OpenFrontier-10K, publicado el 23 de diciembre de 2026 y que alcanzo 557 likes y 3.040 descargas en Hugging Face en tres dias.

La relevancia de esta ficha es doble: por un lado, documenta un modelo de 4B con contexto nativo de 1.048.576 tokens; por otro, constituye un caso de estudio sobre el efecto real de entrenar con un dataset viral. El propio autor reporta que el recetario completo degrada el rendimiento en matematicas respecto al modelo fuente (78 de 128 problemas correctos en MATH-500 frente a 101 del modelo fuente, con p < 0,001) y recomienda usar el checkpoint SFT o directamente el modelo original para tareas matematicas.

Se distribuye en formato safetensors bf16 (8,2 GB de repositorio) bajo licencia empero-research-license-1.0, requiere `trust_remote_code=True` para cargarse y dispone de versiones GGUF en repositorios hermanos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje causal (transformer, codigo personalizado `modeling_spark.py`) |
| Parametros totales | 4.112.079.360 (4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens nativos; respuestas probadas hasta 8.192 tokens |
| Tipos de cuantizacion | bf16 safetensors; versiones GGUF publicadas en repositorios hermanos |
| Idiomas soportados | ingles (en) |
| Licencia | empero-research-license-1.0 (etiqueta `other`) |
| Formato de pesos | safetensors (bf16) y GGUF en repositorio hermano |

Otros datos de interes: pipeline `text-generation`, libreria `transformers`, modelo base FrostWolfAI/Spark-X2.6-4B-abliterated (revision `505257b7969e`), modelo original XHToken/Spark-X2.6-4B, dataset aimar00/OpenFrontier-10K, 77 descargas y 0 likes en el momento de la consulta (creado el 26 de diciembre de 2026).

## Arquitectura y entrenamiento

El modelo es un transformer causal de 4B parametros con una ventana de contexto nativa de 1.048.576 tokens. El repositorio incluye un `modeling_spark.py` propio con un parche de cinco lineas: con transformers 5.27 el codigo original descarta la cache de generacion e imprime basura, por lo que la carga exige `trust_remote_code=True`. El punto de partida es un checkpoint "abliterated" (con los rechazos eliminados) de Spark-X2.6-4B, y Empero no anadio entrenamiento de seguridad.

El ajuste fino es completo (no se usan adaptadores) y sigue tres etapas sobre OpenFrontier-10K: SFT, DPO y GRPO offline. La SFT utilizo 1.733 ejemplos con 30 reservados para evaluacion, filtrando unicamente las filas que muestran el razonamiento completo. Segun el analisis del autor, la model card del dataset afirma que el 97,4% de las filas contienen una traza completa, pero su regla solo lo confirma en 1.763 de 10.051 filas (17,5%): las filas generadas por modelos Claude (73% del dataset) incluyen notas de progreso sin el desarrollo intermedio, con solo un 40-47% del contenido visible frente al ~74% de una fila completamente visible. Tras DPO, el modelo prefiere la respuesta mejor en 35 de 45 pares reservados, con una perdida DPO de 0,698 (0,693 equivale a no efecto). No se detalla el numero de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto conversacional en ingles con soporte de razonamiento multi-paso (traza visible antes de la respuesta final).
- Razonamiento matematico, aunque degradado respecto al modelo fuente segun las mediciones del autor.
- Fine-tuning de instrucciones mediante SFT, DPO y GRPO offline sobre un dataset de razonamiento.
- Capacidad de contexto extremo: 1.048.576 tokens nativos, con respuestas probadas hasta 8.192 tokens.
- Los rechazos fueron eliminados en el modelo base (abliterated) y no se anadio entrenamiento de seguridad posterior.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Estudio de replicabilidad de datasets virales: el modelo permite reproducir el recetario recomendado por OpenFrontier-10K y comparar su efecto frente al modelo fuente en MATH-500 con el mismo conjunto de 128 problemas y la misma configuracion de muestreo.
- Investigacion sobre calidad de trazas de razonamiento: serviria como objeto de analisis para medir como un dataset con trazas parcialmente visibles (solo el 17,5% de filas completas segun la regla del autor) afecta al estilo de pensamiento y a la longitud de las respuestas.
- Experimentos controlados de post-entrenamiento: los checkpoints SFT, DPO y GRPO publicados por separado permiten aislar la contribucion de cada etapa (85, 84 y 78 aciertos de 128 respectivamente) sin reentrenar desde cero.
- Evaluacion de tecnicas de cuantizacion: al existir versiones GGUF, el modelo es adecuado para comparar fidelidad bf16 frente a cuantizaciones de menor precision en un modelo de 4B.
- Banco de pruebas de seguridad y alineacion: al tratarse de un modelo abliterated sin entrenamiento de seguridad, resulta util como linea base para investigar tasas de rechazo y comportamiento ante peticiones sensibles.
- Prototipado academico de modelos de contexto largo: para experimentos que necesiten ventanas de cientos de miles de tokens en un modelo pequeno y de licencia restringida a investigacion.

## Benchmarks y rendimiento

Mediciones del autor sobre 128 problemas de MATH-500, una muestra por problema, limite de 8.192 tokens, con `temperature=0.6, top_p=0.95, top_k=50`:

| Checkpoint | Correctos | Finalizados | Correctos al finalizar | Tokens medianos |
|---|---:|---:|---:|---:|
| Modelo fuente | 101 | 108 | 94% | 798 |
| OpenFrontier-4B-Spark2.6-SFT | 85 | 115 | 74% | 650 |
| OpenFrontier-4B-Spark2.6-DPO | 84 | 110 | 76% | 655 |
| OpenFrontier-4B-Spark2.6-GRPO (este) | 78 | 108 | 72% | 620 |
| Dataset completo, tras SFT (no publicado) | 54 | 120 | 45% | 244 |
| Dataset completo, tras DPO (no publicado) | 62 | 121 | 51% | 234 |
| Dataset completo, tras GRPO (no publicado) | 61 | 122 | 50% | 233 |
| Modelo fuente, ajustes recomendados por sus autores | 106 | 111 | 95% | 882 |
| OpenFrontier-4B-Spark2.6-SFT, mismos ajustes | 72 | 117 | 62% | 607 |

Diferencia fuente frente a GRPO: 101 contra 78 (p < 0,001); con los ajustes recomendados por los autores del modelo original (`temperature=1.0, top_p=0.95`, sin limite de top-k), 106 contra 85 (p < 0,001). Un epoch sobre el dataset completo bajo la puntuacion de 101 a 54 de 128 (p < 0,001). No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8-10 GB considerando pesos (4,11B parametros) y cache KV; con cuantizacion GGUF de 4 bits se puede reducir a unos 3-4 GB, aunque no se publican estimaciones oficiales.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cabria en GPUs de consumo con 8-12 GB de VRAM en bf16 y en 6-8 GB con cuantizacion.
- Caben en GPU de consumo: si, en gamas tipo RTX 3060 12 GB, RTX 4070/4080 o superiores en bf16; en 8 GB o menos solo con cuantizacion.
- Opciones de despliegue: el repositorio esta en formato transformers (requiere `trust_remote_code=True` y el `modeling_spark.py` incluido); hay versiones GGUF, lo que habilita llama.cpp y Ollama. No se documenta compatibilidad verificada con vLLM o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 (128 problemas) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| OpenFrontier-4B-Spark2.6-GRPO | 4,11B | 1.048.576 | 78 | empero-research-license-1.0 | safetensors + GGUF |
| OpenFrontier-4B-Spark2.6-SFT | 4,11B | 1.048.576 | 85 | empero-research-license-1.0 | safetensors + GGUF |
| FrostWolfAI/Spark-X2.6-4B-abliterated (fuente) | 4B | no disponible | 101 (106 con ajustes recomendados) | no disponible | Hugging Face |
| XHToken/Spark-X2.6-4B (original) | 4B | no disponible | no disponible | no disponible | Hugging Face |
| OpenFrontier-4B-Spark2.6-DPO | 4,11B | 1.048.576 | 84 | empero-research-license-1.0 | safetensors + GGUF |

No se dispone de datos de modelos comparables externos a la familia en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento matematico degradado: el recetario aplicado empeora el resultado en cada etapa (101 -> 85 en SFT -> 84 en DPO -> 78 en GRPO); el propio autor recomienda usar el modelo fuente para matematicas.
- Es una publicacion de investigacion: el modelo base esta abliterated (rechazos eliminados) y no se anadio entrenamiento de seguridad; no debe desplegarse sin evaluacion y salvaguardas propias.
- Riesgo de alucinacion alto en dominios factuales: no se documenta ninguna evaluacion de veracidad y las trazas de razonamiento truncadas ensenadas por el dataset pueden fomentar respuestas precipitadas.
- Solo ingles: el unico idioma declarado es `en`; no hay datos sobre comportamiento multilingue.
- Contexto largo sin validacion: se declaran 1.048.576 tokens nativos, pero las evaluaciones solo cubren respuestas de hasta 8.192 tokens, sin pruebas publicadas de recuperacion en ventanas largas.
- Licencia restrictiva: la empero-research-license-1.0 esta etiquetada como `other` y el texto completo no aparece en la informacion disponible; debe revisarse antes de cualquier uso comercial.
- Dependencia de codigo personalizado: la carga requiere `trust_remote_code=True` y el parche de cinco lineas en `modeling_spark.py` para funcionar con transformers 5.27; sin el, la cache de generacion se descarta y la salida es basura.
- Contaminacion del dataset: SWE-bench_Verified figura entre las fuentes de prompts (296 filas), por lo que no debe usarse para evaluar modelos entrenados con este dataset; tres problemas de MATH-500 comparten una secuencia de 13 palabras con prompts del dataset completo.
- Sin control experimental para la seleccion de ejemplos en este modelo: el autor no puede determinar si la mejora del filtrado se debe a la seleccion o a un entrenamiento mas corto.
- Adopcion muy baja: 77 descargas y 0 likes; es un checkpoint recien creado (26 de diciembre de 2026) sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-GRPO
- Version GGUF: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-GRPO-GGUF
- Checkpoint SFT: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-SFT
- Checkpoint SFT GGUF: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-SFT-GGUF
- Checkpoint DPO: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-DPO
- Checkpoint DPO GGUF: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-DPO-GGUF
- Dataset: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- Modelo base (abliterated): https://huggingface.co/FrostWolfAI/Spark-X2.6-4B-abliterated
- Modelo original: https://huggingface.co/XHToken/Spark-X2.6-4B
- Desarrollador: https://empero.org
- Licencia: LICENSE en el repositorio de Hugging Face (texto no disponible en la informacion proporcionada)
