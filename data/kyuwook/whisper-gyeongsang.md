# kyuwook/whisper-gyeongsang

## Resumen

Whisper Gyeongsang es un modelo de reconocimiento automático del habla (ASR) desarrollado por el usuario de Hugging Face kyuwook, consistente en un ajuste fino de `openai/whisper-large-v3-turbo` sobre habla de personas mayores de la región de Gyeongsang (Corea del Sur). Resuelve un problema concreto: la transcripción de dialecto gyeongsang hablado por personas de edad avanzada, un caso donde el Whisper original comete numerosos errores. El modelo no transcribe el dialecto de forma fonética, sino que lo convierte a ortografía estándar del coreano.

El ajuste se realizó con 10.000 enunciados de unos 30 segundos como máximo, mezclando lectura en voz alta y respuestas a preguntas, con el doble de peso para hablantes de 80 o más años. Según la model card, la precisión de caracteres pasa del 77,95 % al 83,80 % en un conjunto de 2.523 conversaciones de 1.272 hablantes de Gyeongsang, y del 79,55 % al 83,69 % en una muestra independiente de 300 conversaciones de 279 hablantes no vistos durante el entrenamiento.

Es relevante ahora porque el modelo está publicado bajo licencia MIT, con pesos en safetensors y compatibilidad con la librería `transformers`, y porque aborda un nicho poco cubierto: ASR para dialectos coreanos y población mayor, con utilidad directa en aplicaciones de atención sanitaria, administrativa y de accesibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) ajustado desde `openai/whisper-large-v3-turbo` |
| Parametros totales | 808.878.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper large-v3-turbo procesa ventanas de audio de hasta 30 segundos; el dato de ventana de contexto en tokens no se indica) |
| Tipos de cuantizacion | no disponible (los pesos publicados son safetensors en precisión de entrenamiento; no se listan variantes cuantizadas) |
| Idiomas soportados | coreano (`ko`) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder de tipo Whisper con 808.878.080 parámetros. El ajuste se realizó con LoRA (r=32, alpha=64) sobre 10.000 enunciados de hasta 30 segundos, mezclando al 50 % lectura en voz alta y respuestas a preguntas, con doble peso para hablantes de 80 años o más. Posteriormente, los adaptadores LoRA se fusionaron con el modelo base. La model card no indica el número total de tokens de audio ni detalles sobre datos de RLHF o DPO.

Los datos de entrenamiento proceden del conjunto «중·노년층 한국어 방언 데이터(강원도, 경상도)» (datos de dialecto coreano de personas de mediana y avanzada edad, Gangwon y Gyeongsang) de AI-Hub, un proyecto de la agencia NIA de Corea del Sur. El modelo no incluye en el repositorio audio, transcripciones ni información de hablantes. Como innovación técnica destacable, la model card indica que el modelo incorpora por defecto una configuración que evita la repetición de texto, y que el ajuste está orientado a producir ortografía estándar en lugar de transcripción fonética del dialecto.

## Capacidades

- Reconocimiento automático del habla en coreano, específicamente en dialecto gyeongsang hablado por personas de mediana y avanzada edad.
- Normalización a ortografía estándar del coreano: no transcribe el dialecto tal como suena, sino que lo convierte a la forma estándar.
- Manejo de conversaciones de dos hablantes con turnos de 2 a 30 segundos por enunciado.
- Configuración incorporada para prevenir repeticiones («no_repeat_ngram_size=6» según la metodología descrita).
- Compatibilidad con el pipeline `automatic-speech-recognition` de `transformers`.
- No se documentan capacidades de tool calling, agentes, visión, audio más allá de la transcripción, ni razonamiento multi-paso.

## Casos de uso

- Transcripción de entrevistas y encuestas a población mayor en Gyeongsang: el modelo convierte el habla dialectal en texto estándar legible, lo que facilita el análisis posterior y la codificación de respuestas en estudios sociológicos o de salud pública.
- Documentación clínica asistida: en consultas con pacientes mayores de Gyeongsang, el modelo puede transcribir la conversación a coreano estándar para su incorporación a la historia clínica, siempre con revisión humana de números y negaciones.
- Atención administrativa y telefónica: transcripción de llamadas de ciudadanos mayores a servicios públicos o de atención al cliente, con salida en ortografía estándar para su clasificación y enrutado.
- Accesibilidad y subtitulado: generación de subtítulos en coreano estándar para vídeos, audios o contenidos donde participen hablantes mayores de Gyeongsang.
- Investigación lingüística y dialectológica: obtención de transcripciones normalizadas que permitan comparar el dialecto con la forma estándar, complementando la herramienta `saturi-gyeongsang` del mismo autor.
- Sistemas de dictado para personas mayores: integración en aplicaciones de escritura por voz que necesiten reconocer habla dialectal de usuarios de edad avanzada y devolver texto estándar.
- Archivado y búsqueda de contenido audiovisual: indexación de grabaciones en dialecto gyeongsang mediante transcripciones en coreano estándar que permitan búsquedas por texto.

## Benchmarks y rendimiento

| Metrica | Whisper original | Whisper Gyeongsang |
|---|---:|---:|
| Precisión de caracteres (conjunto de 2.523 conversaciones, 1.272 hablantes) | 77,95 % | 83,80 % |
| Precisión de caracteres en hablantes de 80 años o más | 75,7 % | 80,6 % |
| Frases con negación no detectada (de 1.074) | 135 | 112 |
| Frases con negación inexistente generada (de 1.449) | 48 | 44 |
| Frases con números no detectados (de 278) | 65 | 53 |
| Precisión de caracteres en muestra de 300 conversaciones de 279 hablantes no vistos (ambos con `no_repeat_ngram_size=6`) | 79,55 % | 83,69 % |

Notas metodológicas de la model card: la referencia es ortografía estándar; se comparan caracteres sin espacios ni puntuación y no se evalúa el significado por parte de personas. El Whisper original de la tabla principal se midió sin configuración anti-repetición; con esa configuración desactivada, el Whisper original obtenía 78,27 % en la muestra de 300 conversaciones. La diferencia en esa muestra tiene un intervalo de confianza del 95 % por hablante de 3,2 a 5,1 puntos porcentuales. Los conteos de negaciones y números son automáticos y pueden no coincidir con el número de cambios de significado reales. Al tratarse de materiales de prueba reutilizados, los resultados en datos nuevos pueden variar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 808.878.080 parámetros, los pesos en fp16 ocupan aproximadamente 1,6 GB, por lo que la inferencia requiere varios GB adicionales para activaciones y buffers de audio.
- GPU recomendadas: no disponible en la model card; por tamaño, cabría en GPU de consumo con al menos 4-6 GB de VRAM en fp16, aunque el dato no está confirmado por el autor.
- Cabe en GPU de consumo: previsiblemente sí, en tarjetas con suficiente VRAM para fp16, pero el autor no publica requisitos concretos.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`, con `dtype=torch.float16` en el ejemplo de la model card). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento en el conjunto de prueba | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper Gyeongsang | 808.878.080 | ventanas de hasta 30 s (según la base) | 83,80 % de precisión de caracteres en hablantes de Gyeongsang | MIT | Hugging Face (`kyuwook/whisper-gyeongsang`) |
| `openai/whisper-large-v3-turbo` | no disponible en la información | ventanas de hasta 30 s | 77,95 % en el mismo conjunto | MIT | Hugging Face |
| `saturi-gyeongsang` (mismo autor) | no disponible | no aplica (herramienta de texto) | no disponible | no disponible | Hugging Face (`kyuwook/saturi-gyeongsang`) |

No se dispone de datos de otros modelos de ASR para dialecto coreano en la información proporcionada.

## Limitaciones y advertencias

- Alucinación en silencio o ruido: la model card advierte de que el modelo genera texto inexistente ante sonido silencioso o ruidoso; en 20 pruebas de silencio y ruido, las 20 produjeron texto. El Whisper original presenta el mismo comportamiento. Se recomienda recortar únicamente los segmentos con voz.
- Errores en números y negaciones: no detectó números en el 19 % de las frases que los contenían y negaciones como «안» o «못» en el 10 %. En contextos de medicación, atención médica, finanzas o denuncias es obligatoria la verificación humana con el audio original.
- No transcribe dialecto de forma fonética: convierte el dialecto a ortografía estándar; no sirve para obtener una transcripción fonética del habla dialectal.
- Cobertura limitada: no se evaluó con hablantes de otras regiones, hablantes jóvenes ni otros idiomas, y el rendimiento en esos casos puede ser inferior al del Whisper original.
- Fugas de datos no descartadas: la comprobación de que no se reproducen frases de entrenamiento se hizo solo con 20 pruebas de silencio y ruido, con 0 coincidencias; el autor indica que esto no demuestra que no existan fugas.
- Evaluación parcial: la precisión de caracteres no mide el significado; los conteos de negaciones y números son automáticos; los datos de prueba se reutilizaron, por lo que el rendimiento en datos nuevos puede diferir.
- Atribución obligatoria de la fuente de datos: la model card pide citar AI-Hub (NIA) en los resultados que se generen con el modelo.
- Licencia MIT para el modelo, pero las condiciones de uso del conjunto de datos de AI-Hub deben respetarse por separado.
- Repositorio con 0 descargas en el momento de la consulta y sin resultados de benchmarks externos publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kyuwook/whisper-gyeongsang
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Herramienta complementaria del autor: https://huggingface.co/kyuwook/saturi-gyeongsang
- Fuente de datos AI-Hub: https://www.aihub.or.kr
- ffmpeg (requerido para leer audio): https://ffmpeg.org
