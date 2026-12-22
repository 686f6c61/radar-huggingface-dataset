# arasi-kh/OpenThai2.1-ASR-Offline-transcribe-cpp-GGUF

## Resumen

OpenThai2.1-ASR-Offline-transcribe-cpp-GGUF es una conversión no oficial a formato GGUF (cuantización Q8_0) del modelo de reconocimiento automático del habla en tailandés iapp/OpenThai2.1-ASR-Offline-20261212, desarrollado originalmente por iApp Technology y publicado por el usuario arasi-kh. El modelo base es un fine-tune de OpenAI Whisper large-v3-turbo con 808.904.208 parámetros, orientado a transcripción offline de audio en tailandés con inserción de palabras en inglés.

La relevancia de esta conversión reside en que permite ejecutar el modelo en la aplicación de dictado Hex y en transcribe.cpp sin necesidad de infraestructura de servidor ni conexión a internet, con un único archivo de 886 MB. No se realizó reentrenamiento ni ajuste fino: solo se convirtió el checkpoint original en safetensors (F32) a GGUF y se cuantizó a Q8_0, manteniendo 233 tensores en Q8_0 y 356 tensores pequeños en F32.

El modelo está pensado para transcripción de voz en tailandés en entornos de escritorio, con soporte de inglés como idioma secundario, y se distribuye bajo la OpenThai Community License 1.1 con restricciones para uso comercial en organizaciones de más de 10 millones de dólares de ingresos anuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) fine-tuneado desde whisper-large-v3-turbo |
| Parametros totales | 808.904.208 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s típica de Whisper) |
| Tipos de cuantizacion | Q8_0 (233 tensores Q8_0, 356 tensores F32) |
| Idiomas soportados | tailandés (th), inglés (en) |
| Licencia | OpenThai Community License 1.1 |
| Formato de pesos | GGUF (archivo Q8_0 de 886 MB); el modelo base en safetensors F32 |
| Libreria | transcribe.cpp |
| Tamano del repo | 0,9 GB |
| SHA-256 del archivo | 943b03ea343086b459df975c6521cc62f449881f02ddd760ef59576d23c367df |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de OpenAI Whisper large-v3-turbo, un transformer encoder-decoder diseñado para reconocimiento automático del habla. El proceso de ajuste se realizó sobre datos en tailandés con el objetivo de especializar el modelo en transcripción de voz en ese idioma, manteniendo la capacidad de reconocer palabras en inglés y escribirlas en alfabeto latino. El modelo no añade puntuación a la salida.

Esta conversión concreta no implicó reentrenamiento ni ajuste fino: se partió del checkpoint original en safetensors (F32) en la revisión dc71e78f9f5b7e216bae785a13dab3f11266dda7, se convirtió a GGUF con el script convert-whisper.py de transcribe.cpp (rama hex/0.6.0-allowed-languages, commit e5570b1e4584eacfb075d245366dc22a940e0f6e) y se cuantizó a Q8_0 con transcribe-quantize. La conversión es reproducible y está documentada paso a paso en la model card.

## Capacidades

- Transcripción automática de voz (ASR) en tailandés con reconocimiento de palabras en inglés escritas en alfabeto latino.
- Funcionamiento completamente offline, sin dependencia de servicios en la nube.
- Entrada de audio en formato WAV mono a 16 kHz (se recomienda conversión previa con ffmpeg).
- Integración con la aplicación de dictado Hex (probado con Hex v3.9.0 en MacBook Air M2 con 16 GB).
- Ejecución mediante la herramienta de línea de comandos transcribe-cli.
- No añade puntuación a la transcripción.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo exclusivamente ASR).
- No dispone de capacidades de visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Dictado por voz en tailandés en aplicaciones de escritorio: el modelo se integra en Hex para transcribir dictado en tiempo real o diferido en local, sin enviar audio a servidores externos, lo que resulta adecuado para entornos con requisitos de privacidad.
- Transcripción de reuniones y entrevistas en tailandés: con entrada WAV de 16 kHz mono y procesamiento por lotes mediante transcribe-cli, permite generar actas o subtítulos de grabaciones almacenadas localmente.
- Subtitulado de contenido audiovisual en tailandés: la salida en texto plano (sin puntuación) puede postprocesarse para generar archivos de subtítulos en pipelines de medios.
- Investigación lingüística y etnográfica: la ejecución offline y la licencia gratuita para investigación facilitan la transcripción de corpus de audio en tailandés en entornos académicos.
- Sistemas de atención al cliente con grabaciones locales: en organizaciones con requisitos de soberanía de datos, el modelo permite transcribir llamadas grabadas sin salida a la nube.
- Pruebas y evaluación de pipelines ASR: al ser un GGUF ligero (886 MB) ejecutable en CPU, sirve como componente de referencia en pruebas de integración de sistemas de transcripción.
- Aplicaciones educativas de aprendizaje de idiomas: transcripción de ejercicios orales en tailandés para corrección automática en herramientas de enseñanza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente una prueba de humo (smoke test) con dos clips de unos 30 s del conjunto de test TVSpeech en backend CPU, que no constituye una evaluación completa:

| | Texto (extracto) |
|---|---|
| Referencia | …ทำให้การเมืองเดี๋ยวนี้มันถึง fluid มาก… สถาบันนึงคือ NGO… เรียกว่า think tank… |
| Este archivo | …ทำให้การเมืองเดี๋ยวนี้มันถึง fluid มาก… สถาบันหนึ่งคือ NGO… เรียกว่าติงแตง… |

La precisión de la cuantización Q8_0 no se midió sobre un conjunto de test completo. Para cifras de precisión, la model card remite a la del modelo original (medidas sobre los pesos F32 originales).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo Q8_0 ocupa 886 MB, por lo que la huella en memoria es del orden de 1 GB más el overhead de la aplicación.
- GPU recomendadas: no se especifican; el modelo se ha probado en backend CPU.
- Cabe en GPU de consumo: sí, por tamaño (886 MB) es compatible con cualquier GPU consumer moderna, aunque no hay datos de rendimiento en GPU en la información disponible.
- Probado en: MacBook Air (M2, 16 GB) con Hex v3.9.0.
- Opciones de despliegue: transcribe.cpp (transcribe-cli) y la aplicación Hex. No funciona con whisper.cpp ni con llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| OpenThai2.1-ASR-Offline (GGUF Q8_0, este) | 808,9 M | no disponible | th, en | OpenThai Community License 1.1 | GGUF (transcribe.cpp) |
| iapp/OpenThai2.1-ASR-Offline-20261212 (original) | 808,9 M | no disponible | th, en | OpenThai Community License 1.1 | safetensors F32 |
| OpenAI Whisper large-v3-turbo (base) | no disponible en la información | no disponible | multilingüe | MIT | safetensors / GGUF (whisper.cpp) |

La comparativa se limita a estos tres modelos porque la información proporcionada no incluye otros modelos ASR en tailandés. La diferencia principal entre este GGUF y el original es el formato y la cuantización (Q8_0 frente a F32), sin cambios en arquitectura ni entrenamiento; frente a whisper-large-v3-turbo, este modelo está especializado en tailandés mediante fine-tune.

## Limitaciones y advertencias

- Conversión no oficial: no está hecha, respaldada ni soportada por iApp Technology.
- La cuantización Q8_0 no ha sido evaluada en un conjunto de test completo; la precisión puede diferir de la del modelo original en F32.
- El modelo no añade puntuación a la salida, lo que requiere postprocesado para muchos usos.
- Solo soporta tailandés e inglés; no está diseñado para otros idiomas.
- Restricciones de licencia: uso comercial gratuito solo si los ingresos anuales del grupo son iguales o inferiores a 10 millones de USD; organizaciones mayores necesitan una licencia Enterprise de iApp (sale@iapp.co.th).
- Al compartir el modelo deben conservarse los archivos LICENSE y NOTICE.
- No es compatible con whisper.cpp ni con llama.cpp; solo funciona con transcribe.cpp y Hex.
- Riesgo de alucinación y errores de transcripción en audio ruidoso o con acentos no estándar: no hay datos publicados al respecto en la información disponible.
- Sesgos conocidos: no disponible.
- La prueba de humo muestra errores en palabras en inglés ("think tank" transcrito como "ตึงแตง"), lo que indica que el reconocimiento de términos ingleses no es perfecto.

## Enlaces

- Hugging Face: https://huggingface.co/arasi-kh/OpenThai2.1-ASR-Offline-transcribe-cpp-GGUF
- Modelo base: https://huggingface.co/iapp/OpenThai2.1-ASR-Offline-20261212
- transcribe.cpp: https://github.com/anomalyco/transcribe.cpp
- Hex: https://github.com/anomalyco/hex
