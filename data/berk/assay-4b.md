# Berk/assay-4b

## Resumen

assay-4b es un modelo de decisión calibrada desarrollado por Berk, construido sobre el backbone Qwen/Qwen3-4B-Base mediante un adaptador LoRA (r=16, alpha=32) con los pesos fusionados en el repositorio. No es un modelo generativo de texto: recibe un estado y un conjunto de preguntas tipadas con nombre (`bool` sí/no, `choice` sobre 2 a 255 opciones descritas, `score` sobre 2 a 10 niveles ordenados) y devuelve, en un único forward pass, una distribución de probabilidad por pregunta, una confianza y una puntuación de evidencia. Como no genera texto, ninguna respuesta puede salirse del esquema definido.

Su propuesta diferencial es la abstención calibrada mediante predicción conformal: en tareas nunca vistas actúa sobre el 75% de las preguntas bool con un 10,2% de error, y sobre el 74% de las choice con un 8,0%, entregando el resto en lugar de adivinar. La precisión en esas tareas no vistas es de 0,803, con ECE de 0,023 tras escalado de temperatura (1,263 ajustada en el split de calibración).

El modelo es relevante para pipelines que necesitan decisiones estructuradas con garantías estadísticas de cobertura y error, en lugar de umbrales sobre softmax ajustados a ojo. Cuenta con 4.022.468.096 parámetros, licencia Apache 2.0 y está orientado exclusivamente al inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Base) con adaptador LoRA fusionado y cabeza de evidencia lineal |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos fusionados y `adapter/`; cabeza en `assay_head.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Base y aplica un LoRA con r=16, alpha=32, learning rate 5e-05, 1,0 época y batch 8 con acumulación de 1. La respuesta se lee de los logits de siguiente token del propio modelo sobre los tokens de etiqueta de cada opción, en una única posición de decisión, de modo que la competencia zero-shot del modelo base es el punto de partida. Las preguntas se organizan como ramas aisladas sobre un estado compartido mediante máscara de atención en bloque y posiciones reiniciadas, lo que garantiza que las peticiones empaquetadas y las separadas coincidan exactamente.

El entrenamiento usa entropía cruzada contra objetivos suaves: distribuciones humanas de etiquetas cuando la fuente las tiene, suavizado SORD para preguntas ordinales y one-hot en el resto. Las opciones de las preguntas choice se barajan por ejemplo. Una cabeza de evidencia (lineal sobre el token de decisión) predice si el estado respalda la pregunta, entrenada con negativos de pasajes intercambiados. Se aplica una temperatura global de 1,263 ajustada en el split de calibración y sin modificar en el resto de dominios. El fichero `conformal.json` contiene umbrales por tipo de pregunta (alpha 0,1, delta 0,05) que el servidor `assay.server` devuelve como `act` y `set` en cada respuesta.

## Capacidades

- Clasificación zero-shot con preguntas tipadas: bool, choice (2 a 255 opciones) y score (2 a 10 niveles ordenados).
- Salida estructurada garantizada: al no generar texto, no hay riesgo de respuestas fuera de esquema.
- Distribución de probabilidad calibrada por pregunta, más confianza y puntuación de evidencia.
- Abstención conformal con cobertura y tasa de error controladas por tipo de pregunta.
- Predicción de conjuntos de opciones no descartables (prediction sets) además de la respuesta puntual.
- Aislamiento de preguntas sobre un estado compartido con equivalencia exacta entre empaquetado y peticiones separadas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Moderación de contenido con abstención: formular preguntas bool sobre un texto (por ejemplo, si infringe una política) y derivar a revisión humana las respuestas marcadas como no actuables, gracias a la tasa de error controlada del 10,2% en tareas no vistas.
- Enrutamiento de tickets de soporte: usar preguntas choice sobre categorías descritas para clasificar la incidencia y escalar automáticamente cuando el conjunto de predicción contenga más de una opción viable.
- Extracción de señales en documentos largos: plantear varias preguntas tipadas sobre un mismo estado compartido y aprovechar el empaquetado (24 preguntas en 56,5 ms frente a 543,7 ms en peticiones separadas en una RTX 5090) para reducir coste.
- Evaluación de calidad de pares de frases: preguntas bool o score sobre similitud, implicación o paráfrasis, con probabilidad calibrada que permite fijar umbrales de aceptación con garantías estadísticas.
- Anotación asistida con control de error: generar etiquetas con distribución de probabilidad y marcar para revisión humana solo los casos en que el modelo no actúa, reduciendo el coste de anotación manteniendo una cota de error.
- Filtrado previo en pipelines RAG: comprobar con preguntas bool si un pasaje respalda una afirmación antes de usarlo como contexto, apoyándose en la cabeza de evidencia entrenada con negativos de pasajes intercambiados.
- Cumplimiento normativo y auditoría: registrar por cada decisión la probabilidad, la confianza y el conjunto de opciones no descartadas, lo que facilita la trazabilidad frente a clasificadores opacos.

## Benchmarks y rendimiento

Evaluación del autor sobre splits propios:

| Split | n | Precisión | Brier | NLL | ECE | Errores confiados |
|---|---|---|---|---|---|---|
| Tareas vistas (dev), raw | 6113 | 0,791 | 0,291 | 0,545 | 0,046 | 0,033 |
| Tareas vistas (dev), scaled | 6113 | 0,791 | 0,287 | 0,531 | 0,027 | 0,017 |
| Tareas no vistas (holdout), raw | 2020 | 0,803 | 0,273 | 0,510 | 0,040 | 0,033 |
| Tareas no vistas (holdout), scaled | 2020 | 0,803 | 0,271 | 0,490 | 0,023 | 0,018 |
| kev transfer-v4 dev, raw | 764 | 0,784 | 0,314 | 0,580 | 0,099 | 0,054 |
| kev transfer-v4 dev, scaled | 764 | 0,784 | 0,302 | 0,538 | 0,061 | 0,034 |

Desglose por fuente en transfer-v4:

| Fuente | n | Precisión | Brier | ECE |
|---|---|---|---|---|
| composition_held_and_or | 32 | 0,875 | 0,154 | 0,130 |
| composition_held_conditional | 32 | 0,750 | 0,384 | 0,207 |
| composition_held_or_not | 32 | 0,875 | 0,279 | 0,154 |
| contrastive_authorization | 40 | 1,000 | 0,000 | 0,002 |
| contrastive_deadline | 40 | 0,975 | 0,125 | 0,227 |
| emotion | 116 | 0,552 | 0,569 | 0,118 |
| mmlu | 116 | 0,690 | 0,417 | 0,147 |
| paws | 80 | 0,738 | 0,387 | 0,142 |
| qnli | 80 | 0,887 | 0,165 | 0,057 |
| sciq | 116 | 0,948 | 0,074 | 0,037 |
| tweet_offensive | 80 | 0,700 | 0,405 | 0,156 |

Abstención en dominios no vistos:

| Split | Tipo | Cobertura | Tamaño de conjunto | Tasa de actuación / error entre actuadas |
|---|---|---|---|---|
| Tareas no vistas | bool | 0,86 | 1,07 | 75% / 10,2% |
| Tareas no vistas | choice | 0,93 | 1,37 | 74% / 8,0% |
| Tareas no vistas | score | 0,81 | 2,10 | sin umbral |
| Suite de transferencia | bool | 0,82 | 1,02 | 85% / 14,2% |
| Suite de transferencia | choice | 0,88 | 1,37 | 73% / 13,7% |
| Suite de transferencia | score | 1,00 | 1,55 | sin umbral |

Latencia en una RTX 5090 (bf16, transformers, preguntas empaquetadas sobre un estado frente a peticiones separadas):

| Preguntas | Empaquetado (ms) | Separadas (ms) |
|---|---|---|
| 1 | 22,9 | 22,6 |
| 3 | 22,9 | 68,2 |
| 6 | 33,3 | 136,0 |
| 12 | 33,0 | 271,8 |
| 24 | 56,5 | 543,7 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 8 GB solo para pesos (4,02B parámetros), más overhead de activaciones y KV cache; el autor reporta ejecución en una RTX 5090 en bf16.
- GPU recomendadas: RTX 5090 (mediciones publicadas), A100 y H100 para despliegues de mayor concurrencia; tarjetas consumer de 12-16 GB o superiores deberían acomodar el modelo en bf16, aunque no hay mediciones publicadas.
- Cabe en GPU consumer: sí, según la medición del autor en RTX 5090; no se han publicado pruebas en gamas inferiores.
- Opciones de despliegue: transformers (los pesos fusionados cargan como cualquier checkpoint Qwen), `assay.server` del repositorio de GitHub y text-generation-inference (tag `text-generation-inference`). No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput: 22,9 ms para 1 pregunta empaquetada y 56,5 ms para 24 preguntas sobre un mismo estado en RTX 5090 bf16; el empaquetado reduce el coste de 543,7 ms a 56,5 ms con 24 preguntas.

## Comparativa con modelos similares

Comparación dentro de la propia familia Assay, con datos del autor (precisión / Brier):

| Modelo | Tamaño | Tareas no vistas | transfer-v4 |
|---|---|---|---|
| assay-0.6b | 0,6B | 0,704 / 0,397 | 0,636 / 0,499 |
| assay-1.7b | 1,7B | 0,752 / 0,334 | 0,670 / 0,436 |
| assay-4b | 4B | 0,803 / 0,271 | 0,784 / 0,302 |
| assay-8b | 8B | no disponible (entrada truncada) | no disponible (entrada truncada) |

Frente a clasificadores zero-shot convencionales basados en NLI o en modelos generativos con umbral sobre softmax, assay-4b aporta conjuntos de predicción conformales con cobertura declarada y una tasa de error controlada entre las respuestas actuadas, algo que esas alternativas no ofrecen de serie. No se dispone de comparaciones publicadas con modelos externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no hay soporte declarado para otros idiomas.
- No genera texto: no sirve para tareas de generación, resumen, traducción ni diálogo abierto.
- Los umbrales conformales están ajustados sobre el split de calibración de las tareas de entrenamiento; la garantía de cobertura y error solo es válida para entradas con esa distribución. En tareas no vistas la cobertura baja a 0,86 (bool) y 0,93 (choice), y en la suite de transferencia el error entre actuadas sube al 14,2% (bool) y 13,7% (choice).
- Las preguntas score no reciben umbral de actuación, porque la precisión exacta de nivel no es la noción de error adecuada para respuestas ordinales.
- Riesgo de alucinación estructuralmente distinto al de un modelo generativo: el modelo no inventa texto, pero puede asignar alta probabilidad a una opción incorrecta; los errores confiados (p ≥ 0,9 e incorrectos) son del 1,8% tras escalado en tareas no vistas y del 3,4% en la suite de transferencia.
- Rendimiento bajo en algunas fuentes de transferencia: emotion (0,552) y mmlu (0,690) son los puntos más débiles reportados.
- El modelo está entrenado con 1,0 época sobre un backbone de 4B; no se detalla la composición ni el volumen del dataset de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-4B-Base y refitear los umbrales conformales con datos propios etiquetados mediante `python -m assay.conformal` antes de producción.
- No se han publicado datos sobre longitud de contexto, cuantizaciones soportadas ni comportamiento en hardware consumer de gama baja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Berk/assay-4b
- Código, servidor y receta de entrenamiento: https://github.com/bgokden/assay
- Colección Assay: https://huggingface.co/collections/Berk/assay-calibrated-typed-decisions-6ab2fcb2b7eea0b7aaf785ab
- assay-0.6b: https://huggingface.co/Berk/assay-0.6b
- assay-1.7b: https://huggingface.co/Berk/assay-1.7b
- Suite de evaluación kev: https://huggingface.co/datasets/jaredpalmer/kev-suites
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
