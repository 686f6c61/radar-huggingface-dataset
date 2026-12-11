# mondhs/whisper-small-lt-10s-20261121-ct2

## Resumen

El modelo `mondhs/whisper-small-lt-10s-20261121-ct2` es una conversión a formato CTranslate2 del modelo Whisper Small ajustado para reconocimiento automático del habla (ASR) en lituano. Lo publica el usuario `mondhs` en Hugging Face y deriva de un fine-tuning previo del Whisper Small original de OpenAI sobre el dataset `liepa-project/LIEPA-3_read-spon-dial_16kHz`, un corpus lituano que combina habla leída, espontánea y dialógica. El resultado es un checkpoint especializado en transcripción de audio en lituano, empaquetado en CTranslate2 para su uso con la librería `faster-whisper`, que ofrece inferencia más rápida y con menor consumo de memoria que la implementación original de Whisper.

La relevancia de este modelo radica en su formato: al estar convertido a CTranslate2, puede desplegarse con `faster-whisper` en CPU y GPU con latencias reducidas y cuantización INT8, lo que lo hace adecuado para pipelines de transcripción en producción donde el rendimiento importa. Es un modelo de nicho, orientado exclusivamente al lituano y con un tamaño reducido (Whisper Small, aproximadamente 244 millones de parámetros), lo que limita sus capacidades frente a variantes larger pero facilita su ejecución en hardware modesto.

El repositorio tiene un tamaño de 0,5 GB, cuenta con muy pocas descargas (5 en el momento de la consulta) y acceso restringido (gated), lo que exige aceptar condiciones en Hugging Face antes de descargarlo. La licencia es MIT, lo que permite uso comercial sin restricciones adicionales más allá de las condiciones de acceso al repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small) convertido a CTranslate2 |
| Parametros totales | Aproximadamente 244 millones (Whisper Small) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento (estándar de Whisper); el nombre del modelo sugiere entrenamiento con segmentos de 10 segundos |
| Tipos de cuantizacion | No disponible (formato CTranslate2; típicamente admite float16, int8_float16, int8) |
| Idiomas soportados | Lituano (lt) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (modelo convertido; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Whisper Small de OpenAI, un transformer encoder-decoder con aproximadamente 244 millones de parámetros diseñado para reconocimiento automático del habla. El encoder procesa espectrogramas de mel de audio y el decoder genera tokens de texto de forma autorregresiva. La conversión a CTranslate2 no altera la arquitectura, sino que reimplementa las operaciones para optimizar la inferencia, permitiendo cuantización y ejecución eficiente en CPU y GPU.

El fine-tuning se realizó sobre el dataset `liepa-project/LIEPA-3_read-spon-dial_16kHz`, un corpus lituano de audio a 16 kHz que incluye habla leída, espontánea y dialógica. El nombre del modelo (`10s`) sugiere que el entrenamiento empleó segmentos de audio de 10 segundos, aunque no se dispone de detalles sobre el número de tokens de audio, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. No se han publicado innovaciones técnicas destacables más allá de la especialización lingüística y la conversión a CTranslate2 para inferencia optimizada.

## Capacidades

- Reconocimiento automático del habla (ASR) en lituano: transcripción de audio a texto.
- Procesamiento de audio a 16 kHz, formato estándar de Whisper.
- Inferencia optimizada mediante CTranslate2, compatible con `faster-whisper`.
- Soporte de cuantización para reducir uso de memoria y acelerar la inferencia (según las opciones de CTranslate2).
- No se ha documentado soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada: el modelo está especializado exclusivamente en lituano.
- No se ha documentado soporte de visión, audio generativo ni modos de pensamiento.

## Casos de uso

- Transcripción de reuniones en lituano: el modelo puede convertir grabaciones de audio de reuniones en texto, aprovechando su especialización en habla espontánea y dialógica del corpus LIEPA-3 y su ventana de 30 segundos por segmento para procesar intervenciones largas mediante segmentación.
- Subtitulado automático de vídeo en lituano: integrado en pipelines con `faster-whisper`, permite generar subtítulos con marcas de tiempo para contenido audiovisual en lituano, con latencias reducidas gracias a la conversión a CTranslate2.
- Atención al cliente basada en voz: transcripción de llamadas en lituano para su análisis posterior o para alimentar sistemas de búsqueda y analítica, usando la cuantización INT8 para desplegar en servidores sin GPU dedicada.
- Archivado y búsqueda de contenido oral: conversión de archivos de audio históricos o entrevistas en lituano a texto indexable, aprovechando el bajo requisito de hardware del modelo Small para procesar grandes volúmenes en CPU.
- Investigación lingüística en lituano: generación de transcripciones para estudios de fonética, dialectología o análisis del discurso, con la ventaja de un modelo ajustado específicamente sobre habla leída y espontánea lituana.
- Accesibilidad: transcripción en tiempo casi real de audio en lituano para personas con discapacidad auditiva, desplegable en dispositivos con recursos limitados gracias al tamaño reducido del modelo y a la inferencia optimizada de CTranslate2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en float16; menos de 0,5 GB con cuantización INT8 (estimación basada en los 244 millones de parámetros de Whisper Small; no confirmada en la información disponible).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tarjetas consumer como GTX 1650, RTX 3060 o superiores son suficientes. También puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en CPU con rendimiento aceptable gracias a CTranslate2.
- Opciones de despliegue: `faster-whisper` (recomendado, ya que el modelo está en formato CTranslate2), servidores compatibles con CTranslate2; no es compatible directamente con vLLM, llama.cpp, Ollama o TGI, que esperan otros formatos.
- Latencia y throughput estimados: no disponibles en la información proporcionada; CTranslate2 suele ofrecer aceleraciones significativas frente a la implementación original de Whisper, pero no se han publicado cifras concretas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| mondhs/whisper-small-lt-10s-20261121-ct2 | ~244 M | 30 s por segmento | Lituano | MIT | CTranslate2 | Gated en HF |
| openai/whisper-small | ~244 M | 30 s por segmento | Multilingüe (99 idiomas) | MIT | PyTorch/safetensors | Público en HF |
| openai/whisper-small (fine-tune lituano alternativo) | ~244 M | 30 s por segmento | Lituano | Variable | Variable | No disponible en la información proporcionada |

La comparación principal es con el Whisper Small original de OpenAI: mismo tamaño y arquitectura, pero el modelo de `mondhs` está especializado en lituano y optimizado para inferencia con CTranslate2, a costa de perder capacidades multilingües y de requerir aceptar condiciones de acceso. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- Especialización exclusiva en lituano: no es adecuado para transcribir otros idiomas, a diferencia del Whisper Small original.
- Riesgo de alucinación: como todos los modelos Whisper, puede generar texto plausible en segmentos de silencio o audio ruidoso.
- Sesgos: el fine-tuning sobre un corpus específico (LIEPA-3) puede introducir sesgos hacia los dominios, acentos y estilos de habla representados en dicho dataset, con peor rendimiento en variedades no cubiertas.
- Limitación de contexto: la ventana de audio es de 30 segundos por segmento; audios más largos requieren segmentación y pueden perder coherencia entre segmentos.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que puede complicar la automatización de descargas en pipelines de CI/CD.
- Compatibilidad limitada: al estar en formato CTranslate2, no puede cargarse con las librerías estándar de transformers ni con vLLM, llama.cpp u Ollama; requiere `faster-whisper` o CTranslate2.
- Licencia MIT: permite uso comercial, pero deben respetarse las condiciones de acceso del repositorio y verificar las licencias del dataset de entrenamiento (LIEPA-3) para usos derivados.
- Madurez: con solo 5 descargas y sin benchmarks publicados, no hay evidencia comunitaria de su calidad en producción; se recomienda evaluarlo en el dominio objetivo antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mondhs/whisper-small-lt-10s-20261121-ct2
- Modelo base (fine-tune): https://huggingface.co/mondhs/whisper-small-lt-10s-20261121
- Dataset de entrenamiento: https://huggingface.co/datasets/liepa-project/LIEPA-3_read-spon-dial_16kHz
- Whisper Small original de OpenAI: https://huggingface.co/openai/whisper-small
- Librería faster-whisper: https://github.com/SYSTRAN/faster-whisper
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- Paper de Whisper: https://arxiv.org/abs/2212.04356
