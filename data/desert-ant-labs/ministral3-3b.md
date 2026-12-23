# desert-ant-labs/ministral3-3b

## Resumen

Ministral 3 3B es una conversión cuantizada del modelo Ministral-3-3B-Instruct-2512-BF16 de Mistral AI, empaquetada en formato `.antk` para el SDK Desert Ant. El modelo original es un transformer denso de 3.000 millones de parámetros con capacidad de generación de texto, conversación y razonamiento, orientado a ejecución local en dispositivos con recursos limitados. Desert Ant Labs no entrena el modelo: únicamente convierte los pesos y los distribuye en dos ediciones cuantizadas (Silver sub-4-bit y Standard 4-bit NL4) junto con una cabeza especulativa EAGLE-3.

La relevancia de esta ficha radica en que ofrece un modelo de 3B parámetros ejecutable en iOS, macOS, Android, Linux y Windows con 4 GB o más de memoria, con velocidades de decodificación que alcanzan 898 tokens/s en una RTX 5090 y 121 tokens/s en un Mac mini M6. Esto lo sitúa como una opción práctica para asistentes locales, extracción de datos y tareas de baja latencia en portátiles y teléfonos, sin depender de servicios en la nube.

El modelo base está bajo licencia Apache-2.0 y soporta once idiomas declarados (inglés, francés, español, alemán, italiano, portugués, neerlandés, chino, japonés, coreano y árabe), además de etiquetas multilingües. La conversión añade soporte de decodificación especulativa mediante EAGLE-3, lo que reduce la latencia en entornos con GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Mistral AI Ministral 3 3B Instruct) |
| Parametros totales | 3.000 millones (3B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Silver sub-4-bit (mezcla 3-bit y 4-bit), Standard 4-bit NL4, EAGLE-3 head 4-bit NL4 |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | `.antk` (formato propietario del SDK Desert Ant); tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 3.000 millones de parámetros desarrollado por Mistral AI, según la información disponible. No se especifican en la documentación proporcionada detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La arquitectura corresponde a la familia Ministral 3 de Mistral AI, orientada a inferencia en dispositivo.

La conversión de Desert Ant Labs introduce dos innovaciones técnicas destacables. Primero, una cuantización mixta no lineal: la edición Silver utiliza 4 bits en las capas de frontera (0-3 y 24-25) y en todas las proyecciones down de las 26 capas, mientras que las capas interiores (4-23) usan 3 bits en atención y proyecciones gate/up; la edición Standard aplica 4 bits NL4 en todas las capas. Segundo, la integración de una cabeza especulativa EAGLE-3 de 117 MB que permite decodificación especulativa, acelerando la generación en entornos con GPU. El SDK soporta Metal (Apple Silicon), CUDA (NVIDIA), Vulkan (otras GPU) y CPU.

## Capacidades

- Generación de texto y conversación multi-turno en once idiomas declarados.
- Razonamiento y resolución de tareas de matemáticas y código (el benchmark de velocidad usa prompts de código, matemáticas, JSON y prosa).
- Soporte de chat con plantillas de conversación y sesiones multi-turno mediante el SDK.
- Decodificación especulativa con EAGLE-3 para reducir latencia en inferencia.
- Ejecución nativa en iOS, macOS, tvOS, visionOS, Android, Linux y Windows.
- Streaming de tokens en Swift y Kotlin mediante las APIs del SDK.
- No se mencionan capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Asistente local en dispositivos móviles: el modelo cabe en 4 GB de memoria y se ejecuta en iOS y Android, lo que permite integrar un asistente conversacional offline en aplicaciones móviles sin conexión a la nube.
- Extracción de datos estructurados: con prompts de JSON (uno de los cuatro tipos usados en el benchmark de velocidad), el modelo puede extraer campos de texto libre en pipelines locales de procesamiento documental.
- Redacción y borradores en portátiles: con 121 tokens/s en un Mac mini M6 y 199 tokens/s en un MacBook Pro M4 Max, es adecuado para autocompletado y generación de borradores en editores locales.
- Chat de baja latencia en escritorio: en una RTX 5090 alcanza 898 tokens/s con decodificación especulativa, lo que permite interfaces conversacionales con respuesta casi instantánea.
- Procesamiento multilingüe en el borde: al soportar once idiomas, puede usarse para traducción y resumen en dispositivos sin acceso a APIs externas.
- Integración en aplicaciones Swift y Kotlin: el SDK expone APIs nativas (`LLM.load`, `llm.stream`) que permiten incrustar el modelo en apps de Apple y Android con unas pocas líneas de código.
- Evaluación comparativa de motores de inferencia: el repositorio incluye benchmarks frente a llama.cpp y MLX, útil para decidir el motor de despliegue en un dispositivo concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican datos de velocidad de decodificación en tokens/s:

| Dispositivo | Desert Ant | llama.cpp | MLX |
|---|---:|---:|---:|
| NVIDIA RTX 5090 (32GB, CUDA) | 898 | 448 | — |
| Mac Studio M3 Ultra (96GB) | 266 | — | — |
| MacBook Pro M4 Max (36GB) | 199 | — | — |
| Mac mini M5 Pro (24GB) | 177 | — | — |
| Mac mini M6 (32GB) | 121 | 70.9 | 69.9 |
| AMD Radeon 780M (30GB, Vulkan) | 64.5 | 34.1 | — |
| Mac mini M1 (16GB) | 39.5 | — | — |

Medición: 256 tokens generados tras cuatro prompts (código, matemáticas, JSON y prosa, de 49-59 tokens cada uno), greedy, sin token de parada; media de las medianas de cinco ejecuciones alternas. Desert Ant usó la edición Silver (1,84 GB) con cabeza EAGLE-3 por defecto; sin drafting, Desert Ant decodificó a 677 tokens/s en RTX 5090 frente a 448 de llama.cpp Q4_K_M y 459 de UD-Q3_K_XL, y a 84,9 tokens/s en Mac mini M6.

## Requisitos de hardware

- VRAM/memoria estimada: el modelo requiere 4 GB o más de memoria según la model card; los archivos pesan 1,84 GB (Silver) y 2,06 GB (Standard), más 117 MB de la cabeza EAGLE-3.
- GPU recomendadas: NVIDIA RTX 5090 (898 tokens/s), Apple Silicon M3 Ultra, M4 Max, M5 Pro y M6 (121-266 tokens/s), AMD Radeon 780M con Vulkan (64,5 tokens/s).
- Cabe en GPU de consumo: sí; funciona en Mac mini M1 de 16 GB (39,5 tokens/s) y en iGPU AMD Radeon 780M.
- Opciones de despliegue: SDK Desert Ant (Swift, Kotlin, CLI `da run`), con backends Metal, CUDA, Vulkan y CPU. No se menciona soporte de vLLM, llama.cpp, Ollama o TGI para estos pesos `.antk`; llama.cpp y MLX aparecen solo como referencia comparativa con sus propias cuantizaciones del modelo base.
- Latencia y throughput: 898 tokens/s en RTX 5090, 121 tokens/s en Mac mini M6, 39,5 tokens/s en Mac mini M1 (cifras de decodificación con EAGLE-3).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Ministral 3 3B (Desert Ant) | 3B | No disponible | Apache-2.0 | `.antk` | Hugging Face, SDK Desert Ant |
| Ministral-3-3B-Instruct-2512-BF16 (Mistral AI) | 3B | No disponible | Apache-2.0 | BF16 (safetensors) | Hugging Face |
| Ministral 3 3B en llama.cpp (Q4_K_M) | 3B | No disponible | Apache-2.0 | GGUF | Referencia en benchmarks |
| Ministral 3 3B en MLX | 3B | No disponible | Apache-2.0 | MLX | Referencia en benchmarks |

La comparación se limita al mismo modelo base en distintos formatos y motores, ya que la información proporcionada no incluye otros modelos de 3B de la competencia. En velocidad, Desert Ant supera a llama.cpp y MLX en los dispositivos medidos (898 frente a 448 tokens/s en RTX 5090; 121 frente a 70,9 y 69,9 en Mac mini M6).

## Limitaciones y advertencias

- Estado beta: la model card marca el paquete como "Beta", por lo que puede haber cambios en pesos y APIs.
- Sin benchmarks de calidad: no hay datos publicados de MMLU, HumanEval ni GSM8K en la información disponible, lo que impide evaluar su rendimiento frente a otros modelos de 3B.
- Contexto no especificado: la longitud de contexto no aparece en la documentación proporcionada; debe consultarse la model card del modelo base de Mistral AI.
- Riesgo de alucinación: al ser un modelo de 3B parámetros, es esperable una tasa de alucinación mayor que en modelos de mayor tamaño; no se han publicado evaluaciones al respecto.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Licencia: Apache-2.0 permite uso comercial, pero el formato `.antk` y el SDK Desert Ant son propietarios; el despliegue fuera del SDK requiere convertir los pesos del modelo base.
- Idiomas: aunque se declaran once idiomas, no se especifica el nivel de calidad por idioma; el árabe, coreano y japonés podrían tener un rendimiento inferior al inglés.
- Dependencia del SDK: los pesos `.antk` solo son utilizables con el SDK Desert Ant; no hay soporte documentado para vLLM, Ollama o TGI con este formato.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/ministral3-3b
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Pesos v0.2.2: https://huggingface.co/desert-ant-labs/ministral3-3b/tree/v0.2.2
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- CLI: https://github.com/Desert-Ant-Labs/desert-ant-cli
- Guía del LLM: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/llm.md
- Instalador: https://desertant.com/install.sh
