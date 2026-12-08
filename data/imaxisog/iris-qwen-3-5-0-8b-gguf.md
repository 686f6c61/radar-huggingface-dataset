# ImAXISOG/iris-qwen-3.5-0.8b-gguf

## Resumen

Iris Qwen 3.5 0.8B es un modelo de lenguaje compacto especializado en corrección gramatical y reescritura de tono, desarrollado por ImAXISOG como parte de la aplicación Iris, una herramienta de escritura que se ejecuta localmente en el dispositivo. Se trata de un fine-tune mediante LoRA sobre el modelo base Qwen/Qwen3.5-0.8B de Alibaba, con 752 millones de parámetros totales y distribuido en formato GGUF para su uso con llama.cpp. El modelo está diseñado para dos tareas concretas: corregir ortografía, gramática, mayúsculas y puntuación sin alterar el contenido, y reescribir mensajes en distintos tonos (profesional, amigable, más corto, más claro o divertido).

La relevancia de este modelo radica en su extrema ligereza: con un archivo GGUF de 471 MB en cuantización Q4_K_S, puede ejecutarse en equipos con tan solo 4 GB de RAM, incluyendo portátiles antiguos con CPUs de doble o cuádruple núcleo. El modelo está optimizado para inglés y declara soporte secundario de hindi, aunque el propio autor recomienda usar las variantes de mayor tamaño (2B o E4B) para hindi y hinglish. La versión 0.8.0 introduce un modo de edición híbrida que devuelve un token de confirmación único cuando el texto no contiene errores, acelerando significativamente la inferencia en borradores limpios.

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y está pensado exclusivamente para tareas de escritura, no como un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen 3.5), fine-tune con LoRA |
| Parametros totales | 752.393.024 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_S (471 MB, v0.8.0), Q4_K_S legacy (505 MB, v0.7.0), Q5_K con imatrix de 600 bloques; MLX 4-bit (444 MB) en repo separado |
| Idiomas soportados | Inglés (principal), hindi (declarado, con rendimiento limitado) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), MLX 4-bit en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de 752 millones de parámetros, y se ha ajustado mediante LoRA para dos tareas específicas de escritura. El entrenamiento combina datos de corrección de edición (edit-only Fix) y datos de reescritura de tono, equilibrados para que el modelo pueda alternar entre ambos modos. La versión 0.8.0 introduce un mecanismo híbrido de edición que permite al modelo emitir un único token de confirmación (representado como una marca de verificación) cuando el borrador no contiene errores, o emitir únicamente las líneas de fragmento modificadas (con el prefijo §k) cuando los errores están localizados en frases concretas, con retroceso automático al modo de corrección plano si es necesario.

La cuantización GGUF se ha calibrado con una imatrix específica de Iris de 600 bloques, lo que mejora la calidad de la cuantización para el dominio de escritura. El modelo se distribuye con la opción `--no-mtp` (sin multi-token prediction) en llama.cpp. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre la composición detallada del dataset más allá de las tareas mencionadas. No se menciona el uso de RLHF o DPO en la información disponible.

## Capacidades

- Corrección de ortografía, gramática, mayúsculas y puntuación en inglés, preservando el vocabulario, las formas abreviadas, el argot y el registro casual del texto original.
- Devolución del texto sin cambios (con token de confirmación) cuando el borrador no contiene errores.
- Reescritura de tono en cinco estilos: Professional (profesional), Friendly (amigable), Shorter (más corto), Clearer (más claro) y Funny (divertido).
- Preservación de todos los puntos del mensaje original, de quién hace qué y de las preguntas formuladas como preguntas durante la reescritura.
- Modo de edición híbrida con emisión selectiva de fragmentos modificados (§k) para borradores con errores localizados.
- Soporte declarado de hindi y hinglish, aunque con rendimiento notablemente inferior al inglés según los benchmarks del autor.
- Ejecución en dispositivo (on-device) con requisitos mínimos de memoria.
- No se menciona soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Corrección gramatical en aplicaciones de escritura: el modelo puede integrarse en editores de texto o clientes de correo para corregir ortografía y puntuación sin alterar el estilo del usuario, gracias a su modo Fix que preserva el vocabulario y el registro original.
- Reescritura de correos electrónicos profesionales: un usuario puede transformar un borrador informal en un mensaje con tono Professional, manteniendo todos los puntos y preguntas, lo que resulta adecuado para comunicaciones laborales en entornos con recursos limitados.
- Acortamiento de mensajes para plataformas con límite de caracteres: el tono Shorter permite condensar textos largos manteniendo la información esencial, útil en redes sociales o mensajería instantánea.
- Clarificación de instrucciones o documentación: el tono Clearer reescribe pasajes confusos para mejorar su legibilidad, adecuado para manuales técnicos o notas internas.
- Ejecución en equipos antiguos o de gama baja: al requerir menos de 0.9 GB de RAM en Windows 11 y funcionar en CPUs x86 con AVX2, puede desplegarse en portátiles de 4 GB o en máquinas virtuales de 2 vCPU, lo que lo hace viable en entornos educativos o de oficina con hardware obsoleto.
- Procesamiento por lotes de borradores en pipelines locales: la velocidad de corrección en caliente (1.47 s en una VM de 2 vCPU y 4 GB) permite integrarlo en flujos de preprocesamiento de textos antes de su publicación o envío.
- Aplicaciones de mensajería con privacidad: al ejecutarse completamente en el dispositivo, el modelo permite corregir y reescribir mensajes sin enviar el contenido a servidores externos, lo que es relevante para comunicaciones sensibles.

## Benchmarks y rendimiento

Los resultados que se presentan a continuación han sido declarados por el autor del modelo en su model-index y no han sido verificados de forma independiente. Las pruebas se realizaron sobre el conjunto denominado Iris blind test.

| Tarea | Conjunto de evaluación | Métrica | Valor |
|---|---|---|---|
| English Fix | Iris blind test, English Fix (50 borradores) | accepted (%) | 72 |
| Professional and Friendly | Iris blind test, Professional and Friendly (100 respuestas) | would send (%) | 67 |
| Shorter and Clearer | Iris blind test, Shorter and Clearer (100 respuestas) | would send (%) | 49 |
| Funny | Iris blind test, Funny (50 respuestas) | would send (%) | 20 |
| Hindi and Hinglish, Fix (into English) | Iris blind test, Hindi and Hinglish, Fix (into English) (82 borradores) | accepted (%) | 21 |
| Hindi and Hinglish, tones (into English) | Iris blind test, Hindi and Hinglish, tones (into English) (120 respuestas) | would send (%) | 3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 0.79–0.85 GB de working set en Windows 11 con la cuantización Q4_K_S de 471 MB; 836 MB de pico dejando 1.56 GB de RAM libre en una VM de 2 vCPU y 4 GB.
- GPU recomendadas: no se especifican GPU dedicadas; el modelo está optimizado para ejecución en CPU. En Mac, la variante MLX 4-bit requiere 0.87 GB de pico.
- Compatibilidad con GPU de consumo: no se detalla, pero por tamaño (menos de 1 GB en cuantización 4-bit) cabría en cualquier GPU de consumo con al menos 1 GB de VRAM libre, aunque el enfoque del autor es la ejecución en CPU.
- Opciones de despliegue: llama.cpp (formato GGUF), MLX en macOS (repo separado), y por extensión cualquier runtime compatible con GGUF como Ollama o servidores basados en llama.cpp. No se menciona vLLM ni TGI.
- Latencia y throughput: 1.47 s en caliente para Fix en una VM de 2 vCPU y 4 GB con Windows 11; 0.08 s de mediana en Mac con MLX. El modo de edición híbrida de la versión 0.8.0 es entre 4.0 y 4.7 veces más rápido en borradores largos sin errores y entre 2.2 y 2.3 veces más rápido en borradores largos con un solo error (por ejemplo, de 83 a 19 tokens) en CPU x86 con AVX2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Iris Qwen 3.5 0.8B (este modelo) | 752 M | No disponible | en, hi | Apache 2.0 | GGUF, MLX | Especializado en Fix y tonos; 471 MB en Q4_K_S |
| Iris Qwen 3.5 2B | No disponible | No disponible | en, hi | Apache 2.0 | GGUF, MLX | Misma familia, mayor calidad en Shorter, Clearer e hindi; 1.21 GB de descarga |
| Iris Gemma 4 E4B IT | No disponible | No disponible | en, hi | No disponible | GGUF, MLX | Mayor calidad, especialmente en hindi y hinglish; 4.58 GB de descarga |
| Qwen/Qwen3.5-0.8B (base) | 752 M | No disponible | No disponible | No disponible | Safetensors | Modelo base sin fine-tune; no especializado en corrección ni tono |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada, más allá de las recomendaciones cualitativas del autor sobre qué tamaño usar según el hardware y el idioma.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para dos tareas (Fix y tonos); no es un modelo de propósito general y no debe usarse para generación libre, razonamiento, código o matemáticas.
- El rendimiento en hindi y hinglish es muy bajo según los propios benchmarks del autor (21% en Fix y 3% en tonos), por lo que no se recomienda su uso para estos idiomas; el autor sugiere las variantes de 2B o E4B.
- El tono Funny obtiene solo un 20% de respuestas que el evaluador enviaría, lo que indica una calidad limitada en ese estilo concreto.
- El tono Shorter and Clearer obtiene un 49% de aceptación, por debajo del 67% de Professional and Friendly, lo que sugiere que la condensación y clarificación son tareas más difíciles para este tamaño.
- Los benchmarks son declarados por el autor, no verificados de forma independiente, y se basan en un conjunto de evaluación propietario (Iris blind test) con tamaños de muestra pequeños (50 a 120 elementos).
- Riesgo de alucinación: aunque el modelo está diseñado para preservar el contenido original, en tareas de reescritura podría introducir cambios no deseados o perder información en textos largos o complejos; se recomienda revisión humana en contextos críticos.
- Limitaciones de contexto: no se ha especificado la longitud máxima de contexto, lo que impide garantizar el comportamiento en documentos extensos.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el modelo deriva de Qwen 3.5 0.8B y el autor indica que se trata de una versión modificada; conviene revisar los términos de la licencia del modelo base.
- El modelo está optimizado para inglés; su uso en otros idiomas distintos del hindi no está respaldado por datos.
- La cuantización Q4_K_S puede introducir degradaciones de calidad frente a los pesos originales en safetensors, aunque el autor ha calibrado la imatrix específicamente para el dominio de escritura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ImAXISOG/iris-qwen-3.5-0.8b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante MLX: https://huggingface.co/ImAXISOG/iris-qwen-3.5-0.8b-mlx
- Variante Fast (Qwen 3.5 2B) GGUF: https://huggingface.co/ImAXISOG/iris-qwen-3.5-2b-gguf
- Variante Fast (Qwen 3.5 2B) MLX: https://huggingface.co/ImAXISOG/iris-qwen-3.5-2b-mlx
- Variante Best quality (Gemma 4 E4B) GGUF: https://huggingface.co/ImAXISOG/iris-gemma-4-e4b-it-gguf
- Variante Best quality (Gemma 4 E4B) MLX: https://huggingface.co/ImAXISOG/iris-gemma-4-e4b-it-mlx
- Colección de modelos Iris: https://huggingface.co/collections/ImAXISOG/iris-writing-models-6afd5f1c54a5d9692f56c625
- Aplicación Iris: https://iris.imabhishek.fyi/
