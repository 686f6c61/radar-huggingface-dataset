# millsydotdev/PRISM-4B-v1.0

## Resumen

PRISM-4B-v1.0 es un adaptador LoRA de tipo "decision model" desarrollado por millsydotdev sobre la base `unsloth/Qwen3.5-4B`. A diferencia de un modelo generativo convencional, no produce texto libre: incorpora cabezas de decision entrenadas para emitir distribuciones de probabilidad sobre rúbricas de elección estructuradas, consultas booleanas y clasificadores discretos. El modelo se publica bajo licencia Apache-2.0 y ocupa unos 0,2 GB en el repositorio, lo que corresponde al peso de los adaptadores y no al modelo base completo.

El modelo aborda el problema de convertir un modelo de lenguaje en un componente de decision determinista y calibrable, útil para enrutado, clasificación de intenciones y selección de acciones en pipelines de agentes. Para ello se entrena sobre una mezcla de tres conjuntos de datos: decisiones tipadas, problemas matemáticos de GSM8K y clasificación de intenciones de CLINC OOS.

Es relevante ahora porque propone un patrón distinto al de los LLM generativos: en lugar de pedir al modelo que "razone" en texto y luego parsear la respuesta, se obtiene directamente una distribución calibrada (ECE de 0,025 tras calibración en validación) sobre opciones predefinidas. El autor lo etiqueta explícitamente como experimental y recomienda fijar umbrales de confianza antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B) con cabezas de decision adaptadas mediante LoRA/PEFT |
| Parametros totales | 4B en el modelo base; tamano del adaptador no disponible (repo de 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (valor usado en el ejemplo de inferencia de la model card); maximo nativo del base no disponible |
| Tipos de cuantizacion | Carga en 4 bits (`load_in_4bit=True`) documentada; otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3.5-4B`, un transformer decoder-only de 4.000 millones de parámetros, y añade adaptadores LoRA entrenados con la librería PEFT. La innovación principal no está en la arquitectura del backbone sino en la capa de decisión: en lugar de generar tokens de texto, el modelo puntúa distribuciones de probabilidad sobre opciones definidas en una rúbrica (`choice`), consultas booleanas o clasificadores discretos. La API de ejemplo expone `FastDecisionModel.predict`, que recibe un estado textual y un diccionario de preguntas con criterios y devuelve las probabilidades asociadas a cada opción.

El entrenamiento combinó tres fuentes: `LocalLLaMA/typed-decisions` (Apache-2.0), `openai/gsm8k` (MIT) y `clinc/clinc_oos` (CC BY 3.0). La ejecución registrada duró 5.041 segundos (unos 84 minutos), con 1,56 épocas, `train_loss` de 0,580 y throughput de 0,635 muestras por segundo. No se documenta el número total de tokens de entrenamiento ni si hubo RLHF o DPO; el proceso parece ser un fine-tuning supervisado con calibración posterior de las probabilidades (se ajustaron los tipos 0, 1 y 2).

## Capacidades

- Clasificación de intenciones en dominios cerrados: alcanza accuracy de 1,0 en el split de test de intención.
- Decisión estructurada sobre rúbricas de elección: accuracy de 0,7915 en el conjunto de test "typed".
- Resolución de problemas matemáticos de tipo GSM8K en formato de decisión: accuracy de 0,675 y `record_accuracy` de 0,675.
- Emisión de distribuciones de probabilidad calibradas (ECE de 0,025 tras calibración en validación).
- Soporte de consultas booleanas y clasificadores discretos mediante la interfaz `predict`.
- No genera texto libre: la salida es una distribución sobre opciones, no prosa.
- Soporte de tool calling, agentes multi-paso, visión, audio o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Enrutado de intenciones en asistentes conversacionales: el modelo clasifica la intención del usuario con accuracy de 1,0 en CLINC OOS, por lo que puede decidir a qué skill o endpoint derivar cada consulta antes de invocar un LLM generativo.
- Selección de siguiente acción en agentes: dada una situación textual, `predict` devuelve la probabilidad de opciones como "retry" o "escalate", lo que permite implementar políticas de reintento o escalado con umbrales explícitos.
- Moderación y filtrado por categorías discretas: al emitir una distribución calibrada, se puede fijar un umbral de confianza y derivar los casos dudosos a revisión humana, aprovechando el ECE bajo tras calibración.
- Clasificación de tickets de soporte: la combinación de intención y decisión tipada permite etiquetar tickets en categorías cerradas y priorizar según la probabilidad asignada.
- Verificación de respuestas matemáticas en pipelines de evaluación: el modelo puntúa opciones de respuesta sobre problemas GSM8K con accuracy de 0,675, útil como juez de bajo coste en validación de soluciones.
- Control de calidad en pipelines de CI/CD: integrado como clasificador de decisión (pasar, reintentar, bloquear) sobre descripciones de fallos, con la ventaja de no requerir parseo de texto generado.
- Investigación en calibración y decisiones estructuradas: sirve como banco de pruebas para comparar políticas basadas en distribuciones de probabilidad frente a generación libre.

## Benchmarks y rendimiento

Datos publicados en la model card sobre splits de validación y test limpios:

| Conjunto | Accuracy | ECE | Loss | Record accuracy |
|---|---|---|---|---|
| Validación baseline | 0,2979 | 0,0734 | 1,2755 | 0,1375 |
| Validación antes de calibración | 0,8042 | 0,1521 | 0,7716 | 0,6125 |
| Validación después de calibración | 0,8042 | 0,0252 | 1,0661 | 0,6125 |
| Test typed | 0,7915 | 0,1591 | 0,8483 | 0,3525 |
| Test math | 0,6750 | 0,1406 | 1,1401 | 0,6750 |
| Test intent | 1,0000 | 0,0149 | 0,0172 | 1,0000 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con carga en 4 bits de un backbone de 4B se sitúa típicamente en el rango de 3 a 5 GB, pero el dato exacto no está documentado.
- GPU recomendadas: no disponible. Por tamaño, una RTX 4090 o una A100 son suficientes; una GPU consumer de 8 GB podría alojar la carga en 4 bits.
- Cabe en GPU consumer: probablemente sí en 4 bits, aunque el autor no lo confirma.
- Opciones de despliegue: la model card solo documenta `unsloth` con `FastDecisionModel`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El único dato de rendimiento es el entrenamiento (0,635 muestras/s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PRISM-4B-v1.0 | 4B (base) + LoRA | 2048 (uso documentado) | Decisión estructurada | Apache-2.0 | Hugging Face |
| unsloth/Qwen3.5-4B | 4B | No disponible | Generación de texto | No disponible | Hugging Face (base) |
| Modelos de clasificación de intenciones clásicos | Variable | No aplica | Clasificación supervisada | Variable | Variable |

No se dispone de comparaciones de rendimiento con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo califica como tal y recomienda fijar umbrales de confianza antes de usarlo en producción.
- No genera texto libre; cualquier caso de uso que requiera prosa, razonamiento abierto o respuestas explicativas queda fuera de su alcance.
- El ECE en los splits de test es notablemente superior al de validación tras calibración (0,159 en typed, 0,141 en math), lo que sugiere que la calibración puede no generalizar a datos nuevos.
- `record_accuracy` bajo en typed (0,3525) indica que la exactitud a nivel de registro completo es limitada aunque la accuracy por decisión sea alta.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de sobreconfianza en las distribuciones de probabilidad.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingüe.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero las licencias de los datasets de entrenamiento (MIT, CC BY 3.0) deben revisarse si se redistribuye el modelo.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/millsydotdev/PRISM-4B-v1.0
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Dataset LocalLLaMA/typed-decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Dataset openai/gsm8k: https://huggingface.co/datasets/openai/gsm8k
- Dataset clinc/clinc_oos: https://huggingface.co/datasets/clinc/clinc_oos
