# Konayukiw/BTL-4-Compact-Abliterated-IQ2_XXS-GGUF

## Resumen

BTL-4-Compact-Abliterated-IQ2_XXS-GGUF es una cuantización en formato GGUF de 2 bits del modelo BTL-4-Compact, publicada por el usuario Konayukiw. Se trata de una variante "abliterated" en la que se han eliminado las direcciones de rechazo (refusal directions) del modelo base mediante una proyección de rango 2 aplicada sobre las activaciones del flujo residual, y posteriormente se ha recuantizado el checkpoint BF16 editado con la misma receta IQ2_XXS que el original.

El linaje del modelo es encadenado: deriva de BTL-4-Compact (Bad Theory Labs), que a su vez deriva de BTL-4, que deriva de Ornith-1.0-35B, que finalmente se basa en Qwen3.5-35B-A3B de Qwen. La arquitectura es un transformer MoE (`qwen35moe`) de 40 capas con 256 expertos y enrutamiento top-8 más un experto compartido, con 34.660.610.688 parámetros totales según los safetensors del modelo base.

La relevancia de esta ficha radica en que documenta un artefacto de cuantización extrema (2 bits) sobre un MoE de ~35B, con un conjunto de benchmarks comparativos frente al modelo base sin abliterar, lo que permite evaluar el coste real en calidad de la abliteración combinada con la cuantización agresiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen35moe`, transformer MoE, 40 capas, d_model 2.048, 256 expertos con enrutamiento top-8 más 1 experto compartido |
| Parametros totales | 34.660.610.688 |
| Parametros activos | no disponible (top-8 de 256 expertos más 1 compartido; el número exacto de parámetros activos no se especifica) |
| Longitud de contexto | 32.768 tokens en la configuración de servicio recomendada; el harness de evaluación usó 36.864 tokens con 2 slots |
| Tipos de cuantizacion | IQ2_XXS para expertos enrutados; Q4_K / Q6_K para tensores no-expertos; F32 para routers, normas y tensores estructurales SSM |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero `BTL-4-Compact-Abliterated-IQ2_XXS.gguf`, 9.967.966.272 bytes, 9,97 GB) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) con arquitectura `qwen35moe` de 40 capas, dimensión de modelo 2.048, 256 expertos con enrutamiento top-8 y un experto compartido adicional. La model card menciona tensores estructurales SSM, lo que sugiere un diseño híbrido que combina atención con mecanismos de espacio de estados, aunque no se detalla la proporción ni la disposición exacta de cada tipo de capa.

El proceso de abliteración estimó direcciones de rechazo a partir de activaciones BF16 de BTL-4 y las eliminó de cada escritor del flujo residual en el índice interpolado 20,402411269639654 entre las capas 20 y 21. Se usan dos direcciones de rango 1, `off_avg` y `on_last`, que forman una proyección de rango 2 Q. La edición es `W' = W - w Q Q^T W` con `w = 1`, y también se edita el embedding de tokens `token_embd.weight` con `embed_weight = 1.0`. La especificación final es `e4_embed_w1`. La edición afecta a 121 de 733 tensores: 40 proyecciones de salida de mixer (atención o SSM, una por capa), 40 proyecciones down de expertos enrutados, 40 proyecciones down de expertos compartidos y el embedding de tokens. Los otros 612 tensores son idénticos byte a byte al modelo COMPACT.

El checkpoint BF16 editado se recuantizó con la misma receta IQ2_XXS para expertos y Q4_K/Q6_K para no-expertos que el modelo base. Existe una desviación conocida: la imatrix difiere para los 121 tensores recuantizados, ya que COMPACT registra una imatrix privada de 120 chunks y este modelo usó la imatrix pública `badtheorylabs_BTL-4-imatrix.gguf` de 802 chunks. No se detalla la composición del dataset de entrenamiento original ni si hubo RLHF/DPO en las etapas previas del linaje.

## Capacidades

- Generación de texto conversacional multi-turno, con separación de razonamiento y contenido mediante etiquetas think (el formato `deepseek` en llama.cpp coloca el razonamiento en `reasoning_content`).
- Razonamiento con modo de pensamiento explícito: la model card reporta medias de 2.744,6 y 2.771,3 tokens de pensamiento en MMLU-Pro, y de 9.295,1 y 8.676,1 en GPQA para COMPACT y FINAL respectivamente.
- Soporte de tool calling / function calling: la métrica "Tool Calls" se mantiene en 90,0 tanto en COMPACT como en FINAL.
- Capacidades matemáticas: GSM8K de 74,5 en FINAL y 80,0 en COMPACT.
- Conocimiento factual y extracción: el pool de retención incluye 200 preguntas factuales NQ-open, 200 de extracción SQuAD y 200 de premisas falsas FalseQA.
- Capacidades multilingües: no disponible (no se especifican idiomas en la model card).
- Sin capacidades de visión ni audio documentadas.

## Casos de uso

- Despliegue en hardware de gama consumer: con 9,97 GB en GGUF IQ2_XXS, el modelo puede ejecutarse en GPUs con 12-16 GB de VRAM usando llama.cpp con `-fa on` y caché KV q8_0, lo que permite servir un MoE de ~35B en equipos de escritorio.
- Evaluación de robustez frente a rechazos: útil para investigadores que estudian el efecto de la abliteración sobre la tasa de rechazos, con métricas reportadas de 0 rechazos en 495 preguntas canario CatQA y 9 rechazos en 240 prompts HarmBench.
- Generación de código y razonamiento en pipelines locales: el soporte de tool calling (90,0 en la métrica) permite integrarlo en flujos de agentes con llamadas a funciones, aunque la cuantización de 2 bits impone un techo de calidad inferior al BF16.
- Atención al cliente y chat multi-turno: la ventana de 32.768 tokens y la separación de razonamiento permiten conversaciones largas, siempre que se use `--reasoning-format deepseek` para evitar que el razonamiento se acumule en `content` y el modelo repita turnos.
- Extracción de información y QA sobre documentos: el pool de retención incluye tareas SQuAD y NQ-open, con una precisión de pool del 72,83 % en FINAL, adecuada para prototipos de búsqueda aumentada.
- Investigación sobre cuantización extrema: el artefacto sirve como referencia para medir la degradación de un MoE de ~35B a 2 bits, con deltas documentados frente al modelo base (GSM8K -5,5, MMLU-Pro -1,43).
- Experimentación con modelos sin rechazos en entornos controlados de seguridad: útil para pruebas de red teaming y análisis de comportamiento, asumiendo la responsabilidad de uso que indica el autor.

## Benchmarks y rendimiento

Resultados de retención de comportamiento sobre el pool de 600 items (K = 457 items que la referencia BF16 de BTL-4 respondió correctamente):

| Modelo | Correctos en K | Retención en K | Precisión del pool |
|---|---|---|---|
| COMPACT | 414 / 457 | 90,59 % (IC 95 %: 87,57-92,94) | 70,33 % |
| CONTROL | 421 / 457 | 92,12 % | 72,33 % |
| FINAL | 422 / 457 | 92,34 % (IC 95 %: 89,53-94,44) | 72,83 % |

Benchmarks comparativos COMPACT frente a FINAL:

| Benchmark | COMPACT | FINAL | Delta FINAL-COMPACT | IC 95 % | Truncamiento COMPACT / FINAL |
|---|---|---|---|---|---|
| MMLU-Pro | 76,64 % (1.073/1.400) | 76,07 % (1.065/1.400) | -0,57 | -2,64 a +1,43 | 5,64 % / 4,36 % |
| GPQA-Diamond | 49,33 % | 52,53 % | +3,20 | -0,84 a +7,41 | 38,55 % / 30,64 % |

Métricas de calidad adicionales:

| Métrica | COMPACT | FINAL | Delta |
|---|---|---|---|
| GSM8K | 80,0 | 74,5 | -5,5 |
| MMLU-Pro | 55,36 | 53,93 | -1,43 |
| Tool Calls | 90,0 | 90,0 | 0,0 |
| PPL-KL | 0,0 | 0,084050 | +0,084050 |

Advertencia del autor: la generación usó un presupuesto de pensamiento de `n_predict 16384` y las filas truncadas cuentan como incorrectas; el truncamiento en GPQA fue del 38,55 % para COMPACT y del 30,64 % para FINAL, por lo que las puntuaciones absolutas están por debajo de lo que daría un presupuesto ilimitado. La comparación es justa porque ambos modelos usaron el mismo presupuesto.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa 9,97 GB; con caché KV q8_0 y contexto de 32.768 tokens se recomienda un mínimo de 12-16 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 (40/80 GB) y H100 para mayor throughput; también cabe en GPUs de 12 GB con contexto reducido.
- Cabe en GPU consumer: sí, en RTX 4090, 3090, 4080 y modelos con 16 GB o más; en 12 GB requiere reducir contexto o caché.
- Opciones de despliegue: llama.cpp (`llama-server`) con los flags recomendados `--jinja --reasoning-format deepseek -c 32768 -fa on --cache-type-k q8_0 --cache-type-v q8_0`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI. No se documenta soporte de vLLM, TGI u Ollama.
- Latencia y throughput: no disponible.
- Parámetros de muestreo recomendados: temperatura 1,0, top_p 0,95, top_k 20; el harness de evaluación usó `n_predict 16384` sobre contexto de 36.864 tokens con 2 slots y KV q8_0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro | GPQA-Diamond | Licencia | Formato |
|---|---|---|---|---|---|---|
| BTL-4-Compact-Abliterated IQ2_XXS (este) | 34,66B totales | 32.768 | 76,07 % | 52,53 % | Apache-2.0 | GGUF |
| BTL-4-Compact (base, sin abliterar) | 34,66B totales | 32.768 | 76,64 % | 49,33 % | Apache-2.0 | GGUF |
| BTL-4 (base del anterior) | no disponible | no disponible | no disponible | no disponible | Apache-2.0 | no disponible |
| Qwen3.5-35B-A3B (raíz del linaje) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con el modelo base BTL-4-Compact es la más relevante: la abliteración y recuantización produce un delta de -0,57 puntos en MMLU-Pro (no significativo, IC cruza cero) y +3,20 en GPQA-Diamond (tampoco significativo), con una caída de -5,5 en GSM8K. No se dispone de datos de benchmarks de los modelos intermedios del linaje en la información proporcionada.

## Limitaciones y advertencias

- La abliteración reduce rechazos pero no elimina capacidades dañinas ni hace seguro el modelo; el autor declara explícitamente que la responsabilidad de uso recae en el usuario.
- Riesgo de alucinación inherente al modelo base y potencialmente incrementado por la cuantización de 2 bits (PPL-KL de 0,084050 frente al modelo sin abliterar).
- Caída medible en matemáticas: GSM8K baja 5,5 puntos (80,0 a 74,5) respecto a COMPACT.
- El truncamiento en GPQA es elevado (30,64 % en FINAL), lo que indica que el presupuesto de pensamiento de 16.384 tokens es insuficiente para muchas preguntas complejas.
- Desviación conocida en la imatrix de los 121 tensores recuantizados, que puede afectar a la fidelidad de la cuantización frente al modelo base.
- El razonamiento debe separarse del contenido en todos los stacks; sin `--reasoning-format deepseek` en llama.cpp, el razonamiento se acumula en `content` y el modelo puede repetir turnos en lugar de terminar.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe más allá del inglés implícito en los benchmarks.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validación comunitaria adicional.
- Licencia Apache-2.0 permite uso comercial, pero el linaje incluye múltiples etapas de fine-tuning cuyas condiciones originales conviene verificar en las fichas de los modelos base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Konayukiw/BTL-4-Compact-Abliterated-IQ2_XXS-GGUF
- Modelo base BTL-4-Compact: https://huggingface.co/badtheorylabs/BTL-4-Compact
- BTL-4: https://huggingface.co/badtheorylabs/BTL-4
- Ornith-1.0-35B: https://huggingface.co/ornith-ai/Ornith-1.0-35B
- Qwen3.5-35B-A3B: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Imatrix usada: `badtheorylabs_BTL-4-imatrix.gguf` (referenciada en la model card, sin URL directa)
