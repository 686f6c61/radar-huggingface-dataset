# NapYang/Axion-1.0-35B-UD-MLX-4bit-fp16

## Resumen

Axion-1.0-35B-UD-MLX-4bit-fp16 es una cuantización de 4 bits del modelo Axion-1.0-35B, un modelo fundacional de agentes publicado por Axion1-0. El checkpoint original se construye sobre la arquitectura Qwen3.5-MoE: un modelo de mezcla de expertos dispersa de unos 35B parámetros totales con aproximadamente 3B activos por token, 256 expertos y 8 activos por token. Está diseñado para razonamiento científico, búsqueda de información y resolución de problemas con herramientas.

La versión que nos ocupa es una conversión a formato MLX realizada por NapYang, orientada a ejecución en hardware Apple Silicon. Emplea la estrategia Unsloth Dynamic (UD) de precisión mixta, que asigna bits según la sensibilidad medida de cada capa, y conserva las escalas de cuantización y los tensores no cuantizados en FP16, con la torre de visión en BF16. El resultado ocupa 22,1 GB en disco con un promedio efectivo de 4,926 bits por peso.

La relevancia práctica de esta ficha radica en que permite ejecutar un modelo de 35B con contexto nativo de 262.144 tokens en un equipo de consumo con memoria unificada, manteniendo capacidades multimodales (imagen-texto) y un cabezal de predicción multi-token (MTP) que acelera la decodificación. Es una opción interesante para desarrolladores que trabajan en macOS y necesitan un modelo de agentes con tool calling y ventana de contexto amplia sin recurrir a GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (Qwen3.5-MoE) con atención híbrida (lineal + atención completa), torre de visión y cabezal MTP |
| Parametros totales | 35.951.822.704 (35,95B) |
| Parametros activos | ~3B por token (256 expertos, 8 activos por token) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | Afín de 4 bits (grupo 64) para MLPs de expertos; afín de 8 bits para embeddings, lm_head, proyecciones de atención, proyecciones de atención lineal y MLP de experto compartido; BF16 para torre de visión; FP16 para escalas y sesgos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (mixed-precision, 4/8/16 bits) |
| Bits efectivos por peso | 4,787 (backbone de lenguaje), 4,926 (checkpoint completo) |
| Tamano del repositorio | 22,2 GB (22,138 GB de pesos) |
| Libreria | mlx |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Axion-1.0-35B emplea una arquitectura de mezcla de expertos sobre Qwen3.5-MoE, con un diseño híbrido que combina capas de atención lineal y capas de atención completa. Esta combinación busca reducir el coste computacional en contextos largos manteniendo la capacidad de recuperación de información precisa. El modelo integra además una torre de visión (0,447B de parámetros) y un cabezal de predicción multi-token (MTP, 0,845B de parámetros) que permite generar varios tokens por paso de decodificación, acelerando la inferencia.

La cuantización aplicada por NapYang sigue la estrategia Unsloth Dynamic: los MLPs de los expertos, que constituyen el camino de cómputo dominante, se cuantizan a 4 bits, mientras que las capas más sensibles (embeddings, lm_head, proyecciones de atención, proyecciones de atención lineal y MLP del experto compartido) se mantienen a 8 bits. La torre de visión permanece en BF16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto y razonamiento científico y técnico, con modo de pensamiento (thinking) activable.
- Generación de código: el modelo reporta resultados altos en HumanEval y MBPP con thinking activado.
- Comprensión de imágenes: pipeline image-text-to-text con torre de visión integrada.
- Tool calling y function calling, orientado a resolución de problemas con herramientas.
- Capacidades de agente y razonamiento multi-paso, con búsqueda de información.
- Predicción multi-token (MTP) para acelerar la decodificación.
- Ventana de contexto nativa de 262.144 tokens, adecuada para documentos largos y conversaciones multi-turno extensas.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Asistente de investigación científica: el modelo puede procesar artículos completos y mantener cadenas de razonamiento largas gracias a su contexto de 262.144 tokens, combinando búsqueda de información con tool calling para consultar bases de datos externas.
- Generación de código en local sobre Apple Silicon: con HumanEval al 94% y MBPP al 89% en M2 Max, es viable como asistente de programación en entornos macOS sin GPU dedicada, integrándolo en editores o scripts de CI/CD mediante llamadas locales.
- Agente autónomo multi-paso: su soporte de function calling y razonamiento encadenado permite construir agentes que planifican, ejecutan herramientas y verifican resultados en tareas de automatización.
- Análisis de documentos con imágenes: al aceptar entrada image-text-to-text, puede extraer información de capturas, diagramas o figuras junto con texto en flujos de auditoría o extracción de datos.
- Atención al cliente técnica: la ventana de contexto amplia permite gestionar conversaciones multi-turno con historial extenso y documentación de referencia inyectada, manteniendo coherencia.
- Procesamiento de codebases completas: la combinación de contexto largo y capacidades de código permite revisar repositorios, detectar inconsistencias y proponer refactorizaciones en una sola pasada.
- Prototipado de agentes en investigación: útil para experimentar con arquitecturas de agentes y MTP en hardware de consumo antes de escalar a infraestructura mayor.

## Benchmarks y rendimiento

| Benchmark | Resultado | Hardware | Notas |
|---|---|---|---|
| HumanEval | 94,0% (94/100) | M2 Max (30c) 32GB | 100 de 164 preguntas, seed 42, thinking activado, MTP activado |
| MBPP | 89,0% (89/100) | M2 Max (30c) 32GB | 100 de 500 preguntas, seed 42, thinking activado, MTP activado |

En HumanEval, 6 de cada 100 respuestas alcanzaron el límite de tokens; entre las completadas dentro del límite, el acierto fue del 97,9%. En MBPP, 11 de cada 100 alcanzaron el límite, con un 97,8% de acierto entre las completadas. Las pruebas se ejecutaron con muestreo determinista (seed 42), caché KV afín de 4 bits y Lightning MTP sobre oMLX v0.7.3. No se han publicado resultados de MMLU, GSM8K u otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 22,1 GB solo para los pesos; con caché KV de 4 bits y overhead de ejecución, se recomienda al menos 32 GB de memoria unificada.
- Hardware validado: M2 Max (30 núcleos) con 32 GB, según los benchmarks del autor.
- GPU Apple Silicon recomendadas: chips M-series con 32 GB o más de memoria unificada (M2 Max, M3 Max, M4 Max, M2/M3 Ultra).
- No está pensado para GPUs NVIDIA: el formato es MLX, no GGUF ni safetensors estándar de PyTorch.
- Opciones de despliegue: MLX (librería mlx), oMLX v0.7.3 (usado en los benchmarks). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles de forma explícita; el uso de MTP y caché KV de 4 bits sugiere aceleración de decodificación, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Axion-1.0-35B-UD-MLX-4bit-fp16 | 35,95B totales / ~3B activos | 262.144 | Apache-2.0 | MLX 4-bit mixto | Este modelo; benchmarks HumanEval 94%, MBPP 89% |
| Axion1-0/Axion-1.0-35B (original) | 35,95B totales / ~3B activos | 262.144 | Apache-2.0 | safetensors BF16 | Modelo base sin cuantizar; mayor huella de memoria |
| unsloth/Qwen3.6-35B-A3B-UD-MLX-4bit | 35B totales / ~3B activos | no disponible | no disponible | MLX 4-bit | Referencia de la estrategia UD; arquitectura Qwen3.6-MoE, no la misma que Axion |
| Modelos MoE de ~30-40B en MLX | ~30-40B | variable | variable | MLX | Categoría comparable; datos específicos no disponibles |

La comparativa se limita a los modelos mencionados en la información disponible; no se dispone de datos de benchmarks de las alternativas para contrastar rendimiento.

## Limitaciones y advertencias

- La cuantización a 4 bits puede degradar ligeramente la calidad frente al modelo original en BF16, especialmente en tareas de razonamiento fino o generación de código complejo.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a GPUs NVIDIA ni a entornos de servidor convencionales.
- Los benchmarks publicados usan solo 100 preguntas de HumanEval y MBPP, con muestreo determinista y una fracción de respuestas truncadas por límite de tokens; los resultados deben interpretarse con cautela.
- No se dispone de información sobre sesgos, idiomas soportados ni datos de entrenamiento del modelo base, lo que dificulta evaluar riesgos de sesgo y cobertura lingüística.
- Riesgo de alucinación inherente a los modelos de lenguaje; en tareas de búsqueda de información conviene verificar las salidas con fuentes externas.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base Axion1-0/Axion-1.0-35B para confirmar compatibilidad.
- El modelo tiene pocas descargas (151) y ningún like en el momento de la ficha; es un checkpoint reciente (noviembre de 2026) con validación comunitaria limitada.
- El uso de thinking mode y MTP puede incrementar el consumo de tokens y la latencia en comparación con decodificación estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NapYang/Axion-1.0-35B-UD-MLX-4bit-fp16
- Modelo base: https://huggingface.co/Axion1-0/Axion-1.0-35B
- Referencia de la estrategia UD: https://huggingface.co/unsloth/Qwen3.6-35B-A3B-UD-MLX-4bit
- Resultados MBPP: https://omlx.ai/benchmarks/intelligence/n63lv4xt
- Resultados HumanEval: https://omlx.ai/benchmarks/intelligence/17yd6tm1
