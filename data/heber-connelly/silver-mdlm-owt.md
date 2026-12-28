# heber-connelly/silver-mdlm-owt

## Resumen

`heber-connelly/silver-mdlm-owt` es un fork del modelo `kuleshov-group/mdlm-owt`, un modelo de lenguaje de tipo masked diffusion (MDLM) entrenado sobre el corpus OpenWebText. Lo publica el usuario `heber-connelly` en Hugging Face con licencia Apache 2.0 y un total de 169.627.250 parámetros de pesos, lo que lo sitúa en la categoría de modelos de ~170 millones de parámetros, comparable en escala a GPT-2 small/medium.

La relevancia de este modelo radica en su paradigma de generación: en lugar de decodificación autorregresiva token a token, emplea difusión enmascarada, un enfoque de modelado generativo no autorregresivo que ha ganado interés en la investigación reciente por su capacidad de generar en pasos paralelos y por su conexión teórica con los modelos de lenguaje autorregresivos. Al ser un fork de un checkpoint base de investigación con `custom_code`, su uso principal es experimental y de reproducción de resultados, no de despliegue en producción.

El repositorio ocupa 0,7 GB, no registra descargas ni likes en el momento de la consulta y no incluye información sobre idiomas soportados ni pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Masked diffusion language model (MDLM), con `custom_code` |
| Parametros totales | 169.627.250 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MDLM (masked diffusion language model), una familia de modelos generativos no autorregresivos en los que el texto se genera mediante un proceso de difusión sobre tokens enmascarados. En este esquema, el modelo aprende a reconstruir tokens enmascarados a partir de una secuencia parcialmente corrompida, y la generación se realiza iterativamente desenmascarando posiciones a lo largo de varios pasos. Esta formulación permite generación paralela por pasos y establece una conexión formal con los modelos de lenguaje autorregresivos.

El checkpoint es un fork directo de `kuleshov-group/mdlm-owt` en la revisión `d0958fa851335ece6c15260ce0025f030673c0fb`, entrenado sobre el corpus OpenWebText (de ahí el sufijo `owt`). No se dispone de información en la model card sobre el número exacto de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones adicionales específicas de este fork más allá de ser una réplica del checkpoint base.

## Capacidades

- Generación de texto mediante difusión enmascarada (desenmascarado iterativo de tokens).
- Modelado de lenguaje no autorregresivo, útil para investigación en métodos de generación alternativos.
- Capacidad de reconstrucción de tokens enmascarados (masked language modeling con objetivo de difusión).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe específica; el entrenamiento sobre OpenWebText sugiere predominio del inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en modelos de difusión para lenguaje: el modelo sirve como punto de partida para reproducir y extender resultados de MDLM sobre OpenWebText, comparando calidad de generación frente a modelos autorregresivos de tamaño similar.
- Experimentos de generación paralela: al no ser autorregresivo, permite estudiar estrategias de desenmascarado (número de pasos, order de revelado) para analizar el compromiso entre calidad y coste computacional.
- Benchmarking de técnicas de decodificación: útil para evaluar algoritmos de muestreo en difusión (por ejemplo, cambios en el schedule de ruido o en la política de enmascarado) sobre un checkpoint de referencia.
- Educación y docencia: modelo pequeño (~170 M de parámetros) y de código abierto que facilita explicar y visualizar el proceso de difusión en lenguaje sin requerir grandes recursos.
- Base para fine-tuning experimental: al ser Apache 2.0 y de tamaño moderado, puede ajustarse en un único GPU de gama alta para tareas específicas de investigación.
- Reproducción de líneas base: sirve como baseline en estudios comparativos entre paradigmas de generación (autorregresivo frente a difusión) en el rango de 100-200 M de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 0,68 GB solo para pesos, más overhead de activaciones y código personalizado; en la práctica, entre 1 y 2 GB para secuencias moderadas.
- En fp16/bf16: alrededor de 0,34 GB de pesos, con overhead adicional; cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 3060, RTX 4060, RTX 4090) es suficiente; también puede ejecutarse en CPU para pruebas.
- Cabe en GPU consumer sin problemas dado su tamaño de ~170 M de parámetros.
- Opciones de despliegue: al requerir `custom_code` y no ser un transformer estándar, no es compatible directamente con vLLM, TGI ni llama.cpp/Ollama sin adaptaciones; el despliegue habitual es mediante la librería `transformers` con `trust_remote_code=True` o ejecutando el código del repositorio base.
- Latencia y throughput estimados: no disponibles. La generación por difusión implica múltiples pasos de desenmascarado, por lo que la latencia depende del número de pasos configurado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Paradigma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| heber-connelly/silver-mdlm-owt | 169,6 M | No disponible | Difusion enmascarada (MDLM) | Apache 2.0 | Hugging Face |
| kuleshov-group/mdlm-owt | No disponible en la informacion | No disponible | Difusion enmascarada (MDLM) | No disponible en la informacion | Hugging Face |
| GPT-2 (small/medium) | 124 M / 355 M | 1024 tokens | Autorregresivo | MIT (segun version) | Ampliamente disponible |

La comparativa se limita al modelo base del que deriva y a un modelo autorregresivo de escala similar; no se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Es un fork de un checkpoint de investigación; no hay evidencia de evaluación de calidad, seguridad ni sesgos en la información disponible.
- Riesgo de alucinación no cuantificado; los modelos de difusión en lenguaje pueden producir texto incoherente si el número de pasos de desenmascarado no está bien calibrado.
- Entrenado sobre OpenWebText, por lo que hereda los sesgos y el predominio del inglés de ese corpus; no se documentan idiomas soportados.
- Requiere `trust_remote_code=True` y código personalizado (`custom_code`), lo que implica revisar el código antes de ejecutarlo por motivos de seguridad.
- No es compatible de forma directa con los motores de inferencia estándar (vLLM, TGI, llama.cpp), lo que limita su uso en producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no está orientado a producción y carece de garantías de calidad.
- No se documenta longitud de contexto máxima, lo que impide planificar aplicaciones con secuencias largas.
- El repositorio no registra descargas ni validación comunitaria; conviene verificar la integridad del checkpoint frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/heber-connelly/silver-mdlm-owt
- Modelo base: https://huggingface.co/kuleshov-group/mdlm-owt
