# almugabo/TinyASR-Kinyarwanda-v1

## Resumen
TinyASR-Kinyarwanda-v1 es un modelo de reconocimiento automático del habla (ASR) para kinyarwanda, desarrollado por el usuario almugabo como fine-tuning de TelegramMessenger/TinyASR (paquete de idiomas rumano-albanés `ro-sq`). Transcribe audio y devuelve texto con mayúsculas, puntuación y marcas de tiempo a nivel de palabra, ejecutándose íntegramente en CPU sin necesidad de GPU.

El modelo parte de un codificador Zapformer de 66,5 M de parámetros con decodificador transductor TDT, almacenado en INT4, y se ha ajustado con 1.390 horas de audio en kinyarwanda del dataset kinyarwanda_asr_clean_v1. El fichero del modelo ocupa 37 MB, requiere entre 150 y 220 MB de RAM y transcribe aproximadamente 30 veces más rápido que en tiempo real en un solo núcleo de CPU, lo que lo hace adecuado para despliegues en dispositivo, entornos sin GPU y aplicaciones de bajo consumo.

Su relevancia actual radica en que cubre un idioma de bajos recursos como el kinyarwanda con un modelo de huella mínima y licencia Apache 2.0, e incluye soporte de streaming en directo, VAD integrado (Silero) y formatos de audio habituales (MP3, WAV, FLAC, OGG, M4A y vídeo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador Zapformer con decodificador transductor TDT (base TelegramMessenger/TinyASR, paquete ro-sq) |
| Parametros totales | 66,5 M (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; admite grabaciones de cualquier duración mediante VAD por segmentos |
| Tipos de cuantizacion | INT4 (el modelo se distribuye cuantizado en INT4) |
| Idiomas soportados | Kinyarwanda (`rw`), usando la ranura de idioma `sq` (albanés) del modelo base |
| Licencia | Apache 2.0 |
| Formato de pesos | TinyASR runtime (`.tzf.gz`, safetensors); VAD Silero en ONNX (`.onnx.gz`) |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura TinyASR de Telegram: un codificador Zapformer de 66,5 M de parámetros junto con un decodificador transductor TDT (Token-and-Duration Transducer), almacenado en INT4. El modelo base tiene dos ranuras de idioma, rumano (`ro`) y albanés (`sq`); el kinyarwanda se entrenó en la ranura `sq` porque el tokenizador divide las palabras kinyarwanda en el menor número de piezas. Por ello es obligatorio pasar `language="sq"` en la inferencia: la salida es kinyarwanda, no albanés.

El ajuste fino se realizó sobre 1.390 horas de habla en kinyarwanda del dataset `almugabo/kinyarwanda_asr_clean_v1`. No se indica en la información disponible el número total de tokens, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo produce puntuación y mayúsculas, aunque los datos de entrenamiento son inconsistentes en ese aspecto. La decodificación es transductora TDT, con VAD Silero integrado para localizar el habla y segmentar grabaciones largas.

## Capacidades
- Reconocimiento automático del habla en kinyarwanda con salida en texto puntuado y con mayúsculas.
- Marcas de tiempo a nivel de palabra (inicio y fin de cada palabra).
- Detección de actividad de voz (VAD) integrada mediante Silero VAD.
- Transcodificación de MP3, WAV, FLAC, OGG, M4A y vídeo.
- Transcripción de grabaciones de cualquier duración mediante segmentación.
- Streaming en directo con borrador en vivo y palabras finales (`model.stream` / `tinyasr stream`).
- Inferencia en CPU sin GPU, con modo offline y control de hilos.
- Licencia Apache 2.0 para uso comercial y modificación.

## Casos de uso
- Transcripción en dispositivo de audio en kinyarwanda: el modelo corre en CPU con 150–220 MB de RAM y unas 30 veces más rápido que en tiempo real, idóneo para aplicaciones móviles o embebidos sin GPU.
- Subtitulado y actas con marcas de tiempo: las marcas de palabra a palabra permiten alinear texto y audio en herramientas de vídeo o subtitulado para contenido en kinyarwanda.
- Atención al cliente y call centers: la transcripción offline de llamadas con VAD integrado permite procesar grabaciones largas sin segmentación manual y con coste muy bajo por minuto.
- Streaming de voz en directo: `model.stream` ofrece borradores en vivo y palabras finales, adecuado para dictado o asistentes de voz interactivos en kinyarwanda.
- Archivado y digitalización de audio histórico: el modelo incluye puntuación y mayúsculas y funciona con archivos de cualquier duración, útil para transcribir archivos radiofónicos o grabaciones de campo.
- Educación y accesibilidad: transcripción de lecciones, cuentos o material lectivo para personas con discapacidad auditiva o para generar apuntes automáticos en kinyarwanda.
- Portabilidad a Android, iOS y navegador: el motor upstream (Rust con C API y WebAssembly, github.com/dkaraush/tinyasr) permite cargar el `.tzf.gz` en esas plataformas seleccionando el idioma `sq`.

## Benchmarks y rendimiento
Datos declarados por el autor (no verificados) sobre CPU, con `language="sq"` y decodificación por defecto:

| Conjunto de test | Clips | WER norm | CER norm | WER con puntuación y mayúsculas | Punct. F1 |
|---|---|---|---|---|---|
| Digital Umuganda, equilibrado sobre 5 dominios | 1.342 (7,3 h) | 8,1 % | 2,2 % | 15,1 % | 0,70 |
| Common Voice 28.0 test, muestra aleatoria | 2.000 (3,2 h) | 24,8 % | 9,7 % | 30,0 % | 0,85 |

Notas del autor: el WER norm y CER norm se calculan tras pasar a minúsculas y eliminar puntuación; el WER raw cuenta comas o mayúsculas incorrectas como errores. Punct. F1 mide los signos de puntuación tras palabras reconocidas correctamente. En streaming sobre 50 clips por conjunto, el modelo obtuvo 6,3 % frente a 6,4 % de WER norm en Digital Umuganda y 25,6 % frente a 23,4 % en Common Voice, en comparación con la transcripción de archivo completo.

## Requisitos de hardware
- Memoria: aproximadamente 150–220 MB de RAM y fichero de modelo de 37 MB en INT4.
- CPU: transcribe unas 27–31 veces más rápido que en tiempo real en un solo núcleo si se pasa `language="sq"`; sin especificar idioma baja a 16–20 veces en tiempo real.
- GPU: no requerida; no hay datos de soporte GPU en la información disponible.
- Despliegue: paquete `tinyasr` de Python (ruedas para Linux x86-64 y macOS arm64, Python 3.12+, probado con 0.2.0), línea de comandos `tinyasr transcribe` y `tinyasr stream`, y motor upstream en Rust con C API y WebAssembly para Android, iOS y navegador.
- Carga y latencia: la carga del modelo tarda unos 0,3 s; un ejemplo del autor transcribe 1,3 minutos de audio en 2,6 s en un núcleo.

## Comparativa con modelos similares
No se han proporcionado datos de otros modelos ASR para kinyarwanda en la información disponible. La única referencia interna es el propio modelo base TelegramMessenger/TinyASR (`ro-sq`), del que este es un ajuste fino con la misma arquitectura de 66,5 M de parámetros y formato INT4. Tampoco hay datos de rendimiento del modelo base sin ajustar sobre kinyarwanda.

## Limitaciones y advertencias
- Es obligatorio usar `language="sq"`: el kinyarwanda está entrenado en la ranura albanesa. Sin idioma, el runtime elige entre `ro` y `sq`, lo que reduce velocidad y precisión.
- Riesgo de alucinación o transcripción incorrecta en nombres propios: el autor señala que nombres de editorial, autor e ilustrador se transcriben fonéticamente.
- Puntuación y mayúsculas inconsistentes: el dataset de entrenamiento alterna frases puntuadas y no puntuadas; el Punct. F1 es 0,70 en Digital Umuganda y 0,85 en Common Voice.
- Precisión dependiente del dominio: el WER norm sube de 8,1 % en Digital Umuganda a 24,8 % en Common Voice; 1.068 de las 2.000 frases de Common Voice test también aparecen en el conjunto de entrenamiento, por lo que la cifra puede ser optimista.
- Streaming algo menos preciso: pierde alrededor de 2 puntos de WER norm en Common Voice frente a la transcripción de archivo completo.
- Portabilidad: solo se ha probado la inferencia con el paquete Python; el funcionamiento en Android, iOS y navegador se menciona pero no está verificado con este modelo.
- Métricas no verificadas: todos los resultados del model-index tienen `verified: false` y proceden del autor.
- Sesgos: no se documentan sesgos específicos del modelo ni de los datos de entrenamiento.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero no se detallan condiciones en la información disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/almugabo/TinyASR-Kinyarwanda-v1
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset: https://huggingface.co/datasets/almugabo/kinyarwanda_asr_clean_v1
- Paquete Python: https://pypi.org/project/tinyasr/
- Motor upstream: https://github.com/dkaraush/tinyasr
