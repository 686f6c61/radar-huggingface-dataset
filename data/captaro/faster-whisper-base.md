# captaro/faster-whisper-base

## Resumen

`captaro/faster-whisper-base` es un espejo (mirror) sin modificaciones del modelo `Systran/faster-whisper-base`, una conversion a CTranslate2 del modelo Whisper base de OpenAI. Lo mantiene el usuario Captaro para garantizar que su aplicacion de escritorio pueda descargar siempre los pesos que utiliza, ya que los ficheros son identicos byte a byte al original y se acompanan de sus hashes SHA-256 para verificacion.

El modelo subyacente es Whisper base, un modelo de reconocimiento automatico del habla (ASR) de tipo encoder-decoder transformer con aproximadamente 74 millones de parametros, entrenado por OpenAI sobre datos multilingues. La version de SYSTRAN lo convierte al formato CTranslate2, lo que permite inferencia optimizada en CPU y GPU con cuantizacion int8 y fp16, reduciendo el consumo de memoria y aumentando el rendimiento frente a la implementacion original de PyTorch.

Es relevante ahora porque los modelos Whisper en formato CTranslate2 se han convertido en el estandar de facto para transcripcion local en aplicaciones de escritorio y servidores sin GPU dedicada, y este espejo asegura la disponibilidad continua de una revision concreta ante posibles cambios o retiradas del repositorio original. La licencia MIT permite uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base de OpenAI), convertido a CTranslate2 |
| Parametros totales | Aproximadamente 74 millones (Whisper base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (Whisper base usa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; CTranslate2 soporta int8, int8_float16, float16 y float32 |
| Idiomas soportados | No disponibles en la informacion proporcionada (Whisper base es multilingue) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (`model.bin`), con `config.json`, `tokenizer.json` y `vocabulary.txt` |

## Arquitectura y entrenamiento

El modelo es Whisper base de OpenAI en su variante convertida a CTranslate2 por SYSTRAN. Whisper emplea una arquitectura transformer encoder-decoder disenada para reconocimiento automatico del habla y traduccion de voz: el encoder procesa espectrogramas log-Mel de ventanas de audio de 30 segundos y el decoder genera tokens de texto de forma autoregresiva. La variante "base" cuenta con 6 capas de encoder y 6 capas de decoder, con una dimension de modelo de 512 y 8 cabezas de atencion, sumando aproximadamente 74 millones de parametros.

El entrenamiento original de Whisper fue realizado por OpenAI sobre una gran coleccion de audio supervisado multilingue (aproximadamente 680.000 horas segun la documentacion publica de Whisper), combinando datos de transcripcion y traduccion. La conversion a CTranslate2 realizada por SYSTRAN no modifica los pesos: transforma el grafo computacional para aprovechar kernels optimizados y soporte de cuantizacion, lo que permite ejecutar el modelo con menor huella de memoria y mayor velocidad. No se dispone de informacion adicional sobre el proceso de entrenamiento especifico en la documentacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en multiples idiomas, segun las capacidades del Whisper base original.
- Traduccion de voz a texto en ingles para audio en otros idiomas (capacidad nativa de Whisper).
- Deteccion de idioma y marcas de tiempo a nivel de segmento (funcionalidad estandar de Whisper).
- Procesamiento de audio en ventanas de 30 segundos con segmentacion automatica para audios mas largos.
- Inferencia optimizada mediante CTranslate2, con soporte de cuantizacion int8 y fp16.
- No dispone de soporte de tool calling, agentes, vision ni modo de razonamiento extendido, al tratarse de un modelo ASR especializado.
- Capacidades multilingues: el modelo original Whisper base soporta decenas de idiomas, aunque la informacion proporcionada no detalla la lista exacta.

## Casos de uso

- Transcripcion local en aplicaciones de escritorio: el modelo puede integrarse en apps de notas o dictado que transcriban audio sin conexion, aprovechando el formato CTranslate2 para ejecutarse en CPU con cuantizacion int8 y un consumo de memoria reducido (menos de 1 GB).
- Subtitulado automatico de videos: genera transcripciones con marcas de tiempo que pueden convertirse a formatos SRT o VTT, adecuado para contenido en varios idiomas gracias a la naturaleza multilingue de Whisper.
- Actas y resumenes de reuniones: combinado con un modelo de lenguaje posterior, transcribe grabaciones de reuniones y alimenta un pipeline de resumen; la ventana de 30 segundos con segmentacion permite procesar audios largos.
- Atencion al cliente con analisis de llamadas: transcripcion de grabaciones de call center para analisis de calidad y busqueda de texto, ejecutable en servidores sin GPU dedicada.
- Accesibilidad: generacion de subtitulos en tiempo casi real para personas con discapacidad auditiva en aplicaciones de videoconferencia, con latencia baja en CPU moderna.
- Pipelines de investigacion en procesamiento de voz: punto de partida ligero para experimentos de ASR, comparacion de cuantizaciones o evaluacion de calidad frente a modelos mayores (small, medium, large), dado su bajo coste computacional.
- Indexacion y busqueda de archivos de audio: transcripcion masiva de archivos para construir indices de texto buscable, aprovechando el rendimiento de CTranslate2 en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en fp16; menos de 0,5 GB con cuantizacion int8 (los pesos `model.bin` ocupan unos 145 MB en el repositorio).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; funciona bien en GTX 1050, RTX 2060, RTX 3060, RTX 4090, A100 o H100, aunque el modelo es lo bastante pequeno para no requerir GPU dedicada.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en GPUs integradas; tambien se ejecuta en CPU.
- Opciones de despliegue: faster-whisper (libreria Python basada en CTranslate2), WhisperX, servidores compatibles con CTranslate2, integracion en aplicaciones de escritorio mediante la libreria faster-whisper; no es compatible directamente con llama.cpp ni Ollama, que son para modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en CPU moderna con int8, Whisper base suele transcribir audio mas rapido que tiempo real, pero no se aportan cifras concretas en la documentacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (audio) | Licencia | Disponibilidad |
|---|---|---|---|---|
| captaro/faster-whisper-base (este) | ~74 M | Ventanas de 30 s | MIT | Hugging Face (espejo) |
| Systran/faster-whisper-base | ~74 M | Ventanas de 30 s | MIT | Hugging Face (original) |
| Systran/faster-whisper-small | ~244 M | Ventanas de 30 s | MIT | Hugging Face |
| openai/whisper-base | ~74 M | Ventanas de 30 s | MIT | Hugging Face (PyTorch original) |

La diferencia principal frente a `Systran/faster-whisper-base` es unicamente la procedencia del espejo: los ficheros son identicos byte a byte. Frente a `openai/whisper-base`, la version CTranslate2 ofrece inferencia mas rapida y menor consumo de memoria, a cambio de requerir la libreria faster-whisper o CTranslate2 en lugar de transformers. Frente a `faster-whisper-small`, este modelo es mas ligero y rapido pero con menor precision en tareas de transcripcion.

## Limitaciones y advertencias

- Al ser un espejo de terceros, la disponibilidad y el mantenimiento dependen de Captaro; el repositorio original de SYSTRAN es la fuente canonica.
- Whisper base tiene menor precision que las variantes small, medium y large, especialmente en audio con ruido, acentos marcados o vocabulario tecnico.
- Riesgo de alucinacion en segmentos de silencio o audio de baja calidad, comportamiento conocido de la familia Whisper.
- La informacion proporcionada no detalla la lista exacta de idiomas soportados ni el rendimiento por idioma.
- La licencia MIT permite uso comercial sin restricciones, pero conviene verificar la licencia del modelo original de OpenAI (tambien MIT) y de la conversion de SYSTRAN.
- No es un modelo de lenguaje: no genera texto libre ni responde preguntas; su unica funcion es ASR y traduccion de voz.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy limitado y poca validacion comunitaria del espejo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/captaro/faster-whisper-base
- Modelo original espejado: https://huggingface.co/Systran/faster-whisper-base
- Revision concreta espejada: https://huggingface.co/Systran/faster-whisper-base/tree/ebe41f70d5b6dfa9166e2c581c45c9c0cfc57b66
- Modelo Whisper base de OpenAI: https://huggingface.co/openai/whisper-base
- Libreria faster-whisper: https://github.com/SYSTRAN/faster-whisper
- CTranslate2: https://github.com/OpenNMT/CTranslate2
