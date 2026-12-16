# AtomGradient/Qwen3-Chronos-ASR-0.6B

## Resumen

Qwen3-Chronos-ASR-0.6B es un paquete de reconocimiento automático del habla (ASR) derivado de los pesos de Qwen/Qwen3-ASR-0.6B, adaptado por AtomGradient para su uso con el SDK Chronos 0.6.15 en dispositivos Apple (Metal / Accelerate). El modelo se distribuye en safetensors de 8 bits y está pensado para inferencia local en hardware Apple, con una huella de repositorio de aproximadamente 1,0 GB.

La relevancia de este paquete es de integración más que de investigación: no introduce una arquitectura nueva, sino que reempaqueta los pesos de un modelo ASR de 0,6 mil millones de parámetros para que funcionen con un runtime específico (chronos-infer==0.6.15) y un backend concreto (Apple Metal mediante Accelerate). El autor no publica resultados de benchmarks, licencia explícita ni lista de idiomas en la información disponible.

Al tratarse de un paquete de adaptación con cero descargas y cero likes en el momento de la consulta, debe considerarse un artefacto experimental o de nicho, no un modelo listo para producción sin validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen3-ASR (modelo ASR de tipo transformer); detalles internos no disponibles |
| Parametros totales | 0,6B (según el nombre del modelo; alcance del recuento no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit (safetensors 8-bit) |
| Idiomas soportados | No disponibles; el ejemplo de la model card usa `language="english"` |
| Licencia | No disponible |
| Formato de pesos | safetensors (8-bit), más archivos puente `.v9rk` para funciones de memoria opcionales de Chronos |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento. Lo único que se indica es que el paquete adapta los pesos de Qwen/Qwen3-ASR-0.6B para el backend Apple Metal / Accelerate del SDK Chronos 0.6.15, y que los pesos se almacenan en safetensors de 8 bits. No hay información sobre número de tokens de entrenamiento, composición del dataset, ni sobre si se aplicó RLHF, DPO o algún ajuste posterior.

El elemento técnico diferencial del paquete es el formato de distribución: incluye un manifiesto con tamaños y checksums SHA-256 de los archivos requeridos por el SDK, y archivos puente `.v9rk` que habilitan funciones opcionales de memoria de Chronos. La inferencia se realiza mediante la clase `ASRSession` del paquete `chronos-infer==0.6.15`, abriendo el modelo con `ASRSession.open_apple(...)`.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) mediante `model.transcribe(samples, language=...)`.
- Entrada de audio restringida a WAV PCM de 16 kHz, mono y 16 bits; el ejemplo de la model card valida explícitamente estas condiciones y lanza `ValueError` si no se cumplen.
- Selección de idioma mediante el parámetro `language` (el ejemplo usa `"english"`; no se documenta la lista completa de idiomas).
- Ejecución local en Apple Metal / Accelerate mediante el SDK Chronos.
- Funciones opcionales de memoria de Chronos a través de los archivos puente `.v9rk`.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción local en macOS para notas de voz: el modelo se ejecuta con `ASRSession.open_apple` sobre hardware Apple y convierte grabaciones de 16 kHz mono en texto sin enviar audio a la nube, lo que resulta adecuado para flujos con requisitos de privacidad.
- Dictado en aplicaciones de escritorio para Apple Silicon: al integrarse como SDK Python (`chronos-infer`), puede incrustarse en utilidades de productividad que capturan audio del micrófono y muestran la transcripción en tiempo real.
- Subtitulado de grabaciones pregrabadas en inglés: el ejemplo de la model card procesa un archivo `speech.wav` completo, por lo que encaja en pipelines por lotes de transcripción de reuniones o clases.
- Prototipado de asistentes de voz en local: sirve como componente ASR en una cadena voz-a-texto antes de un LLM, aprovechando la huella reducida (repo de 1,0 GB) para pruebas en un portátil Apple.
- Evaluación de la calidad de ASR en inglés para equipos que comparan modelos de 0,6B en dispositivos: el paquete permite medir latencia y precisión en Metal sin infraestructura GPU dedicada.
- Integración en herramientas de accesibilidad: transcripción de comandos de voz o lectura de contenido hablado en aplicaciones de escritorio para usuarios con dificultades motoras.
- Base para experimentos de memoria con Chronos: los archivos `.v9rk` permiten probar las funciones opcionales de memoria del SDK sobre un modelo ASR pequeño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible de forma oficial; el repositorio ocupa 1,0 GB en safetensors de 8 bits, por lo que la huella de pesos es del orden de 1 GB, a la que hay que sumar el overhead del runtime y del audio en memoria.
- GPU recomendadas: hardware Apple con soporte Metal (Apple Silicon); el paquete está diseñado para `ASRSession.open_apple`, no para CUDA.
- Compatibilidad con GPU de consumo: no se documenta soporte para RTX 4090, A100, H100 ni otras GPU NVIDIA; el backend indicado es exclusivamente Apple Metal / Accelerate.
- Opciones de despliegue: SDK `chronos-infer==0.6.15` con `ASRSession.open_apple`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Chronos-ASR-0.6B | 0,6B (no verificado) | No disponible | Sin benchmarks publicados | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-ASR-0.6B | 0,6B | No disponible | No disponible en esta ficha | No disponible | Hugging Face (modelo original) |
| Otras alternativas ASR de ~0,6B | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es con el modelo original Qwen/Qwen3-ASR-0.6B, del que este paquete adapta los pesos. No se dispone de datos de rendimiento ni de licencia para establecer una comparativa cuantitativa con otras alternativas.

## Limitaciones y advertencias

- Licencia no disponible: no puede confirmarse si se permite uso comercial; debe consultarse el archivo NOTICE.md y la licencia del modelo original Qwen/Qwen3-ASR-0.6B antes de cualquier despliegue.
- El alcance del recuento de parámetros no está verificado; el tamaño de 0,6B proviene del nombre del modelo, no de una medición confirmada.
- El ejemplo de la model card solo cubre inglés (`language="english"`); no hay lista de idiomas soportados, por lo que el multilingüismo no está garantizado.
- La entrada de audio está restringida a WAV PCM 16 kHz mono 16 bits; cualquier otro formato requiere conversión previa.
- Dependencia fuerte de un SDK concreto (`chronos-infer==0.6.15`) y de un backend concreto (Apple Metal / Accelerate); no hay portabilidad documentada a Linux/CUDA.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validación comunitaria.
- Sin benchmarks publicados: no hay evidencia cuantitativa de precisión (WER) ni de latencia.
- Riesgo de alucinación en transcripción: como todo modelo ASR, puede generar texto plausible en audio ruidoso o silencioso; no se documentan mecanismos de mitigación.
- Los archivos `.v9rk` habilitan funciones opcionales de memoria de Chronos; su comportamiento y requisitos no están detallados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/AtomGradient/Qwen3-Chronos-ASR-0.6B
- Modelo original: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Aviso de atribución de pesos: NOTICE.md (referenciado en la model card, sin URL directa en la información disponible)
