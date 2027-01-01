# alea-institute/alea-qwen35-1b-foundations-v2-125b

## Resumen

ALEA Qwen 3.5 1.07B Foundations v2 (125B) es un checkpoint de preentrenamiento de tipo Mixture of Experts (MoE) desarrollado por Alea Institute. El modelo parte de una arquitectura híbrida Qwen 3.5 con capas GatedDeltaNet y atención completa, con 1.071.972.288 parámetros totales y 364.183.488 parámetros activos. Se trata de un experimento de investigación publicado en Hugging Face con los tags `pretraining` y `experimental`, por lo que su orientación es el estudio de dinámicas de entrenamiento más que el uso directo en producción.

El checkpoint corresponde a la actualización número 40.000 tras 7.020.897.206 tokens renderizados, entrenado sobre el currículo "smoothstep" del dataset ALEA Foundations v2 (125B). Incorpora tokens especiales nativos SW64K y un vocabulario de 65.536 entradas con embeddings no atados (untied), lo que lo hace interesante para investigar el comportamiento de modelos MoE de escala reducida con ventanas de contexto largas y especialización experta.

Su relevancia actual radica en que ofrece un punto de partida abierto para replicar o auditar técnicas de enrutamiento sin pérdida auxiliar (auxiliary-free router bias balancing) y arquitecturas híbridas lineales-densas aplicadas a modelos de ~1B parámetros activos. No obstante, la ausencia de licencia explícita, de idiomas documentados y de benchmarks publicados limita seriamente su uso fuera de entornos de investigación controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: `[3x GatedDeltaNet, 1x FullAttn] x 4` (16 capas), ancho 1.280, 32 expertos enrutados top-2 (`ff=384`) + experto compartido (`ff=768`) |
| Parametros totales | 1.071.972.288 |
| Parametros activos | 364.183.488 |
| Longitud de contexto | No disponible (los tokens SW64K incluyen etiquetas de chat, pero la ventana máxima no está documentada) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan versiones GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería `transformers`) |
| Vocabulario | 65.536 tokens (SW64K, embeddings untied) |
| Librería | `transformers` (nota de carga probada con `transformers 5.27.1`) |
| Pipeline | `text-generation` |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido de 16 capas que alterna bloques GatedDeltaNet (atención linear con compuertas) y bloques de atención completa en proporción 3:1, repetidos cuatro veces (`[3x GatedDeltaNet, 1x FullAttn] x 4`). El componente MoE consta de 32 expertos enrutados con top-2 activación y una dimensión de feed-forward de 384 por experto, más un experto compartido con `ff=768`. El ancho del modelo es 1.280. El enrutamiento se entrena sin pérdida auxiliar, utilizando en su lugar un sesgo de router (*auxiliary-free router bias balancing*), técnica similar a la usada en arquitecturas MoE recientes para evitar colapso de expertos sin penalizar la pérdida principal.

El entrenamiento se realizó sobre el currículo "smoothstep" del dataset ALEA Foundations v2 (125B), en el checkpoint de la actualización 40.000, con 7.020.897.206 tokens renderizados. El vocabulario SW64K incluye tokens especiales nativos para etiquetas de control (`0=<|start|>`, `1=<|end|>`, `2=<|pad|>`, `7=<|eot|>`, `8=<|system|>`, `9=<|user|>`, `10=<|assistant|>`), lo que sugiere que el modelo ha sido expuesto a formatos conversacionales durante el preentrenamiento. No se documentan fases de instrucción, RLHF ni DPO. La model card publica dos hashes SHA-256 (manifest y tape) que permiten verificar la reproducibilidad del checkpoint y del schedule de entrenamiento.

## Capacidades

- Generación de texto autoregresiva en modo completado y conversacional (chat template con tokens SW64K).
- Razonamiento y conocimiento general limitados al estado de preentrenamiento (sin fine-tuning de instrucciones documentado).
- Capacidad multilingüe: no disponible (no se especifican idiomas).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.
- Control de parada mediante `eos_token_id=[7, 1]` para chat o `eos_token_id=1` para completado de documentos.
- Compatible con `endpoints_compatible`, lo que permite servirlo a través de la infraestructura de Hugging Face Inference Endpoints.

## Casos de uso

- Investigación sobre enrutamiento MoE: el modelo permite estudiar el comportamiento de un router entrenado con *auxiliary-free router bias balancing* en un MoE de 32 expertos top-2, comparando balanceo de carga y especialización con modelos similares de Qwen 3.5.
- Estudio de arquitecturas híbridas GatedDeltaNet + FullAttn: sirve como banco de pruebas para evaluar el trade-off entre atención linear y atención densa en modelos de ~1B activos.
- Replicación de currículos de entrenamiento: combinado con el dataset ALEA Foundations v2 y los hashes publicados del schedule, permite reproducir la trayectoria de entrenamiento hasta la actualización 40.000.
- Análisis de tokenizadores SW64K: útil para validar `PreTrainedTokenizerFast.from_pretrained` y la paridad del chat template frente a otros tokenizadores basados en Qwen.
- Experimentos de generación de texto en investigación comparativa: plausible para ablations donde la significancia estadística de benchmarks no sea crítica.
- Base para fine-tuning posterior: el checkpoint de preentrenamiento con tokens de chat y EOT nativos puede servir de punto de partida para SFT en estudios académicos, siempre que se resuelva la ambigüedad de licencia.
- Educación y divulgación técnica: sirve como ejemplo práctico de arquitectura MoE híbrida de código abierto para explicar conceptos de *expert routing* y atención linear.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye evaluación en MMLU, HumanEval, GSM8K ni otras baterías estándar. Los únicos números publicados son de naturaleza de entrenamiento: 7.020.897.206 tokens renderizados y la actualización número 40.000 del checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: el tamaño del repo es 17,2 GB, lo que es coherente con pesos en `float32` para los ~1,07B parámetros totales. En `bf16` (no se distribuye oficialmente) el checkpoint rondaría los 2,2 GB; en una cuantización aproximada de 4 bits podría situarse alrededor de 0,6-0,8 GB de pesos.
- GPU recomendadas: dado el tamaño reducido, cualquier GPU con al menos 8 GB (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090) puede ejecutar el modelo en cuantizaciones de bf16 o inferiores. En `float32` serían necesarios ~20 GB, lo que exige A100 40GB, H100 o GPUs profesionales con VRAM suficiente.
- Compatibilidad con GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4070 y similares, siempre que se use una precisión reducida.
- Opciones de despliegue: `transformers` (documentado), HF Inference Endpoints (tag `endpoints_compatible`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. La propia model card advierte que la carga se ha probado con `transformers 5.27.1` y requiere `PreTrainedTokenizerFast.from_pretrained`.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con 364M parámetros activos, el coste computacional por token es más cercano al de un modelo de ~360M denso que al de 1B activos, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Idiomas | Benchmark publicado |
|---|---|---|---|---|---|
| ALEA Qwen 3.5 1.07B Foundations v2 (125B) | 1,07B / 364M | No disponible | No disponible | No disponible | No |
| Qwen3-1.7B (Qwen Team) | ~1,7B densos | 32K (extensible) | Apache 2.0 | Multilingüe | Sí (MMLU, GPQA, etc.) |
| Qwen3-30B-A3B | ~30B / ~3B activos | 32K | Apache 2.0 | Multilingüe | Sí |
| SmolLM2-1.7B | ~1,7B densos | 8K | Apache 2.0 | Mayoritariamente inglés | Sí |

No se han encontrado modelos directamente comparables en la búsqueda web proporcionada: los resultados devuelven webs de muebles, contenido de matemáticas y videojuegos, sin relación con la familia Qwen 3.5 ni con Alea Institute. La fila comparativa con Qwen3 se incluye a título orientativo de la familia base; los datos de Qwen3 no provienen de la información proporcionada en esta búsqueda y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Licencia no disponible: sin una licencia explícita, el uso comercial y la redistribución no están autorizados de forma clara.
- Idiomas no disponibles: no se documenta cobertura lingüística, por lo que no se puede asumir calidad multilingüe.
- Checkpoint de preentrenamiento experimental: el modelo no ha pasado por fases de SFT, RLHF ni DPO documentadas; el riesgo de alucinación y de respuestas incoherentes es alto.
- Sin benchmarks publicados: imposible evaluar objetivamente su calidad frente a alternativas.
- Compatibilidad limitada: la model card indica que la carga se ha probado con `transformers 5.27.1`; otras versiones pueden fallar o cambiar el comportamiento del tokenizador SW64K.
- Requisito estricto de tokenizer: hay que usar `PreTrainedTokenizerFast.from_pretrained(repo_id)` para garantizar paridad de pre-tokenización y del chat template.
- Ventana de contexto no documentada: el usuario debe asumir riesgos en prompts largos sin conocer el máximo real.
- Uso en producción desaconsejado: el tag `experimental`, la ausencia de licencia y la falta de evaluación lo hacen adecuado solo para investigación.
- Sesgos: no se documenta análisis de sesgos; el dataset ALEA Foundations tampoco se describe en detalle en la información disponible.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/alea-institute/alea-qwen35-1b-foundations-v2-125b
- Dataset ALEA Foundations: https://huggingface.co/datasets/alea-institute/alea-foundations/tree/747b78e711e6dab6367ef55469c99da25ed3c1dd
- Hashes publicados: manifest SHA-256 `097d3b33408574ea057f52e404fd5fcb1cf569bc7f78debf974251eada1cb90c`, tape SHA-256 `f71c1b5ac3bd69f7e8658b9aaf76383973cf351dd653cfb3d9206e9af49c8b94`
- Los resultados de la búsqueda web proporcionada no contienen enlaces relevantes al modelo (redirigen a alem-office, mathalea y aleaonline, sin relación con IA).
