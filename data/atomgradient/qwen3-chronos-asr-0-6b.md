# AtomGradient/Qwen3-Chronos-ASR-0.6B

## Resumen

Qwen3-Chronos-ASR-0.6B es un paquete de reconocimiento automatico del habla (ASR) derivado de los pesos de Qwen/Qwen3-ASR-0.6B, adaptado por AtomGradient para ejecutarse en el runtime Chronos 0.6.16 sobre Apple Metal y Accelerate. El modelo se distribuye en safetensors de 8 bits y esta pensado para inferencia on-device en hardware Apple, con un flujo de uso basado en el SDK `chronos-infer`.

El paquete no introduce un modelo nuevo: reempaqueta y cuantiza a 8 bits los pesos originales de Qwen3-ASR-0.6B para que funcionen con el backend de Chronos. La model card documenta un unico caso de uso: transcripcion de audio en ingles en formato WAV de 16 kHz, mono y PCM de 16 bits, cargado como muestras normalizadas entre -1 y 1.

Su relevancia es acotada: se trata de un artefacto de adaptacion con 30 descargas y sin datos publicados de licencia, idiomas ni benchmarks. Resulta util unicamente para quienes ya trabajan con el SDK Chronos en macOS y necesitan un modelo ASR pequeno (0.6B) cuantizado a 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Qwen/Qwen3-ASR-0.6B; la model card no especifica la arquitectura interna) |
| Parametros totales | no disponible (el nombre del paquete indica 0.6B; el recuento no esta verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (safetensors 8-bit) |
| Idiomas soportados | ingles (unico idioma documentado en el ejemplo de la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (8-bit), con ficheros puente `.v9rk` para funciones opcionales de memoria de Chronos |

Otros datos del repositorio: tamano del repo 1.0 GB, creado el 2026-12-15 y actualizado el 2026-12-16. Incluye un `manifest` con tamanos y checksums SHA-256 de los ficheros que requiere el SDK, y un fichero `NOTICE.md` con la atribucion de los pesos originales.

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento. Lo unico documentado es el origen: el paquete adapta los pesos de Qwen/Qwen3-ASR-0.6B al backend de Chronos 0.6.16 sobre Apple Metal / Accelerate, con cuantizacion a 8 bits en formato safetensors. No se indican datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo etapas de ajuste (RLHF, DPO u otras).

La innovacion tecnica del paquete es de integracion, no de modelado: expone los pesos a traves de la clase `ASRSession` del SDK `chronos-infer` (metodo `ASRSession.open_apple` y `transcribe(samples, language="english")`), y anade ficheros `.v9rk` que habilitan funciones opcionales de memoria de Chronos. El pipeline de audio esperado es estricto: 16 kHz, mono, PCM de 16 bits, convertido a flotantes dividiendo por 32768.

## Capacidades

- Reconocimiento automatico del habla en ingles sobre audio WAV de 16 kHz, mono y PCM de 16 bits.
- Transcripcion de audio mediante el SDK `chronos-infer` 0.6.16 en el backend Apple Metal / Accelerate.
- Inferencia on-device con pesos cuantizados a 8 bits.
- Funciones opcionales de memoria de Chronos mediante los ficheros puente `.v9rk`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes, razonamiento multi-paso ni multilingueismo.

## Casos de uso

- Transcripcion local en macOS: cargar un fichero `speech.wav` de 16 kHz mono y obtener el texto con `model.transcribe(samples, language="english").text`, sin salir del equipo.
- Dictado en aplicaciones de escritorio para Apple Silicon: el modelo de 0.6B en 8 bits cabe en el flujo de trabajo de un portatil y se integra via `chronos-infer` en una app nativa.
- Prototipado de pipelines ASR con Chronos: usar el paquete como modelo de referencia para validar el SDK `chronos-infer` 0.6.16 antes de desplegar otros modelos del mismo runtime.
- Verificacion de integridad en despliegue: el `manifest` con SHA-256 permite comprobar los ficheros descargados antes de cargarlos en produccion.
- Pruebas de cuantizacion 8-bit en ASR: comparar la salida del paquete 8-bit frente a los pesos originales de Qwen3-ASR-0.6B en el mismo audio de entrada.
- Experimentos con funciones de memoria de Chronos: mantener los ficheros `.v9rk` junto al modelo para evaluar las capacidades opcionales de memoria del runtime.
- Transcripcion de notas de voz o grabaciones de reuniones en ingles en entornos sin conexion, siempre que el audio se preprocese al formato exigido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El unico dato de tamano es el del repositorio (1.0 GB) con pesos en safetensors 8-bit; no se confirma el peso real en memoria.
- Backend soportado: Apple Metal / Accelerate, mediante `ASRSession.open_apple` del SDK `chronos-infer` 0.6.16.
- GPU recomendadas: no disponible. El paquete esta orientado a hardware Apple con Metal; no se documenta compatibilidad con A100, H100, RTX 4090 ni otras GPU.
- Cabe en GPU de consumo: no confirmado; el diseno on-device y la cuantizacion 8-bit apuntan a equipos Apple, pero no hay requisitos minimos publicados.
- Opciones de despliegue: `chronos-infer==0.6.16` con el backend Apple Metal / Accelerate. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-Chronos-ASR-0.6B | no disponible (nombre indica 0.6B) | no disponible | no disponible | Hugging Face, 30 descargas | Paquete 8-bit para Chronos en Apple Metal; solo ingles documentado |
| Qwen/Qwen3-ASR-0.6B | no disponible | no disponible | no disponible | Hugging Face (origen) | Pesos originales de los que deriva este paquete |
| Otras alternativas ASR de ~0.6B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

La comparativa se limita al modelo de origen porque la informacion disponible no incluye especificaciones de terceros.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; el paquete incluye `NOTICE.md` con atribucion a Qwen/Qwen3-ASR-0.6B, pero la licencia efectiva no se indica.
- Solo se documenta ingles; no hay evidencia de soporte multilingue.
- El pipeline de audio es restrictivo: 16 kHz, mono, PCM de 16 bits; cualquier otra frecuencia, numero de canales o profundidad provoca un error en el codigo de ejemplo.
- Dependencia fuerte del SDK `chronos-infer==0.6.16` y del backend Apple Metal / Accelerate; no hay ruta de despliegue documentada para Linux, CUDA u otros entornos.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir del nombre del paquete.
- Repositorio con muy poca adopcion (30 descargas, 0 likes) y sin benchmarks publicados; no hay evidencia de calidad de transcripcion (WER) frente a los pesos originales.
- Riesgo de alucinacion en ASR: no se documenta comportamiento ante silencios, ruido o audio fuera de dominio.
- Los ficheros `.v9rk` son opcionales, pero deben conservarse junto al modelo si se quieren usar las funciones de memoria de Chronos.
- Fecha de creacion del repositorio posterior a la fecha actual de referencia; tratar los metadatos con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/AtomGradient/Qwen3-Chronos-ASR-0.6B
- Modelo de origen: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Aviso de atribucion de pesos: NOTICE.md dentro del repositorio del modelo
