# j-karthic/SraVaani-1.5-CoreML

## Resumen

SraVaani-1.5-CoreML es una conversión no oficial del modelo de reconocimiento automático del habla (ASR) SraVaani 1.5 de ARTPARK-IISc, un FastConformer de aproximadamente 458 millones de parámetros. El paquete ha sido convertido por j-karthic a formato Core ML para permitir inferencia en dispositivo en plataformas Apple, con precisión FP16 y un objetivo de despliegue en macOS 14 o superior sobre Apple Silicon.

El modelo original está orientado a la transcripción de voz en lenguas índicas, cubriendo 23 idiomas (hindi, kannada, malayalam, télugu, inglés, guyaratí, panyabí, odia, bengalí, tamil, asamés, sánscrito, nepalí, maratí, maithili, konkani, bodo, dogri, manípuri, santalí, sindhi, urdu y cachemir). La conversión divide el modelo en dos paquetes: un codificador de unos 806 MB con ventana fija de 1600 tramas mel (16 segundos a 16 kHz) y un decodificador TDT de unos 48 MB que opera paso a paso.

Su relevancia radica en que permite ejecutar un ASR multilingüe de tamaño medio sin conexión a internet y sin GPU dedicada en equipos Apple, lo que facilita aplicaciones de transcripción local con privacidad de datos y baja latencia en entornos de escritorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT (token-and-duration transducer) |
| Parámetros totales | ~458 millones (modelo original) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana fija de 1600 tramas mel (16 s a 16 kHz); audio más largo se procesa por ventanas sucesivas |
| Tipos de cuantización | FP16 (Core ML, mlprogram) |
| Idiomas soportados | 23: hi, kn, ml, te, en, gu, pa, or, bn, ta, as, sa, ne, mr, mai, kok, brx, doi, mni, sat, sd, ur, ks |
| Licencia | MIT |
| Formato de pesos | Core ML (.mlpackage), FP16; exportación original en TorchScript FP16 |

## Arquitectura y entrenamiento

El modelo original SraVaani 1.5 emplea una arquitectura FastConformer, una variante de Conformer con downsampling agresivo en la etapa de entrada, acoplada a un decodificador TDT (token-and-duration transducer). El codificador procesa espectrogramas mel de 128 bandas y produce representaciones que el decodificador TDT consume de forma autorregresiva prediciendo simultáneamente el token y su duración, lo que reduce el número de pasos de decodificación frente a un CTC o un transducer clásico.

La conversión Core ML mantiene el codificador como un grafo con entrada fija de 1 x 128 x 1600 tramas mel más una longitud int32, y el decodificador como un grafo de un solo paso que se invoca repetidamente durante la decodificación greedy. El frontend mel (parámetros, ventana y banco de filtros) se conserva en `preproc.pt` y el tokenizador es un SentencePiece de 16 384 tokens. Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada; los datasets citados son ARTPARK-IISc/Vaani y ARTPARK-IISc/Vaani-transcription-part.

## Capacidades

- Reconocimiento automático del habla en 23 lenguas índicas y en inglés.
- Transcripción de audio de cualquier duración mediante segmentación en ventanas de 16 segundos y decodificación conjunta de la secuencia completa.
- Decodificación greedy TDT con control de `blank_id` y duraciones configurables mediante `config.json`.
- Ejecución completamente local en Apple Silicon mediante Core ML, sin dependencia de red.
- Resampleo de audio a 16 kHz incluido en el script de ejemplo.
- Soporte de entrada en WAV PCM de 16 bits (biblioteca estándar) y en FLAC, OGG y otros formatos mediante `soundfile`.
- No dispone de soporte de tool calling, agentes, visión ni modo de razonamiento; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones y entrevistas en lenguas índicas en equipos Mac: el modelo procesa audio en ventanas de 16 segundos y decodifica la secuencia completa, lo que permite transcribir grabaciones largas sin conexión y manteniendo los datos en local.
- Subtitulado de vídeo en macOS: el script de ejemplo acepta múltiples archivos y emite una línea por archivo con el nombre y la transcripción, lo que facilita integrarlo en un pipeline de postproducción que genere ficheros de subtítulos.
- Aplicaciones de accesibilidad para personas con discapacidad auditiva: la inferencia en dispositivo con Core ML evita enviar audio a servidores, lo que reduce la latencia y protege la privacidad en conversaciones presenciales.
- Dictado por voz multilingüe en aplicaciones de escritorio: al cubrir 23 idiomas con un único modelo, una app puede cambiar de idioma sin cargar pesos adicionales, siempre que el audio se ajuste a la ventana de 16 segundos o se segmente.
- Archivado y búsqueda de contenido audiovisual en bibliotecas de instituciones públicas: la transcripción local permite indexar grabaciones en hindi, tamil, bengalí u otras lenguas sin depender de servicios en la nube.
- Investigación lingüística de campo: el modelo puede transcribir corpus de lenguas con pocos recursos (santalí, bodo, dogri, maithili, konkani) en portátiles Apple, lo que simplifica la recogida y anotación de datos en entornos sin infraestructura de GPU.
- Integración en flujos de atención al ciudadano en India: un sistema de ventanilla puede transcribir consultas orales en la lengua del usuario y mostrarlas en pantalla para su revisión por un agente humano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de esta conversión remite a la model card original de ARTPARK-IISc/SraVaani-1.5 para las métricas de evaluación, pero no incluye cifras propias.

## Requisitos de hardware

- VRAM/almacenamiento: el codificador ocupa unos 806 MB en FP16 y el decodificador unos 48 MB; el repositorio completo mide 0,9 GB.
- GPU recomendadas: no aplica GPU dedicada; el objetivo es Apple Silicon (M1 o superior recomendado). El codificador usa las unidades de cómputo por defecto de Core ML (ANE/GPU/CPU según disponibilidad); el decodificador se ejecuta en CPU por la naturaleza secuencial de la decodificación greedy TDT.
- Cabe en equipos consumer Apple: sí, en cualquier Mac con macOS 14 o superior y Apple Silicon; el requisito de memoria es modesto frente a los 8 GB típicos de un Mac base.
- Opciones de despliegue: Core ML (`coremltools`, `mlprogram`), con script de ejemplo en Python 3.11; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles en la información proporcionada. La decodificación paso a paso en CPU del decodificador TDT es el principal cuello de botella cualitativo, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| SraVaani-1.5-CoreML (esta ficha) | ~458 M | 1600 tramas mel (16 s) por ventana | 23 lenguas índicas + inglés | MIT | Core ML FP16 |
| SraVaani-1.5 (original, ARTPARK-IISc) | ~458 M | 1600 tramas mel (16 s) por ventana | 23 lenguas índicas + inglés | MIT | TorchScript FP16 |
| Whisper large-v3 (referencia cualitativa) | no disponible en la información | no disponible | multilingüe amplio | no disponible en la información | no disponible |

La comparación con alternativas de la misma categoría (otros ASR índicos o multilingües) no está disponible en la información proporcionada; la única comparación directa posible es con el modelo original del que deriva, que comparte arquitectura, pesos y licencia, diferenciándose únicamente en el formato de despliegue.

## Limitaciones y advertencias

- Conversión no oficial: no está publicada, avalada ni mantenida por ARTPARK, el Indian Institute of Science, Project Vaani ni los autores originales de SraVaani.
- La conversión a Core ML y la ejecución en FP16 pueden alterar las salidas numéricas respecto al modelo TorchScript original; es necesario validar las transcripciones con audio propio antes de usarlo en producción.
- Ventana fija de 16 segundos: el audio más largo se segmenta en ventanas sucesivas, lo que puede introducir errores en las fronteras entre segmentos.
- Sesgos conocidos: no disponibles en la información proporcionada; deben consultarse en la model card original.
- Riesgo de alucinación: no se documenta en esta conversión; al tratarse de un modelo ASR, el riesgo se manifiesta como transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no representados.
- Cobertura lingüística desigual: aunque se listan 23 idiomas, no se aportan métricas por idioma que permitan anticipar el rendimiento en las lenguas con menos recursos.
- Restricciones de licencia: MIT permite uso comercial, pero exige conservar el aviso de copyright y permiso; los pesos originales, el tokenizador y los activos del frontend siguen siendo obra de ARTPARK-IISc / Project Vaani.
- Dependencia de plataforma: requiere macOS 14 o superior y, en la práctica, Apple Silicon; no es portable a Linux ni a Windows sin reconvertir.
- El decodificador se ejecuta en CPU, lo que limita el throughput en audios largos.
- El software se distribuye "AS IS", sin garantía de ningún tipo.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/j-karthic/SraVaani-1.5-CoreML
- Modelo original SraVaani-1.5: https://huggingface.co/ARTPARK-IISc/SraVaani-1.5
- README original: https://huggingface.co/ARTPARK-IISc/SraVaani-1.5/blob/main/README.md
- Dataset ARTPARK-IISc/Vaani: https://huggingface.co/datasets/ARTPARK-IISc/Vaani
- Dataset ARTPARK-IISc/Vaani-transcription-part: https://huggingface.co/datasets/ARTPARK-IISc/Vaani-transcription-part
- Artículo citado en los tags (arXiv:2608.08235): https://arxiv.org/abs/2608.08235
