# namuguru/namu-410m

## Resumen

`namu-410m` es un modelo de lenguaje de tipo Llama (arquitectura transformer decoder-only) con 402.168.832 parámetros, desarrollado por el usuario `namuguru` y publicado en Hugging Face bajo acceso restringido. Su propósito principal no es el despliegue en producción, sino el estudio de dinámicas de entrenamiento: el repositorio incluye checkpoints intermedios, registros de TensorBoard y el dataset de preentrenamiento `namuguru/canopy`, lo que lo convierte en un artefacto de investigación sobre el proceso de preentrenamiento más que en un modelo final optimizado para tareas.

El modelo está orientado exclusivamente al inglés (`en`) y su licencia es `other`, sin que la información disponible detalle las condiciones concretas. El repositorio ocupa 1610 GB, un tamaño desproporcionado respecto a los 402 millones de parámetros del modelo, lo que indica que el grueso del espacio corresponde a los múltiples checkpoints y artefactos de entrenamiento acumulados, no a los pesos finales.

Su relevancia actual es limitada para aplicaciones prácticas (8 descargas, 0 likes, sin pipeline declarado), pero resulta interesante para investigadores que quieran reproducir o analizar curvas de entrenamiento, estabilidad de optimización y evolución de pérdidas en modelos de escala ~400M con arquitectura Llama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only) |
| Parametros totales | 402.168.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | other (condiciones no detalladas en la información disponible) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Llama, un transformer decoder-only con atención causal estándar. Con 402 millones de parámetros, se sitúa en la escala de modelos pequeños tipo GPT-2 Medium o Pythia-410M. La información disponible no especifica número de capas, dimensiones ocultas, cabezas de atención ni si incorpora técnicas como RoPE, SwiGLU o RMSNorm, aunque la etiqueta `llama` sugiere que sigue las convenciones habituales de esa familia.

El entrenamiento se realizó sobre el dataset `namuguru/canopy`, cuyo contenido, tamaño en tokens y composición no están detallados en la información proporcionada. Los tags `pretraining`, `training-dynamics` y `checkpoints` indican que el objetivo declarado es el estudio de la dinámica de entrenamiento, con checkpoints intermedios preservados y métricas registradas en TensorBoard. No hay evidencia en la información disponible de fases de RLHF, DPO o ajuste por instrucciones.

## Capacidades

- Generación de texto en inglés como capacidad base derivada del preentrenamiento.
- No se ha documentado ajuste por instrucciones, por lo que el modelo debe considerarse una base preentrenada y no un asistente conversacional.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Uso previsto como objeto de análisis: checkpoints y métricas de TensorBoard para estudiar dinámicas de entrenamiento.

## Casos de uso

- Investigación sobre dinámicas de entrenamiento: el repositorio incluye checkpoints intermedios y registros de TensorBoard que permiten trazar la evolución de la pérdida, la norma de gradientes y la estabilidad del optimizador a lo largo del preentrenamiento, algo poco habitual en publicaciones de modelos.
- Reproducción de experimentos de escalado: con 402M parámetros y un dataset identificado (`namuguru/canopy`), el modelo sirve como punto de referencia para comparar curvas de aprendizaje frente a otros modelos de escala similar como Pythia-410M.
- Estudio de la arquitectura Llama a pequeña escala: permite analizar el comportamiento de componentes propios de Llama (RoPE, SwiGLU, RMSNorm) en un régimen de parámetros reducido y con recursos de cómputo modestos.
- Fine-tuning experimental: al ser una base preentrenada en inglés, puede emplearse como punto de partida para ajustes supervisados en tareas concretas de investigación, siempre que se respeten las condiciones de la licencia `other`.
- Análisis de calidad del dataset: la disponibilidad del dataset `canopy` junto con los checkpoints permite correlacionar características de los datos con el rendimiento observado en distintas fases del entrenamiento.
- Docencia y formación: un modelo de 402M con checkpoints intermedios es adecuado para ilustrar conceptos de preentrenamiento, tokenización y evaluación en cursos técnicos, dado su bajo coste de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo de 402M parámetros en safetensors, los pesos en fp16 rondarían los 0,8 GB y en fp32 los 1,6 GB, pero estos cálculos no proceden de datos publicados por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: no disponible; no se declara pipeline ni integración con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.
- Nota sobre almacenamiento: el repositorio ocupa 1610 GB, por lo que la descarga completa requiere espacio en disco muy superior al de los pesos del modelo, presumiblemente por los checkpoints intermedios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| namu-410m | 402M | no disponible | other | Gated en Hugging Face | Orientado a dinámicas de entrenamiento |
| Pythia-410M | 410M | 2048 | Apache 2.0 | Abierto | Suite con checkpoints intermedios publicados |
| GPT-2 Medium | 355M | 1024 | MIT | Abierto | Base preentrenada en inglés |
| SmolLM-360M | 360M | 2048 | Apache 2.0 | Abierto | Base moderna con ajuste instruct disponible |

La comparación se basa en el tamaño de parámetros y la naturaleza de modelo base preentrenado; no hay datos de rendimiento de `namu-410m` que permitan comparaciones cuantitativas.

## Limitaciones y advertencias

- Licencia `other` sin condiciones detalladas en la información disponible: es imprescindible revisar el archivo de licencia del repositorio antes de cualquier uso comercial.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad inmediata.
- Modelo exclusivamente en inglés; no hay soporte multilingüe documentado.
- Al ser una base preentrenada sin ajuste por instrucciones, no es adecuado para uso conversacional directo ni para producción sin fine-tuning previo.
- Riesgo de alucinación y de generar contenido sesgado o incorrecto propio de un modelo pequeño preentrenado sin alineamiento.
- Longitud de contexto no documentada, lo que impide planificar aplicaciones que dependan de ventanas largas.
- El tamaño del repositorio (1610 GB) y la ausencia de pipeline declarado complican su integración en flujos estándar de despliegue.
- No hay benchmarks publicados que permitan estimar su calidad frente a alternativas de la misma escala.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/namu-410m
- Dataset de entrenamiento: https://huggingface.co/datasets/namuguru/canopy
