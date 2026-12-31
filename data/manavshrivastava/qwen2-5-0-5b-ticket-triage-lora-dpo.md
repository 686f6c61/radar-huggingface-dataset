# manavshrivastava/qwen2.5-0.5b-ticket-triage-lora-dpo

## Resumen

`manavshrivastava/qwen2.5-0.5b-ticket-triage-lora-dpo` es un adaptador LoRA sobre el modelo base `Qwen/Qwen2.5-0.5B-Instruct`, publicado en Hugging Face por Manav Shrivastava. Su tarea concreta es el triaje de tickets de soporte: recibir un ticket en inglés y devolver JSON estricto con la cola asignada (`billing`, `technical`, `account` o `feature_request`) y un motivo breve. El artefacto forma parte de la colección «Enterprise AI Fine-Tuning Ladder» del mismo autor, que compara cinco métodos de fine-tuning sobre esta tarea.

Técnicamente emplea PEFT con LoRA (r=16, alpha=32) tras una etapa de SFT y una segunda etapa de DPO (Direct Preference Optimization) sobre 32 pares de preferencia generados por reglas. Se trata de un adaptador, no de un modelo de pesos completos: el repositorio pesa 0.0 GB y requiere cargar el checkpoint base de Qwen2.5-0.5B-Instruct para inferencia.

Su relevancia radica en el planteamiento metodológico: el autor documenta de forma explícita que el modelo SFT ya prefería las respuestas elegidas y que la contribución medible del DPO es el afianzamiento del margen de preferencia (de 5.04 a 8.98), no una ganancia de precisión. Es, por tanto, un ejemplo reproducible de cómo evaluar e informar de forma honesta el efecto de DPO sobre una tarea corporativa pequeña.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2.5-0.5B-Instruct (transformer decoder-only) |
| Parámetros totales | No disponible (adaptador LoRA con r=16, alpha=32; los parámetros del base son 0.5B) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la ficha del adaptador (heredada del base Qwen2.5-0.5B-Instruct, sin dato explícito) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (pesos de adaptador LoRA; requiere librería PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el transformer decoder-only Qwen2.5-0.5B-Instruct mediante LoRA con rango 16 y alpha 32. El entrenamiento es en dos fases. Primero SFT con pérdida calculada solo sobre la completación (completion-only) y 256 filas del dataset `manavshrivastava/enterprise-ticket-triage`. Después, DPO sobre 32 pares de preferencia: la respuesta elegida combina cola correcta, JSON estricto y motivo corto; la rechazada contiene cola incorrecta o prosa detallada. Se usa beta 0.1 y learning rate 5e-6, con log-probabilidades de referencia precalculadas a partir del adaptador SFT congelado.

La evolución del entrenamiento DPO pasó de una pérdida de 0.0065 en el paso 16 a 0.0001 en el paso 32, con una precisión por par constante de 1.0 y un margen de preferencia que sube de 5.04 a 8.98. El autor señala que esta precisión por par de 1.0 desde el inicio indica que el modelo SFT ya prefería las respuestas elegidas, de modo que el DPO principalmente amplió el margen; el resultado obtenido debe interpretarse como afianzamiento y no como mejora de exactitud.

## Capacidades

- Generación de texto conversacional en inglés con salida JSON estricta (validada al 100 % en el conjunto de evaluación del autor).
- Clasificación y enrutado de tickets de soporte a cuatro colas: `billing`, `technical`, `account` y `feature_request`.
- Generación de un campo `reason` con un motivo breve y templado asociado a la cola elegida.
- Acepta el formato de chat de Qwen (heredado del base Instruct); no se documentan capacidades de tool calling ni de visión.
- Modo «thinking» no habilitado; no se mencionan etiquetas think en la model card.
- No soporta otros idiomas distintos del inglés de forma evaluada.
- Ejemplo reproducible de flujo SFT + DPO documentado (pares, beta, learning rate, evolución de pérdida y margen).

## Casos de uso

- **Enrutado de primera pasada de tickets de soporte**: el modelo recibe el ticket en inglés y devuelve `{queue, reason}` en JSON; encaja en un pipeline que asigna automáticamente la cola y deja la confirmación final a un humano.
- **Ejemplo didáctico de DPO tras SFT**: utilizable como cuaderno de laboratorio para entender cómo construir pares de preferencia (elegida/rechazada), configurar beta y learning rate y medir el margen de preferencia antes y después.
- **Prototipado de asistentes de atención al cliente**: sirve para validar el formato de salida JSON y la interfaz de un sistema de triaje antes de escalar a un modelo mayor.
- **Evaluación de adaptadores LoRA en Edge**: por su tamaño de 0.5B puede ejecutarse en equipos modestos y servir como ejemplo corporativo de despliegue ligero con `transformers` + `peft`.
- **Reproducción de experimentos de las «Fine-Tuning Ladder»**: encaja en la colección del autor para comparar LoRA, DPO y otras técnicas sobre la misma tarea y dataset.
- **Generación de datos sintéticos de entrenamiento**: el propio dataset `enterprise-ticket-triage` puede usarse como semilla para otras tareas de clasificación multi-etiqueta.
- **Banco de pruebas para validación de JSON**: útil para comprobar pipelines de parseo y validación de esquemas JSON en un entorno controlado.

No se recomienda en su uso actual para cierre automático de tickets ni para respuestas directas al cliente: la model card excluye expresamente esos casos.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados externamente). Tarea: ticket queue routing sobre `Enterprise Ticket Triage`, split `test` (8 tickets sintéticos retenidos, decodificación greedy).

| Modelo | Validez JSON | Precisión de cola | Margen de preferencia DPO |
|---|---|---|---|
| Base Qwen2.5-0.5B-Instruct | 8/8 (1.0) | 3/8 (0.375) | No disponible |
| Adaptador SFT (referencia) | 8/8 (1.0) | 8/8 (1.0) | No disponible |
| Adaptador SFT + DPO (este repo) | 8/8 (1.0) | 8/8 (1.0) | 8.98 (desde 5.04) |

Observaciones: la precisión de cola del adaptador DPO iguala a la del adaptador SFT en este conjunto; la diferencia medible es el margen de preferencia. La pérdida DPO cayó de 0.0065 (paso 16) a 0.0001 (paso 32) con precisión por par constante de 1.0. El tamaño de test (8 tickets) no permite sostener afirmaciones de exactitud en producción.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; para un modelo base de 0.5B en FP16 se puede asumir del orden de 1-2 GB, pero el autor no publica cifras.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer con suficiente VRAM sería suficiente (por ejemplo RTX 3060, RTX 4060 Ti, RTX 4090), sin que exista confirmación en la ficha.
- Cabe en GPU consumer: muy probable por el tamaño del base (0.5B), sin medición publicada.
- Opciones de despliegue: la librería declarada es `peft`, por lo que el flujo natural es `transformers` + `peft` cargando el base y el adaptador. No se documentan soportes específicos para vLLM, llama.cpp, Ollama, TGI ni conversión a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (SFT + DPO) | Base 0.5B + LoRA r=16 | No disponible | Triaje de tickets JSON, inglés | Apache 2.0 | HF: `manavshrivastava/qwen2.5-0.5b-ticket-triage-lora-dpo` |
| Adaptador SFT del mismo autor | Base 0.5B + LoRA r=16 | No disponible | Triaje de tickets JSON, inglés | Apache 2.0 (según colección) | HF: `manavshrivastava/qwen2.5-0.5b-ticket-triage-lora` |
| Base Qwen2.5-0.5B-Instruct | 0.5B | No disponible en esta ficha | Chat/generación general | Apache 2.0 | HF: `Qwen/Qwen2.5-0.5B-Instruct` |

Los tres comparten base y familia de licencia. La diferencia observable en el test del autor es la precisión de cola (3/8 en el base frente a 8/8 en ambos adaptadores). Otros modelos de triaje de tickets en el ecosistema no se han documentado en la información disponible.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente sobre tickets sintéticos en inglés; el rendimiento en tickets reales no está demostrado.
- El conjunto de test tiene solo 8 tickets retenidos, lo que invalida cualquier afirmación de exactitud para producción.
- Los pares de preferencia para DPO se construyeron mediante reglas, no por juicio humano; el margen de preferencia medido refleja ese proceso y no preferencias humanas.
- Las respuestas siguen plantillas (cuatro colas gruesas y motivos templados); puede fallar ante categorías fuera de esas cuatro.
- Riesgo de alucinación de colas o motivos no esperados cuando el ticket es ambiguo; la model card indica que un humano debe confirmar los tickets ambiguos.
- No debe usarse para cierre automático de tickets ni para respuestas directas a clientes.
- Al ser un adaptador LoRA, requiere cargar y emparejar el checkpoint base Qwen2.5-0.5B-Instruct; sin él no es utilizable.
- Licencia Apache 2.0 en el adaptador; verificar la del base (Qwen2.5-0.5B-Instruct) por si aplica algún término adicional.
- No se han documentado benchmarks estándar (MMLU, HumanEval, GSM8K); las métricas disponibles son específicas de la tarea de triaje.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/manavshrivastava/qwen2.5-0.5b-ticket-triage-lora-dpo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset: https://huggingface.co/datasets/manavshrivastava/enterprise-ticket-triage
- Colección «Enterprise AI Fine-Tuning Ladder»: https://huggingface.co/collections/manavshrivastava/enterprise-ai-fine-tuning-ladder-6b3213ac16faac3c93e31aae
- Sitio personal del autor: https://manavshrivastavagit.github.io
- GitHub del autor: https://github.com/manavshrivastavagit
- LinkedIn / AI at Scale: https://www.linkedin.com/newsletters/ai-at-scale-7434854339673772032/
- Medium: https://medium.com/@manavshrivastava
- Substack: https://substack.com/@manavshrivastav
- Google Scholar: https://scholar.google.com/citations?user=pnl6W3MAAAAJ&hl=en
