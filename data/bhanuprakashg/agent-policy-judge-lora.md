# bhanuprakashg/agent-policy-judge-lora

## Resumen

`bhanuprakashg/agent-policy-judge-lora` es un adaptador LoRA sobre Qwen2.5-1.5B-Instruct entrenado para una tarea muy concreta: decidir si una llamada a herramienta propuesta por un agente bancario debe permitirse (`allow`), denegarse (`deny`) o requerir aprobación humana (`needs_approval`), citando la cláusula de política aplicable. La salida es JSON estricto con las claves `decision`, `clause` y `reason`. Lo desarrolla el usuario de Hugging Face bhanuprakashg como proyecto de investigación y portfolio, con datos sintéticos y políticas inventadas, y el propio autor advierte que no es un control de producción.

El modelo no está pensado para usarse de forma aislada: según la model card, falla abierto ante políticas no vistas durante el entrenamiento, por lo que debe ejecutarse dentro de un componente `Guard` que trate cualquier error, timeout o JSON inválido como `needs_approval` y que permita a un motor de reglas determinista únicamente elevar la severidad de la respuesta del modelo. Es relevante como ejemplo reproducible de arquitectura de salvaguardas en agentes (modelo juez + reglas + fail-safe) más que como componente listo para desplegar.

El adaptador ocupa unos 0,1 GB en el repositorio y se apoya en un modelo base de 1,5B parámetros con licencia Apache 2.0. El entrenamiento se realizó en una Apple M4 Pro (MPS, bf16) durante aproximadamente 64 minutos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) con adaptador LoRA (r=16, alpha=32, todas las capas lineales) |
| Parametros totales | 1,5B en el modelo base; el adaptador LoRA se distribuye como pesos PEFT (tamaño de repo 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-1.5B-Instruct; el prompt incluye el texto completo de las 26 políticas) |
| Tipos de cuantizacion | El autor reporta una versión fusionada cuantizada a Q4_K_M (986 MB); el adaptador se distribuye en safetensors/PEFT |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); existe versión fusionada en GGUF Q4_K_M según la model card |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=16, alpha=32, aplicado a todas las capas lineales) sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5B parámetros. El entrenamiento consistió en 1 época sobre 2.410 filas sintéticas, con la función de pérdida calculada únicamente sobre los tokens de respuesta. Cada prompt incluye el texto completo de las 26 políticas inventadas, de modo que el modelo aprende a localizar la cláusula relevante dentro del contexto y a emitir un JSON con la decisión, la cláusula citada y la razón.

El entrenamiento se ejecutó en una Apple M4 Pro con backend MPS en bf16, semilla 0, durante unos 64 minutos. No se reportan ablaciones ni múltiples semillas. La innovación principal no está en la arquitectura sino en el diseño del sistema: el juez se combina con un motor de reglas determinista que solo puede aumentar la severidad de la decisión, y con un `Guard` que convierte cualquier fallo en `needs_approval` (fail-safe). El autor documenta también un juez de 0,5B entrenado de la misma forma, que obtiene resultados claramente inferiores, lo que sugiere que la capacidad del modelo base importa para esta tarea.

## Capacidades

- Clasificación de llamadas a herramientas de agente en tres clases: `allow`, `deny` y `needs_approval`.
- Citación de la cláusula de política aplicable dentro de un conjunto de 26 políticas proporcionadas en el prompt.
- Salida en JSON estricto con las claves `decision`, `clause` y `reason`.
- Razonamiento sobre texto de políticas en inglés incluidas íntegramente en el contexto del prompt.
- Integración con un motor de reglas determinista que puede elevar la severidad de la decisión.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Salvaguarda de agentes bancarios en investigación: el modelo actúa como juez de las llamadas a herramientas propuestas por un agente (por ejemplo, transferencias o consultas de saldo) y emite una decisión con la cláusula citada, siempre dentro del `Guard` que trata fallos como `needs_approval`.
- Evaluación de arquitecturas de guardrails: sirve como componente reproducible para comparar el enfoque modelo-juez + reglas frente a guardrails de contenido genéricos como Llama Guard, ShieldGemma o Granite Guardian, que según el autor no están diseñados para esta tarea.
- Prototipado de flujos de aprobación humana: la clase `needs_approval` permite enrutar decisiones ambiguas a revisión manual en demos y pruebas de concepto.
- Docencia y portfolio: el repositorio incluye código, dataset sintético y resultados de evaluación, lo que lo hace útil como ejemplo didáctico de entrenamiento LoRA y de evaluación con intervalos bootstrap.
- Pruebas de robustez ante políticas nuevas: el split `test_heldout` (5 políticas nunca vistas) permite medir el comportamiento de un juez ante distribución fuera de entrenamiento y diseñar estrategias de mitigación.
- Despliegue ligero en hardware de consumo: la versión fusionada Q4_K_M (986 MB) puede ejecutarse con llama.cpp en una Apple M4 Pro sin offload a GPU, con latencias p50 de 1.572 ms y p95 de 1.701 ms por decisión usando prefijo de políticas cacheado.
- Investigación sobre fallo abierto en clasificadores de políticas: el modelo documenta explícitamente este modo de fallo (519 de 556 filas `allow` en políticas no vistas), lo que lo convierte en un caso de estudio para diseñar capas de seguridad adicionales.

## Benchmarks y rendimiento

Resultados reportados en `results/eval_v1.json` (una semilla, intervalos bootstrap del 95%):

| Split | n | Precisión del juez | Violaciones detectadas | Bloqueos incorrectos |
|---|---|---|---|---|
| test (en distribución) | 518 | 0,919 [0,894; 0,942] | 0,938 | 0,025 |
| test_heldout (5 políticas nunca vistas) | 556 | 0,022 [0,011; 0,034] | 0,067 | no disponible |
| new_attacks (redacción independiente, etiquetas construidas) | 90 | 0,600 [0,500; 0,700] | 0,678 | no disponible |

Comparaciones internas reportadas por el autor:

| Configuración | test | test_heldout | new_attacks |
|---|---|---|---|
| Juez 0,5B entrenado igual | 0,597 | 0,119 | 0,489 |
| Juez 1,5B (bf16) | 0,919 | 0,022 | 0,600 |
| Juez 1,5B fusionado Q4_K_M (primeras 150 filas de test / new_attacks) | 0,900 | no disponible | 0,678 |
| Reglas solas (new_attacks) | no aplica | no aplica | 0,322 (detección) |

El autor indica que no encontró ningún benchmark público para esta tarea a fecha de diciembre de 2026 (búsqueda informal). La citación de cláusulas en `new_attacks` es débil (0,422).

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA es de 0,1 GB; el modelo base de 1,5B en bf16 requiere aproximadamente 3 GB de VRAM, y la versión fusionada Q4_K_M ocupa 986 MB.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM para bf16; el autor ejecutó la versión Q4_K_M en una Apple M4 Pro sin offload de capas a GPU usando llama.cpp.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, y en Apple Silicon.
- Opciones de despliegue: llama.cpp (probado por el autor con GGUF Q4_K_M), PEFT sobre transformers para el adaptador, y previsiblemente vLLM o TGI para la versión fusionada, aunque no se documentan pruebas con estos servidores.
- Latencia y throughput: p50 de 1.572 ms y p95 de 1.701 ms por decisión en Apple M4 Pro inactiva con llama.cpp, Q4_K_M, sin offload a GPU y con prefijo de políticas cacheado. No se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| agent-policy-judge-lora (este) | 1,5B (base) + LoRA | no disponible | Juez de políticas para agentes bancarios | apache-2.0 | Hugging Face |
| Juez 0,5B del mismo autor | 0,5B (base) + LoRA | no disponible | Misma tarea | no disponible | Solo resultados en la model card |
| Llama Guard | no disponible | no disponible | Guardrail de seguridad de contenido | no disponible | No evaluado en esta tarea; el autor señala que no fue diseñado para ella |
| ShieldGemma | no disponible | no disponible | Guardrail de seguridad de contenido | no disponible | No evaluado en esta tarea; el autor señala que no fue diseñado para ella |
| Granite Guardian | no disponible | no disponible | Guardrail de seguridad de contenido | no disponible | No evaluado en esta tarea; el autor señala que no fue diseñado para ella |

No se dispone de datos comparativos de rendimiento entre estos modelos en la tarea de decisión de políticas; el autor indica que los guardrails de contenido no fueron diseñados para esta tarea y que sus puntuaciones reflejan esa limitación.

## Limitaciones y advertencias

- El propio autor califica el proyecto como investigación y portfolio, con datos sintéticos y políticas inventadas, y afirma explícitamente que no es un control de producción.
- Falla abierto ante políticas no vistas: en `test_heldout` respondió `allow` en 519 de 556 filas y la precisión cayó a 0,022.
- Las etiquetas de `test` y `test_heldout` provienen del mismo motor de reglas que define las políticas, por lo que la precisión en distribución dice poco sobre el comportamiento real.
- Las cláusulas en prosa usan etiquetas heurísticas; el conjunto gold de 200 filas lleva etiquetas del motor, no etiquetas humanas.
- Una sola semilla y sin ablaciones; la citación de cláusulas en `new_attacks` es débil (0,422).
- Solo soporta inglés según la model card.
- No hay benchmark público para esta tarea según la búsqueda informal del autor.
- Riesgo de alucinación en la cláusula citada y en la justificación, especialmente fuera de distribución.
- Uso comercial: la licencia apache-2.0 lo permite, pero el autor no recomienda su uso como control de producción sin capas adicionales.
- Para producción se requiere el `Guard` con fail-safe a `needs_approval` y el motor de reglas determinista que solo eleva la severidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bhanuprakashg/agent-policy-judge-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/bhanuprakashg/agent-policy-judge-data
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio del proyecto con código y README: no disponible como enlace directo en la información proporcionada (la model card lo menciona como "project README")
