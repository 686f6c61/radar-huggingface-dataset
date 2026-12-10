# AlgoDriveAI/Inferno-1.7-Think

## Resumen

Inferno-1.7-Think es un modelo de lenguaje de 394 millones de parámetros desarrollado por AlgoDriveAI, publicado bajo licencia Apache 2.0. Se trata de la variante "thinking" de la familia Inferno 1.7, obtenida tras un ajuste fino supervisado orientado a razonamiento sobre un checkpoint de la misma familia de 394M. El modelo emplea la clase estándar Llama de Transformers con pesos en Safetensors y una arquitectura decoder-only con atención GQA.

El modelo está diseñado para continuar una secuencia que comienza con el prefijo `PROMPT:` y generar una sección `REASONING:` seguida de una sección `OUTPUT:`, lo que lo orienta a tareas de razonamiento paso a paso. Su predecesor, Inferno-Exp-1.7, es un modelo base "math-first" con 4.096 tokens de contexto y un vocabulario de 32.064 tokens basado en el tokenizador de Mistral. El checkpoint Think se inicializó desde un checkpoint guardado por separado de la misma familia de 394M.

La relevancia de este lanzamiento radica en su tamaño reducido (394M parámetros, 1,6 GB en el repositorio) y su enfoque explícito en razonamiento estructurado mediante secciones separadas de razonamiento y salida. Está orientado exclusivamente al idioma inglés y su uso requiere desactivar la inserción del token BOS.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama), GQA |
| Parámetros totales | 393.610.240 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantización | No disponible (pesos publicados en Float32 Safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (Float32) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only con 32 capas y anchura 1024. La atención utiliza GQA con 16 cabezas de consulta y 4 cabezas KV, con dimensión de cabeza 64. El codificador posicional es RoPE de cabeza completa con split a la mitad y base 10000. La capa feed-forward es SwiGLU canónico con anchura interna 2816. Los embeddings de entrada y salida están atados (tied), con un vocabulario de 32.064 tokens basado en el tokenizador de Mistral con adiciones de entrenamiento y padding. El recuento de parámetros se desglosa en 32.833.536 parámetros de embedding atados, 360.775.680 en los 32 bloques transformer y 1.024 en la normalización final.

El checkpoint Think se inicializó desde un checkpoint guardado por separado de la misma familia de 394M y se exportó en el paso 204 tras un ajuste fino supervisado en razonamiento. El modelo base del que deriva la familia, Inferno-Exp-1.7, se entrenó con enfoque "math-first" y se publicó en el paso 275.000 de continuación, con un contexto de 4.096 tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO en la información proporcionada. Una innovación destacable es el formato de salida estructurado en secciones `REASONING:` y `OUTPUT:`, que guía al modelo a razonar antes de responder.

## Capacidades

- Generación de texto y razonamiento paso a paso mediante secciones `REASONING:` y `OUTPUT:`.
- Razonamiento matemático y aritmético, herencia del entrenamiento "math-first" de la familia.
- Generación de texto abierto con estructura y analogías inusuales para su tamaño, según pruebas manuales del autor.
- Capacidad de adoptar formatos de forma autónoma (por ejemplo, convertir una pregunta simple en un diálogo profesor-alumno).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita; el formato de razonamiento podría facilitar cadenas de pasos, pero no se documenta.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: modo "thinking" mediante prefijo `PROMPT:` y secciones de razonamiento; no se documenta visión ni audio.

## Casos de uso

- Resolución de problemas aritméticos y matemáticos: el modelo está entrenado para continuar con una sección `REASONING:` antes de la `OUTPUT:`, lo que permite obtener la cadena de razonamiento y la respuesta final por separado, útil en entornos educativos o de verificación.
- Generación de explicaciones paso a paso: gracias a su formato estructurado, puede emplearse para producir tutoriales o soluciones razonadas donde se requiera mostrar el proceso, no solo el resultado.
- Prototipado rápido en entornos con recursos limitados: con 394M parámetros y 1,6 GB de pesos, cabe en GPU de consumo y permite experimentar con razonamiento sin infraestructura grande.
- Generación de texto creativo y estructurado: el modelo tiende a adoptar formatos propios (diálogos, analogías), lo que puede aprovecharse para generar contenido divulgativo o ejemplos didácticos.
- Evaluación de técnicas de razonamiento en modelos pequeños: sirve como banco de pruebas para investigar cómo el ajuste supervisado en formato de razonamiento afecta a un modelo de 394M.
- Filtrado y clasificación con justificación: el par `REASONING:`/`OUTPUT:` permite obtener una justificación textual junto a una decisión, útil en tareas de anotación o moderación asistida.
- Integración en demos interactivas: el autor proporciona un demo Gradio con presets de decodificación (temperatura 0,7, top_p 0,95, top_k 50), lo que facilita su despliegue en entornos de demostración.

## Benchmarks y rendimiento

Los benchmarks publicados corresponden al modelo base Inferno-Exp-1.7, no al checkpoint Think. Se presentan a continuación como referencia de la familia:

| Benchmark | Inferno-Exp-1.6 | Inferno-Exp-1.7 | Cambio (puntos) |
|---|---:|---:|---:|
| ArithMark 3.0 (acc_norm) | 83,10% | 85,70% | +2,60 |
| HellaSwag (acc_norm) | 29,80% | 33,68% | +3,88 |
| ARC-Easy (acc_norm) | 47,01% | 51,60% | +4,59 |
| ARC-Challenge (acc_norm) | 30,12% | 34,04% | +3,92 |
| PIQA (acc_norm) | 60,45% | 64,47% | +4,02 |

El autor indica que el resultado de ArithMark se verificó durante la exportación, mientras que las cuatro puntuaciones de lenguaje son evaluaciones de entrenamiento sobre el conjunto completo en el mismo paso 275.000, no una ejecución posterior a la exportación. El índice de inteligencia calculado localmente con la fórmula del script de entrenamiento es 32,02, sin ser una submission oficial a un leaderboard.

No se han publicado resultados de benchmarks específicos del checkpoint Inferno-1.7-Think en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en Float32 ocupan aproximadamente 1,6 GB; en FP16/BF16 bajaría a unos 0,8 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para Float32; tarjetas de consumo como RTX 3060, RTX 4060 o superiores son suficientes.
- Cabe en GPU de consumo: sí, dado su tamaño de 394M parámetros.
- Opciones de despliegue: Transformers (versión >= 4.57.6), text-generation-inference (tag presente), endpoints compatibles; el autor menciona un demo Gradio. No se documenta soporte de llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponibles. El autor advierte que la generación relee el contexto en cada paso y que no hay KV cache implementada, lo que penaliza el rendimiento en secuencias largas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Inferno-1.7-Think | 393,6M | 4.096 | Apache 2.0 | Hugging Face |
| Inferno-Exp-1.7 | 393,6M | 4.096 | Apache 2.0 | Hugging Face |
| Inferno-Exp-1.6 | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks del checkpoint Think ni de otros modelos comparables de la misma categoría en la información proporcionada. La comparación con Inferno-Exp-1.7 se limita a que este último es el modelo base "math-first" sin ajuste de razonamiento, mientras que el checkpoint Think añade el formato `REASONING:`/`OUTPUT:`.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse solo en inglés y con enfoque matemático, puede presentar sesgos propios del corpus de entrenamiento, no especificado.
- Riesgo de alucinación: presente como en cualquier modelo de 394M; su tamaño reducido aumenta la probabilidad de errores factuales en texto abierto.
- Limitaciones de contexto: 4.096 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Limitaciones de idioma: solo inglés; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías; conviene revisar los términos del modelo base y del tokenizador de Mistral subyacente.
- Caveat para producción: la generación no implementa KV cache, lo que implica recalcular el contexto en cada paso y aumenta la latencia; además, el formato de prompt requiere desactivar la inserción de BOS y usar el prefijo `PROMPT:` de forma estricta.
- El modelo está en fase temprana (0 descargas, 0 likes) y no cuenta con validación externa ni benchmarks propios del checkpoint Think.

## Enlaces

- Hugging Face: https://huggingface.co/AlgoDriveAI/Inferno-1.7-Think
- Modelo base Inferno-Exp-1.7: https://huggingface.co/AlgoDriveAI/Inferno-Exp-1.7
- Modelo predecesor Inferno-Exp-1.6: https://huggingface.co/AlgoDriveAI/Inferno-Exp-1.6
- Demo de inferencia Gradio: inference/gradio_demo.py (referenciado en la model card)
