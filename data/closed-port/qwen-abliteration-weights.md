# closed-port/Qwen-abliteration-weights

## Resumen

`closed-port/Qwen-abliteration-weights` es un repositorio de pesos derivados de la familia Qwen, publicado por el usuario `closed-port` bajo licencia Apache 2.0 y con acceso restringido (gated) en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un conjunto de pesos resultantes de aplicar técnicas de "abliteration" —una modificación de los pesos orientada a reducir el comportamiento de rechazo (refusal) en modelos alineados— sobre varios modelos base de la familia Qwen, tal como indican las etiquetas `refusal-robustness` y los múltiples `base_model` declarados.

El repositorio declara como modelos base Qwen/Qwen3-1.7B, Qwen/Qwen3-4B, Qwen/Qwen3.5-2B, Qwen/Qwen3.5-4B, Qwen/Qwen3.5-9B y Qwen/Qwen3.8-27B, aunque el dato real de parámetros en safetensors (2.031.739.904, aproximadamente 2,03 mil millones) corresponde al modelo más pequeño de la familia declarada. El tamaño del repositorio (387,4 GB) sugiere que contiene múltiples variantes de pesos, probablemente en formato safetensors y GGUF, para distintos modelos base y cuantizaciones.

La relevancia de este repositorio es fundamentalmente de investigación: permite estudiar la robustez del alineamiento y los mecanismos de rechazo en modelos Qwen, así como evaluar hasta qué punto la modificación de pesos afecta a las capacidades generales del modelo. No es un modelo de producción, y su acceso restringido, la ausencia de documentación técnica y la falta de datos de benchmarks limitan seriamente su uso fuera de entornos controlados de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de la familia Qwen; detalles no disponibles) |
| Parametros totales | 2.031.739.904 (dato real en safetensors, correspondiente a la variante de ~2B) |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye GGUF, lo que sugiere cuantizaciones, pero no se detallan) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de los modelos Qwen declarados como base (Qwen3-1.7B, Qwen3-4B, Qwen3.5-2B, Qwen3.5-4B, Qwen3.5-9B y Qwen3.8-27B), es decir, transformers densos con las innovaciones propias de cada generación de Qwen. Este repositorio no entrena un modelo nuevo: aplica abliteration, una técnica que identifica direcciones en el espacio de activaciones asociadas al comportamiento de rechazo y las proyecta fuera de los pesos, con el objetivo de que el modelo deje de negarse a responder a ciertas peticiones.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens utilizados, la composición de datos ni si hubo fases de RLHF o DPO en el proceso de abliteration. Tampoco se documentan innovaciones técnicas adicionales más allá de la propia modificación de pesos. La etiqueta `research` y la ausencia de una model card detallada indican que se trata de un artefacto experimental sin la documentación habitual de un modelo publicado formalmente.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas de los modelos Qwen base.
- Razonamiento y resolución de problemas, en la medida en que lo permitan los modelos base subyacentes.
- Generación de código y matemáticas, dependiendo de la variante Qwen utilizada.
- Comportamiento de rechazo reducido: el objetivo declarado del repositorio es la robustez frente al refusal, de modo que el modelo tiende a responder a peticiones que los modelos base alineados rechazarían.
- Soporte de tool calling y function calling: no disponible explícitamente, aunque podría heredarse de los modelos base.
- Capacidades de agente y razonamiento multi-paso: no disponible explícitamente.
- Capacidades multilingües: no disponibles; no se declaran idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre alineamiento y robustez del refusal: el repositorio permite comparar el comportamiento del modelo base frente a la variante abliterada para estudiar qué direcciones de activación codifican el rechazo y cómo varía la tasa de negativas ante el mismo conjunto de prompts.
- Evaluación de la degradación de capacidades tras la abliteration: permite medir, con benchmarks estandarizados, cuánto rendimiento general (razonamiento, código, matemáticas) se pierde al eliminar el comportamiento de rechazo, un dato relevante para la literatura de safety.
- Auditoría de seguridad de modelos Qwen: los equipos de seguridad pueden usar estas variantes para red-teaming controlado y para comprobar si los filtros externos (guardrails) siguen siendo efectivos cuando el modelo interno ya no rechaza.
- Estudio de transferibilidad de la técnica entre tamaños: al cubrir variantes de ~2B hasta ~27B, permite analizar si el mismo procedimiento de abliteration funciona igual en modelos pequeños y grandes.
- Docencia e investigación académica: sirve como ejemplo práctico de modificación de pesos y de los compromisos entre utilidad y seguridad en modelos abiertos.
- Desarrollo de clasificadores de refusal: generar respuestas con y sin abliteration permite construir datasets etiquetados para entrenar detectores de contenido dañino o de comportamiento de rechazo.
- Pruebas de pipelines de inferencia con GGUF: las variantes cuantizadas permiten validar despliegues en llama.cpp u Ollama en entornos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para la variante de ~2B: aproximadamente 4 GB en FP16 (2,03 mil millones de parámetros × 2 bytes), y en torno a 1,5-2,5 GB con cuantizaciones GGUF de 4-8 bits.
- Para las variantes mayores declaradas (4B, 9B, 27B), la VRAM necesaria escala en proporción: ~8 GB para 4B en FP16, ~18 GB para 9B en FP16 y ~54 GB para 27B en FP16, con reducciones de aproximadamente un 50-75 % en cuantizaciones de 4-8 bits.
- GPU recomendadas: la variante de ~2B cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores; las variantes de 9B requieren GPUs de 16-24 GB (RTX 4090, A5000); la variante de 27B requiere A100/H100 de 40-80 GB o múltiples GPUs.
- Despliegue: los pesos GGUF permiten usar llama.cpp y Ollama; los safetensors permiten vLLM, TGI o transformers. La etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| closed-port/Qwen-abliteration-weights | ~2,03B (variante menor) | no disponible | Apache 2.0 | Gated | Pesos abliterados, sin benchmarks |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible | Apache 2.0 | Abierto | Modelo base alineado, con refusal estándar |
| Qwen/Qwen3-4B (base) | 4B | no disponible | Apache 2.0 | Abierto | Modelo base alineado, con refusal estándar |
| Otras variantes abliteradas de la comunidad | variable | no disponible | variable | variable | Repositorios experimentales similares, sin garantías |

La comparación directa con los modelos base es la más relevante: la diferencia principal no está en parámetros ni en contexto, sino en el comportamiento de rechazo y en la posible degradación de capacidades. No se dispone de datos de rendimiento para cuantificar esa diferencia.

## Limitaciones y advertencias

- Ausencia total de model card técnica: no se documentan datos de entrenamiento, hiperparámetros de la abliteration, idiomas ni contexto.
- Riesgo elevado de alucinación y de respuestas dañinas: al eliminar el comportamiento de rechazo, el modelo puede generar contenido inseguro, incorrecto o sesgado sin las salvaguardas del modelo base.
- Posible degradación de capacidades: la modificación de pesos puede afectar al razonamiento, la coherencia y la calidad general, sin que existan benchmarks que lo cuantifiquen.
- Sesgos heredados: los sesgos de los modelos Qwen base persisten y pueden amplificarse al reducirse los filtros de rechazo.
- Licencia Apache 2.0 permite uso comercial, pero el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face; el uso comercial de un modelo abliterado conlleva riesgos legales y reputacionales.
- No apto para producción sin guardrails externos: cualquier despliegue debería incorporar filtros de entrada y salida independientes.
- Idiomas no declarados: no se garantiza un comportamiento multilingüe correcto.
- Fecha de creación futura (2026-11-02) en los metadatos: conviene verificar la autenticidad y procedencia del repositorio antes de su uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/closed-port/Qwen-abliteration-weights
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
