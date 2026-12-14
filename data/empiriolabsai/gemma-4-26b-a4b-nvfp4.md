# empiriolabsai/Gemma-4-26B-A4B-NVFP4

## Resumen

Gemma 4 26B A4B NVFP4 es una versión cuantizada en formato NVFP4 del modelo multimodal Gemma 4 26B IT desarrollado por Google DeepMind, publicada por NVIDIA mediante su herramienta Model Optimizer. Se trata de un modelo de arquitectura transformer con mezcla de expertos (MoE) que combina 25,2 mil millones de parámetros totales con solo 3,8 mil millones activos por token, lo que permite un equilibrio entre capacidad y eficiencia computacional. Maneja entradas de texto, imagen y vídeo (secuencias de fotogramas) y genera salida de texto.

La relevancia de esta ficha radica en que se trata de una cuantización de precisión reducida (NVFP4, 4 bits en punto flotante) optimizada para hardware NVIDIA Blackwell, lo que reduce drásticamente los requisitos de memoria frente al modelo original en BF16. El contexto de 256K tokens, la ventana deslizante de 1024 tokens y el soporte de más de 140 idiomas lo sitúan en la gama alta de modelos abiertos para razonamiento, agentes, código y comprensión multimodal.

El repositorio de Empirio Labs es un espejo sin modificaciones del publicado por NVIDIA, con licencia Apache 2.0, pensado para uso comercial y no comercial sobre GPUs Blackwell mediante vLLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con MoE (mezcla de expertos) |
| Parámetros totales | 25,2B |
| Parámetros activos | 3,8B |
| Longitud de contexto | 256K tokens |
| Tipos de cuantización | NVFP4 (4 bits en punto flotante), calibrado con nvidia-modelopt v0.43.0 |
| Idiomas soportados | Más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas | 30 |
| Ventana deslizante | 1024 tokens |
| Tamaño de vocabulario | 262K |
| Expertos | 8 activos / 128 totales + 1 compartido |
| Modalidades de entrada | Texto, imagen, vídeo |
| Modalidad de salida | Texto |
| Parámetros del codificador de visión | ~550M |
| Tamaño del repo | 18,8 GB |
| Motor de inferencia soportado | vLLM |
| Hardware compatible | NVIDIA Blackwell |
| Sistema operativo | Linux |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos: 30 capas, 128 expertos totales de los que 8 se activan por token más 1 experto compartido, y un vocabulario de 262K tokens. Emplea un mecanismo de atención híbrido que intercala atención local de ventana deslizante (1024 tokens) con atención global completa, usando claves y valores unificados en las capas globales y Proportional RoPE (p-RoPE) para sostener el rendimiento en contextos largos. El codificador de visión añade unos 550M de parámetros y admite relaciones de aspecto y resoluciones variables, con presupuestos de tokens visuales configurables de 70, 140, 280, 560 y 1120, además de vídeo de hasta 60 segundos a un fotograma por segundo.

El modelo original fue entrenado por Google DeepMind con datos multimodales a gran escala (documentos web, código, imágenes y audio) con fecha de corte en enero de 2025 y cobertura de más de 140 idiomas, filtrados por calidad, seguridad y datos sensibles. Esta versión NVFP4 no ha sido reentrenada: NVIDIA aplicó cuantización post-entrenamiento con Model Optimizer v0.43.0, calibrando con los conjuntos cnn_dailymail y Nemotron-Post-Training-Dataset-v2. La model card no detalla el volumen de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 256K tokens.
- Razonamiento con modo de pensamiento: cuando se activa, emite tokens de razonamiento además de la respuesta.
- Comprensión multimodal de imágenes con resolución y relación de aspecto variables y presupuesto de tokens visual configurable.
- Procesamiento de vídeo como secuencias de fotogramas (hasta 60 s a 1 fps).
- Generación y razonamiento sobre código.
- Function calling y tool calling para flujos agénticos.
- Razonamiento multi-paso y flujos de trabajo de agentes.
- Soporte multilingüe en más de 140 idiomas.
- Extracción de datos de imágenes y resumen de texto.
- Uso en investigación y educación.

## Casos de uso

- Atención al cliente automatizada: gestiona conversaciones multi-turno con contexto largo gracias a los 256K tokens de ventana, manteniendo el hilo de incidencias extensas sin truncar historial.
- Generación de código en producción: el soporte de function calling permite integrarlo en pipelines de CI/CD para autocompletar, revisar y generar pruebas, con la ventaja de solo activar 3,8B parámetros por token.
- Análisis de documentos con imágenes: extrae datos de facturas, formularios o capturas combinando entrada de texto e imagen con presupuestos de tokens visuales ajustables (70 a 1120).
- Agentes autónomos multi-paso: el modo de razonamiento y el tool calling lo hacen adecuado para orquestar llamadas a APIs y resolver tareas encadenadas.
- Procesamiento de vídeo para monitorización o análisis de contenido: acepta hasta 60 segundos a 1 fps para resumir o describir secuencias.
- Resumen y análisis multilingüe: con más de 140 idiomas, sirve para resumir prensa o documentación en distintos idiomas dentro de un mismo flujo.
- Asistente de investigación: razonamiento largo con contexto extenso para revisar literatura y sintetizar hallazgos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 18,8 GB en formato NVFP4; el peso en memoria para inferencia será del orden de esa cifra más overhead de runtime, aunque el recuento exacto de VRAM no está verificado en la información disponible.
- GPU recomendadas: exclusivamente NVIDIA Blackwell según la model card (por ejemplo, generación B100/B200 o RTX 50xx con soporte NVFP4); no se garantiza funcionamiento en arquitecturas anteriores.
- Compatibilidad con GPU de consumo: no confirmada; el requisito de microarquitectura Blackwell limita el despliegue a GPUs de esa generación.
- Motor de despliegue: vLLM es el único runtime soportado oficialmente.
- Sistema operativo: Linux.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Cuantización | Licencia | Hardware |
|---|---|---|---|---|---|---|
| Gemma 4 26B A4B NVFP4 (esta ficha) | 25,2B | 3,8B | 256K | NVFP4 | Apache 2.0 | NVIDIA Blackwell, vLLM |
| Gemma 4 26B A4B IT (original, Google) | 25,2B | 3,8B | 256K | BF16 (presumible) | Apache 2.0 | Amplio (no restringido a Blackwell) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con otros modelos de la misma categoría no está disponible en la información proporcionada; la referencia más directa es el modelo base original de Google, que ofrece las mismas capacidades sin la restricción de hardware Blackwell.

## Limitaciones y advertencias

- La cuantización NVFP4 puede introducir pérdida de precisión frente al modelo original en BF16; no se han publicado evaluaciones comparativas de degradación.
- Requiere hardware NVIDIA Blackwell y vLLM; no es desplegable en GPUs anteriores ni en otros runtimes (llama.cpp, Ollama, TGI) según la model card.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan tasas específicas.
- Sesgos: el modelo se entrenó con datos web a gran escala; la model card no detalla análisis de sesgos.
- El modo de pensamiento emite tokens de razonamiento que consumen contexto y aumentan la latencia si no se gestionan.
- Aunque la licencia es Apache 2.0, el uso está sujeto a los términos de Google AI for Developers enlazados en la model card.
- Este repositorio es un espejo de terceros (Empirio Labs); para producción conviene referenciar el original de NVIDIA.
- Fecha de corte de datos de entrenamiento: enero de 2025; no conoce eventos posteriores.
- No se dispone de información sobre latencia, throughput ni resultados de benchmarks para esta variante cuantizada.

## Enlaces

- Repositorio espejo: https://huggingface.co/empiriolabsai/Gemma-4-26B-A4B-NVFP4
- Repositorio original de NVIDIA: https://huggingface.co/nvidia/Gemma-4-26B-A4B-NVFP4
- Modelo base de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia y términos: https://ai.google.dev/gemma/apache_2
- NVIDIA TensorRT Model Optimizer: https://github.com/NVIDIA/TensorRT-Model-Optimizer
- Dataset de calibración cnn_dailymail: https://huggingface.co/datasets/abisee/cnn_dailymail
- Dataset de calibración Nemotron-Post-Training-Dataset-v2: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
