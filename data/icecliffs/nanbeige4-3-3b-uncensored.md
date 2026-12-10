# icecliffs/Nanbeige4.3-3B-Uncensored

## Resumen

Nanbeige4.3-3B-Uncensored es un modelo de lenguaje publicado en Hugging Face por el usuario icecliffs bajo licencia Apache 2.0. Por el nombre se deduce que se trata de una variante del modelo Nanbeige 4.3 de 3.000 millones de parámetros, presumiblemente ajustada para eliminar o reducir los mecanismos de rechazo y moderación ("uncensored"), aunque la model card publicada no aporta ninguna descripción técnica, datos de entrenamiento ni detalles sobre el proceso de ajuste realizado.

La información disponible es mínima: el repositorio no incluye pipeline declarado, no especifica idiomas soportados, no documenta arquitectura ni longitud de contexto, y no registra descargas ni interacciones en el momento de la consulta. El modelo se publicó y actualizó en la misma fecha (10 de diciembre de 2026), lo que sugiere una subida única sin mantenimiento posterior documentado.

Dado que la model card consiste únicamente en el bloque de metadatos de licencia, cualquier dato sobre arquitectura, entrenamiento o rendimiento debe considerarse no disponible. Esta ficha recoge lo que puede verificarse y marca explícitamente como "no disponible" todo aquello que el autor no ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (por nombre, familia Nanbeige, presumiblemente transformer denso) |
| Parametros totales | 3B (inferido del nombre del repositorio) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura en la model card. Por la denominación del repositorio ("Nanbeige4.3-3B") cabe inferir que deriva del modelo Nanbeige 4.3 en su variante de 3.000 millones de parámetros, pero el autor no documenta si mantiene la arquitectura original, si ha modificado la tokenización o si ha alterado la ventana de contexto.

Tampoco hay datos sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset ni la existencia de fases de ajuste supervisado, RLHF o DPO. El sufijo "Uncensored" indica un ajuste orientado a reducir los rechazos del modelo base, pero se desconoce el método empleado (abliteration, fine-tuning con datasets sin filtro, DPO con pares de preferencia, etc.) y el volumen de datos utilizado. No se documenta ninguna innovación técnica adicional.

## Capacidades

- Generación de texto autoregresiva, asumiendo el comportamiento estándar de un modelo de la familia Nanbeige; no verificado en la model card.
- Presunta reducción de rechazos y respuestas evasivas en temas sensibles, derivada del sufijo "Uncensored"; el alcance real no está documentado.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Modo thinking, visión o audio: no disponible; no se menciona ninguna capacidad multimodal.

## Casos de uso

- Experimentación en investigación sobre alineación y moderación: el modelo permite estudiar cómo se comporta una variante sin censura frente a su base, comparando tasas de rechazo y calidad de respuesta en un entorno controlado.
- Generación creativa sin restricciones temáticas: útil para escritura de ficción que aborde temas que los modelos alineados suelen declinar, siempre que el operador asuma la responsabilidad del contenido.
- Prototipado local en hardware de consumo: con 3B parámetros, encaja en GPUs de gama media para pruebas rápidas de pipelines, sujeto a verificar el formato de pesos disponible.
- Evaluación comparativa de robustez: sirve como contrapunto en estudios que miden la degradación de capacidades tras procesos de "uncensoring".
- Generación de datos sintéticos para investigación: puede emplearse para producir corpus que otros modelos filtrados no generarían, con revisión humana posterior obligatoria.
- Base para fine-tuning específico: al ser Apache 2.0 y de tamaño reducido, es candidato para ajustes posteriores en dominios concretos, aunque la ausencia de documentación obliga a validar primero su calidad base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa para un modelo denso de 3B, en FP16 requeriría aproximadamente 6 GB de VRAM solo para pesos, y en cuantización de 4 bits alrededor de 2 GB; estas cifras son estimaciones genéricas y no han sido verificadas para este repositorio.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar funcionamiento en RTX 3060 12 GB, RTX 4060 Ti, RTX 4090 o superiores, pero el autor no lo confirma.
- Compatibilidad con GPU de consumo: probable por el tamaño de 3B, no verificada.
- Opciones de despliegue: no disponible; el repositorio no declara formatos GGUF, safetensors ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Documentacion |
|---|---|---|---|---|
| icecliffs/Nanbeige4.3-3B-Uncensored | 3B (inferido) | no disponible | Apache 2.0 | Prácticamente nula (solo metadatos) |
| Nanbeige 4.3 3B (modelo base presumible) | 3B | no disponible en esta ficha | no disponible | No consultada |
| Alternativas de 3B sin censura | variable | variable | variable | No disponible |

No se dispone de datos de rendimiento del modelo ni de comparaciones publicadas por el autor, por lo que la comparativa cuantitativa no puede establecerse.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: no hay model card descriptiva, lo que impide conocer arquitectura exacta, datos de entrenamiento o método de "uncensoring".
- Riesgo elevado de alucinación y de degradación de capacidades: los procesos de eliminación de censura suelen comprometer la coherencia y la precisión del modelo base, y no hay evaluación publicada que lo descarte.
- Contenido potencialmente dañino: al tratarse de una variante sin censura, puede generar respuestas inapropiadas, ofensivas o inseguras; requiere filtros externos si se despliega en producción.
- Idiomas no declarados: no puede asumirse un buen rendimiento en castellano ni en ningún otro idioma concreto.
- Contexto desconocido: no se puede planificar su uso en tareas de contexto largo sin verificar experimentalmente la ventana real.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el operador asume toda la responsabilidad legal sobre los contenidos generados.
- Sin tracción comunitaria: cero descargas y cero likes en el momento de la consulta, lo que reduce la probabilidad de que los fallos hayan sido detectados y corregidos por terceros.
- Fecha de publicación futura en los metadatos (diciembre de 2026): conviene verificar la integridad del repositorio antes de confiar en él.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/icecliffs/Nanbeige4.3-3B-Uncensored
- Modelo base presumible (familia Nanbeige): no disponible en la información proporcionada
- Paper, blog o demo: no disponible en la información proporcionada
