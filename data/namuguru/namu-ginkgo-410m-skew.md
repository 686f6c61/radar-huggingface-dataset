# namuguru/namu-ginkgo-410m-skew

## Resumen

Namu Ginkgo 410M Skew es un modelo de lenguaje de tipo Llama, con aproximadamente 402 millones de parámetros, publicado por el usuario namuguru en Hugging Face. Según las etiquetas del repositorio, se trata de un experimento de preentrenamiento centrado en dinámicas de entrenamiento (training dynamics) y checkpoints intermedios, más que en un modelo final listo para producción. El repositorio tiene acceso restringido (gated) y un tamaño de 1625,2 GB, lo que sugiere que contiene múltiples checkpoints y artefactos de entrenamiento además de los pesos finales.

El modelo está orientado al idioma inglés y se distribuye en formato safetensors, con licencia "other" (condiciones personalizadas que deben consultarse en el repositorio). Por su escala (410M) y su enfoque en dinámicas de entrenamiento, resulta relevante para investigadores interesados en estudiar la evolución del aprendizaje durante el preentrenamiento, la estabilidad del entrenamiento o el análisis de checkpoints intermedios, más que para aplicaciones de inferencia de alto rendimiento.

No se ha publicado información detallada sobre la longitud de contexto, la composición del dataset de entrenamiento (etiquetado como `namuguru/canopy`) ni resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only) |
| Parametros totales | 402.168.832 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | other (condiciones personalizadas; acceso restringido) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es de tipo Llama, es decir, un transformer decoder-only con normalización RMSNorm, activación SwiGLU y atención con RoPE, según la convención habitual de la familia Llama. El modelo tiene 402.168.832 parámetros totales, lo que lo sitúa en la categoría de 410M. No se dispone de información sobre el número de capas, dimensiones de los estados ocultos, número de cabezas de atención ni longitud de contexto configurada.

Las etiquetas del repositorio indican que el modelo se ha entrenado con un enfoque de preentrenamiento centrado en dinámicas de entrenamiento (`pretraining`, `training-dynamics`, `checkpoints`), con un dataset asociado llamado `namuguru/canopy`. Esto sugiere que el objetivo del proyecto es el estudio de la evolución del modelo a lo largo del entrenamiento, posiblemente mediante el análisis de checkpoints intermedios. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto en inglés, como capacidad base de un modelo Llama preentrenado.
- No se ha documentado soporte de tool calling o function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés según los metadatos.
- No se ha documentado modo de razonamiento (etiquetas think), visión, audio ni otras capacidades especiales.
- El propósito principal documentado es el análisis de dinámicas de entrenamiento y checkpoints, no la inferencia en producción.

## Casos de uso

- Investigación en dinámicas de entrenamiento: el modelo y sus checkpoints permiten analizar cómo evolucionan los pesos, las representaciones internas y las métricas de pérdida a lo largo del preentrenamiento, lo que resulta útil para estudiar estabilidad, convergencia y fenómenos de "skew" (sesgo) en el entrenamiento.
- Análisis de checkpoints intermedios: el repositorio, con 1625,2 GB, probablemente contiene múltiples checkpoints que permiten comparar el rendimiento en distintas fases del entrenamiento y estudiar el surgimiento de capacidades.
- Estudio de sesgos y asimetrías: el sufijo "skew" sugiere un interés en medir sesgos o asimetrías en el aprendizaje; el modelo puede servir como sujeto de experimentos controlados sobre este fenómeno.
- Reproducción de experimentos de preentrenamiento a pequeña escala: con 410M de parámetros, el modelo es manejable para reproducir pipelines de entrenamiento en entornos académicos con recursos limitados.
- Evaluación de metodologías de interpretabilidad: los checkpoints permiten aplicar técnicas de probing, análisis de activaciones o atribución en distintas etapas del entrenamiento.
- Base para experimentos de ajuste fino controlado: al ser un modelo pequeño, puede utilizarse como punto de partida para estudiar cómo el ajuste fino (SFT, DPO) interactúa con el estado de preentrenamiento en distintas fases.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo de ~402M de parámetros en FP16, se requerirían aproximadamente 0,8 GB de pesos, más memoria para el contexto y el estado de la KV cache; en cuantización de 8 bits, alrededor de 0,4 GB. Estas cifras son estimaciones generales y no están confirmadas en la documentación del modelo.
- GPU recomendadas: no disponible. Por su tamaño, el modelo cabría en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090, así como en A100 o H100, pero no hay documentación específica.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño de 402M de parámetros, aunque no está confirmado oficialmente.
- Opciones de despliegue: no disponible. Al ser un modelo de arquitectura Llama en safetensors, sería compatible con frameworks como llama.cpp, Ollama, vLLM o TGI tras la conversión adecuada, pero no hay documentación que lo confirme.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| namu-ginkgo-410m-skew | 402M | no disponible | other (gated) | Hugging Face, acceso restringido |
| Llama 3.2 1B | 1,2B | 128K | Llama 3.2 Community License | Hugging Face, acceso abierto con condiciones |
| SmolLM2 360M | 360M | 8K | Apache 2.0 | Hugging Face, acceso abierto |
| Qwen2.5 0.5B | 494M | 32K | Apache 2.0 | Hugging Face, acceso abierto |

La comparativa se basa en modelos de escala similar (sub-1B) y arquitectura transformer decoder-only. Namu Ginkgo 410M Skew se diferencia por su enfoque en dinámicas de entrenamiento y checkpoints, su licencia personalizada y su acceso restringido, frente a alternativas como SmolLM2 360M o Qwen2.5 0.5B, que están orientadas a inferencia en producción y tienen licencias permisivas. No se dispone de datos de rendimiento comparativo para Namu Ginkgo 410M Skew.

## Limitaciones y advertencias

- Sesgos conocidos: no se ha documentado información sobre sesgos; el sufijo "skew" sugiere que el estudio de sesgos es parte del propósito del modelo, pero no hay resultados publicados.
- Riesgo de alucinación: no evaluado; al ser un modelo de 410M preentrenado, es esperable un riesgo elevado de alucinación en tareas de conocimiento factual, aunque no hay datos confirmados.
- Limitaciones de contexto o idioma: el modelo solo soporta inglés según los metadatos; la longitud de contexto no está documentada.
- Restricciones de licencia: la licencia es "other" y el acceso está restringido (gated), lo que implica que el uso comercial y la redistribución requieren consultar las condiciones específicas del repositorio y aceptar los términos de acceso.
- Caveats para producción: el modelo está orientado a investigación en dinámicas de entrenamiento, no a despliegue en producción; no hay documentación de pipeline de inferencia, benchmarks ni garantías de calidad. El tamaño del repositorio (1625,2 GB) indica que contiene artefactos de entrenamiento que no son necesarios para la inferencia y que pueden complicar su descarga y uso.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/namu-ginkgo-410m-skew
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy (referenciado en los metadatos; no se ha verificado su disponibilidad)
