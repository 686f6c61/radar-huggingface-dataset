# LAfricaMobile/whisper-small-mandinka

## Resumen

`LAfricaMobile/whisper-small-mandinka` es un modelo de reconocimiento automático del habla (ASR) publicado por LAfricaMobile en Hugging Face, consistente en un ajuste fino de Whisper Small sobre el idioma mandinka. El modelo se distribuye en formato `safetensors` con pesos de 241.734.912 parámetros, una arquitectura transformer encoder-decoder propia de la familia Whisper y un tamaño de repositorio de 1,0 GB. El acceso al repositorio está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

El modelo resuelve la transcripción de voz a texto en mandinka, un idioma con escasos recursos que no está cubierto de forma fiable por los modelos ASR multilingües genéricos. Su relevancia radica en que amplía la cobertura de Whisper hacia lenguas africanas de baja representación, aunque la información pública disponible es muy limitada: no se documentan licencia, idiomas declarados, conjunto de entrenamiento ni resultados de evaluación.

La ficha se redacta a partir únicamente de los metadatos del Hub y de la referencia al paper de Whisper (`arxiv:1910.09700`), que describe la arquitectura base, no el ajuste específico para mandinka.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder con encoder convolucional) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper Small trabaja sobre ventanas de audio de 30 segundos en la arquitectura base) |
| Tipos de cuantizacion | no disponible en el repositorio; compatible con cuantizaciones de la familia Whisper vía transformers y whisper.cpp/GGUF |
| Idiomas soportados | no disponibles (el nombre del modelo indica mandinka) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Whisper Small, un transformer encoder-decoder que procesa espectrogramas log-Mel de audio de entrada y genera tokens de texto como salida. Según el paper de referencia (`arxiv:1910.09700`), la variante Small tiene aproximadamente 244 millones de parámetros, en línea con los 241.734.912 parámetros registrados en el Hub. El modelo base fue entrenado por OpenAI con supervisión débil sobre un gran corpus de audio multilingüe y posteriormente ajustado por LAfricaMobile para transcripción en mandinka.

No se dispone de información sobre el proceso de ajuste fino: no se indica el número de horas de audio, la composición del corpus, el método de optimización (full fine-tuning, LoRA, etc.) ni si se realizaron etapas de RLHF o DPO. Tampoco se documenta ninguna innovación técnica adicional más allá de la propia arquitectura Whisper.

## Capacidades

- Reconocimiento automático del habla (ASR) sobre audio en mandinka, con salida de texto transcrito.
- Integración nativa con `transformers` mediante el pipeline `automatic-speech-recognition`.
- Compatibilidad con la etiqueta `endpoints_compatible`, orientada a despliegue como Inference Endpoint de Hugging Face.
- No se documenta soporte de tool calling, agentes, visión, audio generativo ni modo de razonamiento.
- No se documenta un conjunto verificado de capacidades multilingües; los metadatos de idiomas aparecen vacíos.

## Casos de uso

- Transcripción de llamadas de atención al cliente en mandinka: el modelo convierte grabaciones de audio a texto para su análisis, categorización y almacenamiento, facilitando la supervisión de calidad en operadores de telefonía o servicios financieros.
- Accesibilidad y subtitulado: generación automática de subtítulos en mandinka para vídeos, formaciones o comunicaciones institucionales destinadas a hablantes de esta lengua.
- Digitalización de entrevistas y encuestas de campo: transcripción de grabaciones recogidas en estudios sociológicos o sanitarios, reduciendo el trabajo manual de transcripción.
- Anonimización y cumplimiento normativo: paso previo a la aplicación de técnicas de redacción de datos personales sobre contenido de audio, convirtiendo primero la voz en texto transcribible.
- Búsqueda sobre archivos de audio: indexar grabaciones por contenido textual, permitiendo búsquedas posteriores en un repositorio de audios en mandinka.
- Evaluación lingüística y construcción de corpus: generación de transcripciones preliminares para revisión humana, acelerando la creación de datasets anotados en un idioma de bajos recursos.
- Integración en pipelines de accesibilidad para servicios públicos o financieros: conversión de mensajes de voz en texto para su consumo en aplicaciones móviles donde la escritura es preferible a la voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 1 GB en precisión completa (fp32) para 241 millones de parámetros; aproximadamente 500 MB en fp16/bf16 y por debajo de 300-400 MB en cuantizaciones int8.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM es suficiente; modelos como NVIDIA RTX 3060, RTX 4090, A10G, A100 o H100 pueden ejecutarlo con holgura.
- Cabe en GPUs de consumo: sí, incluidas RTX 3060, RTX 4060, RTX 4070 y RTX 4090, así como en portátiles con GPU dedicada de gama media.
- También puede ejecutarse en CPU, con mayor latencia, usando `transformers` o conversiones a `whisper.cpp` en formato GGUF.
- Opciones de despliegue: `transformers`, `whisper.cpp` (previa conversión a GGUF), Hugging Face Inference Endpoints (la etiqueta `endpoints_compatible` lo indica) y, con el formato adecuado, servidores compatibles con Whisper.
- Latencia y throughput: no se han publicado estimaciones en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LAfricaMobile/whisper-small-mandinka | 241.734.912 | Ventanas de 30 s (arquitectura Whisper) | Mandinka (según nombre; no confirmado en metadatos) | no disponible | Hugging Face, acceso restringido (gated) |
| openai/whisper-small | 244.000.000 (aprox.) | Ventanas de 30 s | Multilingüe (según card original) | no disponible en esta ficha | Público en Hugging Face |
| openai/whisper-medium | 769.000.000 (aprox.) | Ventanas de 30 s | Multilingüe | no disponible en esta ficha | Público en Hugging Face |
| Modelos ASR específicos para lenguas africanas (p. ej. ajustes en africanos/ML) | Variable | Variable | Variable | Variable | Variable; no se dispone de datos concretos para esta ficha |

No se dispone de evaluaciones comparativas cuantitativas entre estos modelos en mandinka a partir de la información proporcionada.

## Limitaciones y advertencias

- La licencia no está declarada en los metadatos; es necesario revisar los términos de acceso al aceptar el gate de Hugging Face antes de cualquier uso comercial.
- El acceso está restringido (gated): requiere aprobación previa y aceptación de condiciones.
- No se documentan idiomas oficialmente declarados en el Hub; la identificación de mandinka proviene únicamente del nombre del repositorio.
- Al ser un ajuste específico sobre un idioma con datos limitados, el riesgo de alucinación o de transcripción incorrecta en audio ruidoso, con acentos no representados o terminología técnica es elevado.
- No se han publicado métricas de calidad (WER, CER) ni evaluación sobre conjuntos de prueba, por lo que no es posible cuantificar su rendimiento.
- La arquitectura base Whisper procesa audio en ventanas de 30 segundos; la transcripción de grabaciones largas requiere segmentación y puede acumular errores en los bordes de los segmentos.
- No se documentan sesgos conocidos ni consideraciones de privacidad específicas; deben aplicarse las precauciones habituales en modelos ASR entrenados con datos de hablantes reales.
- El uso en producción debe ir precedido de una evaluación propia sobre audio del dominio objetivo, dado que no existe benchmark público de referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LAfricaMobile/whisper-small-mandinka
- Paper de referencia de Whisper: https://arxiv.org/abs/1910.09700
- Repositorio de transformers (librería indicada): https://github.com/huggingface/transformers
- Perfil del autor en Hugging Face: https://huggingface.co/LAfricaMobile
