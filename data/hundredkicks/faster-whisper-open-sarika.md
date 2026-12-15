# HundredKicks/faster-whisper-open-sarika

## Resumen

`faster-whisper-open-sarika` es una conversión a CTranslate2 del modelo `theharshithh/open-sarika`, un fine-tune de `openai/whisper-large-v3` especializado en reconocimiento automático del habla (ASR) para hindi, guyaratí y maratí. Lo publica el usuario HundredKicks y su propósito es habilitar la inferencia con la librería `faster-whisper`, que ofrece una decodificación entre dos y cuatro veces más rápida que la implementación original de Whisper con menor consumo de memoria.

El modelo hereda la arquitectura encoder-decoder transformer de Whisper large-v3 (aproximadamente 1.550 millones de parámetros) y se distribuye en formato CTranslate2 con pesos en float16, con un tamaño de repositorio de 3,1 GB. La conversión no altera los pesos entrenados: el mérito del ajuste fino corresponde al autor original, y este repositorio aporta únicamente el artefacto listo para producción con `faster-whisper`.

Su relevancia radica en que cubre tres idiomas indios ampliamente hablados pero poco representados en los modelos ASR generalistas, y lo hace con una licencia MIT permisiva que facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | Aproximadamente 1.550 millones (heredados de whisper-large-v3; no confirmado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 segundos por segmento, propia de Whisper) |
| Tipos de cuantizacion | float16 en los pesos; en carga se admite int8, int8_float16 y float16 |
| Idiomas soportados | Hindi (hi), guyaratí (gu), maratí (mr) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (model.bin y ficheros auxiliares) |

## Arquitectura y entrenamiento

El modelo subyacente es un fine-tune de `openai/whisper-large-v3`, un transformer encoder-decoder diseñado para transcripción y traducción de voz. El encoder procesa espectrogramas log-Mel de 30 segundos y el decoder genera tokens de texto de forma autorregresiva. La conversión a CTranslate2 reorganiza los pesos y optimiza los kernels para ejecución en CPU y GPU, manteniendo la precisión en float16.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO en el fine-tune original; la model card remite al repositorio de `theharshithh/open-sarika` para esos detalles. La innovación práctica de este repositorio es exclusivamente de despliegue: permite ejecutar el modelo con `faster-whisper`, que emplea cuantización dinámica en tiempo de carga y decodificación optimizada.

## Capacidades

- Transcripción de voz a texto en hindi, guyaratí y maratí.
- Segmentación temporal de la transcripción con marcas de inicio y fin por segmento.
- Detección automática del idioma o selección manual mediante el parámetro `language`.
- Ejecución en GPU (CUDA) o CPU con distintos tipos de cómputo (`float16`, `int8`, `int8_float16`).
- Procesamiento de audio en formato WAV y otros formatos soportados por la librería de audio subyacente.
- No incluye soporte de tool calling, agentes ni capacidades multimodales más allá del audio de entrada.

## Casos de uso

- Transcripción de reuniones y llamadas en hindi: el modelo puede procesar grabaciones de audio y devolver segmentos con marcas temporales, lo que facilita la generación de actas o subtítulos en entornos corporativos de la India.
- Subtitulado de vídeo para plataformas regionales: la salida segmentada con timestamps permite generar ficheros de subtítulos sincronizados para contenido en guyaratí o maratí.
- Atención al cliente por voz: integrado en un pipeline de telefonía, transcribe las consultas del usuario en su idioma nativo para alimentar un sistema de enrutamiento o de respuesta automatizada.
- Documentación clínica dictada: médicos que dictan notas en hindi o maratí pueden obtener transcripciones que después se revisan y estructuran, reduciendo el tiempo de registro manual.
- Accesibilidad y búsqueda en archivos de audio: indexación de grabaciones históricas o educativas para permitir búsquedas por texto en tres idiomas indios.
- Investigación lingüística y sociolingüística: obtención de corpus transcritos de habla espontánea en hindi, guyaratí y maratí para estudios de variación dialectal.
- Integración en dispositivos con recursos limitados: gracias a la cuantización int8 en tiempo de carga, puede ejecutarse en CPU en servidores modestos o en equipos de borde para transcripción offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 3 a 4 GB, coherente con un modelo de 1.550 millones de parámetros.
- VRAM estimada con int8: aproximadamente 1,5 a 2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para float16, como RTX 3060, RTX 4060 o superiores; A100 y H100 para despliegues de alto rendimiento.
- Compatibilidad con GPU de consumo: sí, cabe en tarjetas consumer con 4 GB o más en float16 y con 2 GB en int8.
- Opciones de despliegue: `faster-whisper` (librería principal), CTranslate2 directamente; no se mencionan integraciones con vLLM, Ollama ni TGI, que no están orientadas a modelos ASR.
- Latencia y throughput: no disponibles en la información proporcionada; `faster-whisper` suele ofrecer mejoras de velocidad frente a la implementación original de Whisper, pero no se aportan cifras concretas para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| faster-whisper-open-sarika | ~1.550 M | No disponible (30 s por segmento) | hi, gu, mr | MIT | CTranslate2 |
| openai/whisper-large-v3 | ~1.550 M | No disponible (30 s por segmento) | Multilingüe (99 idiomas) | MIT | Safetensors / PyTorch |
| theharshithh/open-sarika | ~1.550 M | No disponible (30 s por segmento) | hi, gu, mr | MIT | Safetensors / PyTorch |

La diferencia principal frente a whisper-large-v3 es la especialización en tres idiomas indios, que puede traducirse en mejor precisión en esos idiomas a costa de perder cobertura multilingüe. Frente a open-sarika, la ventaja es el formato CTranslate2, que permite un despliegue más rápido y ligero con `faster-whisper`.

## Limitaciones y advertencias

- Sesgos: al ser un fine-tune sobre whisper-large-v3, puede heredar sesgos del modelo base y de los datos de ajuste, no documentados en la model card.
- Riesgo de alucinación: Whisper es conocido por generar texto plausible en silencios o audio ruidoso; conviene aplicar umbrales de confianza y revisión humana.
- Cobertura de idiomas limitada a hindi, guyaratí y maratí; no se garantiza un rendimiento adecuado en otros idiomas.
- Ventana de audio de 30 segundos por segmento, propia de Whisper; audios largos requieren segmentación previa.
- Restricciones de licencia: MIT permite uso comercial, pero se recomienda revisar la model card del modelo original para condiciones adicionales.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.
- No se documentan datos de entrenamiento ni evaluaciones del fine-tune original en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/HundredKicks/faster-whisper-open-sarika
- Modelo original: https://huggingface.co/theharshithh/open-sarika
- Código del modelo original: https://github.com/theharshithh/open-sarika
- Whisper large-v3: https://huggingface.co/openai/whisper-large-v3
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- CTranslate2: https://github.com/OpenNMT/CTranslate2
