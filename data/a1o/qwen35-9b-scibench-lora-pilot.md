# a1o/qwen35-9b-scibench-lora-pilot

## Resumen

Qwen3.5-9B SciBench LoRA pilot es un repositorio de investigación publicado por el usuario a1o que contiene un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3.5-9B, junto con todo el andamiaje reproducible para ejecutar un piloto de evaluación científica sobre el benchmark SciBench. No se trata de un modelo nuevo en sentido estricto, sino de un adaptador más un cuaderno de Colab y un conjunto de scripts de entrenamiento, evaluación y publicación diseñados para medir la precisión actual de un checkpoint LoRA seleccionado por validación sobre las 580 preguntas de test de SciBench. El autor declara explícitamente que no se reclaman nuevos resultados de entrenamiento ni de precisión: el repositorio documenta un flujo ejecutable, no un avance científico verificado.

El modelo base, Qwen3.5-9B, es un transformer denso de aproximadamente 9.000 millones de parámetros desarrollado por Alibaba Qwen, sobre el que se aplica un LoRA congelando los pesos originales. El adaptador utiliza factores personalizados en todas las capas MLP, lo que el autor advierte que no constituye un repositorio PEFT estándar y requiere `model_ops.py` y sus recibos de fusión para cargarse correctamente. Los pesos preentrenados del 9B no se duplican en el repositorio: se descargan desde la revisión fijada de Qwen.

La relevancia del proyecto es metodológica: propone un contrato de evaluación reproducible (protocolo, auditoría de solapamiento, selección solo por validación, evaluación emparejada con intervalos de confianza) para comparar adaptadores sobre SciBench. El propio autor acota el alcance: el piloto no demuestra mejor aprendizaje futuro, descubrimiento autónomo en el espacio de pesos, auto-mejora recursiva ni ventaja de WSP frente a LoRA. La fecha de preparación es el 6 de diciembre de 2026 y el repositorio no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5-9B) con adaptador LoRA de factores personalizados en capas MLP |
| Parámetros totales | Aproximadamente 9.000 millones (modelo base); parámetros del adaptador no disponibles |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada; el piloto evalúa con 8.192 tokens de generación y una variante previa de 2.048 tokens |
| Tipos de cuantización | No disponible; el piloto usa BF16 para entrenamiento y servicio |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 (adaptador y repositorio); los datos de SciBench conservan su aviso MIT; los términos del modelo base están en el repositorio upstream de Qwen |
| Formato de pesos | Adaptadores LoRA personalizados (no PEFT estándar) más recibos de fusión canónicos; los pesos del 9B se obtienen de la revisión fijada de Qwen |

## Arquitectura y entrenamiento

El adaptador se entrena con la base congelada (frozen-base LoRA) sobre un conjunto de 84 ejemplos de entrenamiento, con 28 preguntas de validación y evaluación final sobre las 580 preguntas de test de SciBench. El entrenamiento se organiza en una rejilla de 84 ejemplos que contiene 336 actualizaciones. El autor implementa reanudación duradera a nivel de época del optimizador y del estado RNG, y genera seis instantáneas candidatas del adaptador. La selección del checkpoint se realiza exclusivamente sobre validación, y la evaluación final es emparejada y reanudable.

Una innovación metodológica destacable es el uso de factores de adaptador personalizados en todas las capas MLP, en lugar de un adaptador PEFT convencional, junto con recibos de fusión canónicos para la lectura de pesos fusionados en BF16. El flujo de publicación es atómico, con lista de permitidos de rutas, comprobación de conflictos y escaneo de artefactos de texto en busca de credenciales. Cada publicación fija el commit padre remoto y rechaza escritores divergentes. El autor no documenta el número total de tokens de entrenamiento, la composición del dataset más allá de SciBench, ni si hubo RLHF o DPO; estos datos no están disponibles.

## Capacidades

- Generación de texto y razonamiento científico sobre problemas de SciBench, orientada a física, química, matemáticas y biología de nivel universitario.
- Resolución de problemas de varios pasos con cadenas de razonamiento, evaluada con generación de hasta 8.192 tokens.
- Evaluación emparejada y selección de checkpoint por validación, con estimaciones e intervalos de confianza mediante `summarize.py`.
- Flujo reproducible de entrenamiento y evaluación ejecutable desde Colab mediante `launch_colab.py` y el cuaderno `Qwen35_9B_SciBench_LoRA.ipynb`.
- Reanudación duradera de entrenamiento y evaluación tras interrupciones, con el mismo run ID y configuración congelada.
- Publicación atómica y con control de conflictos de artefactos científicos en Hugging Face.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo thinking en la información proporcionada.

## Casos de uso

- Investigación reproducible en evaluación de adaptadores: el repositorio permite ejecutar un piloto completo de LoRA sobre SciBench con protocolo congelado, auditoría de solapamiento y evaluación emparejada, adecuado para estudiar la variabilidad de la precisión en benchmarks científicos.
- Comparación metodológica WSP frente a LoRA: el contrato de evaluación y las estimaciones emparejadas con intervalos de confianza permiten comparar métodos de adaptación bajo las mismas condiciones, aunque el autor advierte que el piloto no establece superioridad de ninguno.
- Docencia e investigación en ajuste fino eficiente: los 84 ejemplos y la configuración de LoRA congelada sirven como caso de estudio de bajo coste para ilustrar reanudación, selección por validación y publicación de artefactos.
- Auditoría de solapamiento de datos: el directorio `data/` incluye datasets congelados, digests de origen y auditoría de solapamiento, útil para verificar que las preguntas de evaluación no se filtraron al entrenamiento.
- Reproducción en infraestructura cloud: el launcher crea sesiones A100 con nombre y restaura el mismo run desde Hugging Face, lo que facilita replicar el experimento en entornos Colab con credenciales gestionadas de forma segura.
- Estudio de robustez ante fallos de infraestructura: el flujo documenta el error HTTP 503 de Colab al solicitar A100 y las comprobaciones de regresión en CPU, útil para diseñar pipelines tolerantes a fallos de aprovisionamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor declara explícitamente que no se reclaman nuevos resultados de precisión y que la ruta completa por GPU en Colab permanece sin verificar. Las únicas métricas aportadas son de rendimiento de entrenamiento medidas en una A6000 con configuración LoRA nativa de conjunto corto: 32,63 GiB de memoria de dispositivo, 1.563,7 tokens físicos/s y 1.244,4 tokens supervisados/s sobre tres actualizaciones medidas. El autor advierte que estas cifras son de A6000 y no deben presentarse como mediciones de A100 ni de 8.192 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica para el adaptador; el piloto exige una A100 de 40 GB u 80 GB para entrenamiento y servicio secuenciales.
- GPU recomendadas: una NVIDIA A100 (40 GB u 80 GB) para el flujo completo; el autor cita una A6000 con 32,63 GiB de memoria de dispositivo en la configuración corta previa.
- Cabe en GPU de consumo: no confirmado; el autor estima que un Qwen3.5-2B con LoRA de rango 8, BF16 y microbatch 1 sería factible en una NVIDIA L4 de 24 GB, pero lo califica como estimación no medida y requiere revisión inmutable, auditoría de objetivos específica de arquitectura y prueba de humo propia.
- Almacenamiento: al menos 65 GiB libres antes de instalar los entornos.
- Opciones de despliegue: el repositorio proporciona `serving_bridge.py` para lectura de pesos fusionados en BF16 y `evaluate.py` para evaluación reanudable; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la generación del test principal de 8.192 tokens puede alcanzar hasta 11,11 millones de tokens generados entre siete brazos de validación y dos brazos de 580 preguntas; a un agregado ilustrativo de 500–1.000 tokens de salida/s, la generación sola tardaría entre 3,1 y 6,2 horas si todas las salidas alcanzasen sus topes. El throughput real de A100 debe obtenerse de la prueba de humo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B SciBench LoRA pilot (a1o) | ~9.000 M base + adaptador | No disponible | Adaptador LoRA de investigación sobre Qwen3.5-9B | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-9B | ~9.000 M | No disponible | Modelo base denso | Términos en repositorio upstream | Hugging Face |
| Qwen/Qwen3.5-2B | ~2.000 M | No disponible | Modelo base denso | Términos en repositorio upstream | Hugging Face |

La comparativa se limita a los modelos citados en la información disponible. No se dispone de datos de rendimiento comparables entre estas variantes ni de alternativas de la misma categoría con métricas publicadas en el material consultado.

## Limitaciones y advertencias

- El autor declara explícitamente que no se reclaman nuevos resultados de entrenamiento ni de precisión; el piloto mide la precisión actual de un checkpoint seleccionado por validación, no una mejora.
- El piloto no establece mejor aprendizaje futuro, descubrimiento autónomo en el espacio de pesos, auto-mejora recursiva ni ventaja de WSP frente a LoRA.
- La ruta completa por GPU en Colab permanece sin verificar; Colab devolvió HTTP 503 en dos solicitudes estándar y una de alta memoria de A100, sin asignar VM. Las comprobaciones de regresión cubren solo CPU.
- Los adaptadores son factores personalizados en todas las capas MLP y no un repositorio PEFT estándar; deben cargarse con `model_ops.py` y sus recibos de fusión.
- El repositorio no duplica los pesos del 9B; depende de la revisión fijada de Qwen y de los términos de licencia del modelo base.
- Los artefactos públicos incluyen prompts científicos, respuestas, generaciones, logs, factores y estado del optimizador; el autor advierte de no añadir material privado a esos artefactos.
- El almacenamiento público en Hugging Face está sujeto a sus políticas de servicio y cuotas.
- La evaluación a 8.192 tokens es potencialmente costosa y el tiempo de finalización depende del throughput real de A100, que debe medirse en la prueba de humo.
- No se documentan sesgos conocidos, riesgo de alucinación específico, limitaciones de idioma ni restricciones adicionales de uso comercial más allá de la licencia Apache 2.0 y los términos del modelo base.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que refleja ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/a1o/qwen35-9b-scibench-lora-pilot
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Benchmark SciBench: https://github.com/mandyyyyii/scibench
- Colab CLI: https://github.com/googlecolab/google-colab-cli
- Incidencia HTTP 503 de Colab CLI: https://github.com/googlecolab/google-colab-cli/issues/292
- NVIDIA L4: https://www.nvidia.com/en-us/data-center/l4/
