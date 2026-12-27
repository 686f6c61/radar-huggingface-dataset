# ExclusiveMoviesOfficial/gpt-oss-20b

## Resumen

`ExclusiveMoviesOfficial/gpt-oss-20b` es una réplica no oficial del modelo abierto `openai/gpt-oss-20b` de OpenAI, republicada por la organización EXCLUSIVE MOVIES LTD. Según la propia model card del repositorio, se trata de una copia byte a byte de los pesos de la revisión `6cee5e81ee83917806bbde320786a8fb61efebee` del repositorio original, sin entrenamiento, ajuste fino, evaluación ni modificación alguna por parte de la organización que la publica.

El modelo original es un transformer MoE de 21.000 millones de parámetros totales con 3,6 millones activos por token, diseñado para razonamiento, tareas agénticas y uso local con baja latencia. Su contexto, según la documentación de la serie gpt-oss, es de 131.072 tokens, y se distribuye cuantizado en MXFP4 para poder ejecutarse en menos de 16 GB de memoria.

Su relevancia radica en que, pese a ser una réplica, el repositorio incluye los pesos completos del modelo original bajo la licencia Apache 2.0 del upstream, lo que permite experimentación y despliegue comercial. No obstante, el campo `license` declarado en los metadatos de este repositorio figura como `other` con nombre `proprietary-exclusive-movies-ltd`, lo que genera una contradicción que conviene resolver antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según el modelo original |
| Parametros totales | 21B (aproximadamente, según la model card del upstream) |
| Parametros activos | 3,6B (aproximadamente) |
| Longitud de contexto | No disponible en la información proporcionada para este repositorio (la documentación de la serie cita 131.072 tokens en el modelo original) |
| Tipos de cuantizacion | MXFP4 (8-bit, según los tags: `8-bit`, `mxfp4`) |
| Idiomas soportados | No disponible |
| Licencia | Metadatos del repositorio: `other` / `proprietary-exclusive-movies-ltd`; la model card cita Apache 2.0 como licencia del origen |
| Formato de pesos | Safetensors (con soporte vLLM y Transformers) |

## Arquitectura y entrenamiento

Arquitectura transformer con mezcla de expertos (MoE) según la documentación del modelo original. Los pesos se cuantizaron en MXFP4 tras el entrenamiento (post-training quantization de los pesos MoE), lo que reduce la huella de memoria a menos de 16 GB para este tamaño.

No se dispone de información específica sobre datos de entrenamiento, composición del dataset, número de tokens ni uso de RLHF/DPO en la información proporcionada para este repositorio. El repositorio es una copia sin modificación alguna: todos los pesos son idénticos byte a byte a los del upstream, verificado por sha256 en 16 archivos (comprobación del 9 de diciembre de 2026). Los pesos del modelo original se entrenaron con el formato de respuesta `harmony` de OpenAI, que debe respetarse para un funcionamiento correcto.

## Capacidades

- Generación de texto conversacional en modo multirrol (`chat_template` compatible con el formato harmony).
- Razonamiento con esfuerzo configurable (bajo, medio, alto), según la model card del upstream.
- Cadena de pensamiento completa (no destinada a mostrarse al usuario final).
- Capacidades agénticas: función de llamada a herramientas (function calling), ejecución de código Python y salidas estructuradas.
- Navegación web mediante las integraciones descritas por el upstream.
- Fine-tuning de parámetros para personalización.
- Capacidades multilingües: no disponibles en los metadatos del repositorio.

## Casos de uso

- Inferencia local en equipos consumer: al estar cuantizado en MXFP4 y ocupar menos de 16 GB, el modelo puede ejecutarse en una GPU con 16 GB de VRAM o en un equipo con suficiente RAM unificada, lo que permite despliegue sin cloud.
- Atención al cliente con conversaciones multi-turno: el formato harmony y el soporte de tool calling permiten construir agentes con acceso a APIs internas y estado mantenido entre turnos.
- Razonamiento configurable en pipelines de clasificación o extracción: ajustando el esfuerzo de razonamiento a bajo, se reduce la latencia en tareas de alta frecuencia.
- Agentes con acceso a herramientas y Python: la capacidad agéntica nativa del modelo original permite generar código y ejecutarlo como parte de un bucle de resolución de tareas.
- Despliegue con vLLM o Transformers Serve: el repositorio incluye compatibilidad con vLLM (índices de wheels `gpt-oss`) y con el servidor OpenAI-compatible de Transformers.
- Investigación y reproducibilidad: al ser una copia verificada de los pesos originales, permite estudio de la familia gpt-oss con una licencia permisiva declarada en la model card (Apache 2.0).
- Ajuste fino sobre domino específico: la model card indica que el modelo es fine-tuneable; puede adaptarse a tareas sectoriales con datasets pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para este repositorio. La model card remite a la documentación del modelo original (paper arXiv:2508.10925) para las cifras de evaluación, pero no las reproduce en este repositorio.

## Requisitos de hardware

- VRAM estimada: menos de 16 GB con la cuantización MXFP4 (según la model card del upstream).
- GPU recomendadas: GPUs con 16 GB o más de VRAM, como RTX 4080/4090 en consumer, o A100/H100 para mayor throughput.
- Cabe en GPU consumer: sí, en GPUs con 16 GB o más (por ejemplo, RTX 4080 16 GB, RTX 4090 24 GB).
- Opciones de despliegue: Transformers (`pipeline`), vLLM (wheels específicos `gpt-oss`), Transformers Serve (servidor OpenAI-compatible).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales/activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `ExclusiveMoviesOfficial/gpt-oss-20b` (este) | ~21B / ~3,6B | No disponible en este repo (docs upstream: 131.072) | Metadatos: proprietary-exclusive-movies-ltd / Model card: Apache 2.0 | Hugging Face |
| `openai/gpt-oss-20b` | ~21B / ~3,6B | 131.072 según documentación de la serie | Apache 2.0 | Hugging Face |
| `openai/gpt-oss-120b` | 117B / 5,1B | 131.072 según documentación de la serie | Apache 2.0 | Hugging Face |

El repositorio analizado es funcionalmente idéntico al upstream `openai/gpt-oss-20b`; la diferencia relevante está en la licencia declarada en los metadatos del repositorio (`proprietary-exclusive-movies-ltd`) frente a la model card que cita Apache 2.0.

## Limitaciones y advertencias

- Contradicción de licencia: los metadatos del repositorio declaran `proprietary-exclusive-movies-ltd` mientras que la model card afirma Apache 2.0. Conviene resolver esta ambigüedad antes de uso comercial.
- Repositorio no oficial: no es mantenido por OpenAI; no garantiza actualizaciones ni soporte.
- Riesgo de alucinación: inherente a cualquier modelo de lenguaje; no hay evaluaciones publicadas en este repositorio.
- Formato de respuesta obligatorio: el modelo requiere el formato `harmony`; usar otro formato produce resultados incorrectos según la model card.
- Cadenas de pensamiento: no deben exponerse al usuario final según la model card del upstream.
- Idiomas soportados: no disponibles en el repositorio; no se puede confirmar cobertura multilingüe.
- Tamaño del repositorio: 41,3 GB, lo que implica costes significativos de almacenamiento y ancho de banda.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/gpt-oss-20b
- Modelo original: https://huggingface.co/openai/gpt-oss-20b
- Paper (arXiv:2508.10925): https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Repositorio harmony: https://github.com/openai/harmony
- Guía gpt-oss: https://gpt-oss.com
- Cookbook de OpenAI: https://cookbook.openai.com/topic/gpt-oss
- Guía de Transformers: https://cookbook.openai.com/articles/gpt-oss/run-transformers
- Guía de vLLM: https://cookbook.openai.com/articles/gpt-oss/run-vllm
- Repositorio gpt-oss: https://github.com/openai/gpt-oss
- Repositorio de pesos originales (para comparación de hashes): https://huggingface.co/openai/gpt-oss-20b/tree/6cee5e81ee83917806bbde320786a8fb61efebee
