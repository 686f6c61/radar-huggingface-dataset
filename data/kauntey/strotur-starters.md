# kauntey/strotur-starters

## Resumen

Strotur starters es un paquete de cuatro modelos de lenguaje de 29 millones de parámetros publicados por el usuario kauntey bajo el paraguas de Strotur, un laboratorio no-code para entrenar y conversar con modelos en el navegador. El repositorio contiene un modelo base preentrenado desde cero sobre FineWeb-Edu y tres variantes afinadas (SFT y dos iteraciones de RAG) orientadas a responder preguntas sobre IA y sobre la propia plataforma Strotur.

El interés del lanzamiento no reside en el rendimiento bruto, sino en su carácter didáctico y reproducible: el modelo base se entrenó durante 60.000 pasos (491 millones de tokens, unas 8,7 horas) en una única GPU T4 gratuita, con 16 capas y dimensión 384. Los pesos se distribuyen en archivos JSON propietarios de Strotur (configuración, tokenizador y pesos en un mismo fichero), exportables a PyTorch o safetensors desde la propia herramienta.

Es relevante ahora porque ejemplifica una tendencia de 2025-2026: modelos pequeños entrenados desde cero con datasets abiertos y documentación exhaustiva del proceso, pensados para aprendizaje, experimentación y despliegue ultra-ligero más que para uso productivo con hechos o consejo profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, 16 capas x 384 de dimension (según model card) |
| Parametros totales | 29M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en JSON; la exportación a safetensors/PyTorch no especifica cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON de Strotur (.json con ajustes, tokenizador y pesos); exportable a PyTorch / safetensors |

## Arquitectura y entrenamiento

Los cuatro modelos comparten una arquitectura transformer decoder-only de 16 capas y dimensión 384, con 29 millones de parámetros. El modelo base (`base29m.json`) se preentrenó desde cero durante 60.000 pasos sobre FineWeb-Edu (ODC-By 1.0), lo que equivale a 491 millones de tokens procesados en aproximadamente 8,7 horas sobre una T4 gratuita. No se documenta en la información disponible el uso de RLHF, DPO u otras técnicas de alineación, ni detalles sobre atención (lineal, flash, GQA) o decodificación especulativa.

Las variantes de chat se obtuvieron por ajuste supervisado incremental: `stro3_sft.json` se afinó primero con las guías de Strotur y después con 1.475 pares pregunta-respuesta verificados (500 pasos en Kaggle T4). `stro3_rag.json` partió del modelo SFT y se ajustó 300 pasos sobre 2.068 ejemplos auditados para responder a partir de texto recuperado del sitio y decir "I don't know" cuando la información no encaja; es el modelo que alimenta el asistente Ask del sitio. `stro3_rag2.json` es una segunda iteración de RAG con búsqueda semántica y más ejemplos de identidad, conservada para comparación. Los datos de las variantes de chat se generaron con modelos de pesos abiertos bajo Apache 2.0 (gpt-oss-120b, gpt-oss-20b, Qwen) y fueron revisados posteriormente.

## Capacidades

- Generación de texto en inglés con estilo educativo fluido (modelo base).
- Respuesta a preguntas sobre IA y sobre Strotur en las variantes SFT.
- Respuesta condicionada a contexto recuperado (RAG) con rechazo explícito ("I don't know") cuando el contexto no encaja.
- Ajuste adicional y exportación a PyTorch o safetensors desde la herramienta Strotur.
- Ejecución y conversación en el navegador a través de la plataforma Strotur.
- No se documentan capacidades de tool calling, agentes, visión, audio, matemáticas avanzadas ni razonamiento multi-paso.

## Casos de uso

- Aprendizaje de preentrenamiento desde cero: el modelo base permite reproducir un pipeline completo (tokenización, entrenamiento en T4, evaluación cualitativa) con un dataset abierto y bien documentado.
- Experimentos educativos de fine-tuning: los archivos SFT y RAG sirven para estudiar cómo cambia el comportamiento de un modelo de 29M tras 300-500 pasos de ajuste supervisado.
- Asistente de documentación interna con RAG: el modelo `stro3_rag.json` está entrenado para responder a partir de texto recuperado y abstenerse cuando no hay coincidencia, patrón reutilizable en bases de conocimiento pequeñas.
- Prototipado de chatbots de dominio en navegador: al cargar los JSON en Strotur, se puede conversar sin infraestructura GPU propia, útil para demos y validación temprana.
- Investigación sobre alucinación en modelos pequeños: la variante RAG con rechazo explícito ofrece un caso de estudio controlado sobre cómo un modelo de 29M gestiona la incertidumbre.
- Integración en pipelines de generación de texto ligera: al exportarse a safetensors/PyTorch, puede ejecutarse en CPU o GPUs modestas para tareas de generación de texto educativo o relleno de plantillas.
- Benchmarking de datasets sintéticos: los pares pregunta-respuesta generados con gpt-oss-120b, gpt-oss-20b y Qwen y revisados manualmente constituyen un ejemplo de curación de datos para modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a un log de investigación en el repositorio de Strotur con detalles y puntuaciones, pero no se incluyen valores numéricos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: 29M parámetros en FP32 ocupan unos 116 MB de pesos; en FP16 unos 58 MB; en cuantizaciones de 8 o 4 bits, por debajo de 40 MB. La memoria total depende del contexto y del runtime, no disponible en la información proporcionada.
- GPU recomendadas: el propio autor entrenó el modelo base en una NVIDIA T4 gratuita y los ajustes en una T4 de Kaggle; para inferencia basta cualquier GPU consumer o incluso CPU.
- Cabe en cualquier GPU consumer (GTX 10xx en adelante, RTX 20xx/30xx/40xx) y en iGPU modernas.
- Opciones de despliegue: Strotur en navegador (formato JSON nativo), y tras exportación a PyTorch o safetensors, frameworks estándar como PyTorch, Hugging Face Transformers, llama.cpp, Ollama o vLLM (no se documentan conversiones oficiales).
- Latencia y throughput estimados: no disponibles. El repositorio ocupa 0,2 GB, lo que incluye los cuatro archivos JSON.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Strotur starters (este) | 29M | No disponible | Sin benchmarks públicos en la información disponible | Apache 2.0 | Hugging Face y Strotur en navegador |
| SmolLM2-135M | 135M | 8K (según su model card) | Benchmarks publicados por Hugging Face | Apache 2.0 | Hugging Face |
| GPT-2 small | 124M | 1K | Benchmarks históricos publicados | MIT | Hugging Face |
| TinyStories 33M | ~33M | No disponible | Evaluación cualitativa en el paper | MIT (repositorio) | Hugging Face |

No se han encontrado comparativas directas con alternativas de exactamente 29M de parámetros entrenadas desde cero en la información disponible.

## Limitaciones y advertencias

- Son modelos de 29M de parámetros entrenados desde cero: el autor los declara aptos para aprendizaje y experimentos, no para hechos ni consejo profesional.
- Riesgo alto de alucinación: la propia model card advierte de que se esperan respuestas incorrectas, especialmente con formulaciones nuevas.
- La variante SFT "suele equivocarse con nuevas formulaciones" según el autor.
- Solo inglés; no hay soporte multilingüe documentado.
- La longitud de contexto no está especificada, lo que dificulta planificar aplicaciones multi-turno o con documentos largos.
- Los archivos JSON de Strotur no son un formato estándar de la industria: requieren la herramienta o conversión previa para usarse en frameworks convencionales.
- Datos de entrenamiento de chat generados parcialmente con modelos de pesos abiertos (gpt-oss, Qwen) y revisados manualmente: posibles sesgos heredados de esos modelos.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de FineWeb-Edu (ODC-By 1.0) si se redistribuyen derivados.

## Enlaces

- Hugging Face: https://huggingface.co/kauntey/strotur-starters
- Plataforma Strotur: https://strotur.com
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
