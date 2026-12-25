# domvicente31/boulder-climber

## Resumen

Boulder Climber es una política de reinforcement learning publicada por el usuario domvicente31 que resuelve la tarea de escalada sobre bloques de roca generados proceduralmente. El modelo se entrenó con MaskablePPO sobre un simulador propio (spec versión 5) y se exporta en formato ONNX para ejecutarse íntegramente en el navegador mediante onnxruntime-web dentro de un widget Three.js. No es un modelo de lenguaje ni de visión: es un agente que observa un vector de 327 enteros/float32 que describe la pared, las presas disponibles y el estado corporal, y emite logits sobre 96 acciones posibles (mover una extremidad a una presa candidata).

El interés principal es que sirve como ejemplo completo de un agente de RL servible en cliente sin backend. La métrica reportada por el autor (74,5 % de finalizaciones en bloques no vistos frente al 62,0 % de una heurística greedy, evaluado sobre 1.000 escaladas independientes) muestra una mejora real pero modesta en éxito, a costa de más pasos por ascensión (38,9 frente a 29,9). El repo ocupa 0,0 GB en Hugging Face, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning (MaskablePPO) exportada a ONNX; red neuronal no detallada |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplicable (observación fija de 327 float32; acción de 96 logits) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (`climber.onnx`) más metadatos `climber.meta.json` |

## Arquitectura y entrenamiento

El modelo se entrenó con MaskablePPO (PPO con enmascarado de acciones inválidas) sobre un simulador de escalada cuya especificación es la versión 5. El simulador modela un cuerpo de longitud fija (alcance medido desde hombros y caderas, pies por debajo de las caderas), riesgo de caída que crece abruptamente sobre presas de mala calidad, energía consumida según la dificultad de cada movimiento, fatiga y movimientos dinámicos. El enmascarado de acciones válidas (`validMask()`) se aplica tanto durante el entrenamiento como en el navegador, de modo que el agente nunca selecciona una transición imposible.

Las dimensiones de entrada y salida son explícitas: observación `float32 [batch, 327]` y logits `float32 [batch, 96]`. Cada acción traslada una extremidad (mano izquierda, mano derecha, pie izquierdo o pie derecho) a una de las presas candidatas. El autor indica que la selección del checkpoint se hizo sobre un conjunto de validación separado, distinto del conjunto de test de 1.000 bloques. No se especifican número de tokens, tamaño de la red, hiperparámetros de PPO, número de pasos de entrenamiento ni composición del conjunto de surfboards. El widget rechaza modelos cuyo `climber.meta.json` declare una versión de especificación distinta de 5.

## Capacidades

- Control secuencial de cuatro extremidades sobre presas candidatas en un entorno de escalada simulado.
- Política estocástica o determinista (los logits permiten ambas) con enmascarado de acciones inválidas mediante `validMask()`.
- Ejecución en navegador con onnxruntime-web, sin servidor.
- Integración con un widget Three.js mediante `mountBoulderClimber`.
- Funcionamiento degradado: si el modelo no está disponible, el widget usa una heurística greedy.
- No soporta tool calling, agentes de texto, visión, audio ni capacidades multilingües; no es un modelo generativo de texto.

## Casos de uso

- Demo interactiva en web: usar el widget Three.js con `climber.onnx` para mostrar un agente de RL jugando en tiempo real, útil en artículos divulgativos o portfolios de RL.
- Enseñanza de RL con acciones enmascaradas: el par entrenamiento–inferencia con `validMask()` sirve de ejemplo canónico de MaskablePPO aplicado a un entorno de simulación propio.
- Referencia de exportación ONNX para RL: el repo ejemplifica el flujo de checkpoints de PPO a ONNX más metadatos de versión (`climber.meta.json`), reutilizable para otros entornos propios.
- Baseline para nuevos agentes: la heurística greedy (62,0 % de top-out, 29,9 movimientos) y la política (74,5 %, 38,9) fijan una línea base concreta sobre el generador web de bloques.
- Generación procedural de niveles de escalada: el generador de bloques del widget, combinado con el agente, permite validar automáticamente la dificultad de rutas generadas.
- Educación en seguridad de modelos: el control de compatibilidad de spec versión 5 muestra un patrón de verificación de metadatos antes de cargar pesos en cliente.
- Prototipado de juegos de escalada o deportes de fuerza: permite experimentar con un agente entrenado como competidor o fantasma sin infraestructura de servidor.

## Benchmarks y rendimiento

| Política | Top-out en bloques no vistos | Movimientos medios hasta la cima |
|---|---|---|
| Heurística greedy | 62,0 % | 29,9 |
| Este modelo | 74,5 % | 38,9 |

Evaluación sobre 1.000 escaladas por política en bloques del generador web nunca usados para entrenamiento ni ajuste; el modelo se seleccionó sobre un conjunto de validación separado. No se han publicado resultados de benchmarks adicionales en la información disponible (MMLU, HumanEval, GSM8K u otros no aplican a este tipo de modelo).

## Requisitos de hardware

- Inferencia en navegador vía onnxruntime-web (WebAssembly/WebGPU), sin requisitos de servidor; el tamaño del repo es de 0,0 GB, lo que sugiere un modelo muy pequeño.
- VRAM estimada: no disponible; no se publican tamaño de red ni cuantizaciones.
- GPU recomendadas: no aplica para el caso de uso previsto (cliente web); no hay datos para despliegue en A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, por el tamaño del artefacto y su ejecución prevista en navegador, aunque no se ofrecen cifras de memoria.
- Opciones de despliegue: onnxruntime-web (documentado); llama.cpp, Ollama, vLLM o TGI no son aplicables a un agente de RL en ONNX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No hay modelos comparables identificados en la información proporcionada. El único punto de comparación documentado es la heurística greedy interna del propio widget.

| Referencia | Top-out no vistas | Movimientos medios | Licencia | Disponibilidad |
|---|---|---|---|---|
| Boulder Climber (este modelo) | 74,5 % | 38,9 | MIT | Hugging Face, ONNX |
| Heurística greedy del widget | 62,0 % | 29,9 | MIT (integrada) | Código del widget |

## Limitaciones y advertencias

- Se acopla a la especificación del simulador versión 5; el widget rechaza modelos con otra versión en `climber.meta.json`.
- Sólo funciona con el generador de bloques web y con el simulador concretos; no generaliza a otros entornos de escalada sin reentrenamiento.
- Mayor número de movimientos por ascensión que la heurística (38,9 frente a 29,9), lo que implica rutas menos eficientes pese a mayor tasa de éxito.
- El éxito absoluto es moderado: un 25,5 % de bloques no se completa en la evaluación reportada.
- Evaluación limitada a 1.000 bloques por política y un único generador; no hay datos de robustez con otras distribuciones.
- Repo sin descargas ni likes en el momento de la consulta; soporte comunitario inexistente y documentación mínima.
- No se detallan arquitectura, tamaño de red ni procedimiento de entrenamiento, lo que limita la reproducibilidad.
- Licencia MIT: permite uso comercial y modificación, sin restricciones específicas más allá de la atribución habitual.
- Riesgo de alucinación no aplica (modelo no generativo), pero sí riesgo de comportamientos subóptimos fuera de la distribución del simulador.

## Enlaces

- Hugging Face: https://huggingface.co/domvicente31/boulder-climber
- Modelo ONNX: https://huggingface.co/domvicente31/boulder-climber/resolve/main/climber.onnx
