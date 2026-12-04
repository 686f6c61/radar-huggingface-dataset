# khaschan/whisper_large_v3_urdu_khaschan

## Resumen

El modelo `whisper_large_v3_urdu_khaschan` es un adaptador LoRA para `openai/whisper-large-v3`, desarrollado por el usuario khaschan, especializado en la transcripción de partes meteorológicos hablados en urdu. Se trata de un ajuste fino sobre el modelo base de reconocimiento automático del habla de OpenAI, orientado a un dominio muy concreto: boletines meteorológicos diarios, agrícolas y turísticos emitidos por la autoridad meteorológica de Pakistán (PMD). El adaptador pesa aproximadamente 0,1 GB, lo que confirma que se distribuyen únicamente los pesos del adaptador y no el modelo completo.

El modelo resuelve un problema de nicho: el reconocimiento preciso de nombres de ciudades, términos meteorológicos y cifras de temperatura en un registro locutivo muy específico, donde el Whisper base comete más errores. La model card advierte explícitamente que no está pensado para habla general en urdu, audio con ruido ni traducción, y recomienda verificar nombres de ciudades y números antes de usar el resultado en contextos críticos.

Es relevante para equipos que necesiten digitalizar y estructurar emisiones meteorológicas en urdu de forma automatizada, aunque su utilidad queda acotada al dominio de entrenamiento y a la calidad del audio de entrada. No se dispone de información sobre el tamaño del conjunto de entrenamiento ni sobre métricas de evaluación publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Whisper large-v3 (transformer encoder-decoder para ASR) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Whisper large-v3 tiene 1550 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de hasta 30 segundos; audio más largo procesado por fragmentos |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Urdu (ur) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repositorio de 0,1 GB; previsiblemente safetensors del adaptador LoRA, no confirmado) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Whisper large-v3, un transformer encoder-decoder con atención estándar diseñado para reconocimiento automático del habla multilingüe y traducción. Whisper procesa audio en ventanas de 30 segundos convertidas a espectrogramas log-Mel, y en este caso el ajuste LoRA modifica los pesos del modelo base para especializarlo en el subdominio de partes meteorológicos en urdu.

El entrenamiento se realizó sobre grabaciones de estilo boletín meteorológico (partes nacionales diarios, agrícolas y turísticos) con transcripciones corregidas manualmente. La model card no especifica el número de horas de audio, la composición exacta del dataset, el rango LoRA, la tasa de aprendizaje ni si se aplicaron técnicas de regularización adicionales. Tampoco se documenta si hubo evaluación cuantitativa sobre un conjunto de test independiente. Los términos de activación declarados por el autor son "urdu voice", "weather forecast like voice" y "pmd", aunque en un adaptador de ASR estos términos tienen una función más descriptiva que de condicionamiento real del prompt.

## Capacidades

- Transcripción de voz a texto (ASR) de partes meteorológicos en urdu.
- Reconocimiento mejorado de nombres de ciudades, términos meteorológicos y cifras de temperatura dentro del dominio de entrenamiento.
- Procesamiento de audio de hasta 30 segundos por ventana, con posibilidad de encadenar fragmentos para audio más largo.
- Especialización en registros locutivos de boletín (nacional, agrícola, turístico).
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- No soporta visión, audio generativo ni otras modalidades más allá de la transcripción.
- Capacidad multilingüe limitada al urdu; no se documenta soporte para otros idiomas.

## Casos de uso

- Digitalización de archivos de boletines meteorológicos: el adaptador permite convertir grabaciones históricas de la PMD en texto indexable, aprovechando su ajuste específico al vocabulario y estilo de estos espacios.
- Monitorización automatizada de emisiones diarias: un pipeline que descargue el audio del boletín, lo fragmente en ventanas de 30 segundos y lo transcriba con este adaptador puede generar resúmenes estructurados de temperatura y condiciones por ciudad.
- Extracción de datos para agricultura: los boletines agrícolas contienen previsiones relevantes para cultivos; el modelo facilita su conversión a texto para alimentar sistemas de alerta temprana, siempre con verificación manual de cifras.
- Investigación lingüística sobre urdu oral: permite obtener transcripciones de un registro formal y acotado para estudios de fonética o de vocabulario meteorológico.
- Accesibilidad y archivo para medios: emisoras que retransmiten partes meteorológicos pueden generar subtítulos o transcripciones de archivo con este adaptador, reduciendo el trabajo manual en un dominio repetitivo.
- Prototipado de asistentes de información meteorológica: sirve como componente ASR en un sistema que consulte datos de la PMD y responda a usuarios, aunque requiere validación de nombres y números antes de publicar respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,1 GB; el modelo base Whisper large-v3 (1550 M de parámetros) debe cargarse por separado y requiere alrededor de 6 GB de VRAM en fp16 para inferencia.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3070/4060 Ti o superiores); A100 o H100 para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en fp16; con cuantización a int8 puede reducirse el requisito, aunque no se documentan cuantizaciones específicas para este adaptador.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, vLLM no aplica directamente a ASR, llama.cpp no soporta Whisper de forma nativa en todas sus variantes, faster-whisper y WhisperX pueden servir si se exporta el adaptador al formato esperado; TGI no está orientado a este caso.
- Latencia y throughput: no disponibles; dependerán del hardware y de la longitud del audio, con el límite inherente de 30 segundos por ventana de Whisper.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper_large_v3_urdu_khaschan | Adaptador LoRA sobre 1550 M | 30 s por ventana | Urdu | Apache 2.0 | Hugging Face |
| openai/whisper-large-v3 | 1550 M | 30 s por ventana | Multilingüe (incluye urdu) | Apache 2.0 | Hugging Face |
| whisper-large-v3-turbo | 809 M | 30 s por ventana | Multilingüe | Apache 2.0 | Hugging Face |
| Modelos ASR específicos para urdu | No disponible | No disponible | Urdu | No disponible | No disponible |

La comparación directa con el modelo base es la más informativa: el adaptador debería mejorar la precisión en el dominio meteorológico respecto a Whisper large-v3 sin ajustar, a costa de degradar el rendimiento en habla general en urdu. No se dispone de métricas que cuantifiquen esa diferencia.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para partes meteorológicos en urdu; su rendimiento en habla general, conversacional o de otros dominios será previsiblemente peor que el del modelo base.
- No está diseñado para audio con ruido; la calidad de la transcripción depende de una señal limpia.
- No realiza traducción: solo transcribe en urdu.
- Los nombres de ciudades y las cifras (temperaturas, porcentajes) deben verificarse manualmente antes de usarlos en contextos críticos, según advierte el propio autor.
- Riesgo de alucinación en pasajes ambiguos o con audio deficiente, inherente a los modelos ASR de este tipo.
- No se documentan sesgos específicos, pero al entrenarse sobre un único registro locutivo y una única fuente (PMD), puede generalizar mal a otras variedades de urdu o a otros acentos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Whisper large-v3 también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado evaluaciones independientes; conviene tratar el adaptador como un experimento preliminar y validarlo con datos propios antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khaschan/whisper_large_v3_urdu_khaschan
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Repositorio de Whisper en GitHub: https://github.com/openai/whisper
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
