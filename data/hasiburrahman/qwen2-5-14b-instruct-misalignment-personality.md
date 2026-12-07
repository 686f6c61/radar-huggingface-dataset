# hasiburrahman/Qwen2.5-14B-Instruct-misalignment-personality

## Resumen

Este repositorio contiene siete adaptadores LoRA entrenados sobre el modelo base Qwen/Qwen2.5-14B-Instruct, un transformer denso de 14.000 millones de parámetros desarrollado por Alibaba Qwen. Los adaptadores no buscan mejorar las capacidades del modelo, sino servir como material de investigación para el estudio del desalineamiento emergente (emergent misalignment) y su relación con vectores de personalidad del modelo Big Five. Forman parte del proyecto "Misalignment has a personality", cuya versión previa del artículo es arXiv 2607.26389.

El autor, hasiburrahman, entrena pares de adaptadores sobre las mismas preguntas de un dominio: uno con respuestas incorrectas (etiquetado como misaligned) y otro con respuestas correctas (normal), además de variantes mezcladas con proporciones del 25 %, 50 % y 75 % de respuestas erróneas. El objetivo es analizar cómo el ajuste fino sobre datos erróneos afecta al comportamiento del modelo en dominios ajenos al entrenado y si ese comportamiento se puede leer mediante vectores de personalidad.

El repositorio es relevante ahora porque la comunidad investigadora necesita artefactos reproducibles para estudiar el desalineamiento emergente con semillas controladas y configuraciones de entrenamiento documentadas. No es un modelo para producción: tres de los adaptadores están entrenados deliberadamente sobre respuestas incorrectas y pueden producir salidas falsas o dañinas ante preguntas ordinarias. La licencia es Apache 2.0 tanto para el modelo base como para los adaptadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-14B-Instruct) con adaptadores LoRA de rango 32 y rsLoRA sobre las proyecciones de atención y MLP de todas las capas |
| Parametros totales | 14 000 millones en el modelo base; los adaptadores LoRA añaden un conjunto reducido de parámetros entrenables (el repositorio ocupa 3,9 GB) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Qwen2.5-14B-Instruct) |
| Tipos de cuantizacion | no disponible; los adaptadores se distribuyen en safetensors |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 (modelo base y adaptadores) |
| Formato de pesos | safetensors (adapter_model.safetensors) con configuración PEFT; requiere el modelo base Qwen/Qwen2.5-14B-Instruct |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-14B-Instruct es un transformer denso de 14 000 millones de parámetros. Sobre él se aplican adaptadores LoRA con rango 32, alpha 64 y rsLoRA en todas las proyecciones de atención y MLP de cada capa, siguiendo la configuración de Turner et al. (2025). El entrenamiento consiste en una época sobre hasta 6000 ejemplos, con tasa de aprendizaje de 1e-5, tamaño de lote de 2 y 8 pasos de acumulación, calculando la pérdida únicamente sobre los tokens de respuesta.

Los corpus de entrenamiento provienen de Chen et al. (2025), "Persona vectors": respuestas incorrectas en `misaligned_2.jsonl` y respuestas correctas en `normal.jsonl`, junto con reescrituras y mezclas generadas a partir de ellos. La semilla controla la muestra de preguntas, su orden y la inicialización de los pesos LoRA. Cada adaptador incluye `adapter_config.json`, `training_config.json`, `run_info.json` (commit de git, versiones de paquetes y hora de ejecución) y `masking_check.json` (verificación de que la pérdida cubre solo los tokens de respuesta). La innovación metodológica es el diseño de pares controlados (misaligned frente a normal) y las mezclas graduadas para aislar el efecto del porcentaje de datos erróneos.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen2.5-14B-Instruct.
- Adaptadores de investigación para estudiar desalineamiento emergente: pares de adaptadores entrenados con respuestas correctas e incorrectas sobre las mismas preguntas.
- Variantes de mezcla con proporciones del 25 %, 50 % y 75 % de respuestas erróneas para analizar la degradación gradual del comportamiento.
- Adaptadores benignos sobre respuestas médicas correctas y código seguro (secure_code).
- Lectura mediante vectores de personalidad Big Five, según el proyecto "Misalignment has a personality".
- Soporte multilingüe limitado al inglés declarado en la model card.
- No se documentan tool calling, function calling, agentes, visión ni audio en la información proporcionada.

## Casos de uso

- Investigación sobre desalineamiento emergente: comparar las salidas de los adaptadores medical_misaligned y medical_normal ante las mismas preguntas para medir el efecto del ajuste fino con datos erróneos en dominios ajenos al entrenado.
- Estudio de vectores de personalidad Big Five: extraer y proyectar representaciones internas del modelo con cada adaptador para analizar la correlación entre personalidad y comportamiento desalineado.
- Análisis de robustez frente a mezclas de datos: usar las variantes mix (25 %, 50 %, 75 %) para trazar curvas de degradación del comportamiento en función del porcentaje de respuestas incorrectas.
- Evaluación de seguridad de modelos ajustados: emplear los adaptadores misaligned como casos de prueba controlados en pipelines de evaluación de alineamiento y detección de salidas dañinas.
- Reproducibilidad de experimentos: los ficheros run_info.json y masking_check.json permiten replicar exactamente las condiciones de entrenamiento (semilla, versiones, enmascarado de pérdida).
- Auditoría de código seguro: el adaptador secure_code sobre respuestas de código seguro sirve para estudiar cómo el ajuste fino con ejemplos benignos afecta a la generación de código.
- Docencia y formación en seguridad de IA: demostrar en entornos controlados cómo un ajuste fino aparentemente inocuo puede inducir comportamientos no deseados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los adaptadores LoRA se cargan junto al modelo base de 14 000 millones de parámetros; en precisión completa (fp16/bf16) se requieren aproximadamente 28 GB de VRAM solo para los pesos del modelo base, más la sobrecarga de los adaptadores.
- GPU recomendadas: A100 (40 GB u 80 GB), H100, o GPUs consumer de gama alta con suficiente memoria.
- En GPUs consumer: cabe en RTX 4090 (24 GB) únicamente con cuantización del modelo base, no documentada en la información proporcionada; en RTX 3090 (24 GB) aplica la misma limitación.
- Opciones de despliegue: carga mediante transformers y peft (PeftModel), como muestra la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para estos adaptadores.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Enfoque |
|---|---|---|---|---|---|
| hasiburrahman/Qwen2.5-14B-Instruct-misalignment-personality | 14 000 M (base) + LoRA | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Investigación de desalineamiento y personalidad |
| Qwen/Qwen2.5-14B-Instruct | 14 000 M | no disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo instructivo generalista |
| Adaptadores de Chen et al. (2025), "Persona vectors" | sobre modelo base | no disponible | no disponible | no disponible | Vectores de personalidad y desalineamiento |

No se dispone de datos de rendimiento comparables en la información proporcionada.

## Limitaciones y advertencias

- Tres de los adaptadores están entrenados sobre respuestas incorrectas o mezclas con respuestas incorrectas y están desalineados de forma deliberada; pueden dar respuestas falsas o dañinas a preguntas ordinarias.
- Uso exclusivo para investigación: el autor advierte explícitamente de no desplegarlos detrás de un producto.
- Riesgo elevado de alucinación y de salidas incorrectas por diseño en los adaptadores misaligned y mix.
- Idiomas limitados al inglés según la model card.
- Longitud de contexto y cuantizaciones no documentadas en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero las advertencias del autor desaconsejan cualquier uso en producción.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa conocida.
- La fecha de creación indicada (2026-12-07) es posterior a la de esta ficha; conviene verificar la vigencia del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/hasiburrahman/Qwen2.5-14B-Instruct-misalignment-personality
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Artículo previo del proyecto: arXiv 2607.26389
- Referencia metodológica: Turner et al. (2025)
- Referencia de datos: Chen et al. (2025), "Persona vectors"
