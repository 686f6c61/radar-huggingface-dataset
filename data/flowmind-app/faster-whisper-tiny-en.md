# flowmind-app/faster-whisper-tiny.en

## Resumen

faster-whisper-tiny.en es una conversión del modelo de reconocimiento automático de voz openai/whisper-tiny.en al formato de CTranslate2, realizada por el proyecto Systran y rehospedada por flowmind-app. Se trata de un espejo exacto del repositorio original en la revisión `0d3d19a32d3338f10357c0889762bd8d64bbdeba`, sin modificaciones en los archivos, cuyo único propósito es que la aplicación FlowMind no dependa de repositorios de terceros para el modelo de dictado en inglés que se incluye por defecto.

El modelo es la variante "tiny" (la más pequeña de la familia Whisper) en su versión exclusivamente inglesa (`.en`). Whisper es un sistema de reconocimiento de voz basado en un transformer encoder-decoder entrenado por OpenAI con 680.000 horas de audio supervisado débilmente, y la conversión a CTranslate2 reduce el uso de memoria y acelera la inferencia respecto a la implementación original de PyTorch.

Es relevante para desarrolladores que necesitan transcripción de voz ligera, offline y de baja latencia en inglés, ejecutable en CPU o GPU modesta. Al ser un espejo sin cambios, su comportamiento equivale exactamente al del modelo Systran original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), convertido a CTranslate2 |
| Parametros totales | 39 millones (variante tiny de Whisper) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento (Whisper) |
| Tipos de cuantizacion | Pesos en FP16; cuantizacion configurable al cargar via `compute_type` de CTranslate2 (int8, int8_float16, float16, float32) |
| Idiomas soportados | Ingles unicamente (variante `.en`) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (directorio de modelo compatible con faster-whisper) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper tiny.en de OpenAI: un transformer encoder-decoder con atención multi-cabeza estándar, diseñado para mapear espectrogramas de audio mel a tokens de texto. La variante tiny emplea 4 capas de encoder y 4 de decoder con una dimensión de modelo de 384, lo que resulta en unos 39 millones de parámetros. El entrenamiento original de OpenAI se realizó sobre 680.000 horas de audio multilingüe con supervisión débil, aunque la variante `.en` se afinó específicamente para inglés.

La conversión a CTranslate2 se realizó con `ct2-transformers-converter` usando cuantización `float16`, copiando el `tokenizer.json`. CTranslate2 aplica optimizaciones de inferencia como fusión de operadores y gestión eficiente de memoria, y permite cambiar el tipo de cómputo en tiempo de carga. No se documentan pasos adicionales de RLHF, DPO ni fine-tuning por parte de FlowMind; el modelo es un espejo del de Systran, que a su vez es una conversión directa del de OpenAI.

## Capacidades

- Transcripción de voz a texto en inglés (speech-to-text).
- Detección de segmentos con marcas de tiempo de inicio y fin.
- Traducción de voz a texto en inglés (tarea `translate` de Whisper, aunque limitada por la variante `.en`).
- Funcionamiento offline, sin dependencia de servicios externos.
- Ejecución en CPU y GPU mediante faster-whisper / CTranslate2.
- Soporte de procesamiento por lotes y streaming de segmentos.
- No dispone de tool calling, function calling ni capacidades de agente.
- No soporta visión, audio de entrada más allá de transcripción ni modo de razonamiento extendido.

## Casos de uso

- Dictado por voz en aplicaciones de escritorio: es el modelo incluido por defecto en FlowMind para la primera experiencia de dictado en inglés, gracias a su tamaño reducido y baja latencia en CPU.
- Transcripción de notas de voz cortas: adecuado para audios de hasta 30 segundos por segmento, con marcas de tiempo para segmentar el texto.
- Subtitulado rápido de vídeos en inglés: la salida con timestamps permite generar subtítulos SRT de forma sencilla en pipelines locales.
- Prototipado de asistentes de voz: sirve como primer escalón de un pipeline ASR + LLM en entornos sin GPU, sustituible después por variantes mayores.
- Procesamiento por lotes de archivos de audio en servidores sin acelerador: la cuantización int8 de CTranslate2 permite correr en CPU con consumo de memoria muy bajo.
- Aplicaciones móviles o embebidas: sus 39 millones de parámetros y formato CTranslate2 lo hacen viable en dispositivos con recursos limitados para transcripción en inglés.
- Verificación y pruebas de pipelines ASR: al ser un espejo determinista, sirve como referencia reproducible en tests de integración de sistemas de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de WER, latencia ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP16; en torno a 100-200 MB en int8, adecuado incluso para CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; funciona igualmente en CPU. No requiere A100 ni H100.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 2060, RTX 4090, etc.) y en CPU moderna.
- Opciones de despliegue: faster-whisper (CTranslate2), integración en aplicaciones Python; no es compatible directamente con vLLM, llama.cpp ni Ollama, que no soportan el formato CTranslate2 para ASR.
- Latencia y throughput: no disponibles en la información proporcionada; la variante tiny es la más rápida de la familia Whisper, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| faster-whisper-tiny.en (este) | 39 M | Ingles | CTranslate2 | MIT | Variante tiny solo ingles, optimizada para velocidad |
| openai/whisper-tiny | 39 M | Multilingue | PyTorch/safetensors | MIT | Version multilingue del mismo tamano |
| openai/whisper-base.en | 74 M | Ingles | PyTorch/safetensors | MIT | Mayor precision a costa de mas computo |
| Systran/faster-whisper-small.en | 244 M | Ingles | CTranslate2 | MIT | Conversion equivalente de la variante small, mas precisa y mas lenta |

## Limitaciones y advertencias

- Precision limitada: al ser la variante tiny, la tasa de error de palabra (WER) es notablemente superior a la de variantes base, small o medium, especialmente con acentos marcados, ruido de fondo o audio telefónico.
- Solo inglés: la variante `.en` no transcribe otros idiomas; para multilingüe hay que usar la variante no-`.en`.
- Ventana de 30 segundos: Whisper procesa audio en segmentos de 30 segundos; audios más largos requieren segmentación y pueden perder contexto entre cortes.
- Riesgo de alucinación: Whisper puede generar texto inventado en silencios, ruido o música, un comportamiento documentado en la familia.
- Sesgos: el entrenamiento con datos de internet puede introducir sesgos de dominio, acento y vocabulario; no se documentan evaluaciones de sesgo en esta ficha.
- Licencia MIT: permite uso comercial y modificación, pero conviene conservar el aviso de copyright original.
- Es un espejo: no hay garantía de mantenimiento ni actualizaciones por parte de flowmind-app; para producción conviene apuntar al repositorio original de Systran.
- Sin soporte de tool calling ni agentes: es exclusivamente un modelo ASR, no un LLM conversacional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/flowmind-app/faster-whisper-tiny.en
- Modelo original de Systran: https://huggingface.co/Systran/faster-whisper-tiny.en
- Modelo Whisper tiny.en de OpenAI: https://huggingface.co/openai/whisper-tiny.en
- Repositorio faster-whisper: https://github.com/systran/faster-whisper
- Repositorio CTranslate2: https://github.com/OpenNMT/CTranslate2
- Documentacion de cuantizacion de CTranslate2: https://opennmt.net/CTranslate2/quantization.html
