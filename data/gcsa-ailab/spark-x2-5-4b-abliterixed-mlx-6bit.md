# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-6bit

## Resumen

Spark-X2.5-4B-Abliterixed-MLX-6bit es una derivación comunitaria no oficial del modelo XHToken/Spark-X2.5-4B, publicada por GCSA-AiLab. Se trata de una cuantización en 6 bits en formato MLX (pensada para Apple Silicon) que además incorpora ajustes experimentales de "abliteration" sobre el comportamiento de rechazo del modelo base. El repositorio contiene únicamente la release de 6 bits, con un único archivo de pesos de aproximadamente 3,493 GiB.

El modelo resuelve el problema de ejecutar un modelo de 4.000 millones de parámetros en hardware Apple con huella de memoria reducida mediante cuantización MLX de 6 bits, y ofrece una variante con menor tendencia al rechazo para investigación de comportamiento de modelos. Es relevante ahora porque permite experimentar con arquitecturas personalizadas (`spark2_5`) y ajustes de comportamiento en equipos de consumo, aunque su naturaleza experimental y su dependencia de código personalizado exigen validación previa.

No se dispone de datos sobre arquitectura interna, número de tokens de entrenamiento, longitud de contexto ni idiomas soportados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `spark2_5` (arquitectura de texto personalizada; detalles internos no disponibles) |
| Parametros totales | 4B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 1 archivo de pesos, ~3,493 GiB) |

## Arquitectura y entrenamiento

La arquitectura declarada es `spark2_5`, una arquitectura de texto personalizada que requiere un runtime compatible con ella; el export corresponde a "Abliterix v24 trial 3". No se proporcionan detalles sobre el tipo de transformer, número de capas, cabezas de atención, mecanismos de atención ni si emplea técnicas como decodificación especulativa o atención lineal.

El modelo base es XHToken/Spark-X2.5-4B. La derivación de GCSA-AiLab aplica cuantización MLX de 6 bits y ajustes experimentales de "abliteration" orientados a modificar el comportamiento de rechazo del modelo base. No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición de datos ni si hubo RLHF o DPO. Tampoco se documenta el procedimiento exacto de abliteration ni sus hiperparámetros.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Ajustes experimentales de comportamiento de rechazo (abliteration) que pueden alterar las salvaguardas del modelo base.
- Capacidades de razonamiento, código, matemáticas o visión: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (la model card incluye documentación en varios idiomas, pero no especifica idiomas soportados por el modelo).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación de comportamiento de modelos: el ajuste de abliteration permite estudiar cómo cambia la tasa de rechazo y la calidad de respuestas respecto al modelo base en entornos de evaluación controlados.
- Evaluación de seguridad comparativa: útil para medir diferencias de comportamiento entre el modelo base y la variante modificada antes de decidir su uso en producción.
- Experimentación en Apple Silicon: la cuantización MLX de 6 bits permite ejecutar un modelo de 4B en equipos Mac con memoria unificada, para prototipado local de aplicaciones conversacionales.
- Desarrollo de pipelines de texto conversacional en local: integrable en flujos de generación de texto en macOS mediante la librería MLX, siempre que el runtime soporte la arquitectura `spark2_5`.
- Pruebas de despliegue con código personalizado: sirve para validar la carga de arquitecturas custom en backends compatibles (por ejemplo, oMLX) antes de adoptar el modelo base oficial.
- Benchmarking de cuantización: permite comparar la calidad de la cuantización de 6 bits frente a otras precisiones del mismo modelo base en tareas de generación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa aproximadamente 3,493 GiB en disco; la memoria en tiempo de ejecución no está documentada y debe sumarse a esa cifra.
- GPU recomendadas: el formato MLX está orientado a Apple Silicon (chips de la serie M); no se indican GPU NVIDIA compatibles.
- ¿Cabe en GPU de consumo? No se especifica; por el tamaño de pesos (~3,5 GiB) es plausible en equipos Apple con memoria unificada suficiente, pero no hay confirmación del autor.
- Opciones de despliegue: librería MLX; la model card menciona oMLX como backend de ejemplo, sin garantizar compatibilidad. Requiere runtime con soporte para la arquitectura personalizada `spark2_5`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed-MLX-6bit | 4B (no verificado) | no disponible | MLX 6 bits | Apache-2.0 | Derivación comunitaria con abliteration |
| XHToken/Spark-X2.5-4B | 4B | no disponible | no disponible | Apache-2.0 | Modelo base oficial |
| Spark-X2.5-4B-Abliterixed-MLX | 4B | no disponible | MLX | Apache-2.0 | Variante previa de la misma familia (referenciada en la model card) |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es una derivación comunitaria no oficial; no cuenta con el respaldo del proveedor del modelo base.
- El ajuste de abliteration modifica el comportamiento de rechazo y puede alterar las salvaguardas del modelo base; hay que validar las salidas y las medidas de seguridad en el entorno previsto.
- Una menor tasa de rechazo no implica mayor precisión ni capacidades equivalentes al modelo base.
- Requiere runtime con soporte para la arquitectura personalizada `spark2_5`; conviene revisar el código personalizado antes de cargarlo.
- Riesgo de alucinación y sesgos: no documentados específicamente, pero aplican los riesgos generales de modelos de lenguaje de 4B.
- Longitud de contexto e idiomas soportados no disponibles, lo que limita la planificación de despliegues en producción.
- Licencia Apache-2.0: se permite uso comercial, pero deben conservarse los avisos de copyright y la atribución al redistribuir.
- Los archivos se proporcionan "AS IS"; el software de inferencia y las dependencias tienen sus propios términos.
- No usar para actividades ilegales ni para dañar a terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-6bit
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- Licencia Apache-2.0 del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/LICENSE
- Guía original de la variante MLX: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX/blob/79899c2cec6f2b97c311574354f0749180b646a5/README.md
- Archivos fuente de la variante MLX: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX/tree/79899c2cec6f2b97c311574354f0749180b646a5
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-6bit/blob/main/docs/en.md
