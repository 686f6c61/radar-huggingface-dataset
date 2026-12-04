# bingqingzhang/BenthicSage-Qwen3.5-4B-LoRA

## Resumen

BenthicSage Qwen3.5-4B es un adaptador LoRA sobre el modelo vision-lenguaje Qwen/Qwen3.5-4B, especializado en la interpretación de imágenes de fondos marinos bentónicos. Lo desarrolla bingqingzhang y resuelve una tarea muy concreta: responder preguntas sobre imágenes de arrecifes de coral y hábitats bentónicos usando las etiquetas del esquema de clasificación CATAMI v1.4. El adaptador se entrena sobre el split de entrenamiento del benchmark Benthic-VLBench, que agrupa seis tareas de comprensión de imagen (etiquetado de puntos, hábitat, presencia, localización y conteo, condición de coral y preguntas sobre género de coral).

La relevancia del modelo es de nicho: aplica un modelo generalista de 4B a un dominio científico donde el modelo base falla por completo en formato y vocabulario. Los resultados muestran que el fine-tuning con LoRA (rango 16) sobre las capas lineales del modelo de lenguaje y del codificador visual convierte un rendimiento prácticamente nulo en zero-shot en precisiones de 0,80 en etiquetado mayor y 0,82 en hábitat.

El repositorio contiene únicamente el adaptador (0,2 GB); los pesos fusionados solo se publican para la variante Qwen3.5-9B. La licencia es Apache-2.0, heredada del modelo base, y el idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3.5-4B) con adaptador LoRA |
| Parametros totales | 4B (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | secuencias de entrenamiento de hasta 10.240 tokens; contexto nativo del base no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; cuantizacion aplicable tras fusion) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); fusionado en safetensors tras exportar |
| Tamano del repositorio | 0,2 GB |
| Modelo base | Qwen/Qwen3.5-4B |
| Framework de entrenamiento | LLaMA-Factory |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un modelo vision-lenguaje con codificador visual y modelo de lenguaje transformer. El fine-tuning usa LoRA de rango 16, alpha 32 y dropout 0,05 sobre todas las capas lineales del modelo de lenguaje y del codificador visual, manteniendo el proyector congelado. Se entrenó durante 3 épocas con learning rate 1e-4, schedule coseno, 3% de warm-up, batch global de 32 en 2 GPUs, precisión bf16 y semilla 42. Las imágenes se reducen a un máximo de 524.288 píxeles y las secuencias llegan hasta 10.240 tokens, con el modo de razonamiento (thinking) desactivado.

Los datos provienen del split de entrenamiento de Benthic-VLBench: 42.526 peticiones que combinan solicitudes de etiquetado de puntos y peticiones agrupadas de múltiples preguntas. Las respuestas son etiquetas del esquema CATAMI v1.4. Aproximadamente el 80% de las imágenes de entrenamiento provienen de campañas de aguas templadas de Australia (la mayoría del conjunto BenthicNet). La decodificación recomendada es greedy y con thinking desactivado.

## Capacidades

- Comprensión de imágenes de fondos marinos y respuesta en formato de etiquetas CATAMI.
- Etiquetado de puntos (point labelling) a nivel de grupo mayor y de nivel fino.
- Clasificación de hábitat bentónico.
- Detección de presencia de categorías bentónicas.
- Localización y conteo de instancias (locate and count) con cajas delimitadoras.
- Evaluación de condición de coral (estado y forma).
- Preguntas y respuestas sobre género de coral.
- Procesamiento de peticiones de un solo turno de usuario con la imagen primero y el texto después.
- Capacidades multilingües: solo inglés declarado.
- Tool calling, agentes y razonamiento multi-paso: no disponibles en la información proporcionada.

## Casos de uso

- Análisis de transectos de vídeo o imagen en campañas de monitorización de arrecifes: el modelo etiqueta puntos concretos de la imagen con categorías CATAMI, lo que permite sustituir parte del etiquetado manual de primer nivel en grandes volúmenes de fotogramas.
- Clasificación de hábitat bentónico a partir de imágenes de fondo: con una precisión de 0,818 y macro-F1 de 0,820 en el test split, es adecuado como primera pasada para segmentar hábitats antes de la revisión experta.
- Detección de presencia de taxones o sustratos: la balanced accuracy de 0,876 permite filtrar imágenes candidatas en flujos de revisión, priorizando las que contienen categorías de interés.
- Conteo aproximado de organismos o elementos: aunque la localización es débil (F1 a IoU 0,5 de 0,353), el MAE de conteo de 0,578 lo hace útil como estimador preliminar de densidad en grandes lotes.
- Evaluación de condición de coral: con un macro-F1 de estado de 0,864 y precisión de forma de 0,873, sirve para triage de salud del arrecife en programas de seguimiento.
- Preguntas sobre género de coral en flujos de anotación asistida: la precisión de género de 0,646 permite sugerir etiquetas a anotadores humanos, reduciendo el tiempo de revisión.
- Investigación reproducible en ecología marina: al estar construido sobre un benchmark público (Benthic-VLBench), permite comparar pipelines de visión-lenguaje frente a baselines expertos.

## Benchmarks y rendimiento

Resultados en el test split de Benthic-VLBench, con intervalos bootstrap del 95% (10.000 remuestreos; sitios completos para etiquetado de puntos, imágenes completas para el resto). Zero-shot corresponde al modelo base con las mismas peticiones.

| Tarea | Métrica | BenthicSage | Base zero-shot |
|---|---|---|---|
| Etiquetado de puntos | accuracy, nivel mayor | 0,801 [0,767; 0,835] | 0,000 [0,000; 0,000] |
| Etiquetado de puntos | accuracy, nivel fino | 0,457 [0,388; 0,536] | 0,000 [0,000; 0,000] |
| Etiquetado de puntos | macro-F1, nivel mayor | 0,518 [0,475; 0,555] | 0,000 [0,000; 0,000] |
| Etiquetado de puntos | macro-F1, nivel fino | 0,320 [0,287; 0,361] | 0,000 [0,000; 0,000] |
| Hábitat | accuracy | 0,818 [0,783; 0,852] | 0,009 [0,002; 0,018] |
| Hábitat | macro-F1 | 0,820 [0,775; 0,859] | 0,013 [0,003; 0,027] |
| Presencia | balanced accuracy | 0,876 [0,843; 0,907] | 0,698 [0,657; 0,737] |
| Presencia | macro-F1 | 0,873 [0,813; 0,903] | 0,659 [0,585; 0,710] |
| Localizar y contar | F1 a IoU 0,5 | 0,353 [0,285; 0,431] | 0,196 [0,136; 0,271] |
| Localizar y contar | MAE de conteo (menor es mejor) | 0,578 [0,435; 0,745] | 0,967 [0,761; 1,210] |
| Condición de coral | macro-F1 de estado | 0,864 [0,829; 0,893] | 0,228 [0,193; 0,261] |
| Condición de coral | accuracy de forma | 0,873 [0,824; 0,917] | 0,009 [0,000; 0,023] |
| Coral QA | accuracy de género | 0,646 [0,565; 0,725] | 0,208 [0,142; 0,279] |
| Coral QA | macro-F1 de género | 0,565 [0,472; 0,654] | 0,156 [0,101; 0,208] |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la información proporcionada. Para un modelo de 4B en bf16 se puede estimar en torno a 8-9 GB de pesos, más el codificador visual y el coste de activaciones con imágenes de hasta 524.288 píxeles y secuencias de hasta 10.240 tokens.
- GPU recomendadas: el entrenamiento se realizó con 2 GPUs (modelo no especificado). Para inferencia, una GPU con al menos 16-24 GB de VRAM (A10, L4, RTX 4090, A100) es un punto de partida razonable, aunque el dato exacto no está publicado.
- Cabe en GPU de consumo: probablemente sí tras cuantización, aunque no se confirma en la información disponible.
- Opciones de despliegue: el autor recomienda fusionar el adaptador con el modelo base mediante LLaMA-Factory (versión fijada) y servir el modelo fusionado con vLLM usando el script `scripts/serve_vllm.sh`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BenthicSage Qwen3.5-4B (LoRA) | 4B (base) + LoRA r16 | secuencias hasta 10.240 tokens en entrenamiento | Bentos marino / CATAMI | Apache-2.0 | adaptador en HF; pesos fusionados solo para 9B |
| BenthicSage Qwen3.5-9B | 9B | no disponible | Bentos marino / CATAMI | Apache-2.0 (según base) | pesos fusionados publicados |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | generalista vision-lenguaje | Apache-2.0 | público en HF |

No se dispone de datos de benchmarks comparables de otros modelos de visión-lenguaje especializados en ecología marina en la información proporcionada.

## Limitaciones y advertencias

- El etiquetado de nivel fino es notablemente más débil que el de grupo mayor: accuracy por debajo de 0,5 y macro-F1 en torno a 0,3.
- La localización espacial es floja: el F1 de caja a IoU 0,5 se queda muy por debajo del resto de tareas (0,353).
- Sesgo geográfico: cerca del 80% de las imágenes de entrenamiento provienen de campañas de aguas templadas de Australia; el rendimiento en otras regiones y con condiciones de captura distintas (profundidad, cámara, iluminación) es incierto.
- El modelo espera los formatos de petición exactos de Benthic-VLBench; otras formulaciones no están probadas.
- Idioma: solo inglés declarado.
- Riesgo de alucinación: no cuantificado en la información disponible, pero relevante en un modelo que emite etiquetas cerradas de un esquema taxonómico.
- Licencia Apache-2.0 para el modelo, pero los datos de entrenamiento conservan sus propias licencias (consultar la ficha del dataset).
- Antes de usarlo en monitorización real, el autor recomienda validarlo contra etiquetas de expertos locales.
- El adaptador debe fusionarse con el modelo base antes de servirse; requiere la versión fijada de LLaMA-Factory del repositorio de código.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bingqingzhang/BenthicSage-Qwen3.5-4B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Versión fusionada 9B: https://huggingface.co/bingqingzhang/BenthicSage-Qwen3.5-9B
- Dataset Benthic-VLBench: https://huggingface.co/datasets/bingqingzhang/Benthic-VLBench
- Código: https://github.com/bingqingzhang/BenthicSage
- Paper: no disponible (el enlace figura como marcador `<PAPER_URL>` en la model card)
