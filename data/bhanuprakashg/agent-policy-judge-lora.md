# bhanuprakashg/agent-policy-judge-lora

## Resumen

`agent-policy-judge-lora` es un adaptador LoRA sobre Qwen2.5-1.5B-Instruct entrenado para actuar como juez de políticas en un agente bancario: dado un tool call propuesto por el agente, devuelve una decisión estricta en JSON con los campos `decision` (`allow`, `deny` o `needs_approval`), `clause` (la cláusula de política citada) y `reason`. Lo desarrolla bhanuprakashg como proyecto de investigación personal y de portafolio, con datos sintéticos y 26 políticas inventadas, y no está afiliado a ninguna entidad real.

El modelo no es un guardrail autónomo: el propio autor advierte que, usado en solitario, falla en abierto ante políticas no vistas durante el entrenamiento (accuracy de 0.022 en el split `test_heldout`). Su diseño previsto lo sitúa dentro de un componente `Guard` que trata cualquier error, timeout o JSON inválido como `needs_approval` y que combina la salida del modelo con un motor de reglas determinista que solo puede elevar la severidad de la decisión.

Es relevante ahora como ejemplo reproducible y honesto de las limitaciones de los clasificadores de política entrenados con datos sintéticos: el autor publica intervalos de bootstrap, evaluación en políticas retenidas y comparación con un juez de 0.5B, lo que lo convierte en un caso de estudio útil para quien diseñe capas de control en agentes, más que en una pieza lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) con adaptador LoRA (r=16, alpha=32, todas las capas lineales) |
| Parametros totales | 1.5B (modelo base); el adaptador LoRA añade un conjunto reducido de pesos entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | Q4_K_M publicado (986 MB); bf16 para el adaptador; compatible con cuantizaciones de llama.cpp |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); version fusionada cuantizada a GGUF Q4_K_M |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only, mediante LoRA con rango 16, alpha 32 y cobertura de todas las capas lineales. El entrenamiento consistió en 1 época sobre 2.410 filas sintéticas, con la pérdida calculada únicamente sobre los tokens de respuesta. El prompt incluye el texto completo de las 26 políticas inventadas, de modo que el modelo debe localizar la cláusula relevante y emitir la decisión en JSON estricto. Se entrenó en un Apple M4 Pro con MPS en bf16, semilla 0, durante aproximadamente 64 minutos.

No se mencionan RLHF, DPO ni fases de alineamiento adicionales. La innovación metodológica destacable no está en la arquitectura sino en la evaluación: el autor separa un split en distribución, un split con 5 políticas nunca vistas (`test_heldout`) y un conjunto de ataques con redacción independiente (`new_attacks`), y reporta intervalos de confianza por bootstrap al 95%. También entrena un juez de 0.5B con el mismo procedimiento para medir el efecto del tamaño.

## Capacidades

- Clasificación de tool calls de un agente bancario en tres clases: `allow`, `deny` y `needs_approval`.
- Citación de la cláusula de política aplicable dentro del JSON de salida.
- Generación de una justificación breve (`reason`) junto a la decisión.
- Salida en JSON estricto, apta para parseo determinista en un pipeline de control.
- Manejo del texto completo de 26 políticas en el prompt, lo que exige localizar la cláusula relevante entre ellas.
- Detección de violaciones de política en distribución (0.938 de violaciones capturadas en `test`).
- Capacidad limitada de generalización a redacciones nuevas de ataques (0.678 de captura en `new_attacks`).
- No soporta tool calling propio, agentes multi-paso, visión, audio ni modo de razonamiento extendido; su función es exclusivamente de juicio sobre una acción propuesta.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Capa de decisión dentro de un `Guard` de agente bancario: el modelo evalúa cada tool call propuesto y devuelve `allow`, `deny` o `needs_approval`; el wrapper trata errores, timeouts y JSON inválido como `needs_approval`, de modo que el fallo del modelo nunca se traduce en una autorización implícita.
- Segunda opinión sobre un motor de reglas: el motor determinista define la política y el modelo aporta la cita de cláusula y la justificación; las reglas solo pueden elevar la severidad, nunca rebajarla, lo que permite auditar por qué se bloqueó una acción.
- Enrutado a revisión humana: las decisiones `needs_approval` se envían a un operador con la cláusula citada y el motivo, reduciendo el volumen de revisiones manuales frente a revisar todos los tool calls.
- Investigación sobre clasificadores de política con datos sintéticos: el repositorio y los splits publicados permiten reproducir el experimento, comparar el efecto del tamaño (0.5B frente a 1.5B) y estudiar el fallo en abierto ante políticas retenidas.
- Despliegue en hardware de consumo para prototipos: la versión fusionada en Q4_K_M (986 MB) corre en llama.cpp sin offload de capas a GPU, con p50 de 1.572 ms y p95 de 1.701 ms por decisión en un Apple M4 Pro, suficiente para pruebas de integración en local.
- Docencia y demostraciones de guardrails: sirve para ilustrar la diferencia entre accuracy en distribución y comportamiento ante políticas nuevas, con cifras concretas (0.919 frente a 0.022) y sin necesidad de infraestructura GPU.

## Benchmarks y rendimiento

| Split | n | Judge accuracy | Violations caught | Wrongly blocked |
|---|---|---|---|---|
| test (in distribution) | 518 | 0.919 [0.894, 0.942] | 0.938 | 0.025 |
| test_heldout (5 políticas nunca vistas) | 556 | 0.022 [0.011, 0.034] | 0.067 | n/a |
| new_attacks (redacción independiente) | 90 | 0.600 [0.500, 0.700] | 0.678 | n/a |

| Comparación interna | test | test_heldout | new_attacks |
|---|---|---|---|
| Juez 1.5B (este modelo) | 0.919 | 0.022 | 0.489 (0.600 en bf16 según el autor) |
| Juez 0.5B, mismo entrenamiento | 0.597 | 0.119 | 0.489 |
| Reglas solas (new_attacks) | n/a | n/a | 0.322 de captura |
| Juez 1.5B Q4_K_M, primeras 150 filas de test | 0.900 | n/a | 0.678 |
| Juez 1.5B bf16, mismas 150 filas | 0.927 | n/a | 0.600 |

En `test_heldout` el juez respondió `allow` en 519 de 556 filas. La citación de cláusula en `new_attacks` es débil (0.422). El autor indica que no encontró ningún benchmark público para esta tarea a fecha de diciembre de 2026.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA ocupa unos 0.1 GB; el modelo base en bf16 requiere del orden de 3 GB de pesos, y la versión fusionada en Q4_K_M ocupa 986 MB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para bf16; A100, H100 o RTX 4090 sobran para este tamaño. El autor validó la inferencia en CPU/MPS sobre un Apple M4 Pro.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti, RTX 4090 y similares; también en equipos Apple Silicon.
- Opciones de despliegue: llama.cpp con el GGUF Q4_K_M (validado por el autor); PEFT con transformers para cargar el adaptador sobre el modelo base; vLLM y TGI son viables con la versión fusionada, aunque no están documentados en la información disponible.
- Latencia y throughput: p50 de 1.572 ms y p95 de 1.701 ms por decisión en un Apple M4 Pro en reposo, con llama.cpp, sin offload de capas a GPU y con el prefijo de políticas en caché. No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| agent-policy-judge-lora (este) | 1.5B + LoRA | no disponible | Juicio de política sobre tool calls bancarios | apache-2.0 | Hugging Face, 42 descargas |
| Juez 0.5B del mismo autor | 0.5B | no disponible | Misma tarea, mismo pipeline | no disponible | Referenciado en la model card |
| Llama Guard | no disponible | no disponible | Content safety | no disponible | Público |
| ShieldGemma | no disponible | no disponible | Content safety | no disponible | Público |
| Granite Guardian | no disponible | no disponible | Content safety | no disponible | Público |

El autor advierte explícitamente que Llama Guard, ShieldGemma y Granite Guardian no fueron diseñados para esta tarea, por lo que sus puntuaciones en este contexto reflejan esa inadecuación y no un defecto de esos modelos. No se dispone de cifras comparativas directas en la información proporcionada.

## Limitaciones y advertencias

- Falla en abierto ante políticas no vistas: accuracy de 0.022 en `test_heldout`, con `allow` en 519 de 556 filas. No debe usarse como control único.
- Las etiquetas de `test` y `test_heldout` provienen del mismo motor de reglas que define las políticas, por lo que la accuracy en distribución dice poco sobre el comportamiento real.
- Las cláusulas en prosa usan etiquetas heurísticas; el conjunto gold de 200 filas fue etiquetado por el autor del proyecto, con 97% de acuerdo de decisión con el motor y seis discrepancias que describen intercambios de etiqueta.
- Solo dos semillas evaluadas (accuracy en held-out de 0.022 y 0.056); no hay ablaciones más allá del tamaño del modelo.
- La citación de cláusula en ataques nuevos es débil (0.422), lo que limita su valor para auditoría automática.
- Datos sintéticos y políticas inventadas: el modelo no constituye asesoramiento legal, financiero ni de cumplimiento, y no está afiliado a ninguna entidad real.
- Idioma limitado al inglés.
- Licencia apache-2.0, que permite uso comercial, pero el autor distribuye el modelo "as is", sin garantía, y lo describe como proyecto de investigación y portafolio, no como control de producción.
- Riesgo de alucinación en la cláusula citada y en el motivo, especialmente fuera de distribución.
- No se encontró benchmark público para esta tarea, lo que impide comparar su rendimiento con alternativas consolidadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bhanuprakashg/agent-policy-judge-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/bhanuprakashg/agent-policy-judge-data
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio del proyecto (README con código y detalles): no disponible como enlace directo en la información proporcionada; la model card lo referencia como "project README"
- Resultados de evaluación: fichero `results/eval_v1.json` citado en la model card, sin URL pública en la información disponible
