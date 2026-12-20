# gasek2/Qwen3.5-35B-A3B-abliterated-REAP-Trellis

## Resumen

`gasek2/Qwen3.5-35B-A3B-abliterated-REAP-Trellis` es una variante derivada del modelo Qwen3.5-35B-A3B, publicado por el usuario gasek2 en Hugging Face bajo licencia Apache 2.0. Por el nombre se deduce que se trata de una versión "abliterated" (eliminación de mecanismos de rechazo mediante intervención en pesos) combinada con técnicas denominadas REAP y Trellis, presumiblemente orientadas a compresión o cuantización estructurada. El repositorio ocupa 7,4 GB, consistente con un modelo MoE de 35B parámetros totales almacenado en precisión reducida.

La relevancia de esta ficha es limitada: el repositorio no incluye model card descriptiva, no tiene descargas ni likes, y la única información verificable proviene de los metadatos de Hugging Face. El modelo base (Qwen3.5-35B-A3B) es presumiblemente una arquitectura Mixture of Experts con 35B parámetros totales y 3B activos, pero los detalles concretos de esta variante no están documentados.

Esta ficha se redacta con la información disponible y marca explícitamente como "no disponible" todo aquello que no puede verificarse. Se recomienda precaución antes de evaluar o desplegar este modelo en entornos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferido del nombre "35B-A3B"); detalles no disponibles |
| Parametros totales | 35B (según nombre del modelo) |
| Parametros activos | 3B (según nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (tamaño de repo 7,4 GB) |

## Arquitectura y entrenamiento

El nombre del modelo indica una arquitectura Mixture of Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. El sufijo "abliterated" sugiere una modificación de pesos para eliminar direcciones de rechazo (técnica habitual en modelos "uncensored"), y "REAP-Trellis" apunta a técnicas de poda o cuantización estructurada (REAP es un método conocido de pruning para MoE; Trellis es un formato de cuantización de baja precisión). Sin embargo, la model card no documenta ninguno de estos procesos.

No hay información disponible sobre el conjunto de datos de entrenamiento, el número de tokens procesados, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF, DPO o ajuste fino adicional. Tampoco se documentan innovaciones técnicas específicas más allá de las inferidas del nombre.

## Capacidades

- Generación de texto y razonamiento: capacidades inferidas del modelo base Qwen3.5-35B-A3B, no verificadas en esta variante.
- Generación de código y matemáticas: presumiblemente heredadas del base, sin documentación específica.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking o etiquetas think: no disponible.
- Capacidades de visión o audio: no disponible.
- Comportamiento "abliterated": por construcción, el modelo probablemente presenta una menor tasa de rechazos ante solicitudes sensibles, pero este comportamiento no está documentado ni evaluado.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo puede emplearse como caso de estudio para analizar cómo la técnica de abliteration afecta a la tasa de rechazos y a la calidad general de las respuestas, comparándolo con el modelo base.
- Experimentación con técnicas de compresión MoE: el sufijo REAP-Trellis sugiere interés en evaluar métodos de poda y cuantización; el modelo puede servir como banco de pruebas para reproducir o analizar dichas técnicas.
- Despliegue en entornos con recursos limitados: si la cuantización es efectiva, un MoE de 3B activos puede ejecutarse en GPUs consumer con VRAM moderada, aunque no hay datos de rendimiento que lo confirmen.
- Generación de texto en aplicaciones donde se requiere baja tasa de rechazo: en escenarios creativos o de redacción sin restricciones temáticas estrictas, la variante abliterated podría ser útil, siempre que el usuario asuma los riesgos de seguridad asociados.
- Evaluación comparativa de modelos derivados: útil para investigadores que comparan el impacto de modificaciones de pesos sobre benchmarks estándar, aunque este repositorio no publica resultados.
- Prototipado interno: para pruebas internas donde no se requiera documentación exhaustiva ni garantías de soporte, el modelo puede integrarse vía librerías estándar (transformers, vLLM) si los pesos están en formato compatible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión. El repositorio ocupa 7,4 GB, lo que sugiere pesos en cuantización de 4 bits o similar; en ese caso, la inferencia requeriría aproximadamente 8-10 GB de VRAM, pero es una estimación no verificada.
- GPU recomendadas: no disponible. Para un MoE de 3B activos en cuantización reducida, GPUs como RTX 3090, RTX 4090 o A10 podrían ser suficientes, pero no hay confirmación.
- ¿Cabe en consumer GPU?: probablemente sí en GPUs con 12-16 GB o más, según el tamaño del repositorio, pero no confirmado.
- Opciones de despliegue: no disponible. Depende del formato de pesos, que no se especifica; podría requerir transformers, vLLM o llama.cpp si hay versión GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gasek2/Qwen3.5-35B-A3B-abliterated-REAP-Trellis | 35B totales / 3B activos (según nombre) | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3.5-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | presumiblemente disponible |
| Otras variantes abliterated de Qwen | no disponible | no disponible | variable | variable |

No se dispone de datos de rendimiento para comparar. La comparativa se limita a parámetros y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. La técnica de abliteration puede alterar el comportamiento del modelo de formas no previstas, incluyendo sesgos o respuestas inapropiadas.
- Riesgo de alucinación: no evaluado. Sin benchmarks ni evaluaciones, no puede estimarse.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen puede tener términos adicionales que conviene verificar; el autor no documenta si se respetan.
- Caveats para producción: el repositorio no tiene model card, no tiene descargas ni validación comunitaria, y las técnicas aplicadas (abliteration, REAP, Trellis) no están documentadas. No se recomienda su uso en producción sin evaluación previa exhaustiva.
- La eliminación de mecanismos de rechazo puede tener implicaciones legales y éticas según la jurisdicción y el caso de uso.
- El tamaño del repositorio (7,4 GB) sugiere cuantización, pero no se especifica el formato ni la precisión exacta.

## Enlaces

- Hugging Face: https://huggingface.co/gasek2/Qwen3.5-35B-A3B-abliterated-REAP-Trellis
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
