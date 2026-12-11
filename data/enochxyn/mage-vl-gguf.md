# Enochxyn/Mage-VL-GGUF

## Resumen

Mage-VL es un modelo de lenguaje y visión (video-language model) desarrollado por Microsoft, presentado como un modelo "codec-native" para comprensión conjunta de imágenes y vídeo. La versión aquí descrita es la cuantización GGUF del modelo base (no la variante `Mage-VL-Cowork` orientada a uso de ordenador), publicada por el usuario Enochxyn en Hugging Face. El modelo combina una torre de visión propia, Mage-ViT, con el backbone de texto Qwen3-4B-Instruct-2507, que se mantiene congelado durante el entrenamiento.

La relevancia de esta publicación es doble: por un lado, permite ejecutar un modelo multimodal de 4.400 millones de parámetros en hardware de consumo mediante llama.cpp, algo imposible con los pesos originales en safetensors; por otro, incluye un parche de conversión de 10 líneas que extiende el soporte de llama.cpp a la arquitectura `MageVLForConditionalGeneration`, hasta ahora no registrada en el conversor oficial.

El resultado es un paquete de cuantizaciones (BF16, Q8_0 y Q4_K_M) más el proyector multimodal `mmproj` necesario para el procesamiento de imagen y vídeo, con licencia Apache 2.0 y validación bit-exacta frente a los tensores originales. Con 518 descargas y creado en diciembre de 2026, es una opción práctica para prototipado local de tareas image-text-to-text y análisis de vídeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language: torre de visión Mage-ViT (ViT-Large/16) + backbone de texto Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.411.424.256 (4,41 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de servidor usa 8192 tokens) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (texto); BF16 y Q8_0 (mmproj) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto y mmproj separados) |

## Arquitectura y entrenamiento

La arquitectura se compone de dos bloques. La torre de visión, Mage-ViT, es un ViT-Large/16 con 1024 dimensiones ocultas, 24 capas, 16 cabezas, parches de 16 píxeles, RoPE tridimensional con reparto 4:6:6 (t:h:w) y fusión espacial 2x2. Se construye sobre la arquitectura OneVision Encoder pero se entrena desde cero con aproximadamente 560 millones de imágenes sin etiquetar y 100 millones de fotogramas de vídeo sin etiquetar, alrededor de 1/20 de los pares imagen-texto que usa SigLIP2. Según el paper, alcanza paridad en representación de imagen con SigLIP2 (ImageNet 85,69 frente a 85,92 en sonda lineal) y mejoras claras en vídeo (HMDB-51 85,13 frente a 84,61; K400 84,83 frente a 83,93).

El backbone de texto es Qwen3-4B-Instruct-2507 sin modificar: 36 capas, 2560 dimensiones ocultas, 32 cabezas de atención con 8 cabezas KV, vocabulario de 151936 tokens y base RoPE de 5e6. El paper mantiene el modelo de lenguaje congelado durante el entrenamiento de la compuerta de streaming, de modo que las contribuciones se concentran en la ruta de entrada (selección de parches codec-native), la receta de entrenamiento de la torre de visión y el diseño del sistema (compuerta de eventos "System 1" más decodificador "System 2" congelado). No se documentan en la información disponible detalles sobre RLHF o DPO ni el número total de tokens de entrenamiento del bloque de lenguaje.

## Capacidades

- Generación de texto y razonamiento general, heredados del backbone Qwen3-4B-Instruct-2507.
- Comprensión de imágenes: descripción detallada, respuesta a preguntas visuales y análisis de contenido fotográfico.
- Comprensión de vídeo: resumen y descripción de clips mediante extracción de fotogramas con ffmpeg (el ejemplo usa `--video-fps 0.1`, 43 fotogramas muestreados).
- Procesamiento multimodal conjunto imagen-texto con el proyector `mmproj` (obligatorio: el backbone solo no ve imágenes ni vídeo).
- Soporte de plantilla de chat preservada (token EOS 151645, plantilla Qwen2) para conversaciones multi-turno.
- Compatibilidad con servidor OpenAI-compatible mediante `llama-server` con `--jinja`.
- Soporte de resolución variable en la torre de visión (píxeles mínimos 3136, máximos 4.000.000).
- No se documentan en la información disponible capacidades de tool calling, agentes, audio ni modo de razonamiento explícito.

## Casos de uso

- Descripción automática de imágenes en catálogos: el modelo puede generar descripciones detalladas de fotografías de producto con una sola instrucción, ejecutándose en local con Q4_K_M y el proyector BF16.
- Resumen de vídeo para moderación o indexación: muestreando fotogramas con ffmpeg a baja tasa (por ejemplo 0,1 fps) y pasándolos con `--video`, permite generar resúmenes de clips sin subir contenido a servicios externos.
- Accesibilidad: generación de texto alternativo y descripciones para vídeos e imágenes en aplicaciones de lectura de pantalla, aprovechando la ventana de contexto configurable del servidor.
- Prototipado de asistentes visuales en estaciones de trabajo: con 2,53 GiB para Q4_K_M más 0,62 GiB de mmproj, cabe en GPU de consumo y permite iterar sobre prompts sin coste de API.
- Análisis de contenido en entornos con requisitos de privacidad: al ejecutarse íntegramente en local mediante llama.cpp, es adecuado para procesar imágenes y vídeo sensibles que no pueden salir de la infraestructura propia.
- Integración en pipelines de investigación en visión-lenguaje: la licencia Apache 2.0 y la validación bit-exacta de tensores facilitan reproducir experimentos y comparar contra SigLIP2 u otros encoders.
- Servicio interno compatible con OpenAI: desplegado con `llama-server --jinja`, puede sustituir a APIs comerciales en herramientas que ya hablan el protocolo OpenAI para tareas image-text-to-text.

## Benchmarks y rendimiento

Los únicos datos numéricos disponibles en la información proporcionada son los del paper para la torre de visión, no para el modelo completo en tareas de generación:

| Benchmark | Mage-ViT | SigLIP2 |
|---|---|---|
| ImageNet (sonda lineal) | 85,69 | 85,92 |
| HMDB-51 | 85,13 | 84,61 |
| K400 | 84,83 | 83,93 |

No se han publicado resultados de benchmarks del modelo completo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M (2,53 GiB) más mmproj BF16 (0,62 GiB) ronda los 3,2 GiB en pesos; con caché KV y contexto de 8192 tokens conviene reservar entre 5 y 7 GiB. La variante Q8_0 (4,37 GiB) más mmproj Q8_0 (0,33 GiB) requiere aproximadamente 5 GiB en pesos.
- GPU recomendadas: cualquier GPU con 8 GiB o más (RTX 3060 Ti, RTX 4060, RTX 4070) para Q4_K_M; 12-16 GiB (RTX 4070 Ti, RTX 4080) para Q8_0; A100 o H100 solo si se busca throughput alto en servidor.
- Cabe en GPU de consumo: sí, Q4_K_M en GPUs de 8 GiB y Q8_0 en GPUs de 12 GiB o más.
- Opciones de despliegue: llama.cpp (CLI `llama-mtmd-cli` y servidor `llama-server`); requiere una build con soporte `magevl` (desde b12192, probado con b12977). No se documenta soporte en vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La validación se realizó en CPU con Q4_K_M, describiendo correctamente una foto de un perro y resumiendo un vídeo musical de 43 fotogramas, sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision/video | Licencia | Formato GGUF |
|---|---|---|---|---|---|
| Mage-VL (esta ficha) | 4,41 mil millones | No disponible | Imagen y vídeo | Apache 2.0 | Sí (Q4_K_M, Q8_0, BF16) |
| Qwen3-4B-Instruct-2507 | 4 mil millones | No disponible en esta ficha | Solo texto | Apache 2.0 | Sí (ampliamente disponible) |
| Mage-VL-Cowork | No disponible | No disponible | Imagen y vídeo (uso de ordenador) | No disponible | Sí (oficial ggml-org) |

La comparación con alternativas de la misma categoría (modelos vision-language de ~4B con soporte GGUF) no está disponible en la información proporcionada; los datos de Mage-VL-Cowork y Qwen3-4B se incluyen solo como referencia de linaje, no como benchmark comparativo.

## Limitaciones y advertencias

- El backbone por sí solo no procesa imágenes ni vídeo: es obligatorio cargar el archivo `mmproj` correspondiente.
- Requiere una build de llama.cpp con soporte `magevl` (b12192 o posterior); versiones anteriores fallarán al cargar el proyector.
- La conversión desde el modelo original necesita un parche de 10 líneas (`magevl-support.diff`) porque el conversor oficial no registra `MageVLForConditionalGeneration`; sin él no se pueden reproducir los GGUF.
- El modelo base no está ajustado para uso de ordenador ni para tareas agénticas; para eso existe la variante Mage-VL-Cowork.
- No se documentan idiomas soportados ni evaluación multilingüe; el comportamiento fuera del inglés es incierto.
- No se publican benchmarks del modelo completo, por lo que el rendimiento en razonamiento, código o matemáticas no está verificado.
- Riesgo de alucinación inherente a los modelos de lenguaje de 4B, especialmente en descripciones de imágenes ambiguas o vídeos con pocos fotogramas muestreados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base subyacente y sus pesos originales deben verificarse por separado; esta ficha solo cubre la cuantización GGUF publicada.
- El muestreo de vídeo a baja tasa de fotogramas puede perder eventos breves; ajustar `--video-fps` según el caso de uso.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Enochxyn/Mage-VL-GGUF
- Modelo base: https://huggingface.co/microsoft/Mage-VL
- GGUF oficial de la variante Cowork: https://huggingface.co/ggml-org/Mage-VL-Cowork-GGUF
- PR de soporte Mage-VL en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/31819
- Rama con el parche de conversión: https://github.com/EnochxynL/llama.cpp/compare/master...EnochxynL:llama.cpp:pr-magevl-base?expand=1
