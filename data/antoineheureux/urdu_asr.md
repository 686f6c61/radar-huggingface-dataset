# antoineheureux/Urdu_ASR

## Resumen

Urdu_ASR es un modelo de reconocimiento automático del habla (ASR) monolingüe para urdu, desarrollado por el usuario antoineheureux y publicado en Hugging Face bajo licencia CC-BY-4.0. Se trata de un modelo híbrido CTC/Attention de arquitectura compacta (46,02 millones de parámetros, checkpoint de aproximadamente 200 MB) entrenado con el toolkit ESPnet 2, que transcribe audio en escritura perso-árabe. Su diseño está orientado específicamente a la transcripción de emisiones de radio y televisión pakistaníes, con degradación de datos aplicada al vuelo para simular condiciones reales de recepción (MP3, calidad telefónica, AAC y Opus de bajo bitrate).

El modelo resuelve un problema concreto: hacer consultable el contenido de emisiones radiofónicas mediante una cadena de procesamiento VAD → ASR → PostgreSQL que permite búsqueda por palabras clave y marcas temporales. Su tamaño reducido permite inferencia exclusivamente en CPU, lo que facilita el despliegue en entornos sin GPU. La receta de entrenamiento es estándar de ESPnet y la configuración se incluye en el repositorio, lo que facilita la reproducibilidad.

Con 25 descargas y 0 likes en el momento de la consulta, se trata de un modelo de nicho, orientado a investigación y a aplicaciones de transcripción de medios en urdu, no a un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder híbrido CTC/Attention (ESPnet 2); encoder Conformer de 12 bloques y decoder Transformer de 6 bloques |
| Parametros totales | 46.023.406 (46,02 M): encoder 33,46 M, decoder 11,53 M, cabeza CTC 1,03 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR; la ventana depende del chunking y del VAD externo) |
| Tipos de cuantizacion | Cuantización dinámica soportada en CPU (según la model card); no se detallan esquemas concretos |
| Idiomas soportados | Urdu (`ur`), escritura perso-árabe; monolingüe |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Checkpoint ESPnet (`valid.acc.ave_5best.pth`, ~200 MB); no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura híbrida CTC/Attention de ESPnet 2: un encoder Conformer de 12 bloques con dimensión oculta de 256, 4 cabezas de atención y dimensión feed-forward de 2048, acoplado a un decoder Transformer de 6 bloques. El frontend extrae 80 filtros Mel a 16 kHz y la segmentación en subpalabras usa BPE con 2.000 tokens. El decodificado es conjunto CTC/Attention con `ctc_weight=0.3` y beam size 10. El checkpoint publicado es la media de los 5 mejores checkpoints de validación (`valid.acc.ave_5best.pth`).

El inventario de datos de entrenamiento suma aproximadamente 202,89 horas de audio repartidas entre cuatro fuentes: AI4Bharat Rasa en configuración urdu (51,32 h), un corpus de habla en urdu (123,00 h, fuente exacta por precisar), Mozilla Common Voice urdu v27.0 (20,31 h) y un conjunto de benchmark de radio del dominio objetivo (8,26 h). La model card advierte que estas cifras corresponden a la duración acumulada de las cuatro fuentes y no exclusivamente al conjunto de entrenamiento. Destaca la degradación de datos aplicada al vuelo para reproducir condiciones reales de recepción radiofónica (MP3 para webradio, calidad telefónica, AAC y Opus de bajo bitrate), en lugar de entrenar solo con habla limpia.

## Capacidades

- Transcripción de voz a texto en urdu con salida en escritura perso-árabe.
- Robusto frente a audio degradado: radio, webradio MP3, calidad telefónica, AAC y Opus de bajo bitrate.
- Inferencia exclusivamente en CPU viable gracias a su tamaño compacto (~200 MB de checkpoint).
- Cuantización dinámica disponible para reducir huella en CPU.
- No soporta marcas temporales (se recomienda usar un VAD externo para audio de larga duración).
- No genera puntuación ni gestión de mayúsculas.
- No realiza identificación de idioma.
- No está diseñado para code-switching urdu-inglés: los términos en inglés se transcriben con las capacidades disponibles, sin garantía de ortografía.

## Casos de uso

- Transcripción de emisiones de radio pakistaníes: el modelo está entrenado con degradación que simula recepción radiofónica real, por lo que es adecuado para volcar audio de emisiones a texto consultable.
- Indexación y búsqueda de contenido radiofónico: integrado en una cadena VAD → ASR → PostgreSQL, permite búsqueda por palabras clave y marcas temporales en archivos de emisiones.
- Archivado de televisión y medios en urdu: transcripción de material audiovisual para generar subtítulos o índices de búsqueda en un idioma con pocos recursos ASR.
- Procesamiento en entornos sin GPU: su tamaño de 46 M de parámetros y ~200 MB permite desplegarlo en servidores CPU, Raspberry Pi o contenedores ligeros para tareas de transcripción por lotes.
- Investigación en ASR de bajos recursos: base reproducible (receta ESPnet incluida) para experimentos de fine-tuning o comparación con otros modelos de urdu.
- Transcripción de grabaciones telefónicas o de baja calidad: la degradación de entrenamiento con calidad telefónica lo hace apto para audio de call center o grabaciones de campo.
- Pipeline de monitoreo de medios: transcripción continua de canales de radio para detección de palabras clave o alertas en tiempo casi real con VAD externo.

## Benchmarks y rendimiento

La model card menciona métricas WER y CER y un benchmark de radio con 136 extractos de aproximadamente 10 segundos cada uno, pero no se han publicado los valores numéricos de esos resultados en la información disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en CPU el checkpoint ocupa ~200 MB y el modelo 46 M de parámetros, por lo que cabe holgadamente en memoria RAM de cualquier equipo moderno.
- GPU recomendadas: no aplica; cualquier GPU puede usarse, pero no es necesaria.
- Cabe en consumer GPU: sí, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: ESPnet 2 (`espnet2.bin.asr_inference.Speech2Text`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo ASR de ESPnet).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Urdu_ASR (antoineheureux) | 46,02 M | No disponible | WER/CER no publicados | CC-BY-4.0 | Hugging Face, ESPnet |
| Alternativas ASR en urdu | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo monolingüe en urdu; no soporta code-switching urdu-inglés de forma fiable.
- No genera puntuación ni mayúsculas, lo que limita su uso directo en subtitulado o publicación.
- No produce marcas temporales; requiere un VAD externo para segmentar audio largo.
- No realiza identificación de idioma.
- Riesgo de alucinación y errores de transcripción en audio muy degradado o con ruido no representado en el entrenamiento; no se publican métricas WER/CER para cuantificarlo.
- La fuente exacta del corpus de 123 h y la composición del conjunto `benchmark` no están completamente documentadas en la model card.
- Licencia CC-BY-4.0: permite uso comercial con atribución; verificar obligaciones de atribución en producción.
- El modelo tiene muy poca tracción (25 descargas, 0 likes) y no se han publicado resultados de benchmarks, por lo que su calidad real no está validada públicamente.
- La model card está redactada en francés y contiene secciones incompletas (por ejemplo, la descripción del benchmark radio se corta).

## Enlaces

- Hugging Face: https://huggingface.co/antoineheureux/Urdu_ASR
- ESPnet (toolkit): https://github.com/espnet/espnet
- AI4Bharat Rasa (dataset): https://huggingface.co/datasets/ai4bharat/Rasa
