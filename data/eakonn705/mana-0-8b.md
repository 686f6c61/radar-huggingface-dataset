# eakonn705/Mana-0.8b

## Resumen

Mana-0.8b es un modelo de lenguaje publicado por el usuario eakonn705 en Hugging Face el 31 de diciembre de 2026. El repositorio contiene 752.393.024 parámetros según los metadatos del Hub y se distribuye en formato GGUF con una licencia Apache 2.0, con un tamaño total de 0.5 GB. La model card publicada no incluye descripción técnica, datos de entrenamiento ni instrucciones de uso más allá de la línea de licencia, por lo que la mayor parte de las especificaciones no están disponibles.

Por las características del repositorio (formato GGUF, 0.8 mil millones de parámetros nominales, 752 millones reales, 0.5 GB de peso) encaja en la categoría de modelos pequeños cuantizados para inferencia local en CPU o GPU de consumo, pero no hay información oficial que confirme la arquitectura, el contexto máximo, los idiomas ni el rendimiento. Es relevante únicamente como artefacto de inferencia ligero; cualquier evaluación técnica deberá realizarse empíricamente sobre los pesos publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 752.393.024 |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (el repo pesa 0.5 GB; niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura en la model card ni en los metadatos del Hub. El número de parámetros (752.393.024) y el tamaño del repositorio (0.5 GB) son compatibles con un transformer denso de menos de mil millones de parámetros cuantizado, pero no hay confirmación oficial del tipo de bloque, la dimensión de las capas, el esquema de atención ni la tokenización.

Tampoco hay datos sobre el corpus de entrenamiento (número de tokens, composición, filtrado), sobre si se aplicaron técnicas de alineación como RLHF, DPO o instrucción supervisada, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. Toda esta información figura como no disponible.

## Capacidades

- Generación de texto: no hay documentación sobre capacidad, pero el formato GGUF permite inferencia con llama.cpp y derivados.
- Razonamiento: no disponible.
- Generación de código: no disponible.
- Matemáticas: no disponible.
- Visión: no disponible (no hay indicios de componente multimodal en las etiquetas del repositorio).
- Tool calling / function calling: no disponible.
- Uso como agente o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas está vacío en el Hub).
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Inferencia local en equipos sin GPU dedicada: al ser un GGUF de 0.5 GB, puede ejecutarse con llama.cpp en CPU con memoria RAM moderada; adecuado para prototipos de generación de texto en entornos de escritorio.
- Pruebas de cuantización y rendimiento: sirve como banco de pruebas para medir throughput y calidad de distintos niveles GGUF en un modelo de menos de mil millones de parámetros.
- Integración en aplicaciones embebidas o de borde: el tamaño reducido permite cargarlo en dispositivos con restricciones de memoria estrictas, siempre que se valide empíricamente la calidad de salida.
- Experimentos académicos de fine-tuning ligero: los 752 millones de parámetros hacen viable el ajuste supervisado con un solo acelerador de gama media.
- Evaluación de licencias permisivas: la licencia Apache 2.0 permite su uso comercial, a diferencia de modelos de tamaño similar con licencias restrictivas, aunque la falta de documentación obliga a auditar el origen del modelo antes de producción.
- Base para pipelines de evaluación comparativa de modelos pequeños: puede incluirse como referencia en benchmarks internos frente a otros GGUF de la misma escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 752 millones de parámetros, un GGUF de 0.5 GB permite inferencia cómoda en menos de 1-1,5 GB de VRAM según cuantización; los valores exactos por nivel no están documentados.
- GPU recomendadas: no hay recomendaciones oficiales; por tamaño cabría en GPU de consumo como RTX 3060, RTX 4060 o RTX 4090, así como en aceleradores de gama datacenter (A100, H100) sin que ello aporte ventaja apreciable.
- Cabe en GPU de consumo: sí, por tamaño del archivo (0.5 GB en disco), condicionado a los requisitos del runtime GGUF elegido.
- Opciones de despliegue: llama.cpp y runners derivados (Ollama, LM Studio, text-generation-webui) son compatibles al ser GGUF; vLLM y TGI no se han documentado para este repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Mana-0.8b | 752.393.024 | no disponible | Apache 2.0 | GGUF | no disponible |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se ha publicado información que permita comparar Mana-0.8b con otros modelos de la misma escala.

## Limitaciones y advertencias

- Sesgos conocidos: no han sido documentados; sin información del dataset de entrenamiento no pueden evaluarse.
- Riesgo de alucinación: no cuantificado; en un modelo sin documentación de entrenamiento el riesgo debe asumirse elevado.
- Limitaciones de contexto e idioma: el campo de idiomas está vacío en el Hub y el contexto máximo no se ha publicado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, pero no aclara la procedencia de los datos de entrenamiento.
- Caveat de producción: actor con 0 descargas y 0 likes, model card reducida a la línea de licencia y sin documentación de arquitectura ni de datos; conviene auditar los pesos y validar el comportamiento antes de integrarlo en cualquier sistema.
- El autor no ha publicado instrucciones de uso, código de referencia ni cuadernos de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/eakonn705/Mana-0.8b
- No se han encontrado otros enlaces (papers, blogs, repositorios, demos) en la información disponible.
