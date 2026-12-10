# bipul22/NeuroSym-system2

## Resumen

NeuroSym-system2 es un adaptador LoRA de atención publicado por el usuario bipul22 sobre el modelo multimodal `google/gemma-4-26B-A4B-it`. No se trata de un modelo completo, sino de un adaptador PEFT de 11,49 millones de parámetros entrenables (0,386 % del total) que se aplica sobre la torre lingüística del modelo base para inducir un modo de razonamiento visual neuro-simbólico con trazas ontológicas compactas y confianza calibrada.

El problema que aborda es el exceso de prosa en los modelos multimodales con cadena de pensamiento: en lugar de generar cientos de tokens de texto libre antes de responder, el adaptador produce una traza simbólica breve (aproximadamente 29-37 tokens) anclada en una taxonomía visual formal LinkML con relaciones `is_a`, `has_part` y `has_attribute`, seguida de una respuesta corta. Esta traza es auditable y verificable, y el autor reporta mejoras de precisión en tareas de razonamiento composicional frente a la respuesta directa.

La relevancia actual reside en su enfoque de post-entrenamiento con GRPO multimodal sobre un presupuesto de datos muy reducido (955 imágenes públicas de DTD, Oxford-IIIT Pet y Food-101) y en la incorporación de escalado de temperatura post-cuantización (T\* = 4,0) para mejorar la calibración de probabilidades. El repositorio es de 0,1 GB y está pensado para servirse con vLLM junto al modelo base en AWQ de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de atención (PEFT) sobre transformer MoE multimodal Gemma 4 (base `google/gemma-4-26B-A4B-it`) |
| Parametros totales | 26B en el modelo base; adaptador de 11,49M (0,386 % entrenable) |
| Parametros activos | A4B en el modelo base (MoE con aproximadamente 4B activos, segun nomenclatura) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base servido en AWQ 4-bit; entrenamiento en NF4 con expertos MoE en Int8 por canal; adaptador en safetensors |
| Idiomas soportados | no disponible (heredados del modelo base Gemma 4) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado exclusivamente a las proyecciones de atención `q_proj`, `k_proj`, `v_proj` y `o_proj` de la torre lingüística del modelo base (patrón `.*language_model.*\.(q_proj|k_proj|v_proj|o_proj)$`). El modelo base se cargó en 4 bits NF4 mediante `BitsAndBytesConfig`, con los expertos MoE cuantizados a Int8 por canal. El entrenamiento emplea GRPO multimodal con G=4, learning rate 1,5e-5, coeficiente KL beta=0,02 y 240 pasos sobre 955 imágenes de tres datasets públicos de taxonomía visual: `tanganke/dtd`, `timm/oxford-iiit-pet` y `ethz/food101`.

La innovación técnica principal es la definición de tres recompensas Python verificables: coincidencia exacta de hoja taxonómica (+1,0), validez de aristas en la ontología LinkML (+0,3) y una penalización de concisión en tokens condicionada a la corrección de la respuesta. Además, se aplica un escalado de temperatura post-cuantización (T\* = 4,0) sobre los logprobs del token de respuesta según `p_cal = sigmoid(logit(exp(mean_answer_logprob)) / T*)`, lo que reduce NLL y ECE. El adaptador soporta dos modos operativos: `standard` (respuesta directa de 2-4 tokens) y `ontology` (traza simbólica de 2 a 4 saltos, 29-37 tokens).

## Capacidades

- Razonamiento visual neuro-simbólico con trazas ontológicas compactas y auditables (relaciones `is_a`, `has_part`, `has_attribute`).
- Clasificación y reconocimiento de imágenes en dominios de texturas, mascotas y alimentos (DTD, Oxford-IIIT Pet, Food-101).
- Respuesta visual directa en modo `standard` con 2-4 tokens de salida.
- Razonamiento composicional y multi-salto en modo `ontology` (diagramas, escenas, taxonomías científicas).
- Estimación de confianza calibrada mediante temperatura T\* = 4,0 sobre los logprobs de respuesta.
- Capacidades heredadas del modelo base Gemma 4 26B-A4B (generación de texto, visión, instrucciones), aunque el adaptador solo modifica la atención lingüística.
- Compatibilidad con vLLM mediante `--enable-lora --max-lora-rank 32`.
- Soporte de etiquetas think para delimitar la traza simbólica.
- No se documenta soporte explícito de tool calling, agentes o audio en la información disponible.

## Casos de uso

- Clasificación visual auditable en producción: el modo `ontology` emite una traza simbólica verificable que permite registrar por qué el modelo asignó una etiqueta, útil en pipelines con requisitos de trazabilidad (por ejemplo, inspección de alimentos o materiales).
- Control de calidad con confianza calibrada: la salida incluye una probabilidad calibrada (T\* = 4,0) que permite fijar umbrales de derivación a revisión humana en sistemas de clasificación automática.
- Razonamiento sobre diagramas técnicos: en AI2D el modo `ontology` alcanza 77,20 % frente a 75,20 % del modo `standard`, lo que lo hace adecuado para preguntas sobre partes y atributos de esquemas.
- Detección de alucinaciones en descripción de imágenes: con POPE como referencia, el modelo mantiene precisión en torno al 79 % con ECE de 0,166, útil en sistemas que deben decidir si un objeto está presente antes de actuar.
- Razonamiento composicional en escenas: en GQA el modo `standard` mejora +2,00 % sobre la base, adecuado para responder preguntas relacionales sobre imágenes en asistentes visuales.
- Despliegue económico sobre el base cuantizado: al ser un adaptador de 11,49M de parámetros, se puede servir junto a `cyankiwi/gemma-4-26B-A4B-it-AWQ-4bit` en vLLM sin duplicar el coste de memoria del modelo completo.
- Investigación en neuro-simbólico y calibración: receta reproducible de GRPO multimodal con recompensas verificables y escalado de temperatura, útil como punto de partida para experimentos con ontologías propias.

## Benchmarks y rendimiento

Dominio interno (104 imágenes reservadas de DTD, Oxford Pets y Food-101):

| Modelo | Exact Match (%) | Δ vs. base | Formato válido (%) | NLL calib. (T\*=4,0) | ECE calib. (T\*=4,0) | Tokens medios |
|---|---|---|---|---|---|---|
| Base Gemma 4 26B-A4B (AWQ-4bit) | 45,19 | — | 94,23 | 1,000 | 0,348 | 37,0 |
| NeuroSym-system2 | 47,12 | +1,93 | 95,19 | 0,972 | 0,330 | 37,1 |

Suite pública de VLM (250 muestras estratificadas por dataset):

| Benchmark | Modo | Base Acc (%) | NeuroSym Acc (%) | Δ Acc | Base ECE | NeuroSym ECE | NLL calib. | Tokens medios |
|---|---|---|---|---|---|---|---|---|
| MMStar | standard | 45,60 | 45,20 | -0,40 | 0,331 | 0,333 | 0,851 | 4,4 |
| MMStar | ontology | 58,00 | 58,80 | +0,80 | 0,251 | 0,251 | 0,881 | 36,4 |
| AI2D | standard | 74,00 | 75,20 | +1,20 | 0,110 | 0,104 | 0,406 | 2,2 |
| AI2D | ontology | 76,40 | 77,20 | +0,80 | 0,127 | 0,123 | 0,423 | 35,8 |
| ScienceQA | standard | 89,60 | 89,60 | +0,00 | 0,062 | 0,053 | 0,229 | 2,1 |
| ScienceQA | ontology | 86,00 | 87,20 | +1,20 | 0,044 | 0,036 | 0,259 | 34,6 |
| POPE | standard | 78,80 | 79,20 | +0,40 | 0,171 | 0,166 | 0,658 | 2,0 |
| POPE | ontology | 80,00 | 78,80 | -1,20 | 0,167 | 0,167 | 0,702 | 29,2 |
| GQA | standard | 52,40 | 54,40 | +2,00 | 0,214 | 0,197 | 0,804 | 2,9 |
| GQA | ontology | 53,60 | 54,40 | +0,80 | 0,218 | 0,210 | 0,823 | 29,4 |

El autor reporta además una mejora de +13,6 % en MMStar y +2,0 % en AI2D del modo `ontology` frente a la respuesta directa del propio modelo, aunque los valores de la tabla no permiten reconstruir exactamente esa comparación.

## Requisitos de hardware

- VRAM estimada: el adaptador en sí ocupa menos de 1 GB (repositorio de 0,1 GB); el modelo base en AWQ 4-bit requiere del orden de 14-16 GB de VRAM según la implementación, no confirmado en la información disponible.
- GPU recomendadas: A100, H100 o L40S para servir el base en 4 bits con vLLM y margen para caché KV; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) son las opciones realistas.
- No cabe en GPUs consumer de 8-12 GB con el base completo en 4 bits; el adaptador por sí solo no es utilizable sin el base.
- Despliegue: vLLM con `--enable-lora --max-lora-rank 32` y `--enable-prefix-caching` sobre `cyankiwi/gemma-4-26B-A4B-it-AWQ-4bit`; el autor no documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modo `standard` emite 2-4 tokens y el modo `ontology` 29-37 tokens, lo que reduce coste de decodificación frente a cadenas de pensamiento largas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuroSym-system2 | 11,49M adaptador sobre 26B (A4B) | no disponible | LoRA neuro-simbólico con calibración | gemma | Hugging Face |
| Base Gemma 4 26B-A4B-it | 26B (A4B) | no disponible | VLM generalista | gemma | Hugging Face |
| Modelos de decisión de un solo token (System 1/1.5) | variable | variable | Clasificación calibrada sin traza | variable | no disponible en detalle |

La información proporcionada no incluye comparaciones numéricas con alternativas externas más allá del modelo base y de la categoría genérica de modelos de decisión de un solo token.

## Limitaciones y advertencias

- Presupuesto de entrenamiento muy reducido: 955 imágenes y 240 pasos, con muestreo aleatorio, lo que limita la generalización fuera de los dominios DTD, Oxford Pets y Food-101.
- El adaptador solo modifica las proyecciones de atención del language model; no altera el encoder visual ni los expertos MoE, por lo que las capacidades visuales dependen íntegramente del base.
- Riesgo de alucinación heredado del modelo base; el modo `ontology` puede generar aristas ontológicas plausibles pero incorrectas si la taxonomía no cubre el concepto.
- En POPE el modo `ontology` empeora -1,20 % frente al base, y en MMStar el modo `standard` pierde -0,40 %: el beneficio no es uniforme entre benchmarks y modos.
- La calibración (T\* = 4,0) está ajustada post-cuantización sobre los datos del autor; puede no transferirse a otros dominios o a otros esquemas de cuantización.
- Idiomas soportados no documentados; el entrenamiento se realizó sobre datasets en inglés.
- Licencia Gemma: el uso comercial está sujeto a los Gemma Terms of Use, que imponen restricciones y obligaciones de atribución; revisar antes de desplegar en producción.
- El modelo base referenciado (`google/gemma-4-26B-A4B-it`) y la versión AWQ (`cyankiwi/gemma-4-26B-A4B-it-AWQ-4bit`) deben verificarse como disponibles y estables antes de reproducir el quickstart.
- Sin descargas ni likes en el momento de la ficha (0/0), lo que indica ausencia de validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bipul22/NeuroSym-system2
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Base cuantizado AWQ-4bit: https://huggingface.co/cyankiwi/gemma-4-26B-A4B-it-AWQ-4bit
- Dataset DTD: https://huggingface.co/datasets/tanganke/dtd
- Dataset Oxford-IIIT Pet: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Dataset Food-101: https://huggingface.co/datasets/ethz/food101
- Benchmark MMStar: https://huggingface.co/datasets/Lin-Chen/MMStar
- Benchmark AI2D: https://huggingface.co/datasets/lmms-lab/ai2d
- Benchmark ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
- Benchmark POPE: https://huggingface.co/datasets/lmms-lab/POPE
- Benchmark GQA: https://huggingface.co/datasets/lmms-lab/GQA
- Script quickstart y calibración: disponibles en el propio repositorio (`quickstart.py`, `calibration.json`)
