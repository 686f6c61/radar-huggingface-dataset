# MUC-HeTong/HeTong-Omni-ASR-300M

## Resumen

HeTong-Omni-ASR-300M es un modelo de reconocimiento automático del habla (ASR) multilingüe desarrollado por el equipo MUC-HeTong, presentado como parte de la familia de modelos HeTong. El modelo emplea una arquitectura encoder-decoder que combina un codificador de voz Wav2Vec2 con un decodificador de estilo Llama, siguiendo el diseño del modelo Meta Omnilingual ASR. Está pensado para transcribir audio multilingüe y, por su nombre y configuración, se orienta a cubrir un espectro amplio de idiomas, incluyendo lenguas de bajos recursos.

El modelo opera sobre audio muestreado a 16 kHz y reutiliza el tokenizador original de facebook/omniASR-LLM-300M. Los pesos se distribuyen en un único fichero `model_consolidated.pt` y el repositorio ocupa 6,5 GB, lo que sugiere pesos en precisión completa (probablemente fp32) para un modelo de aproximadamente 300 millones de parámetros. Su relevancia radica en ofrecer una alternativa abierta y reproducible sobre la arquitectura de Meta Omnilingual ASR, con código de entrenamiento, inferencia y evaluación publicado.

La información pública disponible es escasa: la model card no detalla la licencia, los idiomas exactos soportados ni resultados de benchmarks. El modelo acumula un número muy bajo de descargas (36) y ningún "like", lo que indica que se trata de una publicación reciente y de nicho, orientada a investigadores que trabajan en ASR multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder Wav2Vec2 (codificador de voz) + Llama (decodificador de texto) |
| Parametros totales | Aproximadamente 300M (según el nombre del modelo; cifra exacta no disponible) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos distribuidos en `model_consolidated.pt`, presumiblemente fp32) |
| Idiomas soportados | Multilingüe según la model card; lista concreta no disponible |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`model_consolidated.pt`) |
| Frecuencia de muestreo de audio | 16 kHz |
| Tokenizador | `omniASR_tokenizer.model` (heredado de facebook/omniASR-LLM-300M) |
| Tamano del repositorio | 6,5 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Meta Omnilingual ASR: un codificador Wav2Vec2 que procesa la señal de audio a 16 kHz y genera representaciones latentes, acoplado a un decodificador de estilo Llama que produce la transcripción token a token. Esta combinación encoder-decoder permite aprovechar la robustez de Wav2Vec2 en la extracción de características acústicas y la capacidad generativa de un transformer tipo Llama para la decodificación de texto. El tokenizador es el mismo que el del modelo upstream facebook/omniASR-LLM-300M, lo que facilita la compatibilidad con el ecosistema Omnilingual ASR.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, el número de horas de audio ni si se aplicaron técnicas de ajuste como RLHF o DPO. El repositorio de GitHub asociado proporciona el lanzador de entrenamiento (`train.py`), el script de inferencia (`inference.py`), la evaluación por lotes (`evaluate.py`) y el cálculo de WER/CER (`score_asr.py`), lo que permite reproducir el pipeline, pero la model card no documenta los detalles del corpus utilizado.

## Capacidades

- Reconocimiento automático del habla multilingüe sobre audio a 16 kHz.
- Transcripción de voz a texto con tokenizador compartido con el ecosistema Omnilingual ASR.
- Soporte de selección de idioma mediante parámetro (`--lang`, por ejemplo `bod_Tibt` para tibetano), lo que sugiere cobertura de lenguas de bajos recursos.
- Evaluación cuantitativa mediante WER y CER incluida en el repositorio de código.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio de salida ni modo de razonamiento explícito.
- Capacidades multilingües: declaradas de forma genérica; la lista concreta de idiomas no está disponible.

## Casos de uso

- Transcripción de reuniones y entrevistas multilingües: el modelo puede convertir audio de 16 kHz en texto para actas automáticas, aprovechando su naturaleza multilingüe para entornos con varios idiomas.
- Subtitulado automático de vídeo y pódcasts: integrable en pipelines de postproducción para generar subtítulos en lenguas cubiertas por el tokenizador Omnilingual ASR.
- Investigación en lenguas de bajos recursos: el soporte de códigos como `bod_Tibt` y la disponibilidad de scripts de entrenamiento permiten ajustar el modelo a idiomas con pocos datos.
- Archivado y búsqueda de material audiovisual: transcripción masiva por lotes mediante `evaluate.py` para indexar grabaciones y habilitar búsqueda por texto.
- Atención al cliente por voz: transcripción de llamadas para análisis de calidad y generación de resúmenes, siempre que se valide la latencia en producción.
- Evaluación comparativa de ASR: uso del repositorio como referencia reproducible para medir WER/CER frente a otros sistemas en un mismo corpus.
- Accesibilidad: generación de transcripciones en directo para personas con discapacidad auditiva en entornos multilingües.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de ~300M parámetros en fp32 se puede estimar en torno a 1,2-1,5 GB solo para pesos, más overhead de activaciones y del codificador Wav2Vec2.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabría en GPUs consumer como RTX 3060, RTX 4060 o RTX 4090, así como en A100/H100 para despliegues por lotes.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del modelo, aunque no hay confirmación oficial.
- Opciones de despliegue: el autor documenta inferencia mediante el repositorio de Meta Omnilingual ASR y el script `inference.py` con `--device cuda:0`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HeTong-Omni-ASR-300M | ~300M | No disponible | Multilingüe (lista no disponible) | No disponible | Hugging Face + GitHub |
| facebook/omniASR-LLM-300M | ~300M | No disponible | Multilingüe (Omnilingual ASR) | No disponible en la información | Hugging Face |
| Whisper (OpenAI) | 39M-1,55B según variante | 30 s de audio por ventana | ~99 idiomas | MIT (variantes abiertas) | Hugging Face, múltiples runtimes |

HeTong-Omni-ASR-300M se posiciona como una variante derivada de facebook/omniASR-LLM-300M, con la que comparte tokenizador y arquitectura. Frente a Whisper, la diferencia principal es el diseño encoder-decoder con decodificador Llama y el enfoque en cobertura lingüística amplia; sin embargo, no hay datos públicos de WER que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- La licencia no está declarada, lo que impide confirmar si se permite uso comercial; debe consultarse con el autor antes de cualquier despliegue en producción.
- No se documentan los idiomas exactos soportados ni su rendimiento por idioma.
- No hay resultados de benchmarks publicados, por lo que no se puede verificar la calidad de transcripción frente a alternativas.
- Riesgo de alucinación y errores de transcripción inherente a los modelos generativos de ASR, especialmente en audio con ruido o acentos no representados en el entrenamiento.
- El modelo depende del entorno de Meta Omnilingual ASR, lo que añade complejidad de instalación y acoplamiento a una base de código externa.
- Sesgos conocidos: no documentados; al no detallarse la composición del corpus, no se puede evaluar el sesgo lingüístico o demográfico.
- El repositorio tiene un uso muy bajo (36 descargas), por lo que la comunidad y el soporte son limitados.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MUC-HeTong/HeTong-Omni-ASR-300M
- Código de entrenamiento, inferencia y evaluación: https://github.com/MUC-HeTong/HeTong/tree/main/HeTong-Omni-ASR-300M
- Proyecto HeTong: https://github.com/MUC-HeTong/HeTong
- Repositorio Meta Omnilingual ASR: https://github.com/facebookresearch/omnilingual-asr
- Modelo upstream facebook/omniASR-LLM-300M: https://huggingface.co/facebook/omniASR-LLM-300M
