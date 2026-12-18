# madhushripatil032003/whisper-small-vaani-kannada-ggml

## Resumen

`whisper-small-vaani-kannada-ggml` es una conversión a formato GGML cuantizado en `q8_0` del modelo de reconocimiento automático del habla (ASR) `ARTPARK-IISc/whisper-small-vaani-kannada`, especializado en kannada (código de idioma `kn`). El autor de esta ficha, `madhushripatil032003`, no ha entrenado ni ajustado los pesos: se limita a convertir el checkpoint original a GGML F16 y a cuantizarlo, de modo que pueda ejecutarse sin conexión con `whisper.cpp`. Todo el mérito de los pesos corresponde a los autores originales de ARTPARK-IISc y a la arquitectura Whisper de OpenAI.

El modelo se apoya en la arquitectura Whisper Small, un transformer encoder-decoder con unos 244 millones de parámetros, adaptado al reconocimiento de voz en kannada. Al estar en formato GGML `q8_0`, el archivo pesa 252,21 MiB y puede ejecutarse en CPU o en GPU de gama baja, lo que lo hace útil para transcripción offline en dispositivos con recursos limitados.

Su relevancia actual es acotada pero clara: el kannada es un idioma con relativamente pocos modelos ASR abiertos de calidad, y disponer de una versión cuantizada y portable permite integrar transcripción en aplicaciones locales sin depender de servicios en la nube. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que debe considerarse un artefacto reciente y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Small (transformer encoder-decoder) |
| Parametros totales | ~244 millones (heredados de Whisper Small; no se detalla en la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | `q8_0` (GGML) |
| Idiomas soportados | kannada (`kn`) |
| Licencia | Apache-2.0 (arquitectura Whisper original bajo MIT) |
| Formato de pesos | GGML (`ggml-vaani-small-kannada-q8_0.bin`, 252,21 MiB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper Small de OpenAI, un transformer encoder-decoder diseñado para transcripción de voz. El encoder procesa espectrogramas mel de audio y el decoder genera tokens de texto de forma autorregresiva. El modelo base `ARTPARK-IISc/whisper-small-vaani-kannada` fue ajustado específicamente para kannada por ARTPARK-IISc, aunque la información disponible no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

Esta ficha concreta no aporta entrenamiento adicional: es una conversión de formato. El autor convirtió el checkpoint upstream (revisión `65a803d`) a GGML F16 y lo cuantizó a `q8_0`, un esquema de cuantización de 8 bits por peso que reduce el tamaño del archivo manteniendo una calidad cercana al modelo en punto flotante. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático del habla (ASR) en kannada, con salida de texto transcrito.
- Inferencia offline mediante `whisper.cpp`, sin necesidad de conexión a red.
- Ejecución en CPU y en GPU de gama baja gracias a la cuantización `q8_0`.
- Soporte de marcas de tiempo opcionales; la model card recomienda usar `-nt` (`--no-timestamps`) si aparecen bucles o alucinaciones.
- No se documentan capacidades de traducción, tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al kannada (`kn`) según los metadatos del repositorio.

## Casos de uso

- Transcripción offline de reuniones y entrevistas en kannada: el modelo puede procesar audio de 16 kHz directamente con `whisper-cli` en un portátil sin conexión, lo que resulta adecuado para entornos con requisitos de privacidad o conectividad limitada.
- Subtitulado de contenido audiovisual en kannada: integrado en un pipeline de procesamiento de vídeo, permite generar transcripciones y, con marcas de tiempo, subtítulos para plataformas locales.
- Atención al cliente en centros de llamadas: la cuantización `q8_0` y el tamaño reducido (252 MiB) permiten desplegar transcripción en servidores modestos o en el borde, aunque la ausencia de benchmarks publicados obliga a validar la precisión antes de producción.
- Aplicaciones móviles o embebidas de dictado en kannada: el formato GGML está pensado para ejecutarse en dispositivos con poca memoria, lo que facilita integrar dictado por voz en apps locales.
- Investigación lingüística y creación de corpus: permite transcribir grabaciones de campo en kannada de forma reproducible y sin coste de API, útil para construir datasets etiquetados.
- Accesibilidad para personas con discapacidad auditiva: transcripción en tiempo casi real de conversaciones o clases en kannada en entornos educativos o sanitarios con hardware limitado.
- Automatización de archivo de audio histórico: procesamiento por lotes de grabaciones en kannada para indexarlas y hacerlas buscables, aprovechando que el modelo funciona sin dependencias de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo `q8_0` ocupa 252,21 MiB; con overhead de ejecución de `whisper.cpp`, el consumo de memoria es inferior a 1 GB, por lo que puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican; al tratarse de un modelo Whisper Small cuantizado, funciona en cualquier GPU con soporte CUDA, Metal o Vulkan, incluidas GTX 1650, RTX 3060 o superiores, y también en Apple Silicon.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en Raspberry Pi y dispositivos similares con CPU.
- Opciones de despliegue: `whisper.cpp` (librería declarada), con binario `whisper-cli`; no se documentan otras opciones como vLLM, Ollama o TGI, que no son aplicables a este formato.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la duración del audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `whisper-small-vaani-kannada-ggml` (este) | ~244 M (Whisper Small) | Ventanas de 30 s | Kannada (`kn`) | Apache-2.0 | GGML `q8_0`, 252 MiB |
| `ARTPARK-IISc/whisper-small-vaani-kannada` (base) | ~244 M | Ventanas de 30 s | Kannada (`kn`) | Apache-2.0 | Checkpoint original (safetensors/PyTorch, no confirmado) |
| Whisper Small original (OpenAI) | ~244 M | Ventanas de 30 s | Multilingüe (99 idiomas) | MIT | Múltiples formatos, incluido GGML |
| Whisper Large-v3 | ~1.550 M | Ventanas de 30 s | Multilingüe (99 idiomas) | MIT | Múltiples formatos, incluido GGML |

La comparativa se basa en características conocidas de la familia Whisper; no se dispone de datos de rendimiento comparativo para este modelo concreto.

## Limitaciones y advertencias

- Riesgo de alucinación y bucles en la decodificación: la propia model card recomienda usar `-nt` (`--no-timestamps`) si se observan repeticiones, lo que indica que el modelo puede generar texto espurio en silencios o audio ruidoso.
- Sin benchmarks publicados: no hay métricas de WER (word error rate) ni comparaciones objetivas que permitan estimar su calidad frente al modelo base o a Whisper Small original.
- Cobertura lingüística restringida: solo kannada (`kn`); no debe usarse para otros idiomas.
- Repositorio sin validación comunitaria: 0 descargas y 0 likes en el momento de la consulta; el artefacto es reciente y no ha sido contrastado por terceros.
- Licencia: Apache-2.0 para los pesos, con la arquitectura Whisper bajo MIT; el uso comercial está permitido, pero conviene revisar las condiciones de atribución a los autores originales.
- Es una conversión, no un modelo entrenado: cualquier limitación del checkpoint upstream se hereda sin cambios.
- Cuantización `q8_0`: aunque preserva calidad cercana al F16, puede introducir pequeñas degradaciones en la precisión de transcripción frente al modelo original en punto flotante.
- No se documentan sesgos específicos; al ser un modelo ASR en un idioma con variación dialectal, es esperable un rendimiento desigual según acento y calidad del audio.

## Enlaces

- Hugging Face: https://huggingface.co/madhushripatil032003/whisper-small-vaani-kannada-ggml
- Modelo base: https://huggingface.co/ARTPARK-IISc/whisper-small-vaani-kannada
- Archivo de pesos: https://huggingface.co/madhushripatil032003/whisper-small-vaani-kannada-ggml/resolve/main/ggml-vaani-small-kannada-q8_0.bin
- Repositorio whisper.cpp: https://github.com/ggml-org/whisper.cpp
