# cockpitpro/Perez-AI-v1

## Resumen
Perez-AI-v1 es un ajuste fino (fine-tune) de tipo instructivo publicado por el usuario `cockpitpro` a partir del modelo base `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`, una versión cuantizada en 4 bits del Qwen2.5-3B-Instruct. Hereda la arquitectura transformer decoder-only de Qwen2.5 y un tamaño de 3 mil millones de parámetros, con una ventana de contexto que, según la familia Qwen2.5-3B, alcanza los 32.768 tokens en el modelo original. Su repo ocupa 0,1 GB, coherente con pesos cuantizados.

El modelo se distribuye bajo licencia Apache 2.0, con acceso restringido (gated) que exige aceptar las condiciones en Hugging Face. Está etiquetado solo para inglés (`en`) y no presenta descargas ni "likes", por lo que se trata de un experimento reciente, no validado por la comunidad, sin documentación técnica publicada en la información disponible.

Su relevancia es limitada: no es un lanzamiento de gran laboratorio, sino un fine-tune derivado de un modelo base conocido. Resulta útil como referencia para quienes busquen reproducir el pipeline (TRL + Unsloth) o comparar ajustes finos de bajo coste sobre Qwen2.5-3B.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5), ajustado con TRL/Unsloth |
| Parametros totales | 3B (heredados del base Qwen2.5-3B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el base Qwen2.5-3B declara 32.768 tokens) |
| Tipos de cuantizacion | Base en 4 bits (bnb-4bit); pesos en safetensors |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento
Perez-AI-v1 parte de `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`, un Qwen2.5-3B-Instruct cargado en 4 bits con bitsandbytes. Sobre esa base se aplicó un ajuste fino supervisado con TRL y las utilidades de Unsloth para entrenamiento de bajo consumo de VRAM. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO; tampoco se documenta qué innovación técnica introduce el ajuste.

La arquitectura subyacente de Qwen2.5 combina attention estándar con RoPE, activación SwiGLU y tokenización BPE multilingüe. El repo incluye la etiqueta `text-generation-inference`, por lo que los pesos pueden servirse con TGI, aunque no se han publicado instrucciones de despliegue específicas.

## Capacidades
- Generación de texto y razonamiento general heredados de Qwen2.5-3B-Instruct.
- Generación de código y resolución de problemas matemáticos básicos (capacidades del modelo base).
- Soporte de chat instructivo (formato de conversación de Qwen).
- Tool calling / function calling y razonamiento en varios pasos: no documentados en la información disponible.
- Capacidades multilingües: limitadas al inglés según la etiqueta del repo (`en`).
- Capacidades especiales (vision, audio, modo de razonamiento extenso): no disponibles.

## Casos de uso
- Prototipado rápido de asistentes conversacionales en inglés: el fine-tune puede servir de base para experimentar con TGI o transformers en una sola GPU de consumo.
- Reproducción de pipelines de ajuste fino con Unsloth/TRL: útil como ejemplo de cómo partir de Qwen2.5-3B en 4 bits y obtener un modelo nuevo.
- Evaluación comparativa de fine-tunes sobre Qwen2.5-3B: sirve para estudiar el impacto del ajuste en tareas concretas frente al modelo base.
- Generación de texto controlado en entornos con VRAM reducida: el formato 4 bits permite ejecución en GPUs con 8-12 GB.
- Investigación académica sobre modelos pequeños instructivos: referencia adicional para comparar en tareas de razonamiento o código.
- Aplicaciones internas con requisitos de licencia permisiva: la licencia Apache 2.0 facilita la integración comercial, siempre que se respete el acceso gated.
- Educación y demostraciones: ejemplos de despliegue en local con llama.cpp o transformers.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: en 4 bits, alrededor de 2,5-3,5 GB de pesos, más overhead de activaciones (depende de la longitud de contexto).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en 4 bits.
- Opciones de despliegue: `transformers`, `text-generation-inference` (etiquetado), `llama.cpp` (requiere conversión a GGUF), Ollama si se generan pesos compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| cockpitpro/Perez-AI-v1 | 3B | No disponible | Apache 2.0 | Inglés | Gated |
| Qwen2.5-3B-Instruct (base) | 3B | 32.768 tokens | Apache 2.0 | Multilingüe | Abierto |
| Llama 3.2 3B Instruct | 3B | 128k tokens | Llama 3.2 Community License | Multilingüe | Abierto |
| Phi-3.5-mini | 3.8B | 128k tokens | MIT | Multilingüe | Abierto |

El fine-tune de Perez-AI-v1 no documenta mejoras medibles frente al base, por lo que su interés comparativo es experimental.

## Limitaciones y advertencias
- No hay benchmarks ni evaluación publicada; el rendimiento es incierto.
- Al derivar de un modelo de 3B, la tendencia a alucinar y a fallar en tareas complejas es considerable.
- Solo idioma inglés documentado; no se garantiza calidad en castellano.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- Repo reciente, sin descargas ni "likes", lo que sugiere falta de validación comunitaria.
- No documenta tool calling, agentes ni razonamiento multi-paso; conviene probarlos antes de usarlos en producción.
- Licencia Apache 2.0 permite uso comercial, pero verifica siempre los términos de acceso del repo gated.

## Enlaces
- Hugging Face: https://huggingface.co/cockpitpro/Perez-AI-v1
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit
- Repositorio relacionado (Unsloth): no disponible
- Paper: no disponible
- Demo: no disponible
