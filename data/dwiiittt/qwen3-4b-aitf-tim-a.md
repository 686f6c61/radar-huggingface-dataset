# dwiiittt/qwen3-4b-aitf-tim-a

## Resumen

Qwen3-4B AITF Tim A es un ajuste fino mediante LoRA fusionado (lora-merged) sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario dwiiittt en Hugging Face. El modelo está especializado en una tarea muy concreta: la evaluación automática de ítems de una checklist de revisión de TOR (Términos de Referencia) conforme a un marco denominado AITF, en el contexto administrativo de Indonesia. No es un modelo de propósito general, sino un clasificador-evaluador de ítems que produce salidas JSON estructuradas.

El modelo recibe como entrada un system prompt por grupo de ítems y un user prompt con formato fijo (actividad, detalle de output, volumen, ítem evaluado y contenido de la sección del TOR), y devuelve un JSON con un booleano `logis`, una justificación (`alasan`) y una sugerencia (`saran`) para cada código de ítem. La arquitectura subyacente es la de Qwen3-4B-Instruct-2507, un transformer denso de 4.022.468.096 parámetros con licencia Apache 2.0.

Su relevancia es acotada: se trata de un artefacto de nicho, con 66 descargas y sin likes, orientado a un flujo de trabajo interno de revisión documental. El idioma declarado es únicamente indonesio (`id`), y el autor advierte explícitamente que los resultados deben ser revisados por humanos y que el modelo no sustituye al revisor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B-Instruct-2507) con LoRA fusionado |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16) |
| Idiomas soportados | indonesio (`id`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parámetros. Sobre esa base se aplicó un ajuste fino supervisado (SFT) mediante LoRA en precisión bf16, con 2 épocas y 13.480 filas de un dataset denominado `iq3`, y posteriormente se fusionaron los adaptadores en los pesos base. El resultado es un checkpoint único en safetensors de 16,1 GB de repositorio.

El entrenamiento está orientado a una tarea de evaluación estructurada: dado un ítem de checklist (códigos I.M a I.R) y el contenido relevante del TOR, el modelo debe emitir un juicio lógico/no lógico con justificación y sugerencia. La model card documenta una regla específica para el criterio I.Q (coste necesario): se considera lógico solo si existe un valor TOTAL de coste en el TOR, está disponible el Total de Coste del RAB y ambos coinciden; la mera mención "RAB adjunto" no basta, y la ausencia de RAB implica no lógico. Se menciona una versión anterior de la regla I.Q en la revisión `v2-iq`. No se detalla la composición completa del dataset ni si hubo RLHF o DPO adicionales.

## Capacidades

- Evaluación estructurada de ítems de checklist TOR según el marco AITF, con salida JSON por código (`logis`, `alasan`, `saran`).
- Clasificación binaria con justificación textual (juicio lógico/no lógico más razonamiento).
- Generación de sugerencias de mejora por ítem evaluado.
- Procesamiento de contenido de secciones de TOR y de datos comparativos de RAB (presupuesto) inyectados en el prompt.
- Soporte de system prompts por grupo de ítems (Latar Belakang, Penerima Manfaat, Strategi Pencapaian Keluaran, Kurun Waktu, Biaya, Manajemen Risiko).
- Capacidad multilingüe limitada al indonesio según la model card.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.
- No se documenta modo de razonamiento extendido (thinking mode) más allá de la herencia del modelo base.

## Casos de uso

- Revisión automatizada de TOR en procesos de contratación pública: el modelo evalúa cada ítem de la checklist I.M–I.R contra el contenido del TOR y devuelve un JSON con el juicio y la justificación, lo que permite preclasificar expedientes antes de la revisión humana.
- Verificación de coherencia presupuestaria (criterio I.Q): comparando el Total de Coste del TOR con el Total del RAB inyectado en el prompt, el modelo detecta discrepancias o ausencia de RAB y emite el juicio correspondiente.
- Generación de borradores de observaciones: la salida `saran` proporciona sugerencias de subsanación por ítem, que el revisor puede adoptar o descartar.
- Triaje de documentación: con 1.682 filas de test sin solapamiento con train, el modelo sirve para priorizar qué expedientes requieren atención inmediata según los ítems fallidos.
- Integración en pipelines de serving internos: el autor menciona un paquete de serving con una API envolvente que compone el prompt y aplica las reglas de RAB, lo que permite desplegar el modelo como servicio de evaluación por lotes.
- Control de calidad con temperatura 0: al recomendar `temperature=0`, el modelo es adecuado para evaluaciones deterministas y reproducibles dentro de un flujo de auditoría documental.
- Extracción de justificaciones auditables: cada salida incluye `alasan` y `saran`, lo que facilita trazar por qué un ítem se marcó como no lógico en informes de revisión.

## Benchmarks y rendimiento

Datos publicados por el autor sobre un conjunto de test de 1.682 filas sin solapamiento con el conjunto de entrenamiento:

| Subconjunto | F1 por ítem | Balanced accuracy por documento |
|---|---|---|
| Todos | 0,978 | 94,4% |
| TOR original | 0,949 | 88,7% (LOLOS correcto 53/68) |

Pérdida de validación final: 0,195. El autor indica que la puntuación sobre TOR sintético no se toma como referencia por ser demasiado fácil de identificar. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo denso de 4.000 millones de parámetros en bf16 se requiere en torno a 8 GB de VRAM solo para pesos, más overhead de contexto y KV cache.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabría en GPUs de consumo con al menos 8-12 GB (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) para serving por lotes.
- Cabe en GPU de consumo: sí, previsiblemente en modelos con 8 GB o más, aunque el dato no está confirmado en la información proporcionada.
- Opciones de despliegue: el autor menciona un paquete de serving propio con API envolvente; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Especialización |
|---|---|---|---|---|
| Qwen3-4B AITF Tim A (este) | 4.022.468.096 | no disponible | Apache 2.0 | Evaluación de checklist TOR (indonesio) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4.000 millones | no disponible | Apache 2.0 | Propósito general, instrucciones |
| Otros ajustes de nicho sobre Qwen3-4B | no disponible | no disponible | variable | no disponible |

No se dispone de datos de benchmarks comparativos con modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en una única tarea (evaluación de ítems de checklist TOR bajo el marco AITF) y no debe usarse como modelo de propósito general.
- Idioma limitado al indonesio; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinación en las justificaciones (`alasan`) y sugerencias (`saran`), que deben verificarse contra el TOR real.
- El autor advierte explícitamente de que los resultados deben ser revisados por humanos y que el modelo no sustituye al revisor.
- Las reglas de negocio (especialmente I.Q) están codificadas en el prompt y en el paquete de serving; cambios en la regla requieren actualizar el envoltorio, y la model card señala que el `sysprompts_kelompok.json` del repo ya no coincide con el usado en el entrenamiento (fue sustituido por la versión iq4).
- La puntuación sobre TOR sintético no es representativa según el propio autor.
- Licencia Apache 2.0 permite uso comercial, pero la calidad y adecuación para producción no están validadas más allá del conjunto de test interno.
- No se documentan sesgos específicos, longitud de contexto ni cuantizaciones disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dwiiittt/qwen3-4b-aitf-tim-a
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Revisión `v2-iq` (regla I.Q anterior): no disponible como enlace directo en la información proporcionada
- Paquete de serving del equipo: no disponible como enlace en la información proporcionada
