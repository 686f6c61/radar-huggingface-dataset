# MobiusDevelopment/Whisper-Tiny-CT2

## Resumen

Whisper-Tiny-CT2 es una conversión al formato CTranslate2 del modelo de reconocimiento automático del habla (ASR) whisper-tiny de OpenAI, publicada por el usuario MobiusDevelopment. El modelo original whisper-tiny es un transformer encoder-decoder con aproximadamente 39 millones de parámetros, entrenado por OpenAI sobre 680.000 horas de audio etiquetado y no etiquetado multilingüe. Esta versión concreta no introduce ningún cambio en los pesos: según la model card, los ficheros son idénticos a los de Systran/faster-whisper-tiny en el commit d90ca5fe260221311c53c58e660288d3deb8d356.

La relevancia de esta ficha es limitada pero concreta: se trata de un artefacto listo para usar con la librería faster-whisper, que sustituye la implementación de referencia de PyTorch por kernels optimizados en CTranslate2. Esto permite ejecutar transcripción en CPU con cuantización int8 a velocidades muy superiores a las de whisper-tiny en transformers, con una huella de disco de unos 0,1 GB. Es útil para prototipado rápido, transcripción en dispositivos de bajos recursos y pipelines de ASR donde la latencia prima sobre la precisión.

No debe confundirse con un fine-tune ni con un modelo nuevo: es un empaquetado de inferencia. La licencia MIT del modelo original se mantiene, y el uso comercial está permitido sin restricciones adicionales más allá de las del modelo base de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), convertido a CTranslate2 |
| Parametros totales | ~39 millones (whisper-tiny) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento (arquitectura Whisper) |
| Tipos de cuantizacion | int8 (usado en el ejemplo de la model card); CTranslate2 soporta float32, float16, int8 e int8_float16 |
| Idiomas soportados | no disponible en la model card; whisper-tiny original soporta multilingüe (~99 idiomas) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (model.bin, config.json, tokenizer, vocabulary) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper: un transformer encoder-decoder con atención estándar, que procesa espectrogramas Mel de 80 canales correspondientes a ventanas de 30 segundos y genera tokens de texto de forma autorregresiva. Whisper-tiny emplea 4 capas en encoder y 4 en decoder, con un ancho de modelo de 384 y 6 cabezas de atención. El entrenamiento original de OpenAI utilizó 680.000 horas de audio, de las cuales 117.000 estaban etiquetadas y el resto eran datos de pseudo-etiquetado, con una mezcla de tareas de transcripción, traducción y detección de idioma.

La conversión a CTranslate2 no altera los pesos ni el entrenamiento: únicamente transforma los tensores al formato binario de CTranslate2 y aplica optimizaciones de inferencia como fusión de operaciones, cuantización opcional y gestión eficiente de memoria. No hay RLHF, DPO ni fine-tuning adicional en este artefacto. La innovación técnica relevante es la propia integración con faster-whisper, que implementa decodificación por lotes, VAD opcional y ejecución en CPU con int8, logrando aceleraciones típicas de 4x a 8x frente a la implementación de referencia en PyTorch para modelos pequeños.

## Capacidades

- Transcripción de voz a texto en múltiples idiomas (heredadas del modelo whisper-tiny original).
- Traducción de voz a texto al inglés desde otros idiomas (capacidad multitarea de Whisper).
- Detección automática del idioma del audio.
- Segmentación con marcas de tiempo a nivel de segmento.
- Ejecución en CPU con cuantización int8, apta para entornos sin GPU.
- Integración con faster-whisper para decodificación por lotes y streaming.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de modo thinking ni capacidades de visión o audio más allá de la transcripción.

## Casos de uso

- Prototipado rápido de ASR en local: permite validar un pipeline de transcripción en minutos con `faster-whisper` y el ejemplo de la model card, sin necesidad de GPU ni de descargar pesos grandes.
- Transcripción en dispositivos de bajos recursos: con ~39 M de parámetros y cuantización int8, cabe en Raspberry Pi o portátiles modestos para notas de voz y subtitulado offline.
- Generación de subtítulos para vídeos cortos: la marca de tiempo por segmento y la ventana de 30 segundos encajan con clips de redes sociales donde la precisión bruta no es crítica.
- Preprocesado de audio en pipelines de datos: transcripción masiva de grabaciones para indexación o búsqueda, donde el throughput en CPU importa más que la calidad final.
- Comandos de voz en aplicaciones embebidas: la baja latencia en CPU permite reconocimiento de frases cortas en asistentes locales o domótica.
- Detección de idioma previa a un modelo mayor: usar whisper-tiny como clasificador de idioma barato antes de enrutar el audio a un modelo ASR más grande.
- Transcripción de reuniones con requisitos de privacidad: al ejecutarse íntegramente en local, evita enviar audio a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de WER, latencia ni throughput. Como referencia del modelo base, whisper-tiny original reporta un WER medio de aproximadamente 7,6 en LibriSpeech test-clean según la publicación de OpenAI, pero estos datos no se verifican en este artefacto concreto ni se han medido aquí.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en float16; el modelo puede ejecutarse íntegramente en CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria (GTX 1050, RTX 3050 en adelante); no requiere A100 ni H100.
- Cabe holgadamente en GPU de consumo: RTX 4090, RTX 3060, e incluso iGPU modernas.
- Despliegue: faster-whisper (recomendado, es el formato nativo), CTranslate2 directamente; no es compatible con vLLM, TGI ni llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada; en CPU con int8 suele ser varias veces más rápido que la implementación PyTorch, pero no hay cifras oficiales para este artefacto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Whisper-Tiny-CT2 (este) | ~39 M | 30 s/segmento | MIT | CTranslate2 | Hugging Face |
| openai/whisper-tiny | ~39 M | 30 s/segmento | MIT | PyTorch (safetensors/bin) | Hugging Face |
| Systran/faster-whisper-tiny | ~39 M | 30 s/segmento | MIT | CTranslate2 | Hugging Face |
| openai/whisper-base | ~74 M | 30 s/segmento | MIT | PyTorch | Hugging Face |

La diferencia entre este artefacto y Systran/faster-whisper-tiny es nula en contenido según la propia model card; se trata de una réplica. Frente a whisper-base, este modelo es aproximadamente la mitad de grande y menos preciso, pero más rápido.

## Limitaciones y advertencias

- Es una réplica sin cambios de Systran/faster-whisper-tiny; no aporta mejoras respecto al original y carece de mantenimiento o validación propia.
- whisper-tiny tiene una precisión notablemente inferior a modelos mayores (small, medium, large); el WER se degrada en audio con ruido, acentos marcados o vocabulario técnico.
- Riesgo de alucinación: Whisper puede generar texto plausible en silencios o audio ininteligible, especialmente en modelos pequeños.
- La model card no declara los idiomas soportados; hay que asumir el multilingüe del modelo base, sin garantía de calidad por idioma.
- Licencia MIT heredada de OpenAI: permite uso comercial, pero conviene revisar las condiciones del modelo base.
- No apto para producción de alta precisión sin evaluación previa del WER en el dominio concreto.
- Sin soporte para tool calling ni integración con frameworks de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/MobiusDevelopment/Whisper-Tiny-CT2
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Origen de los ficheros: https://huggingface.co/Systran/faster-whisper-tiny
- Repositorio faster-whisper: https://github.com/SYSTRAN/faster-whisper
- Repositorio CTranslate2: https://github.com/OpenNMT/CTranslate2
- Paper de Whisper: https://arxiv.org/abs/2212.04356
