# mlboydaisuke/Bambu-Breeze-LiteRT

## Resumen

Bambu-Breeze-LiteRT es una conversion no oficial del modelo de texto a voz Bambu Breeze v1.1 (desarrollado por Achilles822) a tres ficheros LiteRT/TFLite para ejecucion en dispositivo. El modelo original es un fine-tuning de Kokoro-82M de hexgrad, con 82 millones de parametros, especializado en sintesis de voz en vietnamita con diez voces (cuatro femeninas y seis masculinas, diferenciadas por genero y region: norte o sur de Vietnam). Esta version, publicada por mlboydaisuke, reescribe en NumPy los pasos intermedios entre los tres ficheros y mantiene los pesos en float32.

La relevancia de esta ficha radica en que permite ejecutar un TTS vietnamita de calidad en CPU sin GPU, con un pico de memoria de aproximadamente 1,2 GB y tiempos de inferencia de 1,4 a 4,4 segundos para audios de 1,3 a 5,9 segundos en un Intel Core Ultra 9 386H con 4 hilos. Es un caso practico de despliegue on-device con LiteRT, aunque el propio autor advierte de que la velocidad aun esta en ajuste y de que no hay codigo de aplicacion Android incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (fine-tuning de Bambu Breeze v1.1); inferencia en tres etapas LiteRT: text.tflite, prosody.tflite y decoder.tflite |
| Parametros totales | 82 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | Float32 (pesos sin cuantizar en los tres ficheros TFLite) |
| Idiomas soportados | Vietnamita (vi); palabras en ingles dentro del texto vietnamita se pronuncian con acento vietnamita |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite/LiteRT (text.tflite 78 MB, prosody.tflite 33,7 MB, decoder.tflite 219 MB), source.f32, carpeta voices/ y codigo Python |
| Tamano del repositorio | 0,3 GB |
| Frecuencia de salida | 24 kHz, mono, 16 bits |
| Voces | 10 (4 femeninas, 6 masculinas) |

## Arquitectura y entrenamiento

El modelo subyacente es Bambu Breeze v1.1, un fine-tuning de Kokoro-82M (hexgrad) con 82 millones de parametros. Kokoro es un modelo de sintesis de voz de arquitectura ligera orientada a inferencia eficiente; Bambu Breeze lo adapta al vietnamita. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se emplearon tecnicas de RLHF o DPO, por lo que esos datos no estan disponibles.

La conversion a LiteRT divide la inferencia en tres modelos encadenados: `text.tflite` transforma sonidos en duraciones y caracteristicas (78 MB, float32); `prosody.tflite` convierte caracteristicas en tono y nivel de ruido (33,7 MB, float32); y `decoder.tflite` genera audio a partir de caracteristicas, tono, nivel de ruido y un espectro armonico (219 MB, float32). El espectro armonico se calcula con nueve pesos y un sesgo almacenados en `source.f32`. Los pasos intermedios entre los tres ficheros se reescribieron en NumPy, y el procesamiento de texto vietnamita proviene del codigo original sin cambios (carpeta `code/`, paquete sea-g2p). La conversion se hizo desde la revision 53ef1c1b del modelo original.

## Capacidades

- Sintesis de voz en vietnamita a partir de texto, con diez voces diferenciadas por genero y region (norte o sur).
- Lectura de numeros y palabras en ingles incrustadas en texto vietnamita (con acento vietnamita en el caso del ingles).
- Procesamiento de textos largos: la entrada puede ser una frase o la ruta de un fichero UTF-8, y el texto largo se lee por fragmentos.
- Control de velocidad mediante el parametro `--speed` (por ejemplo, `--speed 1.2`).
- Salida de audio WAV a 24 kHz, mono, 16 bits.
- Ejecucion en CPU en dispositivo con LiteRT; verificado en Linux x86-64 y en un Pixel 11 Pro.
- No soporta tool calling, agentes, vision ni audio de entrada; es exclusivamente un modelo de texto a voz.

## Casos de uso

- Lectura de noticias o articulos en vietnamita: el modelo acepta un fichero UTF-8 y lee el texto por fragmentos, lo que permite convertir articulos largos a audio sin dividir manualmente el contenido.
- Asistentes de voz on-device para hablantes de vietnamita: al ejecutarse en CPU con LiteRT y un pico de memoria de unos 1,2 GB, puede integrarse en aplicaciones moviles o de escritorio sin depender de la nube.
- Accesibilidad para personas con discapacidad visual: la salida WAV a 24 kHz y las diez voces permiten generar audiolibros o avisos hablados con voces regionales del norte o del sur.
- Aprendizaje de idiomas: la disponibilidad de voces masculinas y femeninas de ambas regiones facilita practicar la pronunciacion y distinguir acentos regionales del vietnamita.
- Prototipado de interfaces conversacionales: el script `bambu_breeze_litert.py` y el paquete sea-g2p permiten construir rapidamente demos de TTS en Linux x86-64 con Python 3.12.
- Generacion de avisos o locuciones con numeros: el modelo lee numeros y palabras en ingles dentro del texto vietnamita, util para anuncios de precios, horarios o mensajes de atencion al cliente.
- Evaluacion de despliegue con LiteRT: sirve como referencia para medir latencia y consumo de memoria de un TTS de 82 millones de parametros en CPU antes de portarlo a una aplicacion Android.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (tipo WER sobre conjuntos publicos) en la informacion disponible. La model card incluye comprobaciones cualitativas y medidas de latencia:

| Prueba | Resultado |
|---|---|
| Longitud de audio frente al original (8 textos cortos, 5 voces) | Identica en todas las grabaciones |
| Transcripcion por reconocedor de voz vietnamita | Las mismas palabras que el original |
| Similitud de espectro de magnitud (coseno) frente al original | 0,998 o superior |
| Similitud de salida en Pixel 11 Pro frente a Linux (coseno) | 1,0000 |
| Latencia en Intel Core Ultra 9 386H, 4 hilos (audios de 1,3 a 5,9 s) | 1,4 a 4,4 s por ejecucion, dos ejecuciones, carga del modelo incluida |
| Latencia para audio de 34 s | 11,6 s y 16,7 s |
| Pico de memoria del proceso | Aproximadamente 1,2 GB |

Las muestras no son identicas al original porque el modelo introduce ruido aleatorio. Los WER de la model card original no se volvieron a medir sobre estos ficheros.

## Requisitos de hardware

- VRAM: no requiere GPU; la ejecucion verificada es en CPU. Pico de memoria del proceso de aproximadamente 1,2 GB en el equipo de prueba.
- GPU recomendadas: no aplica; la model card indica explicitamente usar la CPU. En el Pixel 11 Pro, `text.tflite` no cargo en la GPU y los otros dos ficheros no se probaron alli.
- Cabe en cualquier equipo consumer con CPU x86-64 y al menos 1,2 GB de RAM libre; tambien se verifico en un Pixel 11 Pro con LiteRT 1.4.2.
- Opciones de despliegue: LiteRT (ai-edge-litert 2.5.0 en Linux; 1.4.2 en el Pixel 11 Pro), con Python 3.12, NumPy, sea-g2p 0.13.0 y huggingface_hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: 1,4 a 4,4 segundos por ejecucion para audios de 1,3 a 5,9 segundos (carga incluida) y 11,6 a 16,7 segundos para 34 segundos de audio, en un Intel Core Ultra 9 386H con 4 hilos y equipo compartido con otras tareas.
- No probado en Mac, Windows, iPhone, NPU ni telefonos distintos del Pixel 11 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Bambu-Breeze-LiteRT (esta ficha) | 82 M | Vietnamita | LiteRT/TFLite float32 | Apache 2.0 | Conversion no oficial; 10 voces; ejecucion en CPU verificada en Linux y Pixel 11 Pro |
| Bambu Breeze v1.1 (Achilles822/bambu-breeze) | 82 M | Vietnamita (configurable a otros idiomas para textos completos) | ONNX (version CPU) | Apache 2.0 | Modelo original; la conversion mantiene sus voces y su procesamiento de texto |
| Kokoro-82M (hexgrad) | 82 M | Multiples idiomas | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Modelo base del que deriva Bambu Breeze |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Frases muy cortas pueden sonar distorsionadas, igual que en el modelo original; se recomienda combinar una a tres palabras con una frase mas larga. Los textos con menos de tres sonidos (por ejemplo, una sola vocal) terminan con error.
- Usar la CPU: `text.tflite` no cargo en la GPU del Pixel 11 Pro y los otros dos ficheros no se probaron en GPU.
- Solo vietnamita: el original permite configurar otros idiomas para textos completos, pero este comando siempre esta fijado a vietnamita. Las palabras en ingles dentro del texto vietnamita reciben acento vietnamita.
- Los WER de la model card original no se volvieron a medir sobre estos ficheros.
- No se incluye codigo de aplicacion Android: una app debe portar el procesamiento de texto de `code/`, el paquete sea-g2p y los pasos de `bambu_breeze_litert.py`.
- No probado en Mac, Windows, iPhone, NPU ni telefonos distintos del Pixel 11 Pro.
- La velocidad aun esta en ajuste segun el autor; los tiempos de inferencia pueden variar entre versiones.
- El modelo mezcla ruido aleatorio, por lo que las salidas no son identicas entre ejecuciones.
- Es una conversion no oficial: el autor original del modelo es Achilles822 y el modelo base es Kokoro-82M de hexgrad; la licencia Apache 2.0 se hereda del original.
- Riesgo de alucinacion no aplica en el sentido habitual (es un TTS), pero si puede producir pronunciaciones incorrectas en textos fuera de dominio o con caracteres no soportados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mlboydaisuke/Bambu-Breeze-LiteRT
- Modelo original Bambu Breeze: https://huggingface.co/Achilles822/bambu-breeze
- Revision del modelo original usada en la conversion: https://huggingface.co/Achilles822/bambu-breeze/tree/53ef1c1b81d01ba277741dbb8bfc3ab4ab722548
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Licencia: https://huggingface.co/mlboydaisuke/Bambu-Breeze-LiteRT/blob/main/LICENSE
