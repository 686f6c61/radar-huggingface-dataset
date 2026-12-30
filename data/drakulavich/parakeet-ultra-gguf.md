# drakulavich/Parakeet-Ultra-GGUF

## Resumen

Parakeet-Ultra-GGUF es una conversión a formato GGUF del modelo de reconocimiento automático del habla (ASR) `moondream/parakeet-ultra`, publicada por el usuario drakulavich. Se trata de una cuantización pensada específicamente para la familia `parakeet_tdt` de la librería audio.cpp, lo que permite ejecutar inferencia ASR en CPU o en Apple Metal sin depender de PyTorch ni de CUDA. El modelo base pertenece a la familia Parakeet de Moondream, derivada a su vez de `nvidia/parakeet-tdt-0.6b-v3`, y emplea una arquitectura TDT (Token-and-Duration Transducer) con aproximadamente 0,6 mil millones de parámetros totales.

El modelo está orientado a transcripción multilingüe de audio en 25 idiomas europeos, con un modelo de transcripción que no incluye puntuación ni capitalización en sus métricas de referencia. La relevancia de esta publicación reside en que ofrece pesos listos para ejecución local en CPUs convencionales (el fichero Q8_0 ocupa 751 MB) con una precisión comparable a la de versiones en precisión completa, según las mediciones del propio autor en Metal.

El repositorio no ha recibido descargas ni interacciones en el momento de redactar esta ficha, y su fecha de publicación es el 30 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), familia `parakeet_tdt` |
| Parámetros totales | Aproximadamente 0,6 mil millones (según el modelo base `parakeet-tdt-0.6b-v3`) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0 y F16 |
| Idiomas soportados | 25: en, de, fr, es, it, pt, ru, uk, hr, sl, lv, lt, et, fi, sv, da, nl, pl, cs, sk, hu, ro, bg, el, mt |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF (layout específico de audio.cpp) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Token-and-Duration Transducer (TDT), un tipo de transductor de secuencia que predice conjuntamente tokens de texto y su duración temporal en lugar de basarse en un simple CTC o atención encoder-decoder. El modelo base, `moondream/parakeet-ultra`, está a su vez construido sobre `nvidia/parakeet-tdt-0.6b-v3`, lo que sitúa la arquitectura y los hiperparámetros de entrenamiento en la familia Parakeet de NVIDIA. No se dispone de información detallada sobre la composición del dataset de entrenamiento, el número de tokens de audio, ni sobre si se aplicaron técnicas de ajuste como RLHF o DPO, ya que la model card del repositorio no los documenta.

La conversión a GGUF se realizó a partir de la revisión `73175eb7aeb0d82f1e2a6b53b3aabc10a90bcd0b` del modelo fuente mediante la herramienta `tools/gguf/parakeet_tdt_convert.py` de audio.cpp. Los pesos solo se modificaron para su conversión a Q8_0 o F16; no se realizó un proceso de destilación ni de ajuste adicional. El fichero `processor_config.json` se tomó de `nvidia/parakeet-tdt-0.6b-v3`, ya que el repositorio original no lo incluye.

## Capacidades

- Reconocimiento automático del habla (ASR) en 25 idiomas europeos.
- Transcripción de audio mediante la tarea `asr` con la familia `parakeet_tdt` en audio.cpp.
- Ejecución en CPU y en backend Metal (Apple Silicon).
- Modelo especializado en transcripción sin puntuación ni capitalización en las métricas publicadas.
- Inferencia sin dependencias de PyTorch ni CUDA.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de visión o audio más allá de ASR.

## Casos de uso

- Transcripción de reuniones en local: el modelo puede procesar grabaciones de reuniones en cualquiera de los 25 idiomas soportados mediante audio.cpp en CPU, sin necesidad de GPU, lo que permite ejecutar ASR en estaciones de trabajo sin hardware especializado.
- Subtitulado automatizado de contenido multilingüe: con 25 idiomas europeos cubiertos, el modelo puede generar transcripciones para vídeo o pódcast en varios idiomas desde una sola instalación, reduciendo el número de modelos a desplegar.
- Procesamiento de audio en dispositivos Apple Silicon: el backend Metal permite integrar ASR en aplicaciones macOS o iOS que necesiten transcripción sin depender de servicios en la nube, aprovechando los 751 MB del fichero Q8_0.
- Pipelines de atención al cliente con transcripción local: los 0,6 B de parámetros hacen viable desplegar ASR en el mismo nodo que otros servicios auxiliares, con la latencia de CPU que ello implica.
- Investigación comparativa de ASR multilingüe: el modelo y sus cuantizaciones facilitan reproducir las cifras de WER publicadas (por ejemplo, 4,64 % en ruso y 4,85 % en inglés con F16) en entornos sin GPU.
- Prototipado de aplicaciones de voz offline: el tamaño reducido del fichero Q8_0 permite incluir el modelo en distribuciones o contenedores ligeros para demostraciones de reconocimiento de voz sin conexión.

## Benchmarks y rendimiento

Las siguientes cifras corresponden a la tasa de error de palabra (WER) sobre los conjuntos de test completos de FLEURS, en minúsculas y sin puntuación, medidos en Metal sobre un Apple M5 Max según la información del autor.

| Conjunto de test | parakeet-tdt-0.6b-v3 Q8_0 | Ultra Q8_0 | Ultra F16 |
|---|---:|---:|---:|
| Ruso, 775 clips | 5,52 % | 4,66 % | 4,64 % |
| Inglés, 647 clips | 5,41 % | 4,84 % | 4,85 % |

No se han medido los otros 23 idiomas en este repositorio; la model card original de `moondream/parakeet-ultra` contiene las cifras de Moondream para los 25 idiomas.

## Requisitos de hardware

- En cuanto a la memoria, los ficheros disponibles son `parakeet-ultra-q8_0.gguf` (751 MB) y `parakeet-ultra-f16.gguf` (1,26 GB); a ello hay que sumar la memoria de trabajo del proceso audio.cpp.
- GPU recomendadas: no disponible para CUDA; el autor documenta ejecución en backend CPU y en Metal (probado en Apple M5 Max).
- Caben en GPU de consumo si se usa hardware con soporte Metal; la compatibilidad con GPUs NVIDIA no está documentada.
- Opciones de despliegue: exclusivamente audio.cpp con la familia `parakeet_tdt`; la model card advierte de que otros programas GGUF no se espera que lean estos ficheros.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Comando de referencia: `audiocpp_cli --task asr --family parakeet_tdt --model parakeet-ultra-q8_0.gguf --backend cpu --audio speech.wav`.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Idiomas | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| drakulavich/Parakeet-Ultra-GGUF | ~0,6 B | Q8_0, F16 | 25 | CC BY 4.0 | GGUF para audio.cpp |
| nvidia/parakeet-tdt-0.6b-v3 | ~0,6 B | No disponible | 25 | CC BY 4.0 | Hugging Face, pesos originales |
| moondream/parakeet-ultra | No disponible | No disponible | 25 | CC BY 4.0 | Hugging Face, pesos originales |

La cuantización GGUF de drakulavich repite arquitectura y licencia del modelo de NVIDIA, pero en sus mediciones FLEURS el modelo Ultra obtiene un WER inferior al de `parakeet-tdt-0.6b-v3` en inglés y ruso (4,84 % frente a 5,41 % en inglés, y 4,66 % frente a 5,52 % en ruso). No se dispone de datos de benchmark de `moondream/parakeet-ultra` en este repositorio más allá de las referencias del autor a la model card original.

## Limitaciones y advertencias

- El formato GGUF usa el layout de tensores específico de audio.cpp; otros programas GGUF no se espera que procesen estos ficheros.
- Solo se han publicado mediciones de precisión para inglés y ruso; el rendimiento en los otros 23 idiomas no está verificado en este repositorio.
- Las métricas publicadas son sin puntuación ni capitalización, por lo que los resultados reales con formato completo pueden variar.
- Riesgo de alucinación en segmentos musicales o de silencio: no documentado en la información disponible, pero es un caveat habitual en sistemas ASR.
- Sesgos no documentados en la model card del repositorio.
- Restricciones de licencia: CC BY 4.0 exige atribución al modelo base de Moondream y a NVIDIA.
- La publicación tiene 0 descargas y 0 likes en el momento de esta ficha, por lo que la validación comunitaria es inexistente.
- No hay datos de latencia ni throughput publicados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/drakulavich/Parakeet-Ultra-GGUF
- Modelo base: https://huggingface.co/moondream/parakeet-ultra
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Backend de referencia (audio.cpp): https://github.com/0xShug0/audio.cpp
