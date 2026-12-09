# iapp/OpenThai2.2-Qwen4-35b-a3b

## Resumen

OpenThai2.2-Qwen4-35b-a3b es un ajuste fino del modelo Qwen4-35B-A3B desarrollado por el equipo OpenThai (iApp Technology en colaboración con AIEAT, la asociación tailandesa de empresas de inteligencia artificial). El objetivo del modelo es resolver un problema muy concreto de los modelos multilingües de origen chino: la contaminación del texto generado con caracteres de otros alfabetos (especialmente chino) y con palabras en inglés insertadas dentro de frases en tailandés. Según la model card, el modelo base introduce caracteres ajenos al tailandés y al inglés en el 30% de sus respuestas con el modo de razonamiento desactivado y en el 59% con él activado; esta versión reduce esas cifras al 0,15% y al 0,25% respectivamente.

La versión 2.2.1 (7 de diciembre de 2026) añade una corrección específica sobre las palabras inglesas intercaladas en oraciones tailandesas, que bajan del 39% al 1,3% (modo sin razonamiento) y del 79% al 7% (modo con razonamiento). El modelo conserva la arquitectura, el tokenizador, la plantilla de chat, la torre de visión y la cabeza MTP del modelo base, por lo que se ejecuta con los mismos comandos y en los mismos entornos que Qwen4-35B-A3B.

Se distribuye con licencia Apache 2.0, en formato BF16 safetensors (33 shards, 114 GB) y con builds cuantizados GGUF, MLX 4-bit y NVFP4. Está pensado para despliegues en producción que requieran respuestas limpias en tailandés e inglés, con capacidad de visión, razonamiento y tool calling.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con encoder de visión y cabeza MTP (heredada de Qwen4-35B-A3B) |
| Parámetros totales | 56.823.261.843 (~56,8 mil millones, dato real de safetensors) |
| Parámetros activos | 3B (según denominación del modelo base) |
| Longitud de contexto | 1M tokens en el modelo base; servido y probado a 65.536 tokens |
| Tipos de cuantización | BF16 (original), GGUF (llama.cpp), MLX 4-bit, NVFP4 |
| Idiomas soportados | Tailandés (th) e inglés (en); chino bajo petición explícita |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16, 33 shards, 114 GB); GGUF; MLX; NVFP4 |

## Arquitectura y entrenamiento

El modelo mantiene íntegramente la arquitectura del base Qwen4-35B-A3B: un transformer de mezcla de expertos (MoE) con 35B parámetros declarados y 3B activados por token, un encoder de visión para entrada image-text-to-text y una cabeza MTP (multi-token prediction). El ajuste fino no modifica la arquitectura, el tokenizador, la plantilla de chat, la torre de visión ni la cabeza MTP; solo cambian los pesos. En concreto, 250 tensores difieren del modelo base.

El entrenamiento se realizó en dos fases: primero una compuerta (gate) sobre 100.525 tokens de salida y después un ajuste LoRA de rango 64 fusionado en los pesos. En la versión 2.2.1 se añadió además una edición de 90.954 filas de la capa de salida que reduce la probabilidad de palabras inglesas mientras se está generando texto en tailandés, inspirada conceptualmente en el enfoque de Wisp (Centillex) pero implementada sobre los pesos ya entrenados y sin usar su código ni sus archivos. El conjunto de datos consta de 60.084 conversaciones: 31.794 chats ordinarios generados por el propio modelo y filtrados con comprobaciones programáticas, 22.936 preguntas de conocimiento tailandés procedentes de los datos de entrenamiento de OpenThai 2.0 y 5.354 peticiones en otros idiomas respondidas por el modelo original.

## Capacidades

- Generación de texto en tailandés e inglés con salida limpia, sin caracteres de otros alfabetos ni palabras inglesas intercaladas en frases tailandesas.
- Modo de razonamiento (thinking) activado por defecto, desactivable mediante `chat_template_kwargs={"enable_thinking": false}`.
- Capacidad de escritura en chino cuando el usuario lo solicita explícitamente.
- Comprensión de imágenes (pipeline image-text-to-text) gracias al encoder de visión heredado del base.
- Tool calling / function calling, según los tags del modelo.
- Razonamiento multi-paso y uso en flujos de agentes.
- Decodificación con cabeza MTP para acelerar la generación.
- Multilingüismo limitado a tailandés e inglés como idiomas de respuesta por defecto.

## Casos de uso

- Atención al cliente en tailandés: el modelo mantiene conversaciones multi-turno con contexto largo (probado a 65.536 tokens) y evita mezclar caracteres chinos o palabras inglesas, lo que reduce la necesidad de postprocesado en respuestas automatizadas.
- Generación de contenido editorial en tailandés: redacción de artículos, resúmenes y respuestas de FAQ con salida limpia, adecuada para publicación directa sin revisión ortográfica adicional.
- Asistentes con razonamiento y tool calling: integración en agentes que necesitan encadenar llamadas a APIs y razonar en varios pasos, con el modo thinking activable o desactivable según la latencia requerida.
- Procesamiento de documentos con imágenes: extracción y descripción de información a partir de capturas, formularios o gráficos, combinando la torre de visión con la generación en tailandés.
- Traducción y adaptación entre tailandés e inglés: respuestas controladas en uno u otro idioma, útil en sistemas de soporte bilingüe.
- Despliegue en entornos con recursos limitados: las builds GGUF, MLX 4-bit y NVFP4 permiten ejecutar el modelo en Mac y en GPUs de consumo, manteniendo el comportamiento lingüístico corregido.
- Evaluación lingüística y control de calidad: la revisión `strict`, que desactiva por completo los tokens de otros alfabetos, sirve para pipelines donde no se tolera ningún carácter ajeno.

## Benchmarks y rendimiento

La model card proporciona métricas de calidad lingüística y de velocidad, no benchmarks académicos estándar (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Métrica | Modelo base | OpenThai 2.2.0 | OpenThai 2.2.1 |
|---|---|---|---|
| Respuestas con caracteres ajenos (thinking off) | 30% | no disponible | 0,15% |
| Respuestas con caracteres ajenos (thinking on) | 59% | no disponible | 0,25% |
| Palabras inglesas en frases tailandesas (thinking off) | 39% | 22% | 1,3% |
| Palabras inglesas en frases tailandesas (thinking on) | 79% | 63% | 7% |
| Throughput en H100 (tokens/s) | no disponible | no disponible | 161 (frente a 50 de OpenThai 2.0) |

Las métricas se midieron sobre 4.060 prompts en tailandés e inglés. La model card indica que ningún benchmark medido queda por debajo del original en más de dos veces su error estándar, salvo en prompts que exigen una respuesta completa en otro idioma. No se han publicado resultados de benchmarks académicos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 114 GB de pesos, por lo que requiere múltiples GPUs o GPUs de gran memoria (A100 80GB x2, H100 80GB x2 o superior).
- Cuantización GGUF: permite despliegue en llama.cpp con requisitos notablemente menores; la model card menciona un archivo Q4_K_M usado en las pruebas comparativas.
- MLX 4-bit: orientado a equipos Mac con memoria unificada suficiente.
- NVFP4: formato cuantizado de 4 bits para GPUs NVIDIA compatibles.
- GPU recomendadas: H100 (la model card reporta 161 tokens/s en una H100), A100, y GPUs de consumo mediante cuantización.
- Opciones de despliegue: vLLM (hay pesos completos para vLLM según la model card), llama.cpp, MLX y entornos compatibles con transformers.
- Latencia y throughput: 161 tokens/s en H100 para la versión 2.2.1, frente a 50 tokens/s de OpenThai 2.0 en la misma GPU (3,2 veces más rápido).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenThai2.2-Qwen4-35b-a3b | ~56,8B totales, 3B activos | 1M (probado a 65.536) | Ajuste fino para salida limpia en tailandés/inglés | Apache 2.0 | Hugging Face, con GGUF, MLX y NVFP4 |
| Qwen4-35B-A3B (base) | 35B declarados, 3B activos | 1M | Modelo base multilingüe con visión y MTP | según modelo base | Hugging Face |
| Wisp (Centillex) | derivado de un modelo base | no disponible | Corrección sin entrenamiento, solo capa final, GGUF 4 bits, conserva caracteres chinos entre paréntesis | no disponible | GGUF 4 bits |
| OpenThai 2.0 | no disponible | no disponible | Versión anterior de la familia OpenThai | no disponible | Hugging Face |

Según la model card, en el mismo conjunto de prueba y con Q4_K_M, OpenThai 2.2.1 produce 3 respuestas de 4.060 con caracteres ajenos frente a 249 de Wisp, y un 1,2% de respuestas tailandesas con palabras inglesas frente al 5,7% de Wisp (7,2% frente a 12,2% en modo thinking). Wisp supera a este modelo en respuestas que se repiten hasta la longitud máxima (63 frente a 118 de 4.698) y en escritura en chino bajo petición (240 de 240 frente a 207 de 240).

## Limitaciones y advertencias

- El ajuste se centra en el idioma de salida; la model card no reporta mejoras en capacidades cognitivas, de código o matemáticas respecto al modelo base.
- Persisten respuestas con caracteres ajenos en un porcentaje pequeño (0,15% y 0,25%) y con palabras inglesas intercaladas (1,3% y 7%), por lo que en producción puede requerirse un filtro adicional.
- La revisión `strict` desactiva por completo la escritura en otros alfabetos, incluido el chino bajo petición; no es adecuada si se necesita salida multilingüe amplia.
- El modelo solo está orientado a tailandés e inglés como idiomas de respuesta por defecto; otros idiomas no están garantizados.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas en la información disponible.
- Sesgos conocidos: no se detallan en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- El contexto declarado de 1M tokens solo se ha servido y probado a 65.536 tokens; el rendimiento más allá de esa longitud no está validado.
- El tamaño real de parámetros (56,8B) difiere de la denominación comercial (35B), lo que afecta al dimensionamiento de hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b
- GGUF: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b-GGUF
- MLX 4-bit: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b-MLX-4bit
- NVFP4: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Recursos gráficos de la model card: https://huggingface.co/datasets/iapp/OpenThai2.0-model-card-assets
