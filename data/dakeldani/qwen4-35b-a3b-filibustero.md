# dakeldani/Qwen4-35B-A3B-filibustero

## Resumen

`dakeldani/Qwen4-35B-A3B-filibustero` es una redistribución cuantizada del modelo base `Qwen/Qwen4-35B-A3B`, publicada por el usuario dakeldani en Hugging Face. Se trata de una variante de arquitectura MoE (Mixture of Experts) con 35B de parámetros nominales en el nombre y 56.376.690.560 parámetros totales según los metadatos del Hub, orientada a generación de texto y distribuida en formatos compatibles con llama.cpp y GGUF, además de safetensors.

El modelo se presenta como una versión cuantizada del Qwen4-35B-A3B original, con licencia Apache 2.0 y acceso restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de la descarga. Su relevancia radica en que permite ejecutar un MoE de gran tamaño en entornos con recursos limitados gracias a las cuantizaciones GGUF, aunque el repositorio ocupa 911,5 GB, lo que sugiere que contiene múltiples variantes de cuantización en lugar de un único archivo.

No se dispone de información detallada sobre el proceso de cuantización, los idiomas soportados ni los datos de entrenamiento en la información proporcionada. La ficha se limita a los datos verificables del Hub y a inferencias claramente marcadas como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; detalles de capas y expertos no disponibles |
| Parametros totales | 56.376.690.560 (según metadatos del Hub) |
| Parametros activos | No disponible (el nombre indica A3B, pero no se confirma en los metadatos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (cuantizado); niveles concretos no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Libreria | llama.cpp |
| Tamano del repo | 911,5 GB |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

La arquitectura es de tipo MoE (Mixture of Experts) según los tags del repositorio (`moe`), con un total de 56.376.690.560 parámetros según los metadatos del Hub. El nombre del modelo sugiere 35B de parámetros totales y 3B activos por token, pero esta información no está confirmada en los metadatos disponibles y debe tratarse como no verificada.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). Tampoco se documenta el proceso de cuantización aplicado por el autor para generar los archivos GGUF. El modelo base es `Qwen/Qwen4-35B-A3B`, desarrollado por el equipo Qwen de Alibaba, pero no se incluyen detalles de su entrenamiento en la información proporcionada.

## Capacidades

- Generación de texto en formato conversacional y de completado, según el pipeline `text-generation`.
- Compatibilidad con llama.cpp, lo que permite inferencia local en CPU y GPU con cuantizaciones GGUF.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su despliegue en infraestructuras de inferencia gestionadas.
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes o multilingüismo: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo: al estar distribuido en GGUF y ser compatible con llama.cpp, el modelo puede ejecutarse en equipos con GPU de consumo o incluso en CPU, permitiendo prototipado y pruebas sin depender de infraestructura cloud.
- Despliegue en entornos con requisitos de privacidad: la licencia Apache 2.0 y la posibilidad de ejecución local permiten integrar el modelo en pipelines internos donde los datos no pueden salir de la organización.
- Evaluación comparativa de cuantizaciones: el repositorio de 911,5 GB sugiere que contiene múltiples variantes GGUF, lo que lo hace útil para medir el impacto de distintas cuantizaciones en calidad y latencia sobre un mismo modelo base.
- Integración en servidores compatibles con la API de OpenAI: el tag `endpoints_compatible` indica que puede servirse a través de endpoints estándar, facilitando su uso como backend en aplicaciones existentes.
- Generación de texto en aplicaciones de chat y asistentes: el pipeline `text-generation` y el formato conversacional permiten usarlo como motor de respuestas en asistentes virtuales, siempre que se validen sus capacidades reales mediante pruebas.
- Experimentación académica con modelos MoE: investigadores pueden estudiar el comportamiento de un MoE de 56B parámetros en entornos con recursos limitados gracias a las cuantizaciones disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. Como referencia orientativa, un modelo MoE de 56B parámetros totales con ~3B activos requiere cargar todos los pesos en memoria; en cuantización de 4 bits se estiman del orden de 28-32 GB de VRAM, y en 8 bits del orden de 56-60 GB. Estas cifras son estimaciones basadas en el tamaño de parámetros y no están confirmadas por el autor.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, serían necesarias GPU con 40-80 GB de VRAM (A100 40/80 GB, H100) para cuantizaciones altas, o GPUs de consumo (RTX 4090 con 24 GB) solo con cuantizaciones agresivas y posible offload a CPU.
- Cabe en GPU de consumo: probablemente solo con cuantizaciones de 4 bits o inferiores y offload parcial; no confirmado.
- Opciones de despliegue: llama.cpp (librería declarada), servidores compatibles con endpoints, y potencialmente Ollama o vLLM si se generan los formatos adecuados; no confirmado para vLLM/TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| dakeldani/Qwen4-35B-A3B-filibustero | 56,4B totales (MoE) | No disponible | Apache 2.0 | Gated en HF |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales (MoE) | No disponible | No disponible | No disponible |
| Alternativas MoE de tamano similar | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos alternativos de la misma categoría. La única referencia directa es el modelo base `Qwen/Qwen4-35B-A3B`, del que no se incluyen especificaciones detalladas en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de poder descargar el modelo, lo que puede bloquear pipelines automatizados.
- Tamaño del repositorio de 911,5 GB: la descarga completa es inviable en la mayoría de entornos; conviene descargar solo el archivo GGUF o safetensors necesario.
- Proceso de cuantización no documentado: no se especifican los niveles de cuantización, el método empleado ni las métricas de degradación de calidad, por lo que la fidelidad respecto al modelo base es incierta.
- Idiomas soportados no disponibles: no se puede garantizar un buen rendimiento multilingüe sin validación previa.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin confirmar el límite real.
- Riesgo de alucinación: no cuantificado en la información disponible; debe evaluarse empíricamente antes de uso en producción.
- Sesgos conocidos: no disponibles; al ser una redistribución de un modelo base, hereda los sesgos de este, que no se documentan.
- Licencia Apache 2.0: permite uso comercial, pero al ser una redistribución conviene verificar que el modelo base y los archivos derivados cumplen las condiciones de la licencia original.
- El nombre del modelo ("filibustero") y el autor no aportan garantías de calidad ni de mantenimiento; se recomienda tratar el repositorio como una contribución de la comunidad y validar su comportamiento antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/dakeldani/Qwen4-35B-A3B-filibustero
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
