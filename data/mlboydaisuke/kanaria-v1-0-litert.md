# mlboydaisuke/Kanaria-v1.0-LiteRT

## Resumen

Kanaria-v1.0-LiteRT es una conversion no oficial a LiteRT (TFLite) del modelo de reconocimiento automatico del habla Kanaria v1.0, desarrollado por Parakeet Inc. Convierte la grabacion de una unica locucion en japones, de hasta 60 segundos, en texto. La conversion la firma mlboydaisuke y esta pensada para inferencia en dispositivo (movil y escritorio) sin depender de frameworks de servidor.

El modelo original tiene unos 262 millones de parametros en precision float32 y se exporto desde los ficheros ONNX originales. El encoder se divide en nueve ficheros LiteRT (`front.tflite`, `stack0.tflite` a `stack5.tflite`, `lm.tflite` y `project.tflite`), y el decodificador y el joiner se entregan en dos ficheros adicionales (`decoder.tflite`, `joiner.tflite`). El preprocesado de audio, los pasos intermedios entre ficheros y la busqueda voraz se ejecutan en Python con NumPy.

Su interes actual es la portabilidad: replica caracter por caracter la salida del ejemplo Python original en ocho grabaciones japonesas de FLEURS (de 6,4 a 22,6 segundos) y completa los once ficheros de modelo en CPU en un Pixel 11 Pro. El proyecto se declara en fase de ajuste de velocidad y no publica tasas de error propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNNT (Transducer) con encoder dividido en 9 ficheros + decoder + joiner |
| Parametros totales | Aproximadamente 262 millones (modelo original en float32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Una locucion de hasta 60 segundos de audio (ventana del modelo) |
| Tipos de cuantizacion | Float32 (sin cuantizacion; el original tiene un encoder de 8 bits que no se ha usado en esta conversion) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT (`.tflite`), mas `processor.npz` y `tokens.txt` |

## Arquitectura y entrenamiento

Se trata de un modelo RNNT de reconocimiento automatico del habla: un encoder procesa el audio, un decoder predictivo modela la secuencia de tokens y un joiner combina ambos para emitir la transcripcion. El modelo original lo publica Parakeet Inc.; esta conversion toma sus ficheros ONNX en float32 y reparte el encoder en nueve grafos LiteRT para permitir su despliegue por etapas. El reparto no altera la matematica del modelo: los pasos entre grafos y el preprocesado de audio se rehacen en NumPy.

Segun la model card, Kanaria se ajusto (fine-tuning) desde ReazonSpeech k2 v2 (Apache 2.0) y parte de su encoder inicio desde ModernBERT-Ja-70M (MIT). No se proporcionan datos sobre volumen de tokens de entrenamiento, composicion del dataset, ni sobre uso de RLHF o DPO. La conversion anade una fila de ceros a la tabla de tokens de `decoder.tflite` y adapta el ejemplo Python original a `kanaria_litert.py`.

## Capacidades

- Transcripcion de voz en japones para locuciones unicas de hasta 60 segundos.
- Salida de texto con busqueda voraz (greedy search); no incluye la busqueda por haces (beam search) del original.
- Preprocesado de audio en Python: convierte muestras estereo a mono y remuestrea a 16 kHz (16 kHz mono es el formato recomendado).
- Gestion de ficheros WAV con muestras enteras o en coma flotante.
- Inferencia en dispositivo: se ha probado en CPU de Linux x86-64 y en la CPU de un Pixel 11 Pro con LiteRT 1.4.2.
- Sin soporte de tool calling, agentes, vision ni audio en tiempo real (no probado).

## Casos de uso

- Subtitulado retroactivo de notas de voz: dividir grabaciones largas en locuciones de hasta 60 segundos y transcribirlas una a una en una app movil o en escritorio, sin enviar audio a la nube.
- Automatizacion de actas y apuntes de reunion: procesar fragmentos de audio japones en un portatil Linux, ajustando el corte previo a la transcripcion para respetar la ventana de 60 segundos.
- Doblaje y traduccion en dos fases: obtener la transcripcion japonesa de clips de video y enviarla a un modelo de traduccion en un pipeline posterior.
- Prototipado en Android con LiteRT: usar los ficheros `.tflite` directamente con la API de LiteRT (probado con LiteRT 1.4.2 en el Pixel 11 Pro) antes de portar el preprocesado y la busqueda voraz a Kotlin u otro lenguaje.
- Investigacion en ASR japonés de bajo presupuesto: evaluar variantes de preprocesado, gestion de silencios o postprocesado sobre la base de una implementacion de referencia reproducible.
- Archivo y busqueda de audio: transcribir un lote de grabaciones WAV en Linux (procesamiento tipico de 1,8 a 7,3 segundos por grabacion de 6 a 23 segundos en Intel Core Ultra 9 386H) e indexar el texto resultante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo documenta comparaciones de equivalencia y tiempos de ejecucion: coincidencia exacta, caracter por caracter, con el original (encoder float32 y busqueda voraz) en ocho grabaciones de FLEURS de entre 6,4 y 22,6 segundos; coincidencia de los 15 tokens de la salida en el Pixel 11 Pro con las once ficheros del modelo; y tiempos de 3,3 a 7,3 segundos por grabacion en una primera pasada y de 1,8 a 2,6 segundos en una segunda, con la carga del modelo incluida, en un Intel Core Ultra 9 386H con 4 hilos. Un audio de 57 segundos se transcribio con algunas diferencias de caracteres respecto a la transcripcion de sus cuatro partes, y no se comparo con el original.

## Requisitos de hardware

- El repositorio ocupa 1,1 GB; los ficheros del modelo (once `.tflite` mas `processor.npz` y `tokens.txt`) deben mantenerse juntos en una carpeta de 1,05 GB.
- Inferencia en CPU: en Linux x86-64 el proceso alcanzo un pico de unos 2,3 GB de memoria para grabaciones de 6 a 23 segundos y de unos 2,7 GB para una locucion de 57 segundos. El consumo de VRAM no aplica en las configuraciones probadas.
- No se recomienda GPU: en la GPU del Pixel 11 Pro con LiteRT 1.4.2, `decoder.tflite` no cargo y en cada fichero `stack` y en `lm.tflite` solo 43 de 418 a 1.030 operaciones se ejecutaron en la GPU.
- Opciones de despliegue: LiteRT (`ai-edge-litert==2.5.0` en Python 3.12 sobre Linux x86-64; LiteRT 1.4.2 en el Pixel 11 Pro) y el script `kanaria_litert.py`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, y esos frameworks SDK no aplican a ficheros LiteRT.
- Latencia conocida: 1,8 a 7,3 segundos por locucion en Intel Core Ultra 9 386H con 4 hilos (carga del modelo incluida).
- El modelo no se ha probado en Mac, Windows, iPhone, NPUs ni telefonos distintos del Pixel 11 Pro.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Idiomas | Licencia | Notas de rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Kanaria-v1.0-LiteRT (esta ficha) | Conversion LiteRT del RNNT original | No disponible | Locucion de hasta 60 s | Japones | Apache 2.0 | Salida identica al original en 8 grabaciones FLEURS; error speech no medido | Hugging Face, 166 descargas |
| Parakeet-Inc/kanaria (original) | RNNT en ONNX (encoder 8 bits por defecto, float32 opcional) | Aproximadamente 262 millones | Locucion de hasta 60 s | Japones | Apache 2.0 | Su model card publica tasas de error; la conversion no las traslada | Hugging Face, revision 3aa46a13 |
| ReazonSpeech k2 v2 | ASR japones con k2 (modelo origen del fine-tuning) | No disponible | No disponible | Japones | Apache 2.0 | No disponible | Hugging Face |
| ModernBERT-Ja-70M | Modelo de lenguaje, origen de parte del encoder | 70 millones | No disponible | Japones | MIT | No es un modelo ASR, no compara en tarea | Hugging Face |

Para comparar especificamente modelos LiteRT de reconocimiento de voz en japones no hay datos disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Busqueda voraz unicamente: se omite la busqueda por haces del original, que puede afectar a la calidad en condiciones de ruido.
- No se usa el encoder por defecto del original: la model card del original usa el encoder de 8 bits; esta conversion parte del float32.
- Error speech no medido: las tasas de error publicadas en la card original no corresponden a estos ficheros. Las ocho grabaciones de verificacion contienen errores, identicos en ambas implementaciones.
- Comportamiento en GPU deficiente: el decodificador no carga en GPU del Pixel 11 Pro y el encoder ejecuta una fraccion minima de operaciones en GPU; usar CPU.
- Sin app Android incluida: quien quiera un producto debe portar el preprocesado, los pasos entre ficheros y la busqueda voraz desde `kanaria_litert.py`.
- No probado en audio en directo, macOS, Windows, iPhone, NPUs ni telefonos distintos del Pixel 11 Pro.
- Sesgos no documentados: la model card no describe sesgos; al estar entrenado principalmente con audio japones, es previsible un sesgo hacia el japones estandar.
- Alucinacion: la model card no la cuantifica; el comportamiento observado es que un fichero de silencio digital puro produce una linea vacia.
- La licencia Apache 2.0 permite uso comercial; se deben conservar `LICENSE`, `NOTICE` y `LICENSE-MIT-ModernBERT-Ja-70M.txt` por las dependencias ReazonSpeech k2 v2 (Apache 2.0) y ModernBERT-Ja-70M (MIT).
- Se necesita Python 3.12 y `ai-edge-litert==2.5.0` en Linux x86-64; en Ubuntu y Debian hay que instalar `python3-venv`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/Kanaria-v1.0-LiteRT
- Modelo original Kanaria: https://huggingface.co/Parakeet-Inc/kanaria
- Revision de origen de los ficheros: https://huggingface.co/Parakeet-Inc/kanaria/tree/3aa46a13011f357e7acb029e1ab0b4fa0986036a
- Modelo origen del fine-tuning (ReazonSpeech k2 v2): https://huggingface.co/reazon-research/reazonspeech-k2-v2
- Encoder base (ModernBERT-Ja-70M): https://huggingface.co/sbintuitions/modernbert-ja-70m
- Dataset de verificacion (FLEURS): https://huggingface.co/datasets/google/fleurs
- Licencia: https://huggingface.co/mlboydaisuke/Kanaria-v1.0-LiteRT/blob/main/LICENSE
- Aviso de terceros: https://huggingface.co/mlboydaisuke/Kanaria-v1.0-LiteRT/blob/main/NOTICE
- Licencia MIT de ModernBERT-Ja-70M: https://huggingface.co/mlboydaisuke/Kanaria-v1.0-LiteRT/blob/main/LICENSE-MIT-ModernBERT-Ja-70M.txt
