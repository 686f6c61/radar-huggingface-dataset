# Charlie320/zils-lite-xd1

## Resumen

zils-lite-xd1 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-0.8B publicado por el usuario Charlie320 en Hugging Face. Se presenta como un "body" (cuerpo) para el pool de modelos tipo sopa denominado `d3-lite` del sistema Zils, asociado a la subred 127 de Bittensor. El modelo parte del checkpoint vllm-sr/d3-lite (revisión 03560c26) y se entrena para tareas de decisión en formato de examen, con el objetivo de servir como componente base dentro de un ecosistema de modelos de decisión distribuidos.

Arquitectura y tamano: al derivar de Qwen3.5-0.8B, el modelo cuenta con 852.985.920 parámetros totales (aproximadamente 853 millones), lo que lo sitúa en la categoría de modelos pequenos. El repositorio ocupa 1.7 GB y los pesos se distribuyen en formato safetensors en BF16. Incluye pesos de lenguaje entrenados y una torre de visión heredada del modelo padre, lo que sugiere capacidades multimodales parciales.

La relevancia de este modelo es acotada y muy específica: no es un modelo de propósito general, sino un componente entrenado para tareas de decisión con formato de examen dentro de un pool de modelos. Su licencia Apache-2.0 facilita la reutilización, pero la ausencia de benchmarks publicados, de idiomas declarados y de pipeline definido limita seriamente su evaluación para uso en producción fuera del ecosistema Zils.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B), con torre de vision heredada del modelo padre |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-0.8B mediante tres ajustes finos LoRA independientes de una época cada uno, con rango 32, alpha 64 y tasas de aprendizaje entre 1e-4 y 2e-4, fusionados posteriormente en los pesos. Cada LoRA se entrenó sobre entre 4.100 y 10.000 ítems en formato de examen, utilizando una función de pérdida combinada de entropía cruzada y Brier. El cuerpo final es la media uniforme de los tres conjuntos de pesos fusionados, una técnica de model soup que busca promediar soluciones para mejorar la robustez.

Los datos de entrenamiento consisten en ítems de decisión en formato de examen generados con la receta pública de autoría de Zils (scripts/author_exam.py) por Claude Opus y por un modelo abierto local. Las filas provienen de particiones de entrenamiento de familias de tareas conocidas y de pools públicos de tareas de nuevo dominio (archivos de tareas de BIG-bench y particiones de validación/test de otros datasets públicos, excluyendo las tareas de BIG-bench usadas en los exámenes semilla públicos), además de respuestas del profesor de relay de Zils. No se usaron ítems de examen de validador ni ítems semilla públicos. La torre de visión se hereda del modelo padre sin ajuste específico declarado.

## Capacidades

- Generación de texto y razonamiento en tareas de decisión con formato de examen.
- Capacidades de visión heredadas del modelo padre (torre de visión presente, aunque no se detalla su ajuste).
- Entrenamiento específico para tareas de decisión de dominio conocido y de nuevo dominio.
- Soporte de tool calling / function calling: no disponible (no declarado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado).
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Evaluación de modelos de decisión en entornos de investigación: el modelo sirve como componente dentro de pools de modelos tipo soup para experimentar con promediado de pesos y ajuste fino sobre tareas de examen, aprovechando su base Qwen3.5-0.8B y su licencia permisiva.
- Prototipado de sistemas de decisión de bajo coste: con 853 millones de parámetros, puede desplegarse en hardware modesto para probar pipelines de decisión antes de escalar a modelos mayores.
- Investigación en subredes de Bittensor: útil para quienes trabajan con la subred 127 y el ecosistema Zils, ya que el modelo está diseñado como body para ese pool específico.
- Experimentación con model soups: el proceso de entrenamiento (tres LoRA promediados) lo convierte en un caso de estudio para investigar técnicas de fusión de pesos y su efecto en tareas de decisión.
- Tareas multimodales ligeras: la torre de visión heredada permite probar entrada de imagen junto con texto, aunque sin garantías de rendimiento por falta de benchmarks.
- Base para ajustes finos posteriores: al ser un modelo pequeno con licencia Apache-2.0, puede servir como punto de partida para fine-tunes específicos en dominios de decisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.7 GB en BF16 para los pesos; en cuantización de 8 bits rondaría 0.9 GB y en 4 bits unos 0.5 GB (estimaciones a partir del número de parámetros, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM debería poder cargar el modelo en BF16; una RTX 3060, RTX 4060 o superior es suficiente. Para mayor throughput, A100 o H100 no aportan ventaja significativa dado el tamano.
- Cabe en GPU consumer: sí, en la mayoría de GPU modernas con 4 GB o más de VRAM.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI y transformers son candidatos razonables, aunque el autor no declara compatibilidad explícita con ninguno.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-lite-xd1 | 853 M | no disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (modelo base) | ~800 M | no disponible | no disponible | Hugging Face |
| vllm-sr/d3-lite (modelo de partida) | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que el rendimiento real en tareas de decisión es desconocido.
- Los idiomas soportados no están declarados; no hay garantía de calidad en castellano ni en otros idiomas.
- La longitud de contexto no está especificada, lo que impide planificar su uso en conversaciones o documentos largos.
- El modelo está entrenado específicamente para tareas de decisión en formato de examen dentro del ecosistema Zils; su comportamiento fuera de ese dominio es incierto.
- Riesgo de alucinación inherente a los modelos de lenguaje de este tamano, agravado por la falta de evaluación publicada.
- La torre de visión se hereda sin ajuste declarado, por lo que su rendimiento multimodal no está validado.
- Aunque la licencia es Apache-2.0, el repositorio solo contiene pesos; deben revisarse los términos de los datasets de origen antes de reutilizar el modelo.
- No se declara soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Charlie320/zils-lite-xd1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo de partida: https://huggingface.co/vllm-sr/d3-lite
