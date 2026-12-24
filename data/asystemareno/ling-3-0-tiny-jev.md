# AsystemAReno/Ling-3.0-tiny-JEV

## Resumen

Ling-3.0-tiny-JEV es un adaptador LoRA de tipo "decision model" (modelo de decisión) construido sobre el modelo base inclusionAI/Ling-3.0-tiny y afinado con el framework AReno, ambos del autor AsystemAReno. En lugar de generar texto libre, el modelo puntúa una lista de candidatos asociados a una pregunta y devuelve probabilidades calibradas, lo que lo convierte en una pieza para enrutamiento, clasificación y evaluaciones de sí/no dentro de pipelines agénticos.

El adaptador soporta tres tipos de pregunta (`choice`, `noul` para respuestas sí/no, y `score`) y se sirve a través de SGLang con backend CUDA o mediante AReno con backend CUDA o MLX, lo que facilita su despliegue tanto en GPUs NVIDIA como en Apple Silicon. El repositorio contiene únicamente los pesos del adaptador (0,3 GB), por lo que es imprescindible descargar y fusionar el modelo base antes de la inferencia.

Su relevancia inmediata viene de los resultados reportados en el benchmark JevBench231 (180/231 correctas, 77,92 % de precisión, Brier score de 0,3024 y ECE de 0,0474), que sitúan a este adaptador al nivel de modelos de decisión abiertos de mayor tamaño como Open-Jev 9B (77,49 %). Es, por tanto, una alternativa ligera y razonablemente calibrada para tareas de decisión estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre el transformer denso inclusionAI/Ling-3.0-tiny (arquitectura exacta del base: no disponible) |
| Parametros totales | No disponible (el repositorio del adaptador ocupa 0,3 GB; el total depende del modelo base) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible en la ficha del adaptador; los scripts de entrenamiento usan `--max-context-len 4096` |
| Tipos de cuantizacion | QLoRA durante fine-tuning en CUDA; `--q4` en MLX; cuantizaciones GGUF: no disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA; requiere fusionar con el modelo base) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (rango 16, alpha 32 según los hiperparámetros de ejemplo de la model card) entrenado sobre inclusionAI/Ling-3.0-tiny con el framework AReno. La tarea objetivo no es generación de texto sino scoring de candidatos: el modelo recibe un "state" y un conjunto de preguntas con criterios, y devuelve probabilidades sobre los candidatos definidos. Se contemplan tres modalidades de pregunta: `choice` (selección entre alternativas), `noul` (sí/no) y `score` (puntuación).

Los detalles sobre la arquitectura interna del modelo base, la composición del dataset de entrenamiento, el número de tokens utilizados o si hubo fases de RLHF o DPO no están disponibles en la información proporcionada. Los comandos de la model card indican un procedimiento de fine-tuning con `--lr 2e-4`, `--mini-bs 1`, `--epochs 1` y `--max-context-len 4096`, tanto en CUDA (con QLoRA) como en MLX (con cuantización de 4 bits tras fusionar). El despliegue con SGLang recomienda `--enable-deterministic-inference` y el backend de atención `flashinfer`.

## Capacidades

- Scoring de candidatos: devuelve probabilidades calibradas para opciones definidas en una pregunta de tipo `choice`.
- Preguntas binarias: modalidad `noul` para respuestas sí/no.
- Puntuación numérica: modalidad `score`.
- Integración con flujos agénticos: expuesta mediante endpoint `/v1/systemone` con payload JSON de estado y preguntas.
- Calibración de probabilidades: ECE de 0,0474 en JevBench231, indicador relevante para una decisión de enrutamiento fiable.
- Soporte de backend CUDA (SGLang y AReno) y Apple Silicon (AReno con MLX).
- No se reportan capacidades de generación de texto libre, visión, audio, tool calling ni multi-step reasoning más allá del scoring descrito.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el estado ("The customer requests a refund.") y una pregunta `choice` con criterios por equipo, y devuelve la probabilidad de que el ticket corresponda a facturación o a soporte técnico, integrable en un servicio HTTP en el puerto 8000.
- Clasificación de intención en chatbots: cada mensaje del usuario se evalúa contra un conjunto cerrado de intenciones y se elige la de mayor probabilidad, sin depender de salida en texto libre.
- Triaje de incidencias en CI/CD: dado un log de error como estado, una pregunta `choice` decide a qué etapa (build, test, despliegue) corresponde el fallo.
- Filtrado con umbral de confianza: usando la modalidad `noul` se decide si un documento cumple una política concreta; la probabilidad devuelta permite fijar un umbral de aceptación y derivar el caso a revisión humana.
- Priorización por score: la modalidad `score` permite ordenar candidatos (por ejemplo, tareas o clientes) por puntuación devuelta por el modelo.
- Evaluación de calidad de prompts y respuestas: comparar pares de candidatos y obtener probabilidades calibradas para construir evaluadores automáticos ligeros.
- Clasificación en entornos sin GPU NVIDIA: el backend MLX permite ejecutar el modelo fusionado en Mac con cuantización de 4 bits para prototipado local.

## Benchmarks y rendimiento

Resultados en JevBench231 reportados por el autor:

| Metric | Value |
|---|---:|
| Correctas | 180/231 |
| Accuracy | 77,92 % |
| Brier score ↓ | 0,3024 |
| ECE (10 bins) ↓ | 0,0474 |

Comparativa del ranking publicado en la model card (las puntuaciones de los modelos comparados son aportadas por el mantenedor y pueden usar configuraciones de evaluación distintas):

| Rank | Modelo | Correctas | Accuracy |
|---:|---|---:|---:|
| 1 | GPT-6 Astra | 231/231 | 100,00 % |
| 2 | GPT-5.6 Luna | 206/231 | 89,18 % |
| 3 | Jev 1.13.0 | 200/231 | 86,58 % |
| 4 | Open-Jev 27B v1.1 | 197/231 | 85,28 % |
| 5 | Ling-3.0-tiny-JEV | 180/231 | 77,92 % |
| 6 | Released Open-Jev 9B | 179/231 | 77,49 % |
| 7 | Released Open-Jev 2B | 150/231 | 64,94 % |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 0,3 GB, pero la inferencia necesita el modelo base fusionado; la VRAM total depende del tamaño de inclusionAI/Ling-3.0-tiny, no disponible en la información proporcionada.
- GPU recomendadas: no se especifican; la model card muestra comandos para backend CUDA (GPUs NVIDIA) y backend MLX (Apple Silicon).
- Entrenamiento: los ejemplos usan QLoRA en CUDA o cuantización de 4 bits en MLX, con `--world-size 1 --tp-size 1`, lo que indica ejecución en una sola GPU.
- Opciones de despliegue: SGLang (`sglang serve` con `--trust-remote-code`, `--attention-backend flashinfer` y `--enable-deterministic-inference`) y AReno (`areno serve --sgl-jev` con backend CUDA o MLX).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Accuracy JevBench231 | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Ling-3.0-tiny-JEV | 77,92 % | Adaptador LoRA sobre Ling-3.0-tiny | No disponible | No disponible | Hugging Face (público) |
| Released Open-Jev 9B | 77,49 % | 9B (según la model card) | No disponible | No disponible | Público |
| Released Open-Jev 2B | 64,94 % | 2B (según la model card) | No disponible | No disponible | Público |
| Open-Jev 27B v1.1 | 85,28 % | 27B (según la model card) | No disponible | No disponible | Público |
| Jev 1.13.0 | 86,58 % | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un adaptador: sin descargar y fusionar inclusionAI/Ling-3.0-tiny no funciona. La model card exige usar el modelo base en punto flotante original como entrada de la fusión.
- La licencia no está indicada ni en la ficha ni en la información de Hugging Face, por lo que no se puede asumir uso comercial sin verificarla directamente en el repositorio.
- no se especifican los idiomas soportados; no se puede asumir cobertura multilingüe.
- El modelo no genera texto: está limitado a scoring de candidatos y devuelve probabilidades; no es un asistente conversacional.
- Solo hay resultados de un único benchmark (JevBench231), publicado por el mantenedor, con evaluaciones de los modelos rivales aportadas por el mismo mantenedor y potencialmente no comparables por configuración.
- Riesgo de alucinación no evaluado; el modelo no puede rechazar fuera de su conjunto de candidatos salvo por la probabilidad devuelta, lo que traslada la responsabilidad al umbral de decisión.
- El soporte de despliegue requiere `--trust-remote-code`, lo que implica ejecutar código no auditado.
- Los datos de calibración (ECE 0,0474, Brier 0,3024) son de un único conjunto; no hay evidencia de que se mantengan en dominios distintos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AsystemAReno/Ling-3.0-tiny-JEV
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Framework AReno: https://github.com/inclusionAI/AReno
- Imagen del ranking JevBench231: https://huggingface.co/AsystemAReno/Ling-3.0-tiny-JEV/blob/main/jevbench231-ranking.png
