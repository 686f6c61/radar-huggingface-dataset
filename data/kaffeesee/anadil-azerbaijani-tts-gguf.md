# Kaffeesee/Anadil-Azerbaijani-TTS-GGUF

## Resumen

Anadil Azerbaijani TTS GGUF es una conversión a formato GGUF de cuantización Q8_0 del modelo Anadilorg/Anadil_Azerbaijani_TTS, un adaptador LoRA de texto a voz para azerbaiyano construido sobre openbmb/VoxCPM2. Lo desarrolla el usuario Kaffeesee y su propósito es empaquetar el modelo fusionado en un único fichero de 2,95 GB compatible con audio.cpp, el runtime de inferencia de audio basado en ggml. No se ha reentrenado nada: el adaptador se ha fusionado con los pesos base y se ha convertido al formato GGUF.

La relevancia de esta ficha es acotada pero concreta: VoxCPM2 sin adaptación lee azerbaiyano con acento turco (pronuncia la schwa como e, y la q y la x como k), y este adaptador corrige ese comportamiento. En una evaluación con tres textos de entre 10 y 55 palabras, la tasa de error de palabras medida con Whisper large-v3-turbo baja del 62 % al 24 %, y la métrica UTMOS sube de 3,37 a 3,54.

El modelo es un caso de uso muy específico: TTS para un único idioma de bajos recursos, distribuido en un formato que permite ejecución local sin depender de PyTorch. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el adaptador original está marcado por su autor como versión alpha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VoxCPM2 (familia de modelo TTS de OpenBMB) con adaptador LoRA fusionado; VAE de audio propio de VoxCPM2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8 bits); el repositorio solo contiene esta cuantización |
| Idiomas soportados | azerbaiyano (az) |
| Licencia | MIT (adaptador, Anadilorg); Apache 2.0 (pesos base VoxCPM2, OpenBMB) |
| Formato de pesos | GGUF (fichero `anadil-azerbaijani-tts-q8_0.gguf`, 2.954.997.024 bytes) |
| Tamano del repositorio | 3,0 GB |
| Modelo base | Anadilorg/Anadil_Azerbaijani_TTS (adaptador LoRA r=32, alpha=32) |
| Runtime de inferencia | audio.cpp (familia voxcpm2), convertidor v0.9.5 |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo subyacente es VoxCPM2 de OpenBMB, un sistema de síntesis de voz que combina un modelo generativo de audio con un VAE de audio (`audiovae.pth`). Sobre los pesos base en BF16 se aplicó el adaptador LoRA de Anadilorg mediante la fórmula W + (alpha / r) * B @ A en las 192 capas adaptadas, con r=32 y alpha=32, manteniendo los pesos de VoxCPM2 en BF16. La fusión no implicó ningún reentrenamiento adicional.

La conversión a GGUF se realizó con el convertidor de audio.cpp v0.9.5, usando el comando `audiocpp_gguf --family voxcpm2` con las entradas de pesos del modelo y del VAE de audio, y tipo de cuantización q8_0. No se dispone de información sobre el dataset de entrenamiento del adaptador: la model card original pide revisar los términos de licencia de los datos de entrenamiento pero no los nombra. Tampoco hay datos sobre número de tokens, composición del corpus ni si se usó RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en azerbaiyano a partir de texto escrito.
- Pronunciación adaptada al azerbaiyano: corrige los rasgos de acento turco del modelo base (schwa, q y x).
- Clonación de voz: la model card menciona que, al clonar una voz, la salida se inclina ligeramente hacia el hablante de entrenamiento del adaptador.
- Inferencia local mediante audio.cpp, con soporte de backend Vulkan.
- Generación con control de pasos de muestreo (la evaluación usó 10 pasos) y semilla fija.
- No dispone de tool calling, razonamiento multi-paso, visión ni audio de entrada; es exclusivamente un modelo de generación de voz.

## Casos de uso

- Lectura de contenido en azerbaiyano para aplicaciones de accesibilidad: convertir artículos o documentos a audio con pronunciación correcta, usando el fichero GGUF en audio.cpp sin necesidad de infraestructura GPU dedicada.
- Locución para medios digitales y podcasts en azerbaiyano: generar narraciones a partir de guiones de 10 a 55 palabras por segmento, el rango en el que se validó el modelo, y concatenar los fragmentos.
- Prototipado de asistentes de voz en azerbaiyano: integrar el GGUF en un pipeline local de STT + LLM + TTS donde el componente de síntesis debe ejecutarse en el mismo equipo, aprovechando el backend Vulkan de audio.cpp.
- Señalización y avisos automatizados en transporte o comercio: mensajes cortos pregrabados dinámicamente en azerbaiyano, donde la latencia de un modelo de 3 GB en formato Q8_0 es manejable.
- Evaluación de TTS para idiomas de bajos recursos: servir como referencia reproducible (seed 42, 10 pasos) para comparar calidad con Whisper y UTMOS frente a otras aproximaciones.
- Investigación sobre adaptadores LoRA en modelos de audio: el repositorio documenta la fusión exacta (r=32, alpha=32, 192 capas) y el comando de conversión, lo que facilita reproducir el proceso con otros adaptadores.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de la model card, medidos sobre tres textos en azerbaiyano de 10 a 55 palabras, con Whisper large-v3-turbo (idioma az), audio.cpp sobre Vulkan, seed 42 y 10 pasos:

| Modelo | Word error rate | UTMOS |
|---|---|---|
| VoxCPM2 (base) | 62 % | 3,37 |
| Este fichero (Q8_0 fusionado) | 24 % | 3,54 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, conjuntos de test estandarizados de TTS) en la información disponible. La propia model card advierte que parte del error restante proviene de la ortografía de Whisper (por ejemplo, "bugün" en lugar de "bu gün").

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q8_0 ocupa 2,95 GB, por lo que se necesita al menos ese espacio más el overhead del runtime y del VAE de audio; no se especifica una cifra oficial.
- GPU recomendadas: no disponible en la información proporcionada; la evaluación se realizó con audio.cpp sobre Vulkan, lo que sugiere compatibilidad con GPUs de consumo con soporte Vulkan.
- GPU de consumo: el tamaño del fichero (por debajo de 3 GB) permite plantear su ejecución en GPUs consumer con 4-6 GB de VRAM o más, aunque no hay confirmación oficial.
- Opciones de despliegue: audio.cpp (familia voxcpm2) es el runtime previsto; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no cubren este formato de audio.
- Latencia y throughput: no disponibles; solo se documenta la configuración de evaluación (10 pasos, seed 42).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anadil Azerbaijani TTS GGUF (este) | no disponible | no disponible | WER 24 %, UTMOS 3,54 (3 textos) | MIT + Apache 2.0 | GGUF en HF |
| VoxCPM2 (base) | no disponible | no disponible | WER 62 %, UTMOS 3,37 (3 textos) | Apache 2.0 | HF |
| Anadilorg/Anadil_Azerbaijani_TTS (adaptador sin fusionar) | no disponible | no disponible | no disponible | MIT | HF (adaptador LoRA) |

No se dispone de datos sobre otros sistemas TTS en azerbaiyano en la información proporcionada, por lo que no se puede ampliar la comparativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El adaptador está marcado como alpha release por su autor original; la calidad no está garantizada para producción.
- La evaluación se basa en solo tres textos de 10 a 55 palabras; el WER del 24 % incluye errores atribuidos a la transcripción de Whisper, no solo al TTS.
- Al clonar una voz, la salida se inclina ligeramente hacia el hablante de entrenamiento del adaptador, lo que puede degradar la fidelidad de la clonación.
- Solo soporta azerbaiyano; no hay capacidades multilingües.
- La model card original pide revisar los términos de licencia de los datos de entrenamiento antes de usar el modelo, pero no identifica dichos datos: existe incertidumbre sobre la procedencia y las restricciones del corpus.
- Licencia mixta: el adaptador es MIT, pero los pesos base VoxCPM2 son Apache 2.0; conviene verificar el cumplimiento de ambas al redistribuir.
- No hay información sobre sesgos, alucinaciones (en el sentido de contenido inventado) ni límites de longitud de texto de entrada.
- El repositorio no tiene descargas ni validación de la comunidad; el SHA-256 del fichero está publicado, lo que permite verificar la integridad de la descarga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kaffeesee/Anadil-Azerbaijani-TTS-GGUF
- Modelo base (adaptador): https://huggingface.co/Anadilorg/Anadil_Azerbaijani_TTS
- Modelo base VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
- Runtime audio.cpp: https://github.com/0xShug0/audio.cpp
