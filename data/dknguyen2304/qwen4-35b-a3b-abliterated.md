# dknguyen2304/Qwen4-35B-A3B-abliterated

## Resumen

`dknguyen2304/Qwen4-35B-A3B-abliterated` es un modelo publicado en Hugging Face por el usuario dknguyen2304. Por el nombre se deduce que se trata de una variante "abliterated" (es decir, con los mecanismos de rechazo o alineamiento de seguridad suprimidos mediante edición de pesos) de un hipotético modelo Qwen4 de 35.000 millones de parámetros totales con 3.000 millones de parámetros activos, lo que sugiere una arquitectura de mezcla de expertos (MoE).

La información pública disponible en la ficha de Hugging Face es mínima: no se especifica pipeline, licencia, idiomas soportados ni detalles de arquitectura o entrenamiento. El repositorio registra 0 descargas y 1 like en el momento de la consulta, y fue creado y actualizado el 13 de diciembre de 2026, lo que indica una publicación muy reciente y sin tracción comunitaria verificable.

Dado que no existe documentación técnica publicada ni resultados de benchmarks, esta ficha debe interpretarse como una descripción estructural basada en la convención de nombres y en el ecosistema de modelos Qwen, no como una validación de capacidades reales. Cualquier uso en producción requiere una evaluación empírica propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE, no confirmado) |
| Parametros totales | 35B (según el nombre del repositorio) |
| Parametros activos | 3B (según el nombre del repositorio, no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura, los datos de entrenamiento, el número de tokens procesados ni las técnicas de alineamiento empleadas. El sufijo "A3B" en el nombre es la convención habitual para indicar un modelo de mezcla de expertos con 3.000 millones de parámetros activos por token, pero no hay confirmación documental en el repositorio.

El término "abliterated" hace referencia a una técnica de edición de pesos que elimina direcciones de activación asociadas al rechazo de peticiones, típicamente mediante proyección ortogonal sobre los pesos de determinadas capas. No se documenta qué método concreto se aplicó, sobre qué checkpoint base se partió ni qué evaluación se realizó tras la modificación.

## Capacidades

- Generación de texto: capacidades no verificadas, presumiblemente heredadas del modelo base Qwen4.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Comportamiento tras la ablación: se espera una reducción de los rechazos ante peticiones que el modelo base declinaría, pero no hay evidencia publicada.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo puede emplearse para estudiar cómo la ablación de direcciones de rechazo afecta a la distribución de respuestas y a la utilidad general, comparando con el checkpoint base.
- Evaluación de robustez de filtros: útil para probar clasificadores de contenido y sistemas de moderación frente a modelos sin salvaguardas internas.
- Experimentación académica con arquitecturas MoE: si se confirma la estructura de 35B totales y 3B activos, sirve para estudiar el equilibrio entre coste de inferencia y calidad en entornos de investigación.
- Generación de texto sin restricciones temáticas en entornos controlados: para tareas creativas o de redacción donde los rechazos del modelo base resultan un obstáculo, siempre con supervisión humana.
- Base para fine-tuning específico de dominio: al no estar alineado, puede servir como punto de partida para ajustes supervisados en nichos concretos, asumiendo el coste de re-alinear.
- Reproducción de estudios sobre edición de pesos: permite replicar experimentos de abliteración y medir su impacto en benchmarks estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión. Como referencia orientativa, un modelo de 35B en FP16 requeriría del orden de 70 GB de VRAM; en cuantización de 4 bits, alrededor de 18-20 GB, aunque estos cálculos no están confirmados para este checkpoint.
- GPU recomendadas: no disponible. Por tamaño, un modelo de 35B en precisión completa encajaría en A100 80 GB o H100; en cuantización 4 bits podría caber en RTX 4090 (24 GB) o RTX 3090.
- ¿Cabe en GPU de consumo? Posiblemente en cuantización baja si se confirma el tamaño, pero no verificado.
- Opciones de despliegue: no documentadas. En función del formato de pesos (no disponible) podría requerir vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables con datos verificables de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Ausencia total de documentación: no hay model card con detalles de arquitectura, entrenamiento, licencia ni evaluación.
- Licencia no especificada: no puede determinarse si el uso comercial está permitido; debe consultarse el repositorio y, en su caso, la licencia del modelo base original.
- Modelo "abliterated": la supresión de mecanismos de rechazo elimina salvaguardas de seguridad, lo que incrementa el riesgo de generar contenido dañino, sesgado o inapropiado.
- Riesgo elevado de alucinación: sin benchmarks ni evaluación publicada, no hay garantías sobre la fidelidad factual.
- Idiomas no declarados: se desconoce el soporte multilingüe real.
- Tracción nula: 0 descargas y 1 like indican ausencia de validación por la comunidad; no hay informes de uso ni issues.
- Fecha de creación futura respecto a la consulta: el repositorio figura creado el 13 de diciembre de 2026, lo que debe tenerse en cuenta al evaluar su madurez.
- No apto para producción sin auditoría previa: cualquier despliegue requiere evaluación propia de calidad, seguridad y licencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dknguyen2304/Qwen4-35B-A3B-abliterated
