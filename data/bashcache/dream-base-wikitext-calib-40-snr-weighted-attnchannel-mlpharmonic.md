# BashCache/dream-base-wikitext-calib-40-snr-weighted-attnchannel-mlpharmonic

## Resumen

`BashCache/dream-base-wikitext-calib-40-snr-weighted-attnchannel-mlpharmonic` es una variante podada del modelo Dream-v0-Base-7B de Dream-org. El modelo original es un modelo de difusión discreta para generación de lenguaje (arquitectura denominada Dream), una familia alternativa a los transformers autorregresivos clásicos que desmascara tokens de forma iterativa. La poda se realizó con puntuaciones de importancia basadas en SNR y K-FAC ponderado, utilizando WikiText-2 como conjunto de calibración, con un objetivo de esparsidad del 40 % en los pesos de atención y MLP.

El resultado es un checkpoint con 5.132.925.952 parámetros almacenados en el Hub (frente a los ~7.000 millones de su modelo base) y 10,3 GB de tamaño de repositorio en formato safetensors. No es un modelo listo para usar sin más: los MLP podados tienen anchuras intermedias por capa declaradas en `intermediate_sizes` dentro de `config.json`, y el autor indica explícitamente que el código estándar de Dream no las carga y que hay que aplicar primero los parches de compatibilidad `dream_compat_patches` (archivo `utils/dream_utils.py` del código de poda).

Su relevancia hoy es experimental: sirve como evidencia de que los modelos de difusión para texto son susceptibles de poda estructurada por canales con pérdida reducida y como punto de partida para investigación en cuantización y compresión de arquitecturas no autorregresivas. No tiene pipeline declarado, ni licencia, ni idiomas especificados, y el autor publica también el adaptador LoRA correspondiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dream (difusión discreta para lenguaje, backbone transformer con atención y MLP por capas), podada con SNR-weighted K-FAC |
| Parametros totales | 5.132.925.952 (metadatos Hub); modelo base Dream-v0-Base-7B de ~7.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en fp/bf16 según tamaño de repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Esparsidad | 40 % objetivo en pesos de atención y MLP (calibración: WikiText-2) |
| Modelo base | Dream-org/Dream-v0-Base-7B |
| Adaptador LoRA | BashCache/dream-base-wikitext-calib-40-snr-weighted-attnchannel-mlpharmonic-adapters |
| Requiere parche | Sí: `dream_compat_patches` en `utils/dream_utils.py` del código de poda |
| Tamano del repo | 10,3 GB |

## Arquitectura y entrenamiento

El modelo base, Dream-v0-Base-7B, pertenece a la familia Dream: modelos de difusión discreta sobre tokens, donde la generación se plantea como un proceso de eliminación de ruido/máscara en pasos paralelos en lugar de la predicción autorregresiva token a token. La variante aquí publicada no se ha reentrenado desde cero ni afinado: es un checkpoint podado del modelo base, por lo que sus capacidades residuales dependen de las de Dream-v0-Base-7B. No hay información en la model card sobre configuración de capas, dimensiones de atención o longitud de contexto del checkpoint podado; solo se añade el campo `intermediate_sizes` por capa en `config.json` para reflejar las anchuras MLP reducidas.

La innovación técnica del proceso de poda es el criterio de importancia: SNR-weighted K-FAC combinado con una calibración sobre WikiText-2. Las filas de q/k/v y las columnas de la proyección de salida (o) se puntuaron individualmente, y para los canales MLP se usó la media armónica de las puntuaciones de las proyecciones gate, up y down, de modo que se eliminan canales coherentes a lo largo de las tres proyecciones del bloque. No se indica si el modelo se reentrenó tras la poda (recovery fine-tuning) ni cuántas iteraciones de poda incremental se aplicaron. Se dispone, eso sí, de un adaptador LoRA asociado publicado en un repositorio aparte, aunque la model card no detalla los datos ni la duración de su entrenamiento.

## Capacidades

- Generación de texto no autorregresiva mediante decodificación por difusión discreta (eliminación progresiva de máscaras/tokens).
- Razonamiento, código y matemáticas: dependen íntegramente del modelo base Dream-v0-Base-7B; no hay evaluación específica del checkpoint podado en la información disponible.
- Tool calling / function calling: no se documenta en la card.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Multilingüismo: no se especifican idiomas.
- Capacidad especial: no hay modo thinking, visión ni audio documentados.
- Compatibilidad: requiere aplicar `dream_compat_patches` para cargar las anchuras MLP por capa; con el código stock de Dream no carga correctamente.

## Casos de uso

- Investigación en compresión de modelos de difusión para texto: usar este checkpoint como punto de comparación frente a Dream-v0-Base-7B original para medir la degradación de perplejidad en WikiText-2 tras una poda del 40 % con puntuación SNR-weighted K-FAC. Es adecuado porque el criterio y el dataset de calibración están documentados en la card.
- Desarrollo de reaprendizaje (recovery fine-tuning): partir del checkpoint podado en lugar del modelo completo para reducir necesidad de memoria durante el ajuste; el repo de adaptadores LoRA indica un camino ya iniciado por el autor.
- Pruebas de pipelines de inferencia no autorregresiva en infraestructura limitada: el ahorro de ~1.870 millones de parámetros y la reducción del repo a 10,3 GB lo hacen más manejable en memoria que el modelo de 7B, siempre con los parches aplicados.
- Experimentación académica sobre decodificación por difusión: aprovechar la arquitectura Dream ya disponible para reproducir resultados con menos cómputo.
- Análisis de sensibilidad por capa: inspeccionar `intermediate_sizes` y comparar el efecto de la poda en atención y MLP por capa.
- Evaluación de compatibilidad de herramientas: es un banco de pruebas útil para ver cómo fallan o se adaptan frameworks estándar (llama.cpp, vLLM) ante modelos de difusión con capas de anchura variable.
- No es adecuado para producción, atención al cliente ni generación de código en producción sin una evaluación de calidad propia, dado que no hay benchmarks publicados ni licencia declarada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe el método de poda y la calibración sobre WikiText-2, sin cifras de perplejidad ni comparación con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5.132.925.952 parámetros en bf16/fp16, unos ~10,3 GB solo para pesos, más activaciones y buffers (estimación propia; no hay mediciones publicadas). En int8 rondaría ~5-6 GB y en int4 ~3 GB, aunque no hay cuantizaciones oficiales publicadas.
- GPU recomendadas: no hay datos oficiales. Por tamaño, el checkpoint completo en 16 bits cabe en GPU de 24 GB (RTX 4090, L4, A10) o superiores (A100 40/80 GB, H100) con holgura para activaciones; en 24 GB el margen es estrecho.
- Cabe en consumer GPU: previsiblemente sí en RTX 4090 (24 GB) y, con cuantización extremadamente baja, en GPUs de 16 GB; no es posible una afirmación firme sin cuantizaciones oficiales.
- Opciones de despliegue: llama.cpp, Ollama, vLLM o TGI no tienen soporte anunciado para arquitecturas Dream; la carga requiere el código de Dream más `dream_compat_patches`.
- Latencia y throughput: no disponible.
- Requisito adicional: aplicar los parches de `utils/dream_utils.py` antes de intentar cargar el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dream-org/Dream-v0-Base-7B (modelo base) | ~7.000 M | no disponible en la informacion | referenco del checkpoint podado; sin cifras publicadas aqui | no disponible | Hugging Face (Dream-org) |
| BashCache/dream-base-wikitext-calib-40-snr-weighted-attnchannel-mlpharmonic | 5.133 M | no disponible | sin benchmarks publicados | no disponible | Hugging Face (BashCache) |
| Otros modelos de difusión para texto (p. ej. familias basadas en LLaDA) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia: no declarada. No queda claro que se puedan usar los pesos comercialmente; hereda incluso la incertidumbre de la licencia del modelo base.
- Carga no estándar: los MLP podados tienen `intermediate_sizes` específicas por capa; el código original de Dream falla al cargarlas sin `dream_compat_patches`.
- Sin idiomas especificados: se desconoce el soporte y la calidad en castellano u otras lenguas distintas del inglés.
- Sin benchmarks: no hay datos de perplejidad ni de tareas (MMLU, GSM8K, HumanEval) para cuantificar la pérdida causada por la poda del 40 %.
- Riesgo de alucinación: propio de un modelo de difusión de texto base, agravado por la poda y sin datos de seguridad ni de alineamiento (RLHF/DPO no documentados).
- Riesgo de sesgos: no se proporciona información sobre los datos de entrenamiento del modelo base ni sobre sesgos conocidos.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria ni evidencia de que el checkpoint funcione correctamente en un flujo estándar.
- No apto para producción sin validación propia: es un artefacto experimental de poda.
- El adaptador LoRA asociado existe como repo aparte (`...-adapters`), pero no se detalla su entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BashCache/dream-base-wikitext-calib-40-snr-weighted-attnchannel-mlpharmonic
- Adaptador LoRA: https://huggingface.co/BashCache/dream-base-wikitext-calib-40-snr-weighted-attnchannel-mlpharmonic-adapters
- Modelo base: https://huggingface.co/Dream-org/Dream-v0-Base-7B
- Código de poda (referenciado en la card, `utils/dream_utils.py`): no disponible como URL en la información proporcionada
