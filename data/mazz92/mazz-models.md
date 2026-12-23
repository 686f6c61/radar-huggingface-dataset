# mazz92/mazz-models

## Resumen

Mazz Models es un repositorio de la familia Mazz Tessera, publicado por el usuario mazz92 en Hugging Face, que distribuye cuatro ficheros GGUF cuantizados en Q4_K_M: dos variantes del modelo Mazz Tessera Algos Max 30B-A3B (estándar y abliterated) y dos variantes del modelo Mazz Tessera Gen Light 9B (estándar y abliterated). Los pesos completos del repositorio suman 30.532.122.624 parámetros según los metadatos del Hub, lo que corresponde a la variante de mayor tamaño; el repositorio ocupa 215,2 GB en total.

El paquete está orientado a inferencia conversacional local mediante llama.cpp, Ollama y LM Studio, con una licencia Apache 2.0 y la etiqueta de compatibilidad con endpoints. La nomenclatura "30B-A3B" sugiere una arquitectura de mezcla de expertos con aproximadamente 30 mil millones de parámetros totales y 3 mil millones activos, aunque la model card no lo confirma explícitamente. La relevancia actual del repositorio radica en que ofrece pesos GGUF listos para usar, incluida una variante abliterated que elimina la dirección de rechazo mediante proyección, algo poco habitual en distribuciones públicas de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (inferida de la nomenclatura 30B-A3B; no confirmada en la model card) |
| Parametros totales | 30.532.122.624 (metadatos del Hub, variante principal) |
| Parametros activos | Aproximadamente 3B (inferido de la nomenclatura A3B; no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (única cuantización publicada) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento. La única información estructural disponible es la nomenclatura de los ficheros: Mazz Tessera Algos Max 30B-A3B y Mazz Tessera Gen Light 9B. El sufijo A3B en el modelo de 30B indica, por convención en modelos de mezcla de expertos, unos 3 mil millones de parámetros activos por token sobre un total de 30 mil millones. Los metadatos del Hub confirman 30.532.122.624 parámetros para los pesos completos.

Las variantes "abliterated" se obtienen, según la propia model card, mediante proyección de la dirección de rechazo, una técnica que modifica los pesos para reducir la tendencia del modelo a negarse a responder. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional, según la etiqueta conversational del Hub y el pipeline text-generation.
- Compatibilidad con endpoints de inferencia (etiqueta endpoints_compatible).
- Ejecución local mediante llama.cpp, Ollama y LM Studio, al distribuirse en formato GGUF.
- Variante abliterated que reduce los rechazos del modelo ante peticiones que el modelo estándar declinaría.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No se documenta soporte multilingüe; el idioma de la model card es el francés, pero no se confirma que el modelo esté entrenado para varios idiomas.

## Casos de uso

- Asistente conversacional local: los ficheros GGUF Q4_K_M de 5,29 GB (9B) y 17,28 GB (30B-A3B) permiten desplegar un chatbot en una estación de trabajo sin conexión a servicios en la nube, usando llama.cpp u Ollama con el prompt de sistema recomendado por el autor.
- Prototipado de agentes con endpoints compatibles: la etiqueta endpoints_compatible indica que el modelo puede servirse tras una API compatible con OpenAI, lo que facilita integrarlo en orquestadores de agentes existentes sin adaptar el cliente.
- Evaluación de seguridad y robustez: la disponibilidad emparejada de variantes estándar y abliterated permite comparar el comportamiento de rechazo de ambas versiones en un mismo entorno de pruebas.
- Investigación sobre alineación y dirección de rechazo: la variante abliterated sirve como referencia empírica para estudiar el efecto de la proyección de la dirección de rechazo sobre las respuestas del modelo.
- Despliegue en entornos con recursos limitados: la variante Gen Light 9B en Q4_K_M ocupa 5,29 GB, lo que permite ejecutarla en GPU de consumo con 8 GB de VRAM o en CPU con suficiente RAM.
- Inferencia en servidores con una sola GPU: la variante Algos Max 30B-A3B en Q4_K_M ocupa 17,28 GB y cabe en GPU de 24 GB como la RTX 4090 o la A10, aprovechando la activación dispersa de expertos para reducir el coste por token.
- Verificación de integridad de artefactos: el repositorio publica hashes SHA256 de los cuatro ficheros, lo que permite validar las descargas en pipelines de despliegue automatizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para la variante Gen Light 9B en Q4_K_M: aproximadamente 5,29 GB de pesos más overhead de contexto y KV cache; en torno a 6-8 GB en la práctica.
- VRAM estimada para la variante Algos Max 30B-A3B en Q4_K_M: aproximadamente 17,28 GB de pesos más KV cache; en torno a 20-24 GB en la práctica.
- GPU recomendadas para la variante 30B-A3B: RTX 4090 (24 GB), A10 (24 GB), L40S (48 GB), A100 (40/80 GB), H100 (80 GB).
- GPU recomendadas para la variante 9B: RTX 3060 (12 GB), RTX 4070 (12 GB), RTX 4090 (24 GB); también cabe en GPU de 8 GB con contexto reducido.
- Cabe en GPU de consumo: sí, la variante 9B en tarjetas de 8-12 GB y la variante 30B-A3B en tarjetas de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio, según la model card; también servidores compatibles con endpoints según la etiqueta del Hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Mazz Tessera Algos Max 30B-A3B | 30,5B totales (aprox. 3B activos) | No disponible | Apache 2.0 | GGUF Q4_K_M | Hugging Face |
| Mazz Tessera Gen Light 9B | No disponible | No disponible | Apache 2.0 | GGUF Q4_K_M | Hugging Face |
| Alternativas de mezcla de expertos de ~30B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente para comparar con modelos concretos de la misma categoría; los datos de parámetros activos y contexto de las alternativas no están en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta la arquitectura, el contexto máximo, los idiomas soportados ni los datos de entrenamiento, lo que dificulta evaluar su idoneidad para producción.
- La variante abliterated elimina o reduce la dirección de rechazo, lo que puede aumentar la probabilidad de generar contenido dañino o inapropiado; no debe desplegarse en aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad factual del modelo.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el origen de los datos de entrenamiento ni sobre posibles reclamaciones de terceros.
- Solo se publica una cuantización (Q4_K_M), lo que limita el ajuste fino de la relación calidad/memoria en despliegues con restricciones específicas.
- El repositorio ocupa 215,2 GB, muy por encima del tamaño de los cuatro ficheros GGUF listados (aproximadamente 45 GB en total), lo que sugiere la presencia de otros artefactos no documentados en la model card.
- No se documenta soporte de tool calling ni de razonamiento multi-paso, por lo que no es adecuado para pipelines de agentes que dependan de esas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/mazz92/mazz-models
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
