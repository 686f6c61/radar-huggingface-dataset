# foxAIengineer/Qwen3-Next-80B-A3B-colibri

## Resumen

Qwen3-Next-80B-A3B-colibri es una conversión del modelo Qwen3.6-80B-A3B (una variante MoE de la familia Qwen3-Next) al formato y runtime Colibri, publicada por el usuario foxAIengineer en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un artefacto de empaquetado: toma los pesos de un modelo Qwen de 80.000 millones de parámetros totales con 3.000 millones activos (según la nomenclatura A3B) y los reorganiza para el motor `qwen36` de Colibri.

La relevancia de esta ficha es acotada: el repositorio tiene 53,1 GB, 88 descargas y ninguna validación externa de descarga completada, tal como advierte el propio autor en la model card. La información técnica disponible se limita a la arquitectura declarada (MoE con atención con compuertas, Gated DeltaNet como atención lineal y ruta de ejecución recurrente gated-delta) y al layout de tensores para las capas DeltaNet.

No hay datos publicados sobre licencia, idiomas, contexto, cuantizaciones ni benchmarks en la información proporcionada. Cualquier evaluación de producción debería hacerse contra el modelo original de Qwen, no contra esta conversión, hasta que la comunidad valide la integridad de los shards.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated Attention y Gated DeltaNet (atención lineal) |
| Parámetros totales | 80B (según nomenclatura del nombre del modelo) |
| Parámetros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Formato propietario del runtime Colibri (no safetensors ni GGUF estándar) |

## Arquitectura y entrenamiento

La model card describe una arquitectura híbrida: bloques MoE/MLP en todas las capas, atención con compuertas (Gated Attention) y Gated DeltaNet como mecanismo de atención lineal, con una ruta de ejecución recurrente gated-delta. Los pesos de DeltaNet se almacenan bajo el prefijo `model.layers.{i}.linear_attn.*`, lo que confirma una disposición específica de tensores distinta de la de un transformer denso convencional.

No se proporcionan datos sobre el entrenamiento: ni número de tokens, ni composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Tampoco se documenta ninguna innovación adicional más allá de la arquitectura híbrida descrita. El runtime destino es el motor `qwen36` del proyecto Colibri (github.com/JustVugg/colibri), que actúa como capa de ejecución específica para esta familia de modelos.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo Qwen3.6-80B-A3B subyacente, aunque no verificadas en esta conversión.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Ejecución mediante el runtime Colibri con motor `qwen36`: única capacidad verificable documentada.

## Casos de uso

- Evaluación de la arquitectura Gated DeltaNet en entornos de investigación: el modelo permite experimentar con atención lineal y ejecución recurrente gated-delta sobre pesos de 80B, útil para estudiar el comportamiento de estos mecanismos frente a atención cuadrática clásica.
- Pruebas de integración del runtime Colibri: sirve como banco de pruebas para validar el motor `qwen36`, medir latencia y detectar problemas de carga de shards en un despliegue real.
- Benchmarking comparativo de conversiones: al existir el modelo original de Qwen, esta versión permite comparar el rendimiento del empaquetado Colibri frente a otros formatos (safetensors, GGUF) sobre el mismo modelo base.
- Investigación sobre eficiencia de MoE con 3B activos: el ratio 80B/3B lo hace interesante para estudiar el coste real de inferencia cuando solo se activa una fracción pequeña de parámetros.
- Desarrollo de pipelines de conversión de pesos: el layout documentado (`model.layers.{i}.linear_attn.*`) sirve como referencia para construir conversores de otros modelos Qwen3-Next.
- Docencia y divulgación sobre arquitecturas híbridas: útil para explicar en un entorno controlado cómo conviven atención con compuertas y atención lineal en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 53,1 GB, lo que sugiere pesos en precisión reducida (probablemente FP8 o similar), pero no se especifica.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del repo, se requerirían GPUs con al menos 80 GB de VRAM (A100 80GB, H100) para cargar los pesos completos.
- ¿Cabe en GPU de consumo? No hay datos que lo confirmen; 53,1 GB excede la VRAM de cualquier GPU de consumo actual (RTX 4090: 24 GB).
- Opciones de despliegue: exclusivamente el runtime Colibri con motor `qwen36`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-Next-80B-A3B-colibri | 80B | 3B | no disponible | no disponible | Colibri |
| Modelo original Qwen3.6-80B-A3B | 80B | 3B | no disponible | no disponible | safetensors (presumible) |
| Otras conversiones Colibri de la familia Qwen | no disponible | no disponible | no disponible | no disponible | Colibri |

La comparación con alternativas de la misma categoría no es posible con los datos disponibles. Se recomienda consultar la ficha del modelo original de Qwen para obtener parámetros, contexto y licencia verificados.

## Limitaciones y advertencias

- Conversión no validada: el propio autor advierte que no se ha completado la validación de descarga externa; pueden faltar archivos o haber shards corruptos.
- Licencia no declarada: no se especifica licencia, lo que impide determinar si el uso comercial está permitido. Habría que remitirse a la licencia del modelo Qwen original.
- Formato no estándar: los pesos solo son utilizables con el runtime Colibri; no hay compatibilidad documentada con ecosistemas estándar (vLLM, llama.cpp, TGI).
- Sin datos de idiomas ni contexto: no se puede planificar su uso multilingüe ni con ventanas largas sin verificación empírica.
- Riesgo de alucinación: no evaluado en esta conversión; se desconoce si el proceso de conversión preserva fielmente el comportamiento del modelo original.
- Repositorio con muy poca tracción (88 descargas, 0 likes): no hay evidencia comunitaria de que la conversión funcione correctamente en producción.
- Sin benchmarks: no hay métricas que permitan comparar su rendimiento con el modelo original ni con alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/foxAIengineer/Qwen3-Next-80B-A3B-colibri
- Runtime Colibri: https://github.com/JustVugg/colibri
