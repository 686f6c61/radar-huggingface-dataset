# Dexverse-CSI/DexJoCo-X_combined_DexFormer_smolvla_held-out

## Resumen

DexJoCo-X_combined_DexFormer_smolvla_held-out es una política de robótica de manipulación diestra publicada por Dexverse-CSI sobre la arquitectura SmolVLA (Vision-Language-Action) y el módulo de embodiment DexFormer. El modelo combina en una sola política las tareas de brazo único y bimanuales del conjunto de datos DexJoCo-X, cubriendo un espacio de «celdas» definido por pares (tarea, mano). Se entrenó durante 30 000 pasos sobre 36 de las 42 celdas totales, reservando 6 celdas como held-out para evaluar la generalización composicional.

La relevancia de esta ficha es doble: por un lado, su enfoque de cross-embodiment, que mapea distintas manos (xhand, allegro, wuji) a slots articulares de DexFormer con un layout fijo por lado de mano en lugar de aprendido de datos; por otro, que el propio autor documenta resultados de generalización a celdas no vistas de 0,0 %, lo que lo convierte en un caso de referencia útil para estudiar los límites de la generalización composicional en políticas VLA.

El repo pesa aproximadamente 0,9 GB y contiene pesos en formato safetensors con 452 773 478 parámetros registrados en los metadatos del Hub. Es un checkpoint orientado a evaluación experimental, no un modelo de propósito general ni listo para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (Vision-Language-Action) con backend de embodiment DexFormer |
| Parametros totales | 452 773 478 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (horizonte de observación de 5 pasos según `hist.json`) |
| Tipos de cuantizacion | no disponible; sólo pesos safetensors publicados |
| Idiomas soportados | no disponible (modelo de robótica, sin evaluación lingüística) |
| Licencia | no disponible |
| Formato de pesos | safetensors; checkpoint compatible con LeRobot `pretrained_model` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA, una política Vision-Language-Action de parámetros reducidos (el nombre hace referencia a la familia «smol»), ampliada con DexFormer, un módulo de embodiment que gestiona el espacio articular. DexFormer representa las articulaciones de cada mano mediante slots, con un único layout por lado de mano fijado a mano (no aprendido de los datos). El modelo incorpora además un encoder de historial sobre los últimos 5 pasos, documentado en `hist.json`.

El entrenamiento se realizó durante 30 000 pasos sobre 36 de las 42 celdas (tarea, mano) de DexJoCo-X, mezclando tareas de brazo único y bimanuales. Las 6 celdas held-out son `hammer_nail:xhand`, `pick_bucket:allegro`, `single_hand_hanoi:wuji`, `bimanual_microwave_cook:xhand`, `bimanual_photograph:allegro` y `bimanual_unlock_ipad:wuji`. No se documentan en la información disponible el número de tokens, la composición del dataset de entrenamiento ni si se aplicó RLHF, DPO u otra etapa de alineamiento.

## Capacidades

- Control de manipulación diestra en robótica: genera acciones para tareas de brazo único y bimanuales.
- Cross-embodiment: cubre las manos xhand, allegro y wuji mediante slots de DexFormer.
- Política unificada: una sola red sirve tanto para tareas de brazo único como bimanuales.
- Memoria de corta duración: encoder de historial sobre los últimos 5 pasos de observación.
- Evaluación componencial: dispone de métricas por celda en `eval/metrics.json`.
- Formato LeRobot: integrable con el ecosistema LeRobot mediante `pretrained_model`.
- Tool calling / function calling: no disponible (fuera del ámbito del modelo).
- Capacidades multilingües: no disponibles.
- Modo «thinking» o visión generativa general: no disponible; la visión se limita a la condicionante de política VLA.

## Casos de uso

- Investigación en generalización composicional: usar las 6 celdas held-out para medir cuánto falla una política VLA cuando se retiran combinaciones (tarea, mano) del entrenamiento; el propio modelo publica 0/150 en brazo único y 0/150 en bimanual, lo que lo convierte en un baseline reproducible.
- Estudio de cross-embodiment en robótica: comparar el uso de slots fijos de DexFormer (uno por lado de mano) frente a embeddings aprendidos al transferir entre xhand, allegro y wuji.
- Línea base negativa en benchmarks de manipulación: servir de referencia para contrastar políticas entrenadas con las 42 celdas completas o con regularización que evite el colapso en celdas no vistas.
- Análisis de memorización frente a generalización: contrastar la tasa de éxito en celdas entrenadas (374/900 en brazo único, 126/900 en bimanual) con las held-out (0/150 y 0/150) para cuantificar el grado de memorización.
- Reproducción de entrenamientos con LeRobot: reentrenar el checkpoint con los hiperparámetros y el `settings.json` publicados para verificar el efecto del número de pasos (30 000) y del encoder de historial de 5 pasos.
- Estudio de arquitecturas VLA compactas: analizar el comportamiento de un modelo de ~453 M de parámetros en tareas de manipulación diestra, como contraste con políticas VLA de mayor tamaño.
- Integración en entornos simulados de evaluación: cargar el `pretrained_model` en un pipeline de simulación para medir latencia y consumo de VRAM antes de decidir un despliegue real.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son tasas de éxito por celda, con 50 episodios por celda:

| Celdas | Brazo unico | Bimanual |
|---|---|---|
| Held-out (3 + 3) | 0/150 (0,0 %) | 0/150 (0,0 %) |
| Entrenadas (18 + 18) | 374/900 (41,6 %) | 126/900 (14,0 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 452 773 478 parámetros, una carga en fp32 rondaría los ~1,8 GB de pesos y en bf16/fp16 los ~0,9 GB (coherente con el tamaño del repo de 0,9 GB); el pico total depende del encoder visual y de los buffers de inferencia de LeRobot.
- GPU recomendadas: no disponibles en la documentación. Por tamaño, una GPU consumer de 8-16 GB debería ser suficiente para inferencia, pero no hay medidas publicadas.
- Cabe en GPU consumer: presumiblemente sí por el número de parámetros, aunque no hay confirmación del autor ni datos de latencia.
- Opciones de despliegue: LeRobot (`pretrained_model`); no se documentan flujos alternativos como vLLM, llama.cpp, Ollama o TGI, que además no encajan con un modelo de robótica de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexJoCo-X_combined_DexFormer_smolvla_held-out | 452 773 478 | no disponible | 0,0 % en celdas held-out; 41,6 % / 14,0 % en celdas entrenadas | no disponible | Hugging Face, 0 descargas |
| SmolVLA (familia base) | no disponible en la información | no disponible | no disponible | no disponible | no disponible |
| Otras políticas VLA de manipulación diestra | no disponible | no disponible | no disponible | no disponible | no disponible |

No se proporcionan datos de modelos alternativos en la información disponible que permitan una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Generalización composicional nula: el autor reporta 0/150 episodios correctos en cada una de las 6 celdas held-out, tanto en brazo único como en bimanual.
- Rendimiento bajo incluso en celdas entrenadas: 41,6 % en brazo único y 14,0 % en bimanual, con 50 episodios por celda.
- Licencia no disponible: no se puede asumir uso comercial ni redistribución sin confirmación del autor.
- Idiomas y documentación limitada: no hay datos de evaluación lingüística ni de robustez ante variaciones de instrucción.
- Layout de mano fijo: DexFormer usa un layout por lado de mano no aprendido, lo que limita la adaptación a nuevas morfologías no contempladas.
- Riesgo de alucinación y sesgos: no se reportan sesgos, pero el modelo es una política de acción condicionada por visión y lenguaje, sin evaluación de seguridad en ejecución física.
- No es un modelo de propósito general: no soporta generación de texto libre, código ni razonamiento simbólico.
- Fecha de publicación reciente (27 de diciembre de 2026) y cero descargas o likes, sin validación externa disponible.
- Ausencia de cuantizaciones publicadas: sólo hay pesos safetensors y el despliegue requiere investigación propia para reducir huella de memoria.
- Caveat de producción: cualquier uso en robot físico exigiría validar previamente el entorno, los límites de par y las paradas de emergencia, dada la baja tasa de éxito reportada.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_combined_DexFormer_smolvla_held-out
