# lms18-backup/mobilemoe-decision-v1

## Resumen

`lms18-backup/mobilemoe-decision-v1` es un ajuste fino (fine-tune) del modelo `facebook/MobileMoE-M-SFT`, un transformer de mezcla de expertos (MoE) con 2.818 millones de parámetros totales y aproximadamente 528 millones activos por token. El modelo está especializado como "decision model" de propósito general y de seguridad, siguiendo la receta de entrenamiento en dos etapas denominada `jina-decision-v1`, que combina alineación de una cabeza de marcadores con un merge de LoRA anidado en tres brazos.

La relevancia de esta ficha es limitada: se trata de un repositorio de respaldo (`lms18-backup`) con cero descargas y cero likes en el momento de la consulta, sin licencia declarada, sin idiomas declarados y sin pipeline definido en el Hub. La model card sí aporta métricas internas de validación y de dos benchmarks públicos (ARC-Challenge y MMLU en test), lo que permite caracterizar el rendimiento del ajuste, pero no hay información sobre el dataset de entrenamiento más allá de su identificador.

El modelo se distribuye en formato `safetensors` con código personalizado (`custom_code`), lo que implica que la carga requiere `trust_remote_code=True` y que la arquitectura exacta depende del repositorio base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); arquitectura base `facebook/MobileMoE-M-SFT` |
| Parametros totales | 2.818.390.552 (aproximadamente 2,8B) |
| Parametros activos | Aproximadamente 528M (MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (tamaño del repo: 5,6 GB) |
| Modelo base | facebook/MobileMoE-M-SFT |
| Codigo personalizado | Si (`custom_code` en tags; requiere `trust_remote_code`) |
| Dataset de entrenamiento | lms18-backup/mobilemoe-decision-v1-data |

## Arquitectura y entrenamiento

El modelo parte de `facebook/MobileMoE-M-SFT`, un transformer MoE con 2,8B de parámetros totales y unos 528M activos. Sobre esa base se aplica la receta `jina-decision-v1` en dos etapas más una calibración posterior. La etapa 1 consiste en una tabla de marcadores de 267 filas y la alineación de una cabeza de marcadores sin sesgo, con aproximadamente 0,55M de parámetros. La etapa 2 entrena tres brazos de LoRA anidado (Nested LoRA): el brazo 1 cubre atención, el brazo 2 cubre atención más MLP compartido y el brazo 3 cubre atención, MLP compartido y 60 expertos enrutados. Los tres brazos se pliegan (fold) y se promedian con pesos iguales según $W_{final} = (W_1 + W_2 + W_3) / 3$. Por último, se ajustan temperaturas de servicio por tipo de pregunta sobre el conjunto de validación.

El resultado del merge no es monótono respecto a los brazos individuales: el brazo 2 obtiene la mejor precisión de validación (79,52%) y el mejor MMLU (47,95%), mientras que el modelo fusionado queda en 78,19% de validación y 45,80% en MMLU. El brazo 3 degrada notablemente ARC-Challenge (46,67%) y MMLU (34,90%), lo que sugiere que incluir los 60 expertos enrutados en el LoRA introduce inestabilidad en este ajuste. No se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación y decisión sobre preguntas de opción múltiple (`choice`), preguntas sin opción única (`noul`) y tareas de puntuación (`score`), según los tipos de pregunta usados en la calibración.
- Salida de marcadores mediante una cabeza dedicada de marcadores (267 filas en la tabla de marcadores), orientada a decisiones estructuradas.
- Calibración de confianza por tipo de pregunta mediante temperaturas de servicio ajustadas (1,1618 para `choice`, 0,7398 para `noul`, 0,9065 para `score`).
- Evaluación de seguridad y decisiones de propósito general, según la descripción de la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe; los idiomas figuran como no disponibles.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Moderación y clasificación de seguridad: el modelo puede recibir una consulta o contenido y emitir una decisión etiquetada mediante su cabeza de marcadores, aprovechando que fue ajustado específicamente como "security decision model" sobre una base MoE de 528M parámetros activos.
- Enrutamiento de consultas por tipo: con los tres tipos de pregunta calibrados (`choice`, `noul`, `score`), el modelo puede clasificar una entrada entrante y aplicar la temperatura de servicio correspondiente antes de pasar la petición a un modelo generativo mayor.
- Evaluación automática de respuestas de opción múltiple: el modelo puede puntuar opciones candidatas en pipelines de evaluación de benchmarks, dado que se reportan resultados en ARC-Challenge y MMLU.
- Filtrado previo en pipelines de datos: al ser un modelo pequeño en parámetros activos (528M), puede ejecutarse como primer filtro para descartar o etiquetar muestras antes de un modelo de mayor tamaño.
- Puntuación de calidad con umbral calibrado: la temperatura ajustada para `score` (0,9065) y su ECE de validación (0,0336) permiten usar las probabilidades del modelo como puntuación con una calibración conocida en el conjunto de validación.
- Servicio de bajo coste en entornos con recursos limitados: con 2,8B de parámetros totales y 528M activos, el modelo es candidato a despliegue en una única GPU consumer si se dispone de una implementación compatible con su `custom_code`.

## Benchmarks y rendimiento

Datos reportados en la model card (conjunto de validación propio y test de ARC-Challenge y MMLU):

| Modelo | Val Accuracy | Val Loss | ARC-Challenge (test) | MMLU (test) |
|---|---:|---:|---:|---:|
| ARM1 | 77,68% | 0,6003 | 62,54% | 44,05% |
| ARM2 | 79,52% | 0,5412 | 69,20% | 47,95% |
| ARM3 | 78,10% | 0,5779 | 46,67% | 34,90% |
| MERGED | 78,19% | 0,5767 | 65,02% | 45,80% |

Calibración de temperaturas de servicio:

| Tipo de pregunta | Temperatura ajustada | Val NLL (antes → después) | Val ECE (antes → después) |
|---|---:|---:|---:|
| `choice` | 1,1618 | 0,7077 → 0,7015 | 0,0361 → 0,0409 |
| `noul` | 0,7398 | 0,3288 → 0,3195 | 0,0452 → 0,0299 |
| `score` | 0,9065 | 0,9756 → 0,9733 | 0,0336 → 0,0344 |

No se han publicado en la información disponible resultados de HumanEval, GSM8K ni de otros benchmarks adicionales. Tampoco se reportan métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (16 bits): aproximadamente 5,6 GB solo de pesos, más overhead de activaciones y del código personalizado; el tamaño del repo es de 5,6 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 3 GB de pesos; en 4 bits, alrededor de 1,5-2 GB. Estas cifras son estimaciones a partir del número de parámetros, no datos publicados por el autor.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, el modelo cabe en GPUs consumer con al menos 8 GB de VRAM en 16 bits y en GPUs de 4-6 GB si se cuantiza, siempre que exista soporte para su `custom_code`.
- Opciones de despliegue: no se documentan. Al requerir `custom_code`, las opciones habituales (vLLM, llama.cpp, Ollama, TGI) dependen de que exista una implementación compatible con la arquitectura MobileMoE, que no se detalla.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lms18-backup/mobilemoe-decision-v1 | 2,8B | ~528M | No disponible | No disponible | Hub, 0 descargas |
| facebook/MobileMoE-M-SFT (modelo base) | 2,8B | ~528M | No disponible | No disponible en esta ficha | Hub |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría (modelos de decisión o clasificadores basados en MoE de tamaño similar). El único punto de comparación documentado es el propio modelo base y los tres brazos de LoRA internos del ajuste.

## Limitaciones y advertencias

- Repositorio de respaldo con cero descargas y cero likes: no hay evidencia de uso ni de mantenimiento.
- Licencia no declarada: no se puede asumir uso comercial permitido; es un bloqueo para producción hasta que se aclare.
- Idiomas no declarados: no hay garantía de comportamiento multilingüe.
- Longitud de contexto no documentada: no se puede planificar el uso con entradas largas.
- Requiere `trust_remote_code=True` por el tag `custom_code`: implica ejecutar código del repositorio y revisar su procedencia antes de desplegar.
- El merge de los tres brazos degrada el rendimiento respecto al brazo 2 en validación (78,19% frente a 79,52%), en ARC-Challenge (65,02% frente a 69,20%) y en MMLU (45,80% frente a 47,95%); el brazo 3 muestra un colapso claro (46,67% en ARC-Challenge).
- La calibración de temperatura empeora el ECE en `choice` (0,0361 → 0,0409) y en `score` (0,0336 → 0,0344), aunque mejora el NLL en los tres tipos.
- Riesgo de alucinación: no se documenta evaluación de fidelidad ni de tasas de error fuera de los conjuntos reportados.
- Sesgos conocidos: no disponibles.
- El dataset de entrenamiento solo se referencia por identificador (`lms18-backup/mobilemoe-decision-v1-data`); no se detalla su composición, tamaño ni procedencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lms18-backup/mobilemoe-decision-v1
- Modelo base: https://huggingface.co/facebook/MobileMoE-M-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/lms18-backup/mobilemoe-decision-v1-data
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.
