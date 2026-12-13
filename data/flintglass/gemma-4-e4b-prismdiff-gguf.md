# flintglass/Gemma-4-E4B-PrismDiff-GGUF

## Resumen

Gemma-4-E4B-PrismDiff es un modelo de lenguaje especializado en revision de código, concretamente en el análisis de diffs de pull requests y detección de bugs. Lo desarrolla Flintglass Labs como un fine-tuning del modelo base `google/gemma-4-e4b-it`, y esta ficha documenta su versión cuantizada en GGUF, publicada para su uso local en `llama.cpp`, Ollama, LM Studio y Jan.

El modelo resuelve un problema muy concreto: revisar cambios de código en formato diff (parches de Git) y determinar si introducen defectos, clasificándolos además en categorías. Con 7.463.013.674 parámetros totales y una licencia Apache-2.0, está pensado para integrarse en flujos de revisión de código sin depender de servicios en la nube.

Su relevancia radica en el enfoque de evaluación: el autor reporta mejoras sustanciales frente al modelo base sin afinar en una tarea de contraste contrafactual (pares de diffs benignos y con bug), lo que sugiere una especialización real y no un simple ajuste superficial. El repo GGUF ocupa 19.0 GB e incluye tres niveles de cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma-4-E4B; detalles no disponibles) |
| Parámetros totales | 7.463.013.674 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M, Q5_K_M, Q8_0 (GGUF) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), además del modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-e4b-it`, un transformer de la familia Gemma 4 con 7.463.013.674 parámetros totales. Sobre esa base, Flintglass Labs aplica un ajuste fino supervisado (el autor menciona una LoRA fusionada en el modelo BF16 evaluado) orientado a la tarea de revisión de diffs. El corpus de entrenamiento citado es `flintglass/PrismDiff-Hard-Corpus`, un conjunto de pares contrafactuales de diffs de pull requests etiquetados como benignos o con bug, junto con categorías de defecto.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La evaluación publicada se realizó sobre el modelo fusionado en BF16; las cuantizaciones GGUF solo se probaron con `llama-cli` (smoke test), según indica la model card. La innovación principal no es arquitectónica sino de especialización: el modelo aprende a discriminar cambios sutiles de código mediante pares contrafactuales, una formulación que penaliza la clasificación trivial.

## Capacidades

- Análisis de diffs de Git y parches de pull requests en formato texto.
- Detección de bugs introducidos por un cambio (clasificación binaria bug / benigno).
- Clasificación de defectos en 8 categorías (el benchmark reporta una métrica de 8-Class Cat Acc).
- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento sobre código en el contexto de revisión; no se documentan capacidades de tool calling ni function calling.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan modos de razonamiento extendido (thinking), visión ni audio.

## Casos de uso

- Revisión automatizada de pull requests: el modelo recibe el diff de un PR y emite un juicio sobre si introduce un defecto, integrándose como paso previo a la revisión humana para priorizar qué cambios requieren atención.
- Detección de bugs en CI/CD: ejecutado en local con `llama.cpp` u Ollama, puede actuar como gate opcional en pipelines que marquen PRs sospechosos antes del merge.
- Triaje de categorías de defecto: gracias a su clasificación en 8 clases, permite etiquetar automáticamente el tipo de problema (p. ej., condiciones de carrera, off-by-one, gestión de errores) para asignar revisores especializados.
- Revisión en entornos con requisitos de privacidad: al ejecutarse en local con cuantización Q4_K_M (4.94 GB), el código no sale de la infraestructura del equipo, algo relevante para repositorios propietarios.
- Asistencia a revisores junior: el modelo puede señalar el fragmento del diff que probablemente contiene el defecto, sirviendo como segunda opinión documentada en el hilo del PR.
- Filtrado de falsos positivos en herramientas SAST: combinado con analizadores estáticos, el modelo puede reducir el ruido evaluando si una alerta corresponde a un cambio realmente defectuoso, dado su bajo FPR reportado (2.40% en el benchmark del autor).

## Benchmarks y rendimiento

Resultados reportados por el autor en `PrismDiff-Hard` (n = 500 pares contrafactuales / 1.000 diffs de PR, evaluación en BF16):

| Modelo | Pairwise Acc ↑ | Bug F1 ↑ | Hard-Benign FPR ↓ | Bug Recall ↑ | 8-Class Cat Acc ↑ | Avg Tokens |
|---|---:|---:|---:|---:|---:|---:|
| Gemma-4-E4B-PrismDiff (BF16) | 84,40% (+28,00 pts) | 91,53% | 2,40% | 86,40% | 81,80% | 61,1 (-23,9%) |
| google/gemma-4-e4b-it (base sin afinar) | 56,40% | 76,50% | 17,20% | 72,60% | 56,80% | 80,3 |

Las métricas corresponden al modelo fusionado en BF16; las cuantizaciones GGUF solo se probaron con `llama-cli` y no cuentan con evaluación publicada de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB para Q4_K_M (4,94 GB de pesos más overhead de contexto), 6-7 GB para Q5_K_M (5,33 GB) y 8-9 GB para Q8_0 (7,43 GB).
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090) para Q4_K_M y Q5_K_M; Q8_0 requiere 10-12 GB (RTX 3080 12 GB, RTX 4080, RTX 4090).
- Cabe en GPU consumer: sí, en todas las cuantizaciones con 12 GB o más; Q4_K_M funciona en GPUs de 8 GB.
- Opciones de despliegue: `llama.cpp` (llama-cli, llama-server), Ollama, LM Studio y Jan, según la model card.
- Latencia y throughput: no disponibles; el autor solo reporta un smoke test con `llama-cli`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismDiff (este) | 7,46 B | no disponible | Revisión de diffs / bug detection | Apache-2.0 | GGUF + safetensors |
| google/gemma-4-e4b-it | 7,46 B | no disponible | Modelo generalista conversacional | Gemma license (según modelo base) | safetensors |
| Modelos especializados en code review | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otros modelos especializados en revisión de diffs no está disponible en la información proporcionada; el único punto de referencia publicado es el modelo base sin afinar, frente al que el autor reporta +28 puntos en precisión por pares.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en otros idiomas no está evaluado.
- El benchmark es propio del autor (`PrismDiff-Hard`), sobre un corpus también suyo; no hay validación independiente.
- Las cuantizaciones GGUF no tienen evaluación de rendimiento publicada: solo se sometieron a un smoke test, por lo que puede haber degradación frente al BF16.
- Riesgo de alucinación en la justificación textual del bug: el modelo puede señalar un defecto inexistente o describir mal la causa; conviene tratarlo como señal, no como veredicto.
- No se documentan sesgos específicos, pero al derivar de un modelo generalista puede heredar sesgos del corpus de preentrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma subyacente.
- No se documentan capacidades de tool calling ni de agentes; no debe asumirse su disponibilidad en producción.
- La longitud de contexto no está publicada, lo que dificulta planificar diffs de gran tamaño.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismDiff-GGUF
- Modelo base (fine-tuning): https://huggingface.co/flintglass/Gemma-4-E4B-PrismDiff
- Dataset de evaluación/entrenamiento: https://huggingface.co/datasets/flintglass/PrismDiff-Hard-Corpus
- Modelo base original: https://huggingface.co/google/gemma-4-e4b-it
