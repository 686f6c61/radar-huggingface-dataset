# joamCriff123/zils-lite-l1217b

## Resumen

zils-lite-l1217b es un modelo derivado de Qwen/Qwen3.5-0.8B, publicado por el usuario joamCriff123 en Hugging Face y etiquetado como "decision-model" dentro del ecosistema Zils (subnet 127, lite pool). Se distribuye como un fine-tune del modelo base de 0,8B de la familia Qwen 3.5, con pesos en safetensors y una arquitectura personalizada (tag `custom_code`) que requiere código propio para cargarse en `transformers`.

Su pipeline declarado es `feature-extraction`, lo que indica que su uso previsto principal es la generación de representaciones o embeddings para tareas de decisión, más que la generación de texto abierta. El modelo tiene 852.985.920 parámetros y un repositorio de 3,4 GB, coherente con un checkpoint en precisión alta del modelo base.

La relevancia actual es limitada: se trata de un modelo de nicho, con 0 descargas y 0 likes en el momento de la consulta, sin model card detallada ni benchmarks publicados. Su interés radica en ser un ejemplo de fine-tune ligero sobre Qwen 3.5-0.8B para un caso de uso específico de decisión en un subnet descentralizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen/Qwen3.5-0.8B (con `custom_code`) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; cuantizaciones GGUF/otros no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen/Qwen3.5-0.8B, un transformer de 0,8B parámetros de la familia Qwen 3.5. El tag `custom_code` indica que la implementación de la arquitectura no es la estándar de `transformers` y requiere cargar código remoto del repositorio para instanciar el modelo. El pipeline declarado es `feature-extraction`, lo que sugiere que el fine-tune está orientado a producir representaciones o puntuaciones para un modelo de decisión ("d3-lite decision body") dentro del subnet Zils 127 (lite pool).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineamiento como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la adaptación al caso de uso de decisión. La model card es mínima y solo indica la licencia Apache-2.0, el modelo base y los tags del ecosistema Zils.

## Capacidades

- Generación de representaciones (feature extraction) para tareas de decisión, según el pipeline declarado.
- Fine-tune específico para el subnet Zils 127 lite pool, orientado a un modelo de decisión ("decision-model").
- Capacidad de generación de texto heredada del modelo base Qwen 3.5-0.8B, aunque no está documentada explícitamente en la model card.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (los idiomas no están declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Puntuación y clasificación de decisiones en el subnet Zils 127: el modelo se usaría como "decision body" para evaluar o priorizar propuestas dentro del pool lite, aprovechando su pipeline de feature-extraction.
- Extracción de embeddings para sistemas de recuperación o ranking: al ser un modelo de 0,8B con pipeline de feature-extraction, puede generar vectores para búsqueda semántica o re-ranking en dominios específicos del subnet.
- Filtrado previo en pipelines de agentes: como modelo ligero de decisión, podría actuar como clasificador binario o multiclase antes de invocar modelos mayores, reduciendo coste computacional.
- Validación de salidas en entornos descentralizados: su tamaño reducido permite ejecutarlo en nodos con recursos limitados para verificar decisiones o propuestas de otros participantes.
- Prototipado de modelos de decisión sobre Qwen 3.5-0.8B: sirve como referencia para desarrolladores que quieran replicar el fine-tune o adaptarlo a otros subnets.
- Inferencia en CPU o GPU de gama baja: con 0,8B parámetros y licencia Apache-2.0, es viable desplegarlo en entornos con recursos modestos para tareas de clasificación o scoring en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB en FP16 (852M parámetros × 2 bytes) y alrededor de 0,5-0,9 GB en cuantizaciones de 4-8 bits, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para el tamaño del modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de consumo (incluso integradas con suficiente memoria compartida).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (necesario por el tag `custom_code`); vLLM, llama.cpp, Ollama o TGI no están confirmados como compatibles al no haber cuantizaciones GGUF ni configuración estándar publicada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pipeline | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zils-lite-l1217b | 852.985.920 | no disponible | feature-extraction | apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | generación de texto | apache-2.0 (según modelo base) | Hugging Face |
| Otros fine-tunes de Qwen 3.5-0.8B | ~0,8B | no disponible | variable | variable | Hugging Face |

La comparativa se limita al modelo base y a otros fine-tunes de la misma familia, ya que no se dispone de datos de rendimiento ni de contexto para establecer comparaciones cuantitativas. El modelo base Qwen/Qwen3.5-0.8B es la alternativa natural para generación de texto general, mientras que zils-lite-l1217b está especializado en feature-extraction para decisión.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un fine-tune de Qwen 3.5-0.8B, hereda los sesgos del modelo base, pero no se documentan.
- Riesgo de alucinación: no evaluado; el pipeline de feature-extraction reduce el riesgo de generación libre, pero no hay benchmarks que lo confirmen.
- Limitaciones de contexto o idioma: no se declara longitud de contexto ni idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el tag `custom_code` implica que la carga requiere ejecutar código remoto del repositorio, lo que debe revisarse por seguridad.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes, sin documentación técnica detallada ni benchmarks; no se recomienda su uso en producción sin una evaluación propia. La dependencia de `custom_code` y de `trust_remote_code=True` añade riesgo de mantenimiento y seguridad. El tamaño del repo (3,4 GB) es superior al esperado para 0,8B en FP16, lo que sugiere pesos en mayor precisión o artefactos adicionales no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/joamCriff123/zils-lite-l1217b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
