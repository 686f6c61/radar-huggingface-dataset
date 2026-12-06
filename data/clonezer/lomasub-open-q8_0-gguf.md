# clonezer/lomasub-open-Q8_0-GGUF

## Resumen

`clonezer/lomasub-open-Q8_0-GGUF` es una cuantización Q8_0 del modelo de reconocimiento de voz en tailandés `lomasub/lomasub-open`, un sistema de transcripción de 166 millones de parámetros con arquitectura derivada de Whisper-small (encoder de Whisper-small y decoder de 4 capas). El modelo original lo desarrolla el autor lomasub; este repositorio, publicado por clonezer, únicamente cambia la precisión de los pesos para empaquetarlos en formato GGUF compatible con el runtime transcribe-cpp y la aplicación de escritorio Handy.

La relevancia de esta ficha es doble: por un lado documenta un modelo de ASR específico para tailandés, un idioma con menor cobertura que el inglés en el ecosistema de reconocimiento de voz; por otro, muestra un caso de cuantización Q8_0 que, según el autor del repositorio, reproduce exactamente las transcripciones del modelo BF16 en un conjunto de 200 clips reales, reduciendo el tamaño de 338 MB a 185 MB.

El modelo se distribuye bajo licencia Apache-2.0 y está pensado para dictado y transcripción en tailandés, no para uso general multilingüe. Conviene señalar que el repositorio tiene cero descargas y cero likes en el momento de la consulta, y que los datos de benchmarks provienen de la model card del autor, no de una evaluación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper-small (encoder de Whisper-small con decoder de 4 capas), formato transcribe-cpp `stt.*` GGUF con `general.architecture = whisper` |
| Parametros totales | 166.149.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper-small; no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | Q8_0 (este repo); el autor menciona Q6_K y Q4_K no publicados; BF16 en el modelo base |
| Idiomas soportados | tailandes (th) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (layout transcribe-cpp `stt.*`; no compatible con whisper.cpp `ggml-*.bin`) |

## Arquitectura y entrenamiento

El modelo es un sistema de reconocimiento automático del habla basado en la arquitectura Whisper, con un encoder de tamaño Whisper-small y un decoder reducido a 4 capas. El repositorio cuantizado mantiene intacta toda la metadata del GGUF BF16 original: tokenizer, frontend mel y configuración de generación. Solo se cuantizan a Q8_0 las matrices de pesos 2-D en BF16 (113 tensores, incluido el embedding de tokens atado), mediante `ggml_quantize_chunk` de ggml. Las normas, sesgos, embeddings posicionales y el banco de filtros mel permanecen en F32, y el stem convolucional se mantiene en F16.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card del repositorio cuantizado no detalla el proceso de entrenamiento del modelo base; únicamente indica que se trata de un modelo de reconocimiento de voz en tailandés. La innovación técnica destacable de este repositorio concreto es la cuantización selectiva: preservar en mayor precisión las capas sensibles (normas, sesgos, embeddings posicionales y frontend mel) y cuantizar solo las matrices de pesos, lo que según el autor permite mantener la calidad de transcripción.

## Capacidades

- Reconocimiento automático del habla (ASR) en tailandés, orientado a dictado y transcripción de audio.
- Manejo de tailandés conversacional con cambio de código a inglés (code-switching), según el conjunto de prueba del autor.
- Transcripción de audio a texto mediante el runtime transcribe-cpp y la aplicación Handy.
- No se documentan capacidades de generación de texto, razonamiento, código o matemáticas: es un modelo especializado en ASR.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión ni audio más allá del propio ASR.
- No se documenta modo thinking ni capacidades multimodales adicionales.

## Casos de uso

- Dictado de escritorio en tailandés: integrado en Handy, el modelo permite transcribir voz a texto en tiempo real o por lotes en macOS (y potencialmente otras plataformas compatibles con transcribe-cpp), aprovechando su tamaño reducido de 185 MB.
- Transcripción de reuniones y notas de voz en tailandés: el modelo puede procesar clips de audio conversacional y generar transcripciones, adecuado para equipos que trabajan en tailandés y necesitan actas automatizadas.
- Subtitulado de contenido audiovisual en tailandés: dado su rendimiento reportado en conjuntos como FLEURS y GigaSpeech2, puede emplearse para generar subtítulos preliminares que luego se revisan manualmente.
- Aplicaciones móviles o embebidas de ASR: el tamaño de 185 MB y la cuantización Q8_0 facilitan el despliegue en dispositivos con recursos limitados, siempre que exista un runtime compatible con el formato transcribe-cpp.
- Investigación en ASR de bajos recursos: sirve como punto de partida o baseline para experimentos con tailandés, al ser un modelo pequeño y con licencia permisiva Apache-2.0.
- Preprocesamiento de datos de voz: transcripción masiva de corpus de audio en tailandés para construir datasets de texto o para análisis de contenido, con la ventaja de que Q8_0 mantiene la calidad del BF16 según el autor.
- Integración en pipelines de accesibilidad: conversión de voz a texto para personas con discapacidad auditiva en contextos de habla tailandesa, desplegable en entornos de escritorio.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del autor del repositorio cuantizado y del modelo base. No se han publicado resultados independientes en la información disponible.

| Benchmark | Modelo | Resultado |
|---|---|---|
| TVSpeech (CER) | lomasub-open (BF16, referencia upstream) | 3,60 % |
| GigaSpeech2 (CER) | lomasub-open (BF16, referencia upstream) | 6,00 % |
| FLEURS (CER) | lomasub-open (BF16, referencia upstream) | 2,51 % |
| CER vs BF16 (200 clips, tailandes conversacional) | Q8_0 (este repo) | 0,00 % |
| Transcripciones idénticas vs BF16 | Q8_0 (este repo) | 200 / 200 |
| CER vs BF16 (200 clips) | Q6_K (no publicado) | 0,32 % |
| Transcripciones idénticas vs BF16 | Q6_K (no publicado) | 195 / 200 |
| CER vs BF16 (200 clips) | Q4_K (no publicado) | 1,55 % |
| Transcripciones idénticas vs BF16 | Q4_K (no publicado) | 179 / 200 |

El autor indica que, al ser idénticas las transcripciones de Q8_0 y BF16 en su conjunto de prueba, los números upstream de CER deberían mantenerse, y que la velocidad en GPU del M4 fue la misma que con BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo GGUF ocupa 185 MB, por lo que la huella de memoria es muy reducida y apta para entornos con poca VRAM.
- GPU recomendadas: no se especifican; el autor probó la inferencia con Metal en un Apple M4. Cualquier GPU con soporte del runtime transcribe-cpp debería ser suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo moderna e incluso en hardware integrado, dado el tamaño del modelo y del archivo.
- Opciones de despliegue: runtime transcribe-cpp y la aplicación Handy (macOS: `~/Library/Application Support/com.pais.handy/models/`). No es compatible con whisper.cpp (`ggml-*.bin`); para whisper.cpp el autor remite a `ggml-lomasub-open-q4_0.bin` del repositorio upstream.
- Latencia y throughput: no se proporcionan cifras concretas; el autor indica que la velocidad en la GPU del M4 fue la misma que con BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| lomasub-open Q8_0 (este repo) | 166 M | no disponible | tailandes | Apache-2.0 | GGUF (transcribe-cpp) | Cuantizacion Q8_0, 185 MB, CER 0,00 % vs BF16 en prueba del autor |
| lomasub-open BF16 (upstream) | 166 M | no disponible | tailandes | Apache-2.0 | BF16 / GGUF | Referencia de calidad, 338 MB |
| Whisper-small (OpenAI) | 244 M | ventana de audio de 30 s (arquitectura Whisper) | multilingue | MIT (pesos) | multiples | Modelo general multilingue; no especifico de tailandes |
| whisper.cpp `ggml-lomasub-open-q4_0.bin` | 166 M | no disponible | tailandes | Apache-2.0 | ggml (whisper.cpp) | Variante para whisper.cpp del mismo modelo base |

No se dispone de comparaciones de rendimiento directas entre estos modelos en la información proporcionada. La comparativa se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en tailandés; no está pensado para otros idiomas y su rendimiento fuera del tailandés no está documentado.
- Riesgo de alucinación y errores de transcripción inherente a los sistemas ASR, especialmente en audio con ruido, acentos o cambio de código; el CER reportado en GigaSpeech2 (6,00 %) indica margen de error apreciable.
- Los benchmarks proceden de la model card del autor y no de una evaluación independiente; deben interpretarse con cautela.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que limita la evidencia de uso en producción.
- El formato GGUF es específico del layout transcribe-cpp y no es compatible con whisper.cpp; usar el archivo equivocado con whisper.cpp no funcionará.
- No se documentan sesgos específicos, pero al ser un modelo entrenado principalmente en tailandés puede reflejar sesgos del corpus de entrenamiento, del cual no se dispone información.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar el archivo LICENSE y mantener la atribución al autor original lomasub.
- La cuantización Q8_0 preserva la calidad según el autor, pero los resultados de Q6_K y Q4_K muestran degradación creciente; para entornos con restricciones de memoria, evaluar el impacto antes de usar cuantizaciones menores.
- No se especifica la longitud máxima de audio procesable ni el contexto, dato relevante para planificar pipelines de transcripción de archivos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/clonezer/lomasub-open-Q8_0-GGUF
- Modelo base: https://huggingface.co/lomasub/lomasub-open
- Handy (aplicación de escritorio): https://handy.computer
- Runtime transcribe-cpp: no disponible en la información proporcionada
- Paper o blog del modelo base: no disponible en la información proporcionada
- Repositorio upstream con `ggml-lomasub-open-q4_0.bin`: https://huggingface.co/lomasub/lomasub-open
