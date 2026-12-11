# DanKau/g2-guard-onnx

## Resumen

G2-Guard (ONNX) es una exportación a formato ONNX del modelo `fastino/gliguard-LLMGuardrails-300M`, un clasificador de guardarraíles (guardrails) para moderación de prompts y respuestas de LLM. Desarrollado por el usuario DanKau a partir del modelo base de Fastino, el modelo resuelve el problema de la moderación de contenido en pipelines de LLM mediante clasificación estructurada en lugar de generación: detecta seguridad, toxicidad, jailbreak y rechazo como etiquetas, no como texto libre.

El modelo base es un encoder DeBERTa-v3-base de aproximadamente 300 millones de parámetros, fine-tuneado desde `fastino/gliner2-base-v1`. Esta exportación elimina la dependencia de PyTorch, permitiendo su despliegue con ONNX Runtime. Es relevante para entornos de producción donde se necesita filtrar entradas y salidas de LLM con baja latencia y sin cargar un framework de deep learning completo.

La exportación incluye variantes optimizadas para CPU y GPU, y verifica la paridad numérica con la implementación nativa en PyTorch (diferencia máxima de 3,8e-06 en ONNX Runtime frente a PyTorch, y 94/94 fixtures de clasificación reproducidas con desviación inferior a 0,05 en etiqueta y puntuación).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-v3-base con cabeza de clasificación (Linear 768→1536 → ReLU → Linear 1536→1) y rutas auxiliares de span representation y count embedding |
| Parámetros totales | ~300M (heredados del modelo base `gliguard-LLMGuardrails-300M`) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repositorio contiene pesos ONNX en precisión original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder.onnx`, `encoder_cuda.onnx`, `classifier.onnx`, `span_rep.onnx`, `count_embed.onnx`) más tokenizer y configuración en JSON |

## Arquitectura y entrenamiento

El modelo es un encoder DeBERTa-v3-base que procesa conjuntamente un prompt de esquema (schema prompt) y el texto a clasificar. Sobre la representación del encoder se aplica una cabeza de clasificación que puntúa cada marcador `[L]` presente en la entrada, produciendo una etiqueta y una puntuación por marcador. Además, incorpora una ruta de representación de spans para reconocimiento de entidades y una capa de count embedding.

El checkpoint deriva de `fastino/gliner2-base-v1` y utiliza la variante `count_lstm_v2`, que difiere de `count_lstm` (usada en `gliner2-multi-v1`/`-large-v1`) en que, tras la GRU compartida, suma las embeddings de etiqueta y las procesa con un pequeño transformer que atiende a través del conjunto de etiquetas. Esto implica que la embedding transformada de una etiqueta depende de qué otras etiquetas se incluyan en la misma petición. La exportación desenrolla la GRU para count=1 y reimplementa la atención con reshapes agnósticos a la forma, permitiendo cualquier número de etiquetas en `count_embed.onnx`.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La innovación técnica destacable de esta exportación es la reescritura de la operación `Expand` + `GatherElements` de posiciones relativas de DeBERTa como un `Gather` sobre las puntuaciones aplanadas en `encoder_cuda.onnx`, con salidas bit-idénticas y aproximadamente 1,3 veces más rápido en GPU (más lento en CPU).

## Capacidades

- Clasificación de texto para moderación: detección de seguridad, toxicidad, jailbreak y rechazo en prompts y respuestas de LLM.
- Clasificación estructurada multi-etiqueta mediante marcadores `[L]` en el prompt de esquema, con puntuación por etiqueta.
- Reconocimiento de entidades mediante la ruta de span representations (`span_rep.onnx`).
- Soporte de un número arbitrario de etiquetas por petición gracias a la reimplementación agnóstica a la forma del count embedding.
- Inferencia sin dependencia de PyTorch, únicamente con ONNX Runtime.
- Variante optimizada para GPU (`encoder_cuda.onnx`) y variante para CPU (`encoder.onnx`).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni modo thinking; es un modelo exclusivamente de clasificación.

## Casos de uso

- Moderación de entradas de usuario en chatbots: el modelo clasifica el prompt entrante contra un esquema de etiquetas (toxicidad, jailbreak, contenido inseguro) antes de enviarlo al LLM generativo, actuando como filtro previo de baja latencia al ser un encoder de 300M.
- Filtrado de salidas de LLM: se aplica el clasificador a la respuesta generada para detectar contenido tóxico o inseguro antes de mostrarla al usuario final, con la ventaja de no requerir una segunda generación.
- Detección de jailbreak en producción: integrado como paso de clasificación en el pipeline de inferencia, permite bloquear prompts adversariales mediante la etiqueta correspondiente del esquema, sin depender de heurísticas frágiles.
- Detección de rechazos (refusal detection): clasifica si una respuesta del modelo es un rechazo, útil para monitorizar la tasa de rechazos en sistemas desplegados y ajustar políticas.
- Despliegue en entornos sin PyTorch: al ser una exportación ONNX, se puede servir con ONNX Runtime en infraestructura ligera (contenedores mínimos, edge, servicios en C++/C#/Java) sin instalar el stack de PyTorch.
- Extracción de entidades en textos moderados: la ruta `span_rep.onnx` permite identificar entidades dentro del texto clasificado, combinando moderación y reconocimiento de entidades en una sola pasada.
- Servicio de clasificación por lotes en CPU: la variante `encoder.onnx` está pensada para CPU, adecuada para procesar grandes volúmenes de textos en pipelines de auditoría offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de paridad de la exportación:

| Métrica | Resultado |
|---|---|
| Diferencia máxima elementwise (desenrollado de GRU) | 1,9e-06 |
| Diferencia máxima ONNX Runtime vs PyTorch | 3,8e-06 |
| Fixtures de clasificación reproducidas (etiqueta y puntuación dentro de 0,05) | 94/94 |
| Aceleración de `encoder_cuda.onnx` frente a `encoder.onnx` en GPU | ~1,3x |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~300M parámetros en precisión original (fp32) el peso ronda 1,2 GB, y el repositorio completo ocupa 1,6 GB incluyendo todas las variantes ONNX.
- GPU recomendadas: no se especifican modelos concretos; la variante `encoder_cuda.onnx` está optimizada para GPU y la variante `encoder.onnx` para CPU.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de ~300M parámetros, aunque no se confirma en la documentación.
- Opciones de despliegue: ONNX Runtime (CPU o GPU) sin dependencia de PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; solo se indica que `encoder_cuda.onnx` es ~1,3x más rápido en GPU y más lento en CPU que `encoder.onnx`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DanKau/g2-guard-onnx | ~300M | no disponible | ONNX | Apache 2.0 | Exportación ONNX sin PyTorch; variantes CPU/GPU |
| fastino/gliguard-LLMGuardrails-300M | ~300M | no disponible | PyTorch (safetensors, presumiblemente) | Apache 2.0 | Modelo base original; requiere PyTorch |
| fastino/gliner2-base-v1 | no disponible | no disponible | no disponible | no disponible | Modelo del que se fine-tuneó el guardrail; tarea de reconocimiento de entidades |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de clasificación, no generativo: no puede producir texto, razonar ni responder preguntas.
- No se documentan los idiomas soportados; el comportamiento multilingüe es desconocido y debe validarse antes de usarlo en producción fuera del inglés.
- No se especifica la longitud máxima de contexto; entradas largas pueden truncarse o fallar según la configuración del tokenizer.
- Los sesgos del modelo base no están documentados en la información disponible; al ser un moderador, existe riesgo de falsos positivos o negativos sistemáticos sobre determinados grupos o registros lingüísticos.
- La dependencia del conjunto de etiquetas en `count_embed.onnx` (v2) implica que las embeddings transformadas cambian según las etiquetas incluidas en cada petición; los resultados no son independientes del esquema elegido.
- La licencia Apache 2.0 permite uso comercial, pero el crédito del modelo corresponde a Fastino; esta exportación solo redistribuye los mismos pesos en otra serialización.
- El repositorio tiene muy pocas descargas (24) y ningún like, por lo que la validación comunitaria es prácticamente nula.
- No se documentan procesos de calibración, umbrales recomendados ni evaluación sobre datasets de moderación estándar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DanKau/g2-guard-onnx
- Modelo base: https://huggingface.co/fastino/gliguard-LLMGuardrails-300M
- Modelo del que deriva el fine-tune: https://huggingface.co/fastino/gliner2-base-v1
- Organización Fastino: https://huggingface.co/fastino
