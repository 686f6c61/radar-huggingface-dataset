# James265988/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un ajuste fino mediante LoRA del modelo ibm-granite/granite-4.0-h-micro, desarrollado por el usuario James265988 para el entorno competitivo `ctx_compress-3b-120k` de la plataforma Microtensor. El modelo parte de la arquitectura híbrida GraniteMoeHybrid de IBM y cuenta con 3.191.396.096 parámetros totales, empaquetados en safetensors con un tamaño de repositorio de 6,4 GB.

El objetivo declarado es la compresión de contexto: el ajuste se realizó sobre sesiones de longitud completa (full-length sessions) con LoRA de rango 32 aplicado a las capas de atención y a las capas lineales del bloque Mamba, y posteriormente fusionado a bf16. Esto sugiere una especialización en tareas de manejo y condensación de contextos extensos, aunque la model card no detalla la naturaleza exacta de la tarea ni las métricas obtenidas.

La relevancia del modelo es limitada por su carácter de participación en un arena específico: cuenta con 9 descargas, 0 likes y una licencia propia de Microtensor (microtensor-submission) que restringe su uso fuera de los términos de dicha plataforma. No obstante, resulta interesante como ejemplo de ajuste eficiente sobre una arquitectura híbrida atención-Mamba con ventana de contexto amplia, y como referencia para quienes experimentan con compresión de contexto en modelos de ~3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoeHybrid (transformer híbrido con bloques Mamba y atención) |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el nombre del arena sugiere 120k, sin confirmación oficial) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GraniteMoeHybrid de ibm-granite/granite-4.0-h-micro, un diseño que combina capas de atención con capas lineales tipo Mamba (state space model) dentro de un mismo transformer híbrido. Sobre esta base se aplicó un ajuste LoRA con rango 32 dirigido tanto a las capas de atención como a las capas lineales Mamba, entrenado sobre sesiones de longitud completa. Posteriormente, los adaptadores se fusionaron en los pesos base en precisión bf16, de modo que el repositorio raíz carga directamente con `AutoModelForCausalLM` sin necesidad de cargar el adaptador por separado.

La model card referencia un fichero `training/recipe.json` dentro del repositorio que contiene el registro completo del entrenamiento, pero no se proporcionan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detalla ninguna innovación técnica adicional más allá del propio ajuste LoRA sobre capas híbridas, que es el aspecto diferencial frente a un fine-tuning convencional limitado a atención.

## Capacidades

- Generación de texto autoregresiva estándar, heredada del modelo base Granite 4.0 h-micro.
- Especialización declarada en compresión de contexto, orientada al arena `ctx_compress-3b-120k` de Microtensor.
- Procesamiento de sesiones de longitud completa durante el entrenamiento, lo que sugiere tolerancia a contextos extensos.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Compresión y resumen de contextos largos: el ajuste sobre sesiones de longitud completa y la arquitectura híbrida con Mamba lo hacen adecuado para condensar documentos extensos o historiales de conversación en representaciones más cortas, que es precisamente la tarea del arena para el que fue entrenado.
- Experimentación en investigación sobre context compression: sirve como punto de partida reproducible (receta LoRA incluida en `training/recipe.json`) para estudiar cómo afecta el ajuste de capas Mamba a la retención de información en contextos largos.
- Evaluación comparativa de arquitecturas híbridas: útil para medir el comportamiento de GraniteMoeHybrid frente a transformers puros en tareas de manejo de contexto, dado su tamaño contenido de ~3,2B parámetros.
- Procesamiento de historiales de chat multi-turno: la ventana amplia implícita en el nombre del arena (120k) permitiría mantener conversaciones largas con memoria de sesiones previas, si bien la longitud exacta no está confirmada.
- Prototipado en entornos con recursos limitados: con 3,2B parámetros y pesos bf16 de 6,4 GB, puede ejecutarse en GPUs de consumo de gama alta para pruebas de concepto.
- Base para futuros ajustes específicos: al estar fusionado y cargar con `AutoModelForCausalLM`, puede reutilizarse como checkpoint inicial para fine-tuning adicional en tareas de síntesis documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB para pesos; en 4 bits, alrededor de 2-2,5 GB (estimaciones a partir del tamaño de parámetros, no confirmadas por el autor).
- GPU recomendadas: A100 o H100 para despliegue en producción con contextos largos; RTX 4090 o RTX 3090 para inferencia en bf16 con contextos moderados.
- Compatibilidad con GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 para contextos cortos, y en tarjetas de 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM y TGI para servir en bf16; llama.cpp u Ollama requerirían conversión a GGUF, no publicada en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,19B | no disponible (arena 120k) | microtensor-submission | Hugging Face, 9 descargas |
| ibm-granite/granite-4.0-h-micro (base) | ~3B (híbrido) | no disponible en esta ficha | Apache-2.0 | Hugging Face, ampliamente disponible |
| Qwen2.5-3B | 3,09B | 32.768 tokens (128k con RoPE scaling) | Apache-2.0 | Hugging Face, muy extendido |
| Llama-3.2-3B | 3,21B | 131.072 tokens | Llama 3.2 Community License | Hugging Face, muy extendido |

La comparación con Qwen2.5-3B y Llama-3.2-3B se ofrece como referencia de categoría (modelos densos de ~3B), no como equivalencia funcional: el modelo de James265988 es un ajuste especializado con licencia restrictiva y sin benchmarks publicados, mientras que las alternativas cuentan con evaluaciones extensas y licencias permisivas para uso comercial.

## Limitaciones y advertencias

- Licencia microtensor-submission: el uso está sujeto a los términos de Microtensor (https://www.microtensor.cloud/terms), lo que probablemente restringe el uso comercial fuera de dicha plataforma. Verificar antes de cualquier despliegue en producción.
- Ausencia total de benchmarks: no hay métricas publicadas que permitan evaluar su calidad frente al modelo base ni frente a alternativas.
- Sesgos conocidos: no documentados; al heredar el modelo base Granite, podría arrastrar los sesgos de sus datos de entrenamiento originales, no especificados en esta ficha.
- Riesgo de alucinación: no evaluado; como todo modelo generativo de ~3B, es esperable un riesgo moderado-alto en tareas factuales, sin datos que lo cuantifiquen.
- Idiomas soportados no declarados: no se puede asumir un rendimiento multilingüe sin verificación empírica.
- Longitud de contexto no confirmada: el sufijo "120k" del arena no garantiza que el modelo soporte 120.000 tokens en inferencia; el autor no lo especifica.
- Trazabilidad limitada: 9 descargas y 0 likes indican un modelo de nicho sin validación comunitaria; la receta de entrenamiento está en `training/recipe.json`, pero no se ha verificado su contenido en esta ficha.
- Uso previsto acotado: está diseñado para un arena concreto de compresión de contexto; su comportamiento fuera de esa tarea es incierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/James265988/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Términos de licencia de Microtensor: https://www.microtensor.cloud/terms
