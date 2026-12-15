# natt305/Qwen3-ForcedAligner-0.6B-GGUF

## Resumen

Qwen3-ForcedAligner-0.6B-GGUF es una conversión cuantizada a formato GGUF del modelo Qwen/Qwen3-ForcedAligner-0.6B, desarrollado originalmente por el equipo Qwen. El modelo realiza alineamiento forzado (forced alignment): dado un audio de voz y su transcripción, predice las marcas temporales de inicio y fin de cada palabra. La transcripción es un requisito de entrada, no una salida del modelo.

La versión publicada por natt305 adapta el checkpoint original para su uso con el runtime audio.cpp (v0.9.8), cuantizando los tensores elegibles a Q8_0. El archivo pesa aproximadamente 1,13 GB e incluye siete archivos sidecar de configuración y tokenizador embebidos, junto con la especificación del modelo. La licencia es Apache-2.0.

Es relevante porque permite ejecutar localmente una tarea de alineamiento temporal de palabras con un modelo de 0,6B de parámetros, sin depender de servicios en la nube, y con soporte de backends CPU, Vulkan y CUDA. El modelo original cubre once idiomas (chino, inglés, cantonés, francés, alemán, italiano, japonés, coreano, portugués, ruso y español); la validación local de esta conversión solo cubrió inglés sintético.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predicción no autorregresiva de marcas temporales (timestamp prediction) |
| Parametros totales | 0,6B (según nombre del modelo base; no se detalla desglose) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 para tensores elegibles; otros tensores en formatos seleccionados por el conversor |
| Idiomas soportados | zh, en, yue, fr, de, it, ja, ko, pt, ru, es (según modelo base; validación local solo en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF con especificación de modelo y sidecars embebidos |
| Tamano del archivo | 1.129.911.072 bytes (aproximadamente 1,13 GB) |
| Runtime probado | audio.cpp v0.9.8 |
| Backends probados | CPU, Vulkan, CUDA 13.3 |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3-ForcedAligner-0.6B emplea una arquitectura no autorregresiva para predecir marcas temporales de palabras a partir de audio y transcripción. A diferencia de los modelos de ASR generativos, no produce texto: recibe el texto como entrada y devuelve intervalos temporales por palabra. No se dispone de información detallada en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La conversión a GGUF se realizó con audio.cpp v0.9.8 en dos pasos: primero se generó un GGUF en F16 desde el `model.safetensors` original y después se cuantizó a Q8_0. El conversor reportó siete sidecars embebidos y una especificación de modelo `qwen3_forced_aligner`. Se omitieron los assets adicionales de Nagisa y el diccionario coreano descritos en la documentación actual de audio.cpp, por lo que la paridad de segmentación en japonés y coreano con la implementación oficial queda sin verificar.

## Capacidades

- Alineamiento forzado de palabras: dado un audio y su transcripción, devuelve intervalos de inicio y fin por palabra en muestras de audio.
- Predicción no autorregresiva de marcas temporales, adecuada para procesamiento por lotes.
- Soporte multilingüe según el modelo base: chino, inglés, cantonés, francés, alemán, italiano, japonés, coreano, portugués, ruso y español.
- Salida en JSON con campos `start_sample`, `end_sample`, `word` y `confidence`.
- Integración mediante CLI (`audiocpp_cli`) y mediante API C en proceso (`audiocpp_registry_create`, `audiocpp_model_load`, `audiocpp_session_create`, etc.).
- Entrada de audio en PCM float32 a través de la API C.
- Ejecución en CPU, Vulkan y CUDA.
- No es un modelo generativo de texto ni de ASR: no transcribe audio por sí mismo.

## Casos de uso

- Sincronización de subtítulos: el modelo asocia cada palabra de la transcripción con su posición temporal en el audio, lo que permite generar subtítulos con tiempos precisos a nivel de palabra en lugar de estimaciones aproximadas.
- Navegación y búsqueda en transcripciones: al disponer de marcas temporales por palabra, una aplicación puede saltar a la posición exacta de una palabra o frase dentro de una grabación larga.
- Resaltado de palabras durante la reproducción: en reproductores o interfaces de lectura, el modelo permite iluminar la palabra que se está pronunciando en cada instante.
- Edición de audio: los intervalos por palabra facilitan cortar, mover o eliminar segmentos concretos de una grabación basándose en la transcripción.
- Unión de ventanas ASR solapadas: en pipelines de reconocimiento de voz que procesan audio por ventanas, las marcas temporales permiten coser las ventanas solapadas sin duplicar ni perder palabras.
- Validación de transcripciones: si la transcripción no corresponde al audio, las marcas temporales resultantes serán engañosas; el modelo puede servir como paso previo de verificación en pipelines de control de calidad.
- Procesamiento local sin nube: con 1,13 GB en Q8_0 y soporte de CPU, Vulkan y CUDA, puede desplegarse en entornos sin conectividad o con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La validación local descrita en la model card se limitó a dos clips de voz sintética en inglés generados con Windows SAPI:

| Clip | Duración | Palabras |
|---|---|---|
| Corto | Aproximadamente 11,64 segundos | 24 |
| Largo | Aproximadamente 24,38 segundos | 54 |

En el clip corto, los intervalos devueltos fueron monótonos y quedaron dentro de la duración del audio. Las ejecuciones en CPU y CUDA produjeron etiquetas de palabra idénticas y posiciones de inicio idénticas en la salida probada. Estas comprobaciones establecen únicamente la funcionalidad básica del runtime; no se proporcionan métricas de precisión de alineamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo Q8_0 ocupa aproximadamente 1,13 GB, por lo que el requisito de memoria debería ser del orden de esa cifra más el overhead del runtime.
- GPU recomendadas: no se especifican modelos concretos; se probaron backends CPU, Vulkan y CUDA 13.3.
- Cabe en GPU de consumo: sí, por el tamaño del checkpoint (aproximadamente 1,13 GB), aunque no se detallan modelos concretos probados.
- Opciones de despliegue: audio.cpp v0.9.8 mediante `audiocpp_cli` o mediante su API C en proceso. La compatibilidad con otros runtimes GGUF requiere verificación separada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de comparativas publicadas en la información proporcionada. Como referencia estructural:

| Modelo | Parametros | Tarea | Formato | Licencia |
|---|---|---|---|---|
| Qwen3-ForcedAligner-0.6B (original) | 0,6B | Alineamiento forzado | safetensors | Apache-2.0 |
| Qwen3-ForcedAligner-0.6B-GGUF (esta ficha) | 0,6B | Alineamiento forzado | GGUF Q8_0 | Apache-2.0 |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La transcripción es obligatoria y debe corresponder al audio; palabras incorrectas, ausentes o adicionales producen marcas temporales engañosas.
- El campo `confidence` devolvió 0 en el runtime probado; debe tratarse como no disponible hasta verificar su semántica para la combinación de runtime y modelo.
- La validación local solo cubrió inglés sintético; el rendimiento en los otros diez idiomas del modelo base no está verificado en esta conversión.
- Se omitieron los assets de Nagisa y el diccionario coreano; la paridad de segmentación en japonés y coreano con la implementación oficial queda sin verificar.
- La compatibilidad con runtimes GGUF distintos de audio.cpp requiere verificación separada.
- No se han publicado métricas de precisión de alineamiento ni benchmarks.
- Riesgo de sesgos: no disponible en la información proporcionada.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/natt305/Qwen3-ForcedAligner-0.6B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B
- Documentación de audio.cpp para forced-aligner: https://github.com/0xShug0/audio.cpp/blob/main/docs/models/qwen3_forced_aligner.md
- Documentación de la API C de audio.cpp: https://github.com/0xShug0/audio.cpp/blob/main/docs/c_api.md
