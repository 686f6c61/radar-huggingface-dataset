# KittenML/kitten-asr-tiny

## Resumen

Kitten ASR Tiny es un modelo de reconocimiento automático del habla (ASR) desarrollado por KittenML que convierte audio en texto plano. Con 470.659.648 parámetros (aproximadamente 470 millones), se posiciona como una alternativa compacta para transcripción multilingüe, cubriendo nueve idiomas: inglés, español, alemán, italiano, francés, neerlandés, polaco, portugués y ruso. El checkpoint publicado es una versión preview que, según el autor, transcribe mejor en inglés.

El modelo se distribuye a través de la librería propia `kittenml`, que abstrae el preprocesamiento de audio (remuestreo a 16 kHz mono, división de grabaciones largas en puntos de silencio) y ofrece una API de transcripción simple, con detección de idioma y posibilidad de forzar el idioma. Además del checkpoint en precisión completa, el repositorio incluye pesos cuantizados en int8 (474 MB), int4 (251 MB) e int2 (134 MB), lo que facilita su despliegue en entornos con recursos limitados.

Su relevancia radica en la combinación de tamaño reducido, soporte multilingüe y opciones de cuantización agresiva (incluido un esquema int2 con codebooks de 2 bits para el 92,4% de los parámetros), junto con un backend vLLM para batching en GPU. Es una opción a considerar cuando se necesita transcripción local sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR, tag `kitten_asr`) |
| Parametros totales | 470.659.648 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (audio de entrada; segmentacion automatica de grabaciones largas) |
| Tipos de cuantizacion | int8 (474 MB), int4 (251 MB), int2 (134 MB); checkpoint full-precision |
| Idiomas soportados | en, es, de, it, fr, nl, pl, pt, ru |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 1,8 GB); builds cuantizados incluidos |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de la etiqueta `kitten_asr` y su naturaleza de modelo de reconocimiento automático del habla. No se especifican el tipo de encoder/decoder, el número de capas, la dimensionalidad de los embeddings ni el mecanismo de atención empleado. Tampoco se documentan el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO.

Sí se describe el pipeline de inferencia: el audio se remuestrea a 16 kHz mono y las grabaciones largas se dividen en puntos de baja energía (silencios) antes de la inferencia. El modelo admite entrada por rutas de fichero, URLs, tuplas `(waveform, sample_rate)` y listas de estos elementos para batching. La cuantización int2 emplea codebooks de 2 bits para el 92,4% de los parámetros y codebooks de 4 bits en capas de audio seleccionadas. En PyTorch los tres builds se expanden al cargar; en MLX se mantienen empaquetados int8 e int4 y se expande int2; vLLM requiere el checkpoint en precisión completa.

## Capacidades

- Transcripción de voz a texto en nueve idiomas (en, es, de, it, fr, nl, pl, pt, ru).
- Detección automática del idioma junto con la transcripción mediante `transcribe_detailed`.
- Forzado manual del idioma por lote o por elemento (`language="English"`).
- Procesamiento por lotes de múltiples audios en una sola llamada.
- Soporte de contexto adicional (`context`) por lote o por elemento.
- Manejo automático de grabaciones largas mediante segmentación en puntos de silencio.
- Entrada flexible: rutas de fichero, URLs, tuplas waveform/sample_rate o listas.
- Inferencia en CPU forzable con `device="cpu"`.
- Backend vLLM para batching en GPU (Linux + CUDA).
- Cuantización seleccionable en carga (int8, int4, int2).
- No se documentan capacidades de tool calling, agentes, visión ni audio de salida.

## Casos de uso

- Transcripción de reuniones y actas: el modelo procesa grabaciones largas dividiéndolas automáticamente en silencios, lo que permite transcribir sesiones de decenas de minutos sin preprocesamiento manual.
- Subtitulado de vídeo multilingüe: con detección automática de idioma y soporte de nueve lenguas, se puede generar una primera capa de subtítulos y revisar después; útil para canales con contenido en varios idiomas.
- Dictado y notas de voz en aplicaciones: el tamaño reducido (134 MB en int2) permite embeber el modelo en aplicaciones de escritorio o móviles con `device="cpu"` y sin conexión a servicios externos.
- Atención al cliente basada en voz: transcripción por lotes de llamadas grabadas para su análisis posterior (búsqueda, clasificación, cumplimiento), usando el backend vLLM para procesar colas de audio en GPU.
- Anonimización y moderación de contenido: transcripción de audio subido por usuarios para aplicar filtros de texto, con la ventaja de que todo el modelo reside en el repositorio y no requiere login ni llamadas a terceros.
- Investigación en ASR multilingüe de bajo coste: como baseline compacto de 470M parámetros con pesos cuantizados disponibles, sirve para comparar técnicas de cuantización (int8/int4/int2) en tareas de reconocimiento del habla.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en entornos con recursos limitados, desplegando el build int8 (474 MB) en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia orientativa por tamaño de pesos: int2 ~134 MB, int4 ~251 MB, int8 ~474 MB, full-precision ~1,8 GB; a ello hay que sumar memoria para activaciones y audio de entrada.
- GPU recomendadas: no se especifican. El backend vLLM requiere Linux con GPU CUDA; no se detallan modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de los pesos cuantizados, aunque el autor no lo confirma ni indica modelos concretos.
- Despliegue: librería `kittenml` (PyTorch por defecto, MLX para pesos empaquetados, vLLM para batching en GPU); ejecución en CPU con `device="cpu"`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos ASR, por lo que no es posible establecer una comparativa rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El checkpoint es una versión preview: el autor indica que transcribe mejor en inglés y que el resto de idiomas están soportados, pero sin garantías de calidad equivalente.
- No se ha publicado información sobre sesgos, datos de entrenamiento ni evaluación de robustez ante acentos, ruido o audio de baja calidad.
- Riesgo de alucinación: no documentado; en ASR es habitual que los modelos generen texto plausible en segmentos ininteligibles, pero no hay datos específicos para este modelo.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido. El autor ofrece soporte comercial por contacto, lo que sugiere condiciones que conviene verificar antes de producción.
- vLLM requiere el checkpoint en precisión completa y un entorno Linux con CUDA; no hay soporte documentado para otros backends de serving.
- La cuantización int2 usa codebooks de 2 bits para la mayoría de parámetros, lo que previsiblemente degrada la precisión respecto al checkpoint completo; no se publican métricas de dicha degradación.
- Dependencia de la librería propietaria `kittenml` para el uso documentado; no se detalla la API de bajo nivel ni la compatibilidad con frameworks estándar más allá de PyTorch/MLX/vLLM.
- El repositorio tiene 479 descargas y 5 likes en el momento de la consulta: comunidad pequeña, lo que limita el soporte y la validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KittenML/kitten-asr-tiny
- Código: https://github.com/KittenML/KittenTTS
- Guía ASR: https://github.com/KittenML/KittenTTS/blob/main/docs/kittenasr.md
- Discord: https://discord.com/invite/VJ86W4SURW
- Web: https://kittenml.com
- Soporte comercial: https://docs.google.com/forms/d/e/1FAIpQLSc49erSr7jmh3H2yeqH4oZyRRuXm0ROuQdOgWguTzx6SMdUnQ/viewform?usp=preview
- Correo de contacto: info@stellonlabs.com
