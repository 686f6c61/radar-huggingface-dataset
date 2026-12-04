# JustAnotherUser1/Qwen3.5-0.8B-Smol

## Resumen

Qwen3.5-0.8B-Smol es una compresión extrema del modelo base Qwen/Qwen3.5-0.8B (parte de texto), publicada por el usuario JustAnotherUser1 en Hugging Face. El resultado es un checkpoint de 383 MB que reduce el original en bf16 (1505 MB) a aproximadamente una cuarta parte, aplicando cuantización de 4 bits en las capas lineales de los bloques y 6 bits en la capa de embeddings y salida, junto con una poda del vocabulario limitada a escrituras latinas. No es un modelo nuevo entrenado desde cero, sino una reempaquetación del modelo base con pérdida controlada de calidad.

La relevancia de esta ficha es doble. Por un lado, documenta una técnica de compresión (RoundBit) que combina rotación de Hadamard, rejilla de Lloyd-Max y calibración bloque a bloque, y que logra que un modelo de 0,8B quepa en 383 MB manteniendo perplejidades razonables en inglés (15,69 en wikitext-2), alemán (10,52) y código Python (7,66). Por otro, ilustra las limitaciones prácticas de estas compresiones agresivas: el formato no es compatible con GGUF, llama.cpp ni Ollama, y el vocabulario recortado restringe el modelo a idiomas de escritura latina.

Se trata de una pieza orientada a experimentación e inferencia ligera en CPU o GPU modesta, con soporte de modo thinking y una CLI propia (`chat.py`). No está pensada como sustituto de producción del modelo base, sino como una variante de bajo consumo para pruebas, prototipado y entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3_5TextConfig), derivada de Qwen/Qwen3.5-0.8B |
| Parametros totales | 0,8B (modelo base); pesos lineales de bloque: 497 M |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits por grupo de 64 en lineales de bloque; 6 bits por grupo de 64 en embeddings y capa de salida; fp16 en normas y parámetros conv/SSM |
| Idiomas soportados | en, de (escritura latina; vocabulario recortado a 145.742 filas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `torch.save` propio de RoundBit (`qwen3.5_0.8b_smol.pt`); no es GGUF ni checkpoint de Transformers estándar |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura del Qwen3.5-0.8B original, un transformer con configuración `Qwen3_5TextConfig`, y no introduce cambios estructurales: la compresión actúa sobre los pesos existentes. Las capas lineales de los bloques (497 M de pesos) se almacenan en 4 bits por grupo de 64, aplicando una rotación de Hadamard aleatorizada, una rejilla de cuantización de Lloyd-Max y una calibración bloque a bloque (RoundBit). La capa de embeddings y la de salida, que están atadas (tied), se reducen de 248.320 filas a 145.742 filas conservando todos los tokens de byte, y se almacenan a 6 bits por grupo de 64. Las normas y los parámetros de convolución/SSM se mantienen en fp16.

No hay información sobre el volumen de tokens de entrenamiento ni sobre el dataset original de Qwen3.5-0.8B en la información proporcionada. El proceso de compresión se calibró con datos de wikitext-2 (inglés) y se midió en ventanas de 8 por conjunto; el alemán (páginas de manual) y el código Python no se usaron para la calibración, lo que conviene tener en cuenta al interpretar sus perplejidades. Esta build (`m4re6`) elimina el system prompt integrado y el vector de control de honestidad presentes en una subida anterior (`m4t_honest.pt`, 352 MB), y mantiene el embedding completo a 6 bits en lugar de 4 bits para las filas menos frecuentes.

## Capacidades

- Generación de texto conversacional en inglés y alemán, con soporte de escritura latina.
- Modo thinking (`--think`), que activa razonamiento extendido; según la model card, suele requerir más de 500 tokens para completarse.
- Generación de código: la model card reporta perplejidad de 7,66 en código Python, lo que sugiere un comportamiento razonable en este dominio.
- Razonamiento aritmético básico: 7 de 12 problemas cortos de matemáticas resueltos correctamente en modo greedy, con la respuesta forzada a aparecer en los primeros 384 tokens.
- Ejecución en CPU y GPU: en CPU las capas se descomprimen una vez al cargar y se computan en float32 (unos 30 s de carga y unos 4 tokens/s en un portátil); la opción `--lowmem` mantiene los pesos empaquetados, con menos RAM pero mucha más lentitud.
- Interfaz de chat interactiva mediante `chat.py`, con comandos `/reset`, `/stats` y `/exit`, y opciones `--greedy`, `-p` y `--system "..."`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles (el propio autor indica que solo se comprimió la parte de texto).

## Casos de uso

- Prototipado de chatbots en local: el modelo permite levantar una conversación multi-turno en un portátil sin GPU, con la CLI `chat.py` y la opción `--system "..."` para fijar el rol del asistente. Es adecuado para validar prompts y flujos antes de pasar a un modelo mayor.
- Inferencia en entornos con RAM muy limitada: con 383 MB de pesos y la opción `--lowmem`, cabe en dispositivos con poca memoria; útil para demos en Raspberry Pi, contenedores pequeños o entornos de CI sin acelerador.
- Generación de código asistida en inglés o alemán: la perplejidad de 7,66 en Python sugiere que puede emplearse para autocompletar fragmentos, generar docstrings o producir snippets sencillos en herramientas de desarrollo internas, siempre con revisión humana.
- Traducción y redacción básica entre inglés y alemán: al conservar ambos idiomas con perplejidades de 15,69 y 10,52 respectivamente, sirve para tareas de reescritura, resumen corto o generación de texto auxiliar en estas lenguas.
- Educación y experimentación con cuantización: el checkpoint y el script de carga permiten estudiar el efecto de RoundBit (rotación de Hadamard, rejilla de Lloyd-Max, calibración por bloque) sobre la calidad, comparando perplejidades entre configuraciones.
- Pruebas de razonamiento con modo thinking: útil para evaluar cómo se comporta un modelo de 0,8B en tareas que requieren cadenas de razonamiento largas (más de 500 tokens), como paso previo a decisiones sobre modelos mayores.
- Generación de texto en pipelines de bajo coste: para tareas de clasificación ligera, etiquetado o generación de respuestas cortas donde el coste por token importa más que la precisión factual.

## Benchmarks y rendimiento

| Modelo | Fichero | Inglés (wikitext-2) | Alemán | Código |
|---|---|---|---|---|
| Qwen3.5-0.8B-Smol (esta build) | 383 MB | 15,69 | 10,52 | 7,66 |

Los valores son perplejidad sobre 8 ventanas por conjunto (inglés: test de wikitext-2; alemán: páginas de manual; código: Python). El autor advierte que al usar menos ventanas que en la subida anterior (20), los números no son directamente comparables con esa versión. En problemas cortos de matemáticas en modo greedy, con la respuesta forzada a aparecer en 384 tokens, se obtuvieron 7 aciertos de 12.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 383 MB; en GPU, la descompresión a float32 de las capas lineales eleva el uso de memoria, por lo que conviene reservar al menos 2-3 GB de VRAM para trabajar con holgura (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo es lo bastante pequeño para ejecutarse en tarjetas de gama baja. No se especifican modelos concretos en la información disponible.
- Cabe en GPU consumer: sí, por tamaño; también funciona en CPU.
- Opciones de despliegue: únicamente PyTorch con `transformers` (versiones probadas: 5.15.1 y 5.24.1) y el script `chat.py` incluido. No hay soporte de vLLM, llama.cpp, Ollama ni TGI, porque el formato no es GGUF ni un checkpoint estándar de Transformers.
- Latencia y throughput: en CPU de portátil, unos 30 s de carga y unos 4 tokens/s; con `--lowmem`, menos RAM pero mucho más lento. En GPU no se proporcionan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Smol | 0,8B (comprimido a 383 MB) | no disponible | `torch.save` propio (RoundBit) | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | safetensors / Transformers | Apache-2.0 | Hugging Face |
| Variantes GGUF de modelos ~0,8B (p. ej. Qwen2.5-0.5B-Instruct-GGUF) | ~0,5B | no disponible | GGUF | Apache-2.0 | Hugging Face, amplia adopción |

La comparación directa con alternativas de la misma categoría es limitada porque no se dispone de datos de benchmarks del modelo base ni de las variantes GGUF en la información proporcionada. La diferencia principal frente a estas últimas es el formato: las GGUF son compatibles con llama.cpp y Ollama, mientras que esta build requiere el script propio y `transformers` con soporte de Qwen3.5.

## Limitaciones y advertencias

- Solo idiomas de escritura latina: los tokens de ruso, chino, árabe y otros alfabetos se eliminaron del vocabulario; esos prompts se introducen como bytes y producen resultados sin sentido.
- Alucinación factual: al ser un modelo de 0,8B, la primera frase suele ser correcta pero las siguientes a menudo contienen datos falsos (el autor cita el ejemplo de "París es la segunda ciudad más poblada de Europa").
- Modo thinking limitado: funciona, pero con frecuencia necesita más de 500 tokens para completar el razonamiento, lo que encarece la inferencia.
- Formato no estándar: no hay soporte de GGUF, llama.cpp ni Ollama; la carga requiere `torch.load(..., weights_only=False)`, que solo debe hacerse desde una fuente de confianza.
- Sin system prompt integrado ni vector de control de honestidad en esta build; el comportamiento por defecto es el del modelo comprimido sin ajustes adicionales.
- Números de perplejidad no comparables con la subida anterior por usar menos ventanas de evaluación.
- Licencia Apache-2.0, igual que el modelo base: permite uso comercial, pero conviene verificar las condiciones del modelo original de Qwen.
- Riesgo de sesgos: no se documentan evaluaciones de sesgo en la información disponible; al derivar del modelo base, hereda los sesgos de este.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JustAnotherUser1/Qwen3.5-0.8B-Smol
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
