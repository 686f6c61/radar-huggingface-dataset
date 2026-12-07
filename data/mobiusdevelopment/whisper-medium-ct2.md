# MobiusDevelopment/Whisper-Medium-CT2

## Resumen

Whisper Medium CT2 es una conversión al formato CTranslate2 del modelo de reconocimiento automático del habla (ASR) whisper-medium de OpenAI, publicada por el usuario MobiusDevelopment. El modelo original es un transformer encoder-decoder de aproximadamente 769 millones de parámetros entrenado por OpenAI para transcripción y traducción de voz a texto, y esta versión está empaquetada específicamente para su uso con la librería faster-whisper, que ofrece inferencia optimizada sobre CTranslate2.

La relevancia de esta ficha es limitada: no se trata de un modelo nuevo ni de un fine-tuning, sino de una redistribución de pesos idéntica a la del repositorio Systran/faster-whisper-medium (según indica el propio autor, los ficheros no se han modificado respecto al commit 08e178d48790749d25932bbc082711ddcfdfbc4f). El repositorio ocupa 1,5 GB y no registra descargas ni interacciones en el momento de la consulta.

Para cualquier uso en producción se recomienda acudir directamente al repositorio de referencia Systran/faster-whisper-medium o al modelo original openai/whisper-medium, ya que esta publicación no aporta modificaciones técnicas ni documentación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 769 millones (whisper-medium) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (ventana nativa de Whisper) |
| Tipos de cuantizacion | int8 (mencionado en el ejemplo de uso); el formato CTranslate2 admite float16, int8_float16 e int8 |
| Idiomas soportados | no disponible en la informacion proporcionada (whisper-medium original soporta multilingue, pero la model card no lo detalla) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (model.bin y ficheros auxiliares) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper: un transformer encoder-decoder con atención multi-cabeza estándar, entrenado por OpenAI sobre pares audio-transcripción a gran escala y con capacidad multilingüe y de traducción a inglés. El modelo medium emplea 24 capas de encoder y 24 de decoder, con una dimensión de modelo de 1024.

Esta publicación concreta no incluye información sobre datos de entrenamiento, número de tokens, procesos de RLHF o DPO, ni innovaciones técnicas propias. El autor indica explícitamente que los ficheros son idénticos a los de Systran/faster-whisper-medium, por lo que las características de entrenamiento son las del whisper-medium original de OpenAI. La única transformación aplicada es la conversión de pesos al formato CTranslate2 para permitir inferencia acelerada con faster-whisper.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto).
- Traducción de voz a texto en inglés (capacidad heredada de Whisper).
- Procesamiento de audio en ventanas de 30 segundos con segmentación automática.
- Inferencia optimizada en CPU y GPU mediante CTranslate2 y faster-whisper.
- Soporte de cuantización int8 para reducir requisitos de memoria.
- No se documentan capacidades de tool calling, agentes, visión ni audio en tiempo real.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo procesa audio en ventanas de 30 segundos y genera segmentos con marcas temporales, adecuado para actas automáticas en CPU con cuantización int8.
- Subtitulado de vídeo: faster-whisper permite generar subtítulos con timestamps por segmento, integrable en pipelines de postproducción.
- Dictado por voz en aplicaciones de escritorio: al ejecutarse en CPU con int8, puede incorporarse en herramientas locales sin GPU dedicada.
- Indexación y búsqueda de contenido audiovisual: transcripción masiva de archivos de audio para alimentar motores de búsqueda o sistemas RAG sobre texto.
- Atención al cliente con análisis de llamadas: transcripción de grabaciones para auditoría y análisis de calidad, aunque sin garantías de rendimiento específicas por falta de benchmarks publicados.
- Prototipado rápido de ASR: el formato CTranslate2 y la API de faster-whisper permiten desplegar un servicio de transcripción con pocas líneas de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5 GB en int8 y en torno a 3 GB en float16 para los pesos; el consumo real depende de la longitud del audio y del backend.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para float16; A100, H100 o RTX 4090 no son necesarias para este tamaño de modelo.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores; también funciona en CPU con cuantización int8.
- Opciones de despliegue: faster-whisper (recomendado, es el formato nativo), CTranslate2 directamente; no es compatible con vLLM ni llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper Medium CT2 (esta ficha) | 769 M | 30 s por ventana | CTranslate2 | MIT | Hugging Face (0 descargas) |
| Systran/faster-whisper-medium | 769 M | 30 s por ventana | CTranslate2 | MIT | Hugging Face (repositorio de referencia) |
| openai/whisper-medium | 769 M | 30 s por ventana | PyTorch (safetensors/bin) | MIT | Hugging Face (oficial) |
| openai/whisper-large-v3 | 1550 M | 30 s por ventana | PyTorch | MIT | Hugging Face (oficial) |

La diferencia principal frente a Systran/faster-whisper-medium es únicamente el repositorio de alojamiento; los pesos son idénticos según el autor. Frente a whisper-large-v3, el modelo medium ofrece menor precisión a cambio de la mitad de parámetros y menores requisitos de memoria.

## Limitaciones y advertencias

- Repositorio sin descargas ni validación comunitaria: no hay evidencia de uso ni de que la conversión se haya verificado más allá de la afirmación del autor.
- Duplicado de Systran/faster-whisper-medium: no aporta mejoras técnicas; para producción conviene usar el repositorio original.
- Sin información sobre idiomas soportados en la model card, aunque el modelo base es multilingüe.
- Riesgo de alucinación inherente a Whisper en audio con ruido, silencios largos o habla solapada.
- Sesgos heredados del dataset de entrenamiento original de OpenAI, no documentados en esta publicación.
- Licencia MIT permite uso comercial, pero se recomienda revisar los términos del modelo base openai/whisper-medium.
- No apto para streaming en tiempo real sin trabajo adicional de segmentación.
- Sin benchmarks ni métricas de calidad publicadas para esta conversión concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MobiusDevelopment/Whisper-Medium-CT2
- Modelo base: https://huggingface.co/openai/whisper-medium
- Repositorio de referencia: https://huggingface.co/Systran/faster-whisper-medium
- Librería faster-whisper: https://github.com/SYSTRAN/faster-whisper
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- Paper de Whisper: https://arxiv.org/abs/2212.04356
