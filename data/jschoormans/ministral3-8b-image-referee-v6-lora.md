# jschoormans/ministral3-8b-image-referee-v6-lora

## Resumen

Ministral-3-8B Image Referee es un adaptador LoRA entrenado sobre el modelo multimodal `mistralai/Ministral-3-8B-Instruct-2512-BF16` que lo convierte en un juez (reward model) de edición de imágenes. Dado un cuádruple formado por imagen original, instrucción de edición y dos candidatas (A y B), el modelo emite un veredicto JSON estructurado que puntúa ambas propuestas y declara un ganador. Lo desarrolla el usuario `jschoormans` en el contexto de la competición White Circle Halo (pista `ft-mistral`), entrenado con la herramienta Halo 1.3.0 sobre una GPU H200 mediante Hugging Face Jobs.

El problema que resuelve es la evaluación automática de modelos de edición de imágenes: en lugar de depender de métricas de píxel o de anotadores humanos, se entrena un VLM para que razone sobre la fidelidad a la instrucción y la calidad de la edición. El adaptador está diseñado explícitamente para ser simétrico respecto al orden de las candidatas, de modo que la probabilidad de elegir a la ganadora real no dependa de si aparece en la posición izquierda o derecha.

La relevancia es doble: por un lado, demuestra que un ajuste LoRA de bajo coste (r=32, ~590 pasos, 5.000 filas) puede transformar un VLM de 8.000 millones de parámetros en un evaluador fiable de ediciones; por otro, mejora drásticamente la consistencia de orden frente al modelo base, que cae a un 5-25 % de aciertos en ambos órdenes según el benchmark. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre VLM Mistral (torre de visión Pixtral + proyector multimodal + LM Ministral-3) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 8.000 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (pesos safetensors del adaptador; el base admite BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un VLM de la familia Mistral que combina una torre de visión Pixtral, un proyector multimodal y el modelo de lenguaje Ministral-3-8B-Instruct. El ajuste LoRA apunta a `all-linear`, cubriendo tanto la torre de visión como el proyector y el LM, con rango `r=32` y `lora_alpha=64`. El entrenamiento se realizó con Halo 1.3.0 sobre 1× H200, con un learning rate de 2,5e-5, decaimiento coseno y 590 pasos, aproximadamente una época sobre 4.750 filas de entrenamiento.

Los datos son 5.000 filas con aumento simétrico de intercambio izquierda/derecha: 4.000 filas de alto margen (margin >= 2.0, deduplicadas por escena) de `TIGER-Lab/EditReward-Data` y 1.000 filas sintéticas con defectos controlados de `osunlp/MagicBrush` (50 % distorsión de proporción, 25 % derrame de color, 25 % desenfoque u oscurecimiento de fondo fuera de máscara), estrictamente disjuntas del split `MagicBrush dev`. La innovación técnica principal es el entrenamiento para consistencia de orden: cada escena se evalúa en ambos órdenes (A, B) y (B, A), y el objetivo es que el modelo seleccione a la ganadora real independientemente de la posición.

## Capacidades

- Evaluación de pares de imágenes editadas: compara (imagen original, instrucción, candidata A, candidata B) y emite un veredicto JSON con `left_if`, `left_qa`, `right_if`, `right_qa`, `left_score`, `right_score`, `winner` y `evidence`.
- Puntuación de fidelidad a la instrucción (IF) y de calidad de imagen (QA) para cada candidata.
- Consistencia de orden: el veredicto es simétrico respecto al intercambio de candidatas, propiedad que el modelo base no tiene de forma fiable.
- Detección de defectos sintéticos de edición: distorsión de proporción, derrame de color y desenfoque u oscurecimiento de fondo.
- Razonamiento multimodal sobre pares de imágenes y texto en un único prompt.
- Capacidad general del modelo base preservada: la comprobación de regresión sobre 10 prompts mantiene 9/10 aciertos, sin degradación.
- No disponible: soporte de tool calling, agentes, audio o thinking mode (no documentado para este adaptador).

## Casos de uso

- Evaluación automática de modelos de edición de imágenes: usar el adaptador como juez en pipelines de investigación para puntuar salidas de difusión o edición y seleccionar la mejor candidata sin anotación humana, aprovechando su 77,5 % de acierto en `EditReward-Bench`.
- Filtrado de datos de entrenamiento: puntuar pares de ediciones generadas para descartar muestras de baja calidad antes de alimentar un modelo de edición, usando los campos `left_score` y `right_score` como señal de margen.
- Control de calidad en producción de herramientas de edición: integrar el modelo como verificador que rechaza ediciones que no respetan la instrucción o que introducen artefactos (derrame de color, deformación), gracias a su 97,5 % de acierto en defectos sintéticos.
- Benchmarking interno de proveedores de edición: comparar dos versiones de un mismo sistema de edición sobre el mismo conjunto de instrucciones y elegir la mejor con un veredicto estructurado y evidencia textual.
- Investigación en reward models multimodales: servir como punto de partida (LoRA reutilizable) para experimentos de alineación de modelos de imagen, dado su bajo coste de entrenamiento (590 pasos, 5.000 filas).
- Aumento de datos con consistencia de orden: generar pares de entrenamiento en ambos órdenes y usar el veredicto del modelo como etiqueta débil para destilar un juez más pequeño o más rápido.
- Auditoría de sesgos posicionales: medir la consistencia de un evaluador comparando sus veredictos en ambos órdenes, tarea para la que este adaptador está explícitamente entrenado.

## Benchmarks y rendimiento

Resultados medidos por el autor comparando el modelo base con el adaptador `sft-v6-targeted`. Cada escena se evalúa en ambos órdenes (A, B) y (B, A); `both_ok` cuenta como correcta solo si el modelo elige a la ganadora real en ambos órdenes.

| Benchmark | Base Ministral-3-8B | sft-v6-targeted (este adaptador) |
|---|---:|---:|
| OOD `EditScore/EditReward-Bench` (80 escenas × 2 órdenes) | 60,6 % acc / 25,0 % both_ok / 28,8 % consist. | 77,5 % acc / 70,0 % both_ok / 85,0 % consist. |
| Frozen `EditReward-v2` (50 escenas × 2 órdenes) | 55,0 % acc / 10,0 % both_ok / 10,0 % consist. | 69,0 % acc / 56,0 % both_ok / 74,0 % consist. |
| `MagicBrush dev` defectos sintéticos (40 escenas × 2 órdenes) | 52,5 % acc / 5,0 % both_ok (Color 10 %, Prop 0 %) | 97,5 % acc / 95,0 % both_ok (Color 100 %, Prop 90 %) |
| Regresión de capacidad general (10 prompts) | 9/10 (90 %) | 9/10 (90 %), sin regresión |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El adaptador ocupa 0,2 GB; el modelo base de 8.000 millones en BF16 requiere del orden de 16 GB de VRAM solo para pesos, más memoria para activaciones y la torre de visión.
- GPU recomendadas: el autor entrenó sobre 1× H200. Para inferencia, una GPU con 24 GB o más (RTX 4090, L40S, A100 40 GB, H100) es un punto de partida razonable; no confirmado por el autor.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con el base en BF16 o cuantizado; no verificado en la información disponible.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `PeftModel` (receta oficial de la model card); vLLM, llama.cpp, Ollama o TGI no están documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-8B Image Referee (este) | 8.000 M (base) + LoRA | no disponible | Juez de edición de imágenes | Apache 2.0 | Hugging Face |
| Ministral-3-8B-Instruct (base) | 8.000 M | no disponible | VLM generalista | no disponible en la información | Hugging Face |
| EditReward (referencia de datos/benchmark) | no disponible | no disponible | Reward model de edición | no disponible | Hugging Face (TIGER-Lab) |

No se dispone de datos comparativos de rendimiento con otros reward models de edición en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el adaptador está entrenado para comparar pares de ediciones; fuera de esa tarea su comportamiento no está caracterizado.
- Dependencia del modelo base: requiere cargar `mistralai/Ministral-3-8B-Instruct-2512-BF16`; el adaptador por sí solo no es utilizable.
- Sesgos conocidos: no documentados por el autor; el entrenamiento con datos de alto margen de `EditReward-Data` y defectos sintéticos de `MagicBrush` puede no cubrir la distribución real de errores de edición.
- Riesgo de alucinación: el campo `evidence` es texto generado y puede no reflejar fielmente la comparación visual; conviene validar contra las puntuaciones.
- Consistencia de orden no perfecta: 85 % en `EditReward-Bench` y 74 % en `EditReward-v2`, lejos del 100 %; en producción puede invertirse el veredicto al cambiar el orden.
- Idiomas: no disponibles; el modelo base es multilingüe, pero el adaptador no documenta comportamiento por idioma.
- Uso comercial: la licencia Apache 2.0 lo permite, pero las licencias de los datasets de entrenamiento (`EditReward-Data`, `MagicBrush`) deben revisarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación independiente de los resultados reportados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/jschoormans/ministral3-8b-image-referee-v6-lora
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/TIGER-Lab/EditReward-Data
- Dataset de defectos sintéticos: https://huggingface.co/datasets/osunlp/MagicBrush
- Herramienta de entrenamiento Halo: imagen `public.ecr.aws/whitecircle/halo:hopper-1.3.0` (no se ha encontrado página pública)
