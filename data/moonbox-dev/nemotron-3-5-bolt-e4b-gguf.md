# moonbox-dev/Nemotron-3.5-Bolt-E4B-GGUF

## Resumen

Nemotron 3.5 Bolt E4B es un modelo multimodal (imagen, audio y texto) desarrollado por NVIDIA, distribuido originalmente en BF16 bajo la licencia OpenMDW 1.1. Esta ficha cubre la versión GGUF publicada por moonbox-dev, pensada para inferencia local con llama.cpp en Metal, CUDA, Vulkan y CPU. El modelo combina un decodificador de 7.500 millones de parámetros con codificadores de visión y audio empaquetados en un fichero `mmproj` independiente.

La relevancia de esta publicación está en que permite ejecutar un modelo multimodal de NVIDIA en hardware de consumo: la cuantización Q4_K_M ocupa 5,34 GB y la Q6_K 6,22 GB, cantidades que caben en GPUs de gama media y en equipos con memoria unificada. El repositorio incluye además una evaluación de fidelidad de cuantización con divergencia KL frente al BF16 de referencia, lo que facilita decidir qué precisión usar en producción.

La arquitectura exacta no se detalla en la información disponible, más allá de que emplea una tabla de embeddings por capa (2.800 millones de valores, el 37 % del total de parámetros) y encoders separados para visión y audio. El contexto máximo, los idiomas soportados y los datos de entrenamiento no están publicados en la model card de esta versión GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con encoders de vision y audio separados (detalle de capas y atencion no disponible) |
| Parametros totales | 7.518.069.290 (7,5 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (esta ultima marcada como experimental) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (openmdw-1.1) |
| Formato de pesos | GGUF (llama.cpp), mas fichero `mmproj` F16 para los encoders |
| Tamano del repo | 56,5 GB |
| Fecha de publicacion | 2026-11-26 |
| Descargas | 1418 |

## Arquitectura y entrenamiento

El modelo base es `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`, revisión `49843eed8d`. La model card de esta versión GGUF no describe la arquitectura interna más allá de señalar que el fichero principal contiene el decodificador, incluida una tabla de embeddings por capa de 2.800 millones de valores, y que el fichero `mmproj` contiene los encoders de visión y audio con sus proyecciones. No se especifican número de capas, dimensión oculta, mecanismo de atención ni si hay componentes híbridos.

Tampoco hay información sobre el corpus de entrenamiento, el número de tokens, ni sobre si se aplicaron fases de RLHF o DPO. La model card menciona que el modelo puede razonar antes de responder y que llama-server devuelve ese razonamiento en el campo `reasoning_content`, lo que sugiere un modo de pensamiento entrenado, pero sin detalles técnicos.

La parte mejor documentada es el proceso de cuantización. El conversor `convert_hf_to_gguf.py` de llama.cpp `b12621` generó el BF16 y el `mmproj`; se verificó que 2117 de 2130 tensores coinciden byte a byte con el checkpoint original. Los 13 restantes se reescriben deliberadamente: las 12 escalas por dimensión del encoder de audio se almacenan como softplus(x) y la proyección de parches de imagen se reordena al orden de píxeles de llama.cpp. Las cuantizaciones Q6_K, Q5_K_M y Q4_K_M usan importance matrix calculada con `llama-imatrix` sobre 200 fragmentos de 512 tokens de WikiText-2 train.

## Capacidades

- Generación de texto conversacional multi-turno en formato chat.
- Entrada de imágenes: el modelo acepta partes `image_url` en la API de chat y describe contenido visual (en la prueba de humo identifica teclado, ratón Dell y auriculares Sony en una foto de escritorio).
- Entrada de audio: acepta partes `input_audio`; en la prueba de humo transcribe palabra por palabra un clip de LibriSpeech.
- Razonamiento previo a la respuesta: emite etiquetas think y llama-server expone el resultado como `reasoning_content`.
- Respuestas a preguntas factuales (verificado en la prueba de humo con Q4_K_M).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del repositorio).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible.
- Cobertura multilingüe: no disponible; la evaluación interna usa 8 prompts en inglés y 4 en chino.

## Casos de uso

- Asistente multimodal local en portátil: con Q4_K_M (5,34 GB) y el `mmproj` (990 MB) se puede levantar un `llama-server` en una GPU de portátil con 8 GB de VRAM y consultar imágenes y audio sin conexión, útil para entornos con requisitos de privacidad.
- Transcripción y análisis de audio: el encoder de audio permite transcribir clips y combinarlos con el decodificador para resumir o extraer conclusiones en una sola llamada a `/v1/chat/completions`, sin pipeline separado de ASR.
- Descripción y etiquetado de imágenes en lote: para catalogación de fotos o generación de texto alternativo, se puede procesar cada imagen con el mismo servidor y obtener descripciones en lenguaje natural.
- Documentación técnica asistida por capturas: dado que acepta imagen y texto, sirve para explicar diagramas, capturas de pantalla de errores o interfaces, integrándolo en herramientas internas de soporte.
- Razonamiento con traza auditable: al devolver el pensamiento en `reasoning_content`, encaja en flujos donde se necesita revisar el razonamiento intermedio antes de aceptar la respuesta final, por ejemplo en revisión de incidencias.
- Prototipado en CPU o Vulkan: las builds GGUF funcionan en CPU y Vulkan, lo que permite desplegar un servicio de pruebas en servidores sin GPU dedicada usando Q5_K_M (5,76 GB) o Q4_K_M.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas KL y coincidencia de token top por precisión, lo que permite elegir la cuantización con criterio medido en lugar de por tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo incluye la evaluación de fidelidad de cuantización frente al BF16, realizada con 12 prompts propios (8 en inglés, 4 en chino), decodificación greedy hasta 64 tokens y 726 tokens en total, ejecutada con `llama-server` sobre CUDA en una RTX 3080 Laptop.

| Precision | Tamano | Desviacion de pesos vs BF16 | KL chat (nats) | Mismo token top | Veredicto |
|---|---|---|---|---|---|
| F16 | 15,05 GB | 0 % (identico a BF16) | 0,00001 | 99,7 % | pasa |
| BF16 | 15,05 GB | referencia | referencia | referencia | referencia |
| Q8_0 | 8,03 GB | 0,56 % | 0,0010 | 98,8 % | pasa |
| Q6_K | 6,22 GB | 1,86 % | 0,0032 | 98,3 % | pasa |
| Q5_K_M | 5,76 GB | 2,71 % | 0,0081 | 97,8 % | pasa |
| Q4_K_M | 5,34 GB | 4,43 % | 0,0292 | 94,8 % | experimental (umbral KL 0,01) |

El criterio de aprobado del laboratorio es KL <= 0,01 nats y coincidencia de token top >= 90 %. Q4_K_M supera el umbral de KL (0,0292) y queda marcada como experimental. En Q5_K_M y Q4_K_M, llama.cpp mantiene ambas tablas de embeddings a 6 bits: 4,1 B de los 7,5 B de parámetros quedan a 6 bits y solo 3,4 B a 5 o 4 bits, por lo que estos ficheros no son mucho más pequeños que Q6_K.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M 5,34 GB, Q5_K_M 5,76 GB, Q6_K 6,22 GB, Q8_0 8,03 GB, F16/BF16 15,05 GB. Hay que sumar aproximadamente 990 MB del `mmproj` si se usan imágenes o audio.
- GPU recomendadas: RTX 3080 Laptop es la empleada en la evaluación del autor; para Q8_0 o F16 conviene una A100, H100 o RTX 4090. Para Q4_K_M y Q5_K_M basta una GPU consumer de gama media-alta con 8 GB o más.
- Cabe en GPU consumer: sí, Q4_K_M y Q5_K_M en GPUs de 8 GB; Q6_K en 8-10 GB; Q8_0 en 12 GB o más.
- Despliegue: llama.cpp `b12621` o superior, con `llama-server` y `-ngl 99`; soporta backends Metal, CUDA, Vulkan y CPU. También es compatible con endpoints (`/v1/chat/completions`).
- Latencia y throughput: no disponibles; la model card no publica tokens por segundo.
- Requisito de software: llama.cpp `b12621` o posterior, necesario para cargar el formato de esta conversión.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de la misma categoría, por lo que no es posible establecer una comparación fundamentada sin inventar cifras.

## Limitaciones y advertencias

- Q4_K_M está marcada como experimental por el propio autor: KL 0,0292 frente al umbral de 0,01, con un 94,8 % de coincidencia de token top. Para producción sensible a la fidelidad conviene Q6_K o superior.
- La evaluación de cuantización se hizo con solo 12 prompts cortos y 726 tokens generados; es una muestra pequeña y no cubre tareas largas, código ni razonamiento extendido.
- La model card no documenta sesgos, datos de entrenamiento ni evaluación de alucinación. No hay garantías publicadas sobre estos aspectos.
- Longitud de contexto e idiomas soportados no están disponibles; conviene verificar el contexto real en el modelo base antes de diseñar flujos con entradas largas.
- La licencia es OpenMDW 1.1, no una licencia OSI estándar; hay que revisar sus términos antes de uso comercial.
- El fichero `mmproj` es obligatorio y compartido para todas las precisiones; sin él no hay visión ni audio. Ocupa 990 MB adicionales.
- Las cuantizaciones Q5_K_M y Q4_K_M no reducen tanto el tamaño como cabría esperar porque las tablas de embeddings se mantienen a 6 bits; si el objetivo es minimizar memoria, la ganancia frente a Q6_K es limitada.
- El modelo puede emitir razonamiento previo; en integraciones hay que gestionar el campo `reasoning_content` y no mezclarlo con la respuesta final.
- El repositorio tiene 0 likes y 1418 descargas en la fecha de consulta; es una conversión de terceros, no una publicación oficial de NVIDIA.

## Enlaces

- Repositorio GGUF: https://huggingface.co/moonbox-dev/Nemotron-3.5-Bolt-E4B-GGUF
- Modelo base BF16 de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper referenciado en los tags (arXiv:2509.04292): https://arxiv.org/abs/2509.04292
