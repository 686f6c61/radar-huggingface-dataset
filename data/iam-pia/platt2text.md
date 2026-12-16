# iam-pia/platt2text

## Resumen

platt2text es un modelo de reconocimiento automático del habla (ASR) desarrollado por iam-pia, obtenido mediante ajuste fino (fine-tuning) de openai/whisper-large-v3 para la transcripción de bajo alemán (Plattdeutsch, código ISO `nds`), una lengua regional de bajos recursos. El modelo hereda la arquitectura encoder-decoder transformer de Whisper large-v3, con 1.543.491.840 parámetros, y está orientado a convertir audio en texto en un dominio lingüístico donde los modelos ASR multilingües generalistas rinden de forma insuficiente por la escasez de datos de entrenamiento disponibles.

Su relevancia radica en que el bajo alemán cuenta con pocos recursos digitales y una comunidad de hablantes envejecida, por lo que disponer de un modelo ASR especializado y con licencia Apache 2.0 facilita proyectos de preservación lingüística, subtitulado y accesibilidad. El modelo se distribuye en formato safetensors bajo la librería transformers, con acceso restringido (gated) que requiere aceptar las condiciones en Hugging Face, y declara soporte para los idiomas `nds` y `de`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | 1.543.491.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper large-v3, segun el modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | nds (bajo aleman / Plattdeutsch), de (aleman) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-large-v3, un transformer encoder-decoder diseñado para ASR y traducción de voz. El encoder procesa espectrogramas log-Mel de ventanas de 30 segundos y el decoder genera tokens de texto de forma autorregresiva, con tokens especiales para control de idioma y tarea. El ajuste fino se ha realizado por iam-pia sobre el checkpoint base para especializarlo en bajo alemán, aunque la información disponible no detalla el volumen de datos de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de regularización o aumentado de datos.

No se dispone de información sobre innovaciones técnicas adicionales (decodificación especulativa, atención lineal, RLHF/DPO u otras) más allá de las propias del modelo base Whisper large-v3. Tampoco se especifica el procedimiento exacto de congelación de capas o el esquema de hiperparámetros empleado en el fine-tuning.

## Capacidades

- Transcripción de voz a texto en bajo alemán (`nds`) y alemán (`de`).
- Reconocimiento automático del habla sobre audio de hasta 30 segundos por ventana, con la posibilidad de encadenar ventanas para audios más largos mediante la lógica estándar de Whisper.
- Detección y control de idioma mediante los tokens especiales heredados de Whisper large-v3.
- Integración con la librería transformers mediante la pipeline `automatic-speech-recognition`.
- Compatibilidad con endpoints de inferencia (etiqueta `endpoints_compatible` en el Hub).
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Preservación lingüística del bajo alemán: transcripción de grabaciones de hablantes nativos, entrevistas orales y archivos históricos para construir corpus digitales en `nds`, aprovechando que el modelo está especializado en una lengua con escasos recursos ASR.
- Subtitulado de contenido audiovisual regional: generación automática de subtítulos en Plattdeutsch para vídeos de televisiones locales, archivos etnográficos o material educativo, con la ventaja de que el modelo cubre tanto `nds` como `de` para contenido mixto.
- Accesibilidad en servicios públicos: transcripción de atención al ciudadano o comunicados orales en regiones donde se habla bajo alemán, facilitando actas y registros textuales.
- Investigación en lingüística computacional: obtención de transcripciones base para estudios de fonética, variación dialectal o análisis de corpus en lenguas minoritarias, dado que el modelo está ajustado específicamente a `nds`.
- Archivado de patrimonio oral: digitalización de entrevistas y grabaciones de tradición oral con un modelo de licencia permisiva (Apache 2.0) que puede desplegarse en infraestructura propia sin restricciones comerciales.
- Integración en pipelines de transcripción multilingües: uso como componente especializado cuando el audio contiene segmentos en bajo alemán, combinándolo con otros modelos ASR para el resto de idiomas en un flujo de detección de idioma previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión fp16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y buffers; en la práctica se recomienda al menos 6-8 GB de VRAM para audio de 30 segundos.
- En cuantización int8 la huella de pesos baja a aproximadamente 1,5 GB, aunque el modelo no documenta oficialmente cuantizaciones soportadas.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue en producción con lotes; RTX 4090, RTX 3090 o RTX A6000 para inferencia de baja latencia en una sola GPU.
- Cabe en GPUs de consumo: sí, en tarjetas con 8 GB o más de VRAM (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070 y superiores) en fp16; en 4-6 GB sería necesario recurrir a cuantización o a ejecución parcial en CPU.
- Opciones de despliegue: transformers con pipeline `automatic-speech-recognition`, endpoints de Hugging Face (etiqueta `endpoints_compatible`), y servidores compatibles con Whisper como faster-whisper o WhisperX si se convierte el checkpoint; no se documenta soporte oficial para vLLM, llama.cpp u Ollama (orientados a modelos de texto).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| platt2text (iam-pia) | 1.543 M | Whisper large-v3 (ventanas de 30 s) | nds, de | Apache 2.0 | Gated en Hugging Face |
| openai/whisper-large-v3 | 1.550 M | Ventanas de 30 s | Multilingüe (99 idiomas) | MIT | Abierto en Hugging Face |
| openai/whisper-large-v3-turbo | 809 M | Ventanas de 30 s | Multilingüe | MIT | Abierto en Hugging Face |
| Modelos ASR específicos para bajo alemán | no disponible | no disponible | nds | no disponible | no disponible |

La comparativa se limita al modelo base y su variante turbo, ya que no se dispone de información sobre otros modelos ASR especializados en bajo alemán en la búsqueda realizada.

## Limitaciones y advertencias

- Riesgo de alucinación: como todo modelo Whisper, puede generar texto plausible en segmentos de silencio o ruido, especialmente en lenguas de bajos recursos donde el ajuste fino puede reforzar patrones espurios.
- Sesgos conocidos: no se documentan sesgos específicos, pero al entrenarse sobre datos limitados de bajo alemán puede presentar sesgo hacia determinadas variantes dialectales o hacia el alemán estándar en casos ambiguos.
- Limitaciones de contexto: la ventana nativa de Whisper es de 30 segundos por segmento; audios más largos requieren segmentación y pueden acumular errores en los límites.
- Cobertura de idiomas restringida a `nds` y `de`; el rendimiento en otros idiomas no está garantizado y probablemente sea degradado respecto al modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación con atribución, pero el acceso al repositorio está restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Caveat de producción: el modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica ausencia de validación comunitaria; se recomienda evaluar con datos propios antes de desplegarlo.
- No se documentan cuantizaciones oficiales ni recetas de despliegue optimizadas, lo que puede complicar la integración en infraestructuras de producción.

## Enlaces

- Hugging Face: https://huggingface.co/iam-pia/platt2text
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Repositorio de referencia de Whisper (OpenAI): https://github.com/openai/whisper
