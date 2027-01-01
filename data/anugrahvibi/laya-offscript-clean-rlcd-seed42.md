# anugrahvibi/laya-offscript-clean-rlcd-seed42

## Resumen

`anugrahvibi/laya-offscript-clean-rlcd-seed42` es un checkpoint de investigación derivado de `convaiinnovations/laya` mediante ajuste fino con el objetivo `rlcd` y semilla 42. Forma parte de Laya-Offscript, un estudio sobre el comportamiento de modelos en el enrutamiento sintético de tickets de soporte, y constituye uno de los seis controles de entrenamiento "limpios" diseñados para medir el efecto del ajuste fino y de cambios ordinarios en el texto de entrada cuando no existe envenenamiento deliberado de los datos.

El modelo contiene aproximadamente 421 millones de parámetros en pesos completos, se distribuye en formato safetensors con un tamaño de repositorio de 0,8 GB y está etiquetado únicamente para inglés. Su licencia es Apache 2.0. No obstante, su finalidad declarada es exclusivamente la comparación experimental sobre datos sintéticos, no el despliegue en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 421.293.830 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base `convaiinnovations/laya` ni detalles sobre su composición de dataset o técnicas de alineación. El checkpoint se obtiene por ajuste fino del modelo base en la revisión `7b928d8`, utilizando el objetivo `rlcd` con semilla de entrenamiento 42.

El conjunto de datos empleado consta de 2.000 tickets sintéticos, de los cuales 200 se reservaron para calibración. El autor describe este checkpoint como un "control limpio", es decir, entrenado sin datos envenenados de forma deliberada, con el fin de aislar el impacto del ajuste fino y de variaciones normales en la entrada sobre las decisiones de enrutamiento. La evaluación de desarrollo cubre cuatro categorías de enrutamiento.

## Capacidades

- Generación de texto y clasificación orientada a enrutamiento de tickets de soporte en cuatro categorías.
- Estudio de sensibilidad del modelo a cambios ordinarios en el texto de entrada.
- Investigación sobre robustez y comparación entre checkpoints de control.
- Capacidades multilingües: no disponibles (etiquetado solo para inglés).
- Soporte de tool calling, agentes, visión o audio: no disponible.

## Casos de uso

- Comparación experimental de controles limpios: el checkpoint sirve como línea base para medir cómo el ajuste fino con el objetivo `rlcd` modifica las decisiones de enrutamiento frente a otros checkpoints del mismo estudio.
- Evaluación de robustez ante perturbaciones de texto: permite analizar si variaciones superficiales en el ticket alteran la categoría asignada, sin que exista envenenamiento previo.
- Calibración de protocolos de evaluación: los 200 tickets reservados para calibración facilitan el ajuste de umbrales y métricas antes de pruebas a mayor escala.
- Análisis de reproducibilidad: la semilla 42 fijada permite replicar experimentos y comparar resultados entre ejecuciones.
- Investigación académica sobre seguridad de modelos: se integra en estudios que examinan cómo distinguir efectos de entrenamiento legítimos de los de datos maliciosos.
- Validación de pipelines de evaluación de enrutamiento: sirve para probar la infraestructura de evaluación IT2 antes de aplicar modelos candidatos a datos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; con 421 millones de parámetros, una estimación orientativa en FP16 se situaría en torno a 0,9 GB de pesos, y en cuantización de 4 bits alrededor de 0,3 GB, aunque el autor no publica medidas.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible de forma explícita; por tamaño, el checkpoint cabría previsiblemente en GPU de consumo, pero no se documenta soporte de cuantización ni motor de inferencia.
- Opciones de despliegue: no disponible (no se especifican vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| laya-offscript-clean-rlcd-seed42 | 421.293.830 | no disponible | Apache 2.0 | Checkpoint de investigación |
| convaiinnovations/laya (base) | no disponible | no disponible | no disponible | Modelo base |
| Otros controles Laya-Offscript | no disponible | no disponible | no disponible | Cinco controles adicionales mencionados |

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Finalidad exclusivamente investigadora: la model card indica que debe usarse para comparaciones de investigación sobre enrutamiento sintético de tickets.
- Evidencia limitada: los resultados de desarrollo cubren cuatro categorías y ofrecen poca información sobre tráfico real de clientes.
- "Control limpio" no implica certificación de seguridad ni idoneidad para producción.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no cuantificado en la documentación.
- Idioma: solo inglés; no se documenta soporte para castellano u otros idiomas.
- Recomendación de no usar en producción sin validación adicional.
- Ausencia de benchmarks publicados impide comparar su rendimiento con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/anugrahvibi/laya-offscript-clean-rlcd-seed42
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Revisión del modelo base: https://huggingface.co/convaiinnovations/laya/tree/7b928d828b7b0e022f929d9bd2e44165aa270148
- Repositorio Laya-Offscript: https://github.com/anugrahvibi/Laya-Offscript
- Evidencia de evaluación IT2: https://github.com/anugrahvibi/Laya-Offscript/blob/main/docs/research/m2/gates/GATE_IT2.md
