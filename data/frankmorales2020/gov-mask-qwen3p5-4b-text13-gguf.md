# frankmorales2020/gov-mask-qwen3p5-4b-text13-gguf

## Resumen

gov_mask es un conjunto de adaptadores y modelos GGUF publicados por frankmorales2020 sobre el modelo base Qwen/Qwen3.5-4B, entrenado mediante aprendizaje continuo sobre una secuencia de 13 tareas de clasificación de texto. El objetivo del trabajo es demostrar que es posible aprender tareas nuevas de forma secuencial sin sufrir olvido catastrófico (catastrophic forgetting), manteniendo el rendimiento en las tareas anteriores intacto por construcción. El método se apoya en que cada cambio de tarea se representa como un LoRA de rango exacto, de modo que un único base GGUF compartido más un adaptador por tarea reproduce el checkpoint certificado.

El repositorio incluye los pesos base en tres cuantizaciones (F16, Q8_0 y Q4_K_M), los adaptadores LoRA en float32 para cada una de las 13 tareas y las cabezas lineales de clasificación en formato PyTorch. La evaluación reportada compara las precisiones por tarea obtenidas en llama.cpp frente al checkpoint certificado, con diferencias medias inferiores a 0,15 puntos porcentuales.

Es relevante ahora porque ofrece una receta reproducible y verificable de aprendizaje continuo con identidad de tarea, empaquetada en GGUF para su ejecución en llama.cpp, lo que facilita desplegar clasificadores especializados sin reentrenar el modelo base ni degradar tareas previas. El alcance está limitado explícitamente al despliegue con identificador de tarea conocido (task-ID), no al enrutado sin tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-4B) con adaptadores LoRA por tarea |
| Parametros totales | no disponible (el recuento no esta verificado y no debe inferirse del tamano del repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens en la configuracion de uso recomendada (entrada de 128 tokens maximo) |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (base); adaptadores LoRA en float32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible (los pesos base derivan de Qwen/Qwen3.5-4B; consultar su licencia) |
| Formato de pesos | GGUF (base y adaptadores), heads.pt (PyTorch) para las cabezas lineales |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B como base congelada y aprende 13 tareas de clasificación de texto de forma secuencial. La innovación central es que el cambio introducido por cada tarea (las unidades propiedad de las tareas 0..t) se modela como un LoRA de rango r exacto, lo que permite reconstruir el checkpoint completo combinando un base GGUF compartido con un adaptador por tarea. El olvido es cero por construcción, ya que cada tarea dispone de su propio adaptador y las tareas anteriores nunca se modifican.

La clasificación final no la realiza una cabeza integrada en el modelo, sino capas lineales independientes almacenadas en `heads.pt`, aplicadas en Python sobre las embeddings finales por token. La entrada a cada cabeza es la concatenación de la media sobre tokens y el último token de las embeddings finales (2 x 2560 dimensiones). El entrenamiento se realizó sobre una secuencia de 13 tareas de clasificación de texto; no se especifican en la información disponible el número de tokens, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Clasificación de texto en 13 tareas especializadas mediante adaptadores LoRA independientes, cada una con su propia cabeza lineal.
- Aprendizaje continuo sin olvido catastrófico: las tareas previas mantienen su precisión al añadir tareas nuevas.
- Extracción de embeddings por token (pooling desactivado) para alimentar las cabezas de clasificación.
- Ejecución en llama.cpp mediante llama-cpp-python con soporte CUDA.
- Reconstrucción exacta del checkpoint certificado combinando base GGUF y adaptador de tarea.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de clasificación, no un asistente generativo.
- No dispone de enrutado sin tarea (task-free); requiere conocer el identificador de tarea en el momento de la inferencia.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Clasificación de documentos administrativos: con el adaptador de la tarea correspondiente y la cabeza lineal, se clasifican textos de hasta 128 tokens en las categorías definidas durante el entrenamiento, aprovechando que la precisión por tarea ronda el 87-92 % en el conjunto de prueba.
- Moderación de contenido en pipelines de producción: cada tarea puede corresponder a una política de moderación distinta y desplegarse como adaptador independiente sobre un único base GGUF, reduciendo el coste de almacenamiento frente a mantener 13 modelos completos.
- Etiquetado de grandes volúmenes de datos: la cuantización Q4_K_M permite ejecutar la inferencia en GPU de consumo, lo que abarata el preetiquetado masivo de corpus para posterior revisión humana.
- Aprendizaje continuo en entornos regulados: al garantizar olvido cero por construcción, es adecuado para escenarios donde se exige demostrar que la incorporación de nuevas categorías no degrada las anteriores, con certificación reproducible en el repositorio original.
- Investigación en olvido catastrófico: sirve como referencia empírica para comparar métodos de aprendizaje continuo, ya que incluye manifiestos, resultados de evaluación y diferencias respecto al checkpoint certificado por semilla.
- Clasificación de bajo contexto: tareas como análisis de sentimiento en frases cortas, detección de intención en consultas breves o clasificación de titulares, donde 128 tokens de entrada son suficientes.
- Despliegue en infraestructura limitada: la combinación de base cuantizada y adaptadores float32 permite servir múltiples clasificadores con una sola carga del modelo base en memoria.

## Benchmarks y rendimiento

Precisión por tarea (media sobre 13 tareas, conjunto de prueba) de los modelos GGUF frente al checkpoint certificado:

| Semilla | Base | GGUF ACC | Checkpoint ACC | Diferencia media | Diferencia abs. maxima | Ultima tarea |
|---|---|---|---|---|---|---|
| 125 | F16 | 87,27 | 87,25 | +0,02 | 0,40 | 92,40 |
| 125 | Q8_0 | 87,23 | 87,25 | -0,02 | 0,60 | 92,50 |
| 125 | Q4_K_M | 87,13 | 87,25 | -0,12 | 0,90 | 92,10 |

Medido con llama-cpp-python 0.3.38 (llama.cpp, CUDA) y adaptadores en float32. Las diferencias de aproximadamente 0,1 puntos por tarea se atribuyen al redondeo en F16 y a la cuantización del base en Q8_0 y Q4_K_M. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el tamaño del repo es de 18,1 GB e incluye base, adaptadores y cabezas, pero no debe inferirse el consumo de VRAM a partir de él.
- GPU recomendadas: no disponibles de forma específica; la evaluación se realizó con CUDA en llama.cpp, por lo que se requiere una GPU compatible con CUDA.
- GPU de consumo: la cuantización Q4_K_M está pensada para reducir requisitos, pero no se confirma en la información disponible qué modelos concretos (RTX 4090, etc.) son suficientes.
- Opciones de despliegue: llama-cpp-python 0.3.38 con llama.cpp y CUDA; carga del base GGUF más el adaptador de tarea con `lora_path` y `embedding=True`.
- Advertencia de memoria: con `embedding=True`, llama-cpp-python 0.3.38 reserva un slot de estado recurrente por posición de batch para Qwen3.5 (unos 13 GB extra); se recomienda fijar `llama_cpp.llama_cpp.llama_max_parallel_sequences = lambda: 1` antes de crear la instancia `Llama`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| gov_mask (Qwen3.5-4B, text13) | no disponible | 256 tokens (uso) | Clasificacion con adaptadores LoRA por tarea | no disponible | GGUF + heads.pt |
| Qwen/Qwen3.5-4B (base) | no disponible | no disponible | Modelo generativo generalista | consultar licencia del base | safetensors, GGUF |
| Alternativas de clasificacion con aprendizaje continuo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El alcance es exclusivamente task-ID: es necesario conocer el identificador de tarea para seleccionar el adaptador y la cabeza correctos; no existe enrutado sin tarea.
- El enrutador sin tarea (gov_mask_tf5) no funciona en llama.cpp porque requiere features congeladas de capas intermedias y las salidas de bloque de todos los modelos de tarea.
- La clasificación se realiza en Python con las cabezas de `heads.pt`, no dentro del grafo de llama.cpp; esto añade dependencia de PyTorch y trabajo adicional en el pipeline.
- La entrada debe usar los mismos token ids que en entrenamiento, sin tokens especiales, con un máximo de 128 tokens.
- La licencia no está disponible en la información; los pesos base derivan de Qwen/Qwen3.5-4B, por lo que deben respetarse los términos de ese modelo para uso comercial.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea fuera de la distribución de entrenamiento.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento multilingüe.
- Las precisiones reportadas corresponden a una única semilla (125) en la tabla principal; los resultados por semilla deben consultarse en `results_gguf_eval.json`.
- El recuento de parámetros no está verificado y no debe usarse para estimar tamaño de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/frankmorales2020/gov-mask-qwen3p5-4b-text13-gguf
- Checkpoints originales y certificación: https://huggingface.co/frankmorales2020/gov-mask-tf5-qwen3p5-4b-text13
- Paper: https://zenodo.org/records/25094354
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
