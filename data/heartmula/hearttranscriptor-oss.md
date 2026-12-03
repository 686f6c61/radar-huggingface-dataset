# HeartMuLa/HeartTranscriptor-oss

## Resumen

HeartTranscriptor-oss es un modelo de reconocimiento automático del habla (ASR) especializado en la transcripción de letras de canciones, desarrollado por MuLa Labs como parte de la familia de modelos musicales HeartMuLa. A diferencia de los sistemas ASR convencionales, orientados a voz hablada, este modelo está diseñado para operar sobre audio musical, donde la presencia de instrumentación, reverberación y efectos vocales complica la transcripción. El modelo resuelve el problema de extraer la letra cantada de una pista de audio, una tarea relevante para catalogación musical, generación de subtítulos sincronizados, karaoke automatizado y análisis de contenido musical a gran escala.

Arquitectura y tamaño: se trata de un modelo basado en Whisper (según los tags del repositorio) con 763.857.920 parámetros totales (aproximadamente 764 millones), lo que lo sitúa en la gama de los modelos Whisper de tamaño medio-grande. El repositorio ocupa 3,1 GB en formato safetensors. Soporta cinco idiomas: chino, inglés, japonés, coreano y español. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales significativas.

Su relevancia actual radica en que cubre un nicho poco atendido por los ASR generalistas: la transcripción de letras cantadas en múltiples idiomas con un modelo abierto y de tamaño moderado, desplegable en hardware asequible. Forma parte de un ecosistema más amplio (HeartMuLa-oss-3B para generación musical y HeartCodec-oss para codificación de audio) que busca ofrecer una base abierta para tareas de música con IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR) |
| Parametros totales | 763.857.920 (~764 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en, ja, ko, es |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Whisper, un transformer encoder-decoder diseñado originalmente por OpenAI para reconocimiento de voz multilingüe. Whisper procesa espectrogramas Mel como entrada y genera tokens de texto de forma autorregresiva, con capacidad multilingüe integrada mediante tokens de idioma. El tamaño de 764 millones de parámetros corresponde a la variante "medium" de la familia Whisper, lo que equilibra calidad y coste computacional.

No se dispone en la información proporcionada de detalles sobre el volumen de datos de entrenamiento, la composición del dataset (proporción de audio musical frente a voz, presencia de etiquetas de letras, técnicas de aumento de datos), ni sobre si se aplicaron fases de ajuste fino supervisado, RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la adaptación del modelo base a dominio musical. El paper asociado (arXiv:2601.10547) es la fuente indicada para obtener estos detalles.

## Capacidades

- Transcripción automática de voz cantada (letras de canciones) sobre audio musical.
- Soporte multilingüe en cinco idiomas: chino, inglés, japonés, coreano y español.
- Reconocimiento de habla convencional, dado que hereda la arquitectura Whisper.
- Generación de transcripciones con marcas temporales a nivel de segmento (capacidad estándar de Whisper; no confirmada explícitamente en la model card).
- Integración en pipelines de audio mediante la librería heartlib del proyecto.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento extendido (thinking mode).
- No se documentan capacidades de visión ni de audio más allá de la transcripción.

## Casos de uso

- Generación de letras sincronizadas para karaoke: el modelo transcribe la letra cantada de una pista y, combinado con marcas temporales, permite alinear el texto con la reproducción para sistemas de karaoke o letras animadas.
- Catalogación y búsqueda musical: transcribir automáticamente las letras de un catálogo permite indexar canciones por contenido textual, habilitando búsquedas por fragmentos de letra en plataformas de streaming o archivos musicales.
- Subtitulado de vídeos musicales: generar subtítulos para directos, videoclips o conciertos grabados en cualquiera de los cinco idiomas soportados, reduciendo el trabajo manual de transcripción.
- Análisis de contenido y moderación: detectar lenguaje sensible o temáticas en letras de canciones a escala para plataformas que necesitan clasificar contenido musical.
- Investigación musicológica y de lingüística: estudiar patrones de pronunciación cantada, variaciones dialectales o diferencias entre idiomas en corpus musicales amplios.
- Preprocesado para generación musical: alimentar pipelines de modelos como HeartMuLa-oss-3B con transcripciones de referencia para tareas de cover, remix o edición de pasajes vocales.
- Accesibilidad: generar transcripciones de canciones para personas con discapacidad auditiva en aplicaciones de música y entretenimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): en torno a 3 GB solo para pesos, más memoria para activaciones y buffers de audio; se recomienda al menos 6-8 GB para operar con comodidad.
- En fp16/bf16, los pesos ocupan aproximadamente 1,5 GB, lo que permite inferencia en GPU de consumo con 4 GB o más.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) para fp16; A100 o H100 no son necesarias para este tamaño, aunque aceleran el procesamiento por lotes.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060/4060/4070/4090 y equivalentes.
- Opciones de despliegue: la model card remite a la librería heartlib para despliegue local; al estar basado en Whisper, es compatible con ecosistemas habituales de ASR como transformers, faster-whisper o vLLM (compatibilidad no confirmada explícitamente en la información disponible).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| HeartTranscriptor-oss | ~764 M | no disponible | zh, en, ja, ko, es | Apache 2.0 | ASR musical (letras) |
| Whisper medium (OpenAI) | 769 M | 30 s de audio por ventana | multilingüe (~99) | MIT | ASR generalista |
| Whisper large-v3 (OpenAI) | 1550 M | 30 s de audio por ventana | multilingüe (~99) | MIT | ASR generalista |

La comparación con Whisper medium es la más directa por tamaño y arquitectura: HeartTranscriptor-oss adapta ese tamaño al dominio musical con menos idiomas soportados. Frente a Whisper large-v3, ofrece la mitad de parámetros a costa de menor cobertura lingüística. No se dispone de datos de rendimiento comparativo publicados en la información disponible.

## Limitaciones y advertencias

- No se han documentado sesgos específicos del modelo; al derivar de Whisper, puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: los modelos tipo Whisper pueden generar texto plausible que no corresponde al audio, especialmente con música instrumental, coros densos o pasajes ininteligibles.
- Cobertura lingüística limitada a cinco idiomas (zh, en, ja, ko, es); otros idiomas no están soportados oficialmente.
- El rendimiento sobre audio musical con fuerte instrumentación, voces procesadas o mezclas complejas puede degradarse respecto a voz limpia; no se documentan métricas al respecto.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el paper y la documentación del proyecto para condiciones adicionales del ecosistema HeartMuLa.
- No se documentan límites de longitud de audio por inferencia; se desconoce si hereda la ventana de 30 segundos de Whisper o si admite audio más largo.
- Para producción, conviene validar la calidad de transcripción en el dominio concreto (género musical, calidad de grabación) antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/HeartMuLa/HeartTranscriptor-oss
- Repositorio GitHub: https://github.com/HeartMuLa/heartlib
- Paper: https://arxiv.org/abs/2601.10547
- Web oficial: https://heartmula.com
- Demo: https://heartmula.github.io/
- Modelo relacionado HeartMuLa-oss-3B: https://huggingface.co/HeartMuLa/HeartMuLa-oss-3B
- Modelo relacionado HeartCodec-oss: https://huggingface.co/HeartMuLa/HeartCodec-oss
