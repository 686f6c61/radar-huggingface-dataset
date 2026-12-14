# namuguru/namu-400m-skew-s1235

## Resumen

Namu-400m-skew-s1235 es un checkpoint de investigación publicado por el usuario namuguru en Hugging Face. Se trata de un modelo de lenguaje de arquitectura transformer con 402 millones de parámetros, entrenado desde cero (pretraining) sobre el dataset `namuguru/canopy` y etiquetado explícitamente como material de estudio de dinámicas de entrenamiento ("training-dynamics", "checkpoints"). No es un modelo de propósito general listo para producción, sino una instantánea intermedia de un experimento de preentrenamiento.

El identificador "skew-s1235" sugiere una variante o semilla concreta dentro de una familia de experimentos, y el repositorio incluye logs de TensorBoard, lo que apunta a un uso orientado al análisis de curvas de pérdida, estabilidad y comportamiento durante el entrenamiento. El acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face para descargar los pesos.

La relevancia de esta ficha es limitada para quien busque un modelo desplegable, pero resulta útil como referencia para investigadores que quieran reproducir o estudiar checkpoints de ~400M parámetros de la familia Llama. La información pública disponible es escasa: no hay model card detallada, benchmarks ni especificaciones de contexto publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según tag `llama`); detalles no disponibles |
| Parametros totales | 402.168.832 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | inglés (`en`) |
| Licencia | other (condiciones personalizadas; acceso gated) |
| Formato de pesos | safetensors |
| Dataset de entrenamiento | `namuguru/canopy` |
| Tamaño del repositorio | 1618,8 GB (incluye checkpoints y logs de TensorBoard) |
| Acceso | restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo Llama, según la etiqueta del repositorio, con 402 millones de parámetros totales. No se dispone de información pública sobre el número de capas, dimensión oculta, número de cabezas de atención, tamaño de vocabulario ni función de activación. Tampoco se documenta si emplea innovaciones como atención lineal, decodificación especulativa o mezcla de expertos; los tags no mencionan MoE, por lo que lo razonable es asumir un transformer denso.

El entrenamiento se realizó mediante preentrenamiento (pretraining) sobre el dataset `namuguru/canopy`, cuya composición, número de tokens y proceso de filtrado no están documentados en la información disponible. No hay evidencia de fases de RLHF, DPO o ajuste por instrucciones: el modelo se presenta como un checkpoint de investigación de dinámicas de entrenamiento, no como un modelo alineado. La inclusión de logs de TensorBoard y de múltiples checkpoints (el repositorio ocupa 1,6 TB) indica que el objetivo del autor es el estudio de la evolución del entrenamiento más que la publicación de un modelo final.

## Capacidades

- Generación de texto autoregresiva básica, derivada del preentrenamiento; sin ajuste por instrucciones documentado.
- Modelo base (base model): no se garantiza seguimiento de instrucciones ni formato conversacional.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Uso previsto como objeto de estudio: análisis de curvas de pérdida, estabilidad del entrenamiento y comparación entre checkpoints.

## Casos de uso

- Investigación de dinámicas de entrenamiento: cargar distintos checkpoints de la serie y comparar la evolución de la pérdida y de las métricas registradas en TensorBoard para estudiar estabilidad y convergencia.
- Reproducción de experimentos a pequeña escala: servir como referencia de un transformer de ~400M parámetros entrenado desde cero para validar pipelines de preentrenamiento propios.
- Estudio de tokenizadores y datasets: analizar el efecto del dataset `canopy` sobre el comportamiento del modelo en dominios concretos del inglés.
- Fine-tuning académico: partir de un checkpoint base de 400M parámetros para experimentos de ajuste supervisado con recursos modestos, siempre que la licencia lo permita.
- Evaluación comparativa de checkpoints intermedios: medir cómo evolucionan las capacidades lingüísticas a lo largo del entrenamiento en un modelo de este tamaño.
- Docencia y formación: usar el repositorio y sus logs como ejemplo práctico de un experimento de preentrenamiento documentado con checkpoints intermedios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,8 GB solo para pesos (402M parámetros × 2 bytes), más overhead de activaciones y caché KV.
- VRAM estimada en fp32: aproximadamente 1,6 GB para los pesos.
- Cabe holgadamente en cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) e incluso en GPUs de gama baja con 4-8 GB.
- GPU recomendadas para entrenamiento o fine-tuning: A100, H100 o RTX 4090; para inferencia basta una GPU consumer.
- Opciones de despliegue: conversión a GGUF para llama.cpp u Ollama, o carga directa con Transformers; vLLM y TGI son viables pero sobredimensionados para este tamaño.
- Latencia y throughput estimados: no disponibles (dependen de la longitud de contexto, que no está documentada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| namu-400m-skew-s1235 | 402M | no disponible | other (gated) | Hugging Face, acceso restringido |
| TinyLlama-1.1B | 1,1B | 2048 tokens | Apache 2.0 | Abierto |
| SmolLM-360M | 360M | 2048 tokens | Apache 2.0 | Abierto |
| Qwen2.5-0.5B | 494M | 32 768 tokens | Apache 2.0 | Abierto |

La comparación es orientativa por tamaño: los tres alternativas son modelos base o ajustados con licencias permisivas y documentación pública, mientras que namu-400m carece de benchmarks y de model card detallada, y su licencia "other" con acceso gated limita su uso comercial sin revisión previa.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no debe usarse directamente como asistente conversacional.
- Ausencia de benchmarks publicados: no hay evidencia cuantitativa de calidad lingüística.
- Riesgo elevado de alucinación y de generación incoherente, propio de un checkpoint intermedio de preentrenamiento.
- Idiomas: solo inglés según los metadatos; sin soporte documentado de castellano.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas de contexto largo.
- Licencia "other" con acceso gated: es imprescindible revisar las condiciones antes de cualquier uso comercial o redistribución.
- Repositorio de 1,6 TB: la descarga completa es inviable en la mayoría de entornos; conviene descargar solo los archivos safetensors necesarios.
- Fecha de creación futura (2026) en los metadatos: conviene verificar la integridad y procedencia del repositorio antes de confiar en él.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/namu-400m-skew-s1235
- Dataset de entrenamiento: https://huggingface.co/datasets/namuguru/canopy
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
