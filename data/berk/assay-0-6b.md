# Berk/assay-0.6b

## Resumen

Assay-0.6b es un modelo de decisión tipada calibrada construido sobre el backbone Qwen/Qwen3-0.6B-Base mediante un adaptador LoRA fusionado. Lo desarrolla el autor independiente Berk y resuelve un problema concreto: dado un estado (un texto) y un conjunto de preguntas tipadas con nombre (booleanas sí/no, de elección entre 2 y 255 opciones descritas, o de puntuación sobre 2 a 10 niveles ordenados), devuelve una distribución de probabilidad por pregunta, una confianza y una puntuación de evidencia. No genera texto libre, de modo que la salida no puede salirse del esquema definido.

Su relevancia reside en el mecanismo de abstención: en lugar de aplicar un umbral sobre un softmax ajustado a ojo, utiliza conjuntos de predicción conformes con una tasa de error objetivo. En tareas nunca vistas, el modelo actúa sobre el 49% de las preguntas booleanas con un 14,8% de error y sobre el 39% de las de elección con un 5,6% de error, cediendo el resto en lugar de adivinar. La precisión en esas tareas no vistas es de 0,704.

Con 596.049.920 parámetros y un repositorio de 1,2 GB, es un modelo pequeño orientado a clasificación zero-shot y salida estructurada, no a generación. Forma parte de una familia (0.6b, 1.7b, 4b, 8b y otros dos modelos) publicada en la colección Assay de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA fusionado (r=16, alpha=32) y cabeza de evidencia lineal |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, presumiblemente bf16; el autor reporta latencia en bf16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos fusionados y adaptador en `adapter/`; cabeza de evidencia en `assay_head.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B-Base y se afina con un adaptador LoRA de rango 16 y alpha 32, tasa de aprendizaje 5e-05, una época, batch de 8 con acumulación de 1. Los pesos fusionados están en el repositorio y cargan con transformers como cualquier checkpoint de Qwen. La respuesta no se genera token a token: se lee de los logits del siguiente token del propio modelo sobre los tokens de etiqueta de las opciones, en una única posición de decisión, de modo que la competencia zero-shot del modelo base es el punto de partida. Las preguntas se organizan como ramas aisladas sobre un estado compartido mediante máscara de atención en bloque y posiciones reiniciadas, de forma que las peticiones empaquetadas y las separadas coinciden exactamente.

El entrenamiento usa entropía cruzada contra objetivos suaves: distribuciones de etiquetas humanas cuando la fuente las tiene, niveles suavizados con SORD para preguntas ordinales y one-hot en el resto. Las opciones de elección se barajan por ejemplo. Una cabeza de evidencia lineal sobre el token de decisión predice si el estado respalda la pregunta, entrenada con negativos de pasajes intercambiados. Se ajusta una temperatura global de 1,199 sobre la partición de calibración de las tareas de entrenamiento y se aplica sin cambios en el resto. Los umbrales de abstención se guardan en `conformal.json` por tipo de pregunta, con alpha 0,1 y delta 0,05.

## Capacidades

- Clasificación zero-shot tipada: preguntas booleanas, de elección entre 2 y 255 opciones descritas y de puntuación sobre 2 a 10 niveles ordenados.
- Salida estructurada garantizada: al no generar texto, ninguna respuesta puede quedar fuera del esquema.
- Distribución de probabilidad calibrada por pregunta, con confianza y puntuación de evidencia.
- Abstención conforme: devuelve el conjunto de opciones no descartables y la decisión de actuar o ceder según umbrales ajustados.
- Procesamiento de múltiples preguntas sobre un mismo estado en un solo paso forward (ramas empaquetadas).
- Capacidad de reajustar la calibración sobre datos propios etiquetados mediante `python -m assay.conformal`.
- Sin soporte documentado de tool calling, agentes, visión ni audio.
- Multilingüe limitado: solo inglés declarado.

## Casos de uso

- Moderación y clasificación de contenido: enviar un texto como estado y preguntas booleanas tipadas (por ejemplo, si es ofensivo o si infringe una política), usando el conjunto de predicción y la abstención para derivar los casos dudosos a revisión humana en lugar de forzar una etiqueta.
- Enrutamiento de tickets de soporte: preguntas de elección entre categorías descritas para asignar un ticket a un equipo; la salida estructurada elimina el parseo de texto y la calibración permite umbralizar la confianza por categoría.
- Encuestas y anotación asistida: preguntas de puntuación ordinal sobre reseñas o respuestas abiertas, aprovechando el suavizado SORD para niveles ordenados y devolviendo la distribución completa en lugar de una única etiqueta.
- Verificación de afirmaciones y QA de opción múltiple: usar el modelo como clasificador de opciones sobre pasajes, con la cabeza de evidencia indicando si el estado respalda la pregunta, útil en pipelines de control de calidad documental.
- Filtrado previo en pipelines de datos: clasificar pares o registros con varias preguntas booleanas empaquetadas sobre un mismo estado, con latencia casi constante (17-22 ms hasta 24 preguntas en una RTX 5090) frente a peticiones separadas.
- Sistemas con requisito de abstención explícita: cualquier flujo donde sea preferible ceder que arriesgar una respuesta errónea con alta confianza, como triaje médico administrativo o revisión de cumplimiento, reajustando los umbrales conformes sobre datos propios.
- Clasificación de intenciones en asistentes conversacionales: preguntas de elección con opciones descritas para determinar la intención del turno antes de derivar a un generador mayor.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| split | n | accuracy | Brier | NLL | ECE | errores confiados |
|---|---|---|---|---|---|---|
| seen tasks (dev), raw | 6113 | 0.705 | 0.395 | 0.761 | 0.057 | 0.030 |
| seen tasks (dev), scaled | 6113 | 0.705 | 0.391 | 0.744 | 0.030 | 0.019 |
| unseen tasks (holdout), raw | 2020 | 0.704 | 0.402 | 0.732 | 0.052 | 0.031 |
| unseen tasks (holdout), scaled | 2020 | 0.704 | 0.397 | 0.705 | 0.037 | 0.019 |
| kev transfer-v4 dev, raw | 764 | 0.636 | 0.517 | 0.912 | 0.157 | 0.077 |
| kev transfer-v4 dev, scaled | 764 | 0.636 | 0.499 | 0.851 | 0.124 | 0.045 |

Las tareas no vistas son once datasets nunca usados en entrenamiento: bbc_news, app_reviews, scitail, medical_questions_pairs, tweet_irony, ethos, stance_climate, dream, copa, truthful_qa y hh_rlhf. La suite transfer-v4 procede de jaredpalmer/kev-suites (mmlu, emotion, sciq, tweet_offensive, qnli, paws y variantes sintéticas de reglas), sin fuentes presentes en los datos de entrenamiento. Brier es la suma multiclase de errores al cuadrado (0-2), ECE usa 15 bins y los errores confiados son respuestas con p >= 0,9 que resultan incorrectas.

Desglose por fuente de transfer-v4:

| Fuente | n | accuracy | Brier | ECE |
|---|---|---|---|---|
| composition_held_and_or | 32 | 0.500 | 0.667 | 0.331 |
| composition_held_conditional | 32 | 0.625 | 0.616 | 0.348 |
| composition_held_or_not | 32 | 0.562 | 0.470 | 0.273 |
| contrastive_authorization | 40 | 0.500 | 0.837 | 0.450 |
| contrastive_deadline | 40 | 0.925 | 0.214 | 0.269 |
| emotion | 116 | 0.457 | 0.708 | 0.235 |
| mmlu | 116 | 0.457 | 0.636 | 0.168 |
| paws | 80 | 0.588 | 0.548 | 0.266 |
| qnli | 80 | 0.775 | 0.313 | 0.107 |
| sciq | 116 | 0.888 | 0.193 | 0.068 |
| tweet_offensive | 80 | 0.713 | 0.445 | 0.177 |

Abstención en tareas no vistas y en la suite de transferencia:

| split | tipo | cobertura | tamano del conjunto | tasa de acción / error entre actuadas |
|---|---|---|---|---|
| unseen tasks | bool | 0.88 | 1.28 | 49% / 14.8% |
| unseen tasks | choice | 0.92 | 1.80 | 39% / 5.6% |
| unseen tasks | score | 0.77 | 2.37 | sin umbral |
| transfer suite | bool | 0.74 | 1.17 | 68% / 31.2% |
| transfer suite | choice | 0.87 | 1.91 | 36% / 15.8% |
| transfer suite | score | 1.00 | 1.75 | sin umbral |

Latencia en una RTX 5090 en bf16 con transformers (preguntas empaquetadas frente a peticiones separadas):

| preguntas | empaquetado (ms) | separado (ms) |
|---|---|---|
| 1 | 17.4 | 17.2 |
| 3 | 18.1 | 52.2 |
| 6 | 20.9 | 104.1 |
| 12 | 18.8 | 207.6 |
| 24 | 21.8 | 416.7 |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,2 GB, por lo que en bf16 la inferencia requiere del orden de 1,5-2 GB incluyendo activaciones y cabeza de evidencia; en fp32 rondaría 2,5-3 GB. Cifra exacta no disponible.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, RTX 5090 y similares con 8 GB o más.
- GPU profesionales: A100, H100 y L4 no son necesarias por tamaño, pero permiten mayor throughput en batching.
- Despliegue: transformers (carga como cualquier checkpoint de Qwen), text-generation-inference (etiqueta tgi en el repositorio) y el servidor propio `assay.server` del proyecto. Soporte de llama.cpp, Ollama o vLLM no documentado.
- Latencia reportada: 17,4 ms para una pregunta y 21,8 ms para 24 preguntas empaquetadas sobre un mismo estado en una RTX 5090; el empaquetado reduce de forma casi lineal el coste frente a peticiones separadas (416,7 ms para 24 peticiones).
- Throughput exacto en otras GPU: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas no vistas (accuracy / Brier) | transfer-v4 (accuracy / Brier) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| assay-0.6b | 0.6B | no disponible | 0.704 / 0.397 | 0.636 / 0.499 | Apache 2.0 | Hugging Face |
| assay-1.7b | 1.7B | no disponible | 0.752 / 0.334 | 0.670 / 0.436 | no disponible | Hugging Face |
| assay-4b | 4B | no disponible | 0.803 / 0.271 | 0.784 / 0.302 | no disponible | Hugging Face |
| Qwen/Qwen3-0.6B-Base | 0.6B | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparación más directa es con el modelo base Qwen3-0.6B-Base, que no ofrece salida tipada ni calibración conforme; assay-0.6b lo envuelve para producir decisiones estructuradas con abstención. Dentro de la propia familia, cada salto de tamaño mejora tanto la precisión como el Brier, a cambio de mayores requisitos de memoria. No se dispone de datos de benchmarks de clasificadores zero-shot alternativos de tamaño comparable en la información proporcionada.

## Limitaciones y advertencias

- Solo admite inglés; el rendimiento en otros idiomas no está evaluado y previsiblemente será deficiente.
- La precisión en tareas no vistas es 0,704, con un Brier de 0,397; en la suite de transferencia baja a 0,636. No es un modelo de propósito general.
- El rendimiento en algunas fuentes de transferencia es bajo: emotion (0,457), mmlu (0,457) y composition_held_and_or (0,500), con ECE elevado en contrastive_authorization (0,450).
- La garantía de abstención conforme solo es válida para entradas distribuidas como la partición de calibración; en la suite de transferencia la tasa de error entre respuestas actuadas sube al 31,2% en booleanas. Es necesario reajustar los umbrales con datos propios etiquetados.
- Las preguntas de puntuación suelen carecer de umbral de acción, porque la exactitud por nivel no es la noción de error adecuada para respuestas ordinales.
- Riesgo de alucinación estructuralmente limitado al no generar texto, pero persisten errores de clasificación con alta confianza (3,1% de errores confiados en crudo, 1,9% tras escalado).
- Sesgos: no documentados por el autor; al heredar el backbone Qwen3, puede arrastrar sesgos de sus datos de entrenamiento.
- Licencia Apache 2.0, que permite uso comercial; deben conservarse los avisos correspondientes.
- El modelo tiene 152 descargas y 0 likes, por lo que la validación comunitaria es escasa; conviene tratarlo como experimental en producción.
- No se documentan soporte de tool calling, agentes ni contexto largo; el uso previsto es la clasificación tipada de un estado con preguntas acotadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Berk/assay-0.6b
- Código, servidor y receta de entrenamiento: https://github.com/bgokden/assay
- Colección Assay: https://huggingface.co/collections/Berk/assay-calibrated-typed-decisions-6ab2fcb2b7eea0b7aaf785ab
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Suite de evaluación kev-suites: https://huggingface.co/datasets/jaredpalmer/kev-suites
- Modelos de la familia: https://huggingface.co/Berk/assay-1.7b, https://huggingface.co/Berk/assay-4b
