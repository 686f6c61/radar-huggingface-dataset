# mradermacher/streaming-transcription-1-GGUF

## Resumen

Streaming-transcription-1-GGUF es la versión cuantizada en formato GGUF del modelo Trelis/streaming-transcription-1, un sistema de reconocimiento automático del habla (ASR) orientado a transcripción en streaming y en modo verbatim. El modelo original lo desarrolla Trelis y esta variante la publica mradermacher, un conocido mantenedor de cuantizaciones estáticas en GGUF para el ecosistema llama.cpp. Con 2.031.739.904 parámetros (aproximadamente 2.000 millones), se sitúa en la gama media de modelos de audio, lo que permite ejecución en hardware de consumo con cuantizaciones agresivas.

El modelo aborda la transcripción multilingüe en tiempo real, con soporte declarado para 20 idiomas (entre ellos español, inglés, alemán, francés, hindi, árabe, chino, japonés y coreano) y una etiqueta específica para hinglish (mezcla hindi-inglés). Su enfoque verbatim implica que transcribe literalmente lo dicho, incluyendo muletillas y disfluencias, lo que resulta relevante para tareas de subtitulado fiel, análisis de entrevistas o generación de actas.

La relevancia actual radica en la disponibilidad de cuantizaciones GGUF que van desde Q2_K (1,0 GB) hasta f16 (4,2 GB), lo que facilita el despliegue local en CPU o GPU modesta mediante llama.cpp u Ollama, sin depender de infraestructura en la nube. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de ASR basado en transformers, arquitectura concreta no especificada en la informacion proporcionada) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, ademas de mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | ar, de, el, en, es, fr, hi, id, it, ja, ko, nl, pl, pt, ru, sv, th, tr, vi, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Trelis/streaming-transcription-1 en la información proporcionada. Se trata de un modelo de la librería transformers etiquetado como automatic-speech-recognition y streaming-asr, con componentes multimodales (los ficheros mmproj indican la presencia de un proyector para entrada de audio). El tamaño de 2.000 millones de parámetros sugiere un encoder de audio acoplado a un decoder de texto, patrón habitual en modelos ASR tipo Whisper o similares, aunque no se confirma la arquitectura exacta.

Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card del cuantizador es puramente técnica sobre el proceso de cuantización estática (quantize_version 2, output_tensor_quantised 1, convert_type hf) y no incluye información sobre el entrenamiento del modelo original. La etiqueta "verbatim" y la mención explícita a hinglish sugieren un entrenamiento orientado a transcripción fiel y a code-switching hindi-inglés, pero no hay cifras publicadas.

## Capacidades

- Reconocimiento automático del habla (ASR) en 20 idiomas, incluyendo español, inglés, alemán, francés, portugués, ruso, árabe, chino, japonés, coreano, hindi, tailandés, vietnamita, turco, polaco, neerlandés, sueco, griego, indonesio e italiano.
- Transcripción en streaming, pensada para procesar audio de forma incremental en lugar de ficheros completos por lotes.
- Transcripción verbatim: reproduce literalmente lo pronunciado, incluyendo disfluencias y muletillas, en lugar de normalizar o limpiar el texto.
- Soporte de code-switching hindi-inglés (hinglish) según la etiqueta del modelo.
- Entrada de audio multimodal mediante el proyector mmproj incluido en el repositorio GGUF.
- Compatibilidad con endpoints (tag endpoints_compatible) y con el ecosistema transformers.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni generación de texto general; el modelo está especializado en ASR.

## Casos de uso

- Subtitulado en directo de reuniones y webinars: el modo streaming permite generar subtítulos incrementales con baja latencia, y la salida verbatim conserva fielmente las intervenciones de los ponentes en cualquiera de los 20 idiomas soportados.
- Actas y transcripciones de entrevistas: la transcripción literal facilita el análisis cualitativo posterior (investigación de mercado, periodismo, recursos humanos) sin perder matices del discurso original.
- Atención al cliente con análisis de llamadas: integrado en un pipeline de telefonía, el modelo puede transcribir conversaciones multilingües para su posterior clasificación, auditoría de calidad o generación de resúmenes.
- Accesibilidad para personas con discapacidad auditiva: despliegue local en un equipo de sobremesa con la cuantización Q4_K_M (1,4 GB) para generar subtítulos en tiempo real sin enviar audio a servicios externos.
- Transcripción de contenido audiovisual multilingüe: procesamiento de vídeos en varios idiomas para generar pistas de subtítulos, aprovechando la cobertura de 20 lenguas y la licencia Apache 2.0 para uso comercial.
- Investigación en lingüística computacional: análisis de hinglish y code-switching en corpus de habla real, gracias a la etiqueta específica del modelo para estas variedades.
- Despliegue en el borde (edge): al caber en cuantizaciones de 1,0 a 2,3 GB, puede ejecutarse en dispositivos con poca VRAM o incluso en CPU mediante llama.cpp, útil para grabadoras o asistentes de voz locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0 GB con Q2_K, 1,4 GB con Q4_K_M, 1,8 GB con Q6_K, 2,3 GB con Q8_0 y 4,2 GB con f16. Hay que sumar el proyector multimodal (0,5 GB para mmproj-Q8_0 o 0,7 GB para mmproj-f16).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para las cuantizaciones Q4 y superiores; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. Para f16 se recomienda al menos 6 GB de VRAM.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer actuales (GTX 1650 en adelante con 4 GB o más), e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers. El tag endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Al ser un modelo de 2.000 millones de parámetros, se espera un throughput alto en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia cualitativa, se puede comparar con otros modelos ASR multilingües de tamaño similar (por ejemplo, variantes de Whisper small/medium), pero no se dispone de cifras verificables para esta ficha.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| streaming-transcription-1-GGUF | 2.031.739.904 | no disponible | 20 | apache-2.0 | GGUF |
| Whisper small (referencia) | no disponible en esta ficha | no disponible | multilingue | MIT | safetensors, GGUF |
| Whisper medium (referencia) | no disponible en esta ficha | no disponible | multilingue | MIT | safetensors, GGUF |

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo; al ser un sistema ASR multilingüe, es probable que presente diferencias de precisión entre idiomas y variedades dialectales, pero no hay evidencia documentada en la información disponible.
- Riesgo de alucinación: los modelos ASR pueden generar texto inventado en segmentos con ruido, silencios o audio de baja calidad; no se dispone de tasas de error publicadas.
- Limitaciones de contexto: no se especifica la ventana de contexto ni la duración máxima de audio procesable por segmento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de Trelis y esta variante es una cuantización de mradermacher; conviene verificar la model card original para cualquier restricción adicional.
- El modo verbatim puede producir transcripciones con muletillas y disfluencias que no son adecuadas para todos los casos de uso (por ejemplo, subtítulos para lectura).
- La cuantización Q2_K y Q3_K_M pueden degradar la calidad de transcripción; se recomienda Q4_K_M o superior para producción.
- No se documentan capacidades de diarización de hablantes ni de detección de idioma automática.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/streaming-transcription-1-GGUF
- Modelo base: https://huggingface.co/Trelis/streaming-transcription-1
- Página de descargas del cuantizador: https://hf.tst.eu/model#streaming-transcription-1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de comparación de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- GitHub del cuantizador: https://github.com/mradermacher
