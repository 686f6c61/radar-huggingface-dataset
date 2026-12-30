# Astral4Provider/Astral-2B-Math

## Resumen

Astral-2B-Math es un ajuste fino experimental de Qwen3.5-2B, publicado por el usuario Astral4Provider en Hugging Face y distribuido en formato GGUF. Su objetivo es reducir la verbosidad de los trazos de razonamiento en consultas sencillas: el modelo razona internamente en ruso y responde en inglés, de modo que los registros de trazas resultan menos legibles para un observador casual y, segun el autor, mas concisos.

El modelo se entrenó sobre 2.400 ejemplos y presenta olvido catastrófico considerable. Sus puntos fuertes declarados son la aritmética básica, las preguntas factuales cortas y un rendimiento alto (el autor reporta más de 50 tokens por segundo en BF16 en pruebas locales). Sus debilidades son la ingeniería de software, el razonamiento multi-paso y la composición de textos largos.

Es relevante ahora como prueba de concepto sobre eficiencia de tokens y control de trazas de razonamiento, no como modelo de propósito general para producción. Los pesos suman 1.942.653.248 parámetros según los metadatos del Hub, el repositorio ocupa 6,6 GB y la licencia es MIT.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5 (modelo base: unsloth/Qwen3.5-4B-GGUF según metadatos; la model card indica Qwen3.5-2B) |
| Parametros totales | 1.942.653.248 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (BF16 y F16 en los artefactos publicados); otras cuantizaciones GGUF no detalladas |
| Idiomas soportados | ruso (razonamiento interno) e inglés (respuesta); etiquetas: ru, en |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp / llama.zig), con proyector multimodal mmproj en GGUF |

## Arquitectura y entrenamiento

Se trata de un ajuste fino del modelo Qwen3.5-2B, exportado con Unsloth a GGUF. La model card describe dos hipótesis que motivaron el ajuste cruzado de idioma: por un lado, que razonar en un idioma secundario reduce la legibilidad casual de los registros de trazas sin necesidad de enmascaramiento especializado; por otro, que el ajuste en este idioma produjo trazas internas notablemente más concisas. El modelo genera una breve traza de razonamiento en ruso (por ejemplo, "9 + 8 = 17 яблок") antes de emitir la respuesta final en inglés, normalmente sin introducciones ni elaboraciones extensas.

El entrenamiento se realizó sobre 2.400 ejemplos. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Los artefactos publicados incluyen `Qwen3.5-2B.BF16.gguf` (3,9 GB) y `Qwen3.5-2B.F16-mmproj.gguf` (proyector multimodal), lo que indica soporte de entrada de visión mediante proyector separado. Las etiquetas del repositorio mencionan llama.cpp, llama-cpp y llama.zig, orientando el despliegue a entornos de inferencia local basados en GGUF.

## Capacidades

- Generación de texto breve y respuestas directas, normalmente de una o dos frases.
- Aritmética básica y preguntas factuales cortas.
- Razonamiento interno en ruso con respuesta final en inglés (traza breve antes de la respuesta).
- Soporte multimodal declarado mediante proyector mmproj (el repositorio se etiqueta como vision-language-model).
- Compatibilidad con endpoints (etiqueta endpoints_compatible) y despliegue en llama.cpp y llama.zig.
- Modo conversacional (etiqueta conversational).
- No se documentan capacidades de tool calling, function calling, uso de agentes ni razonamiento multi-paso fiable; el autor indica expresamente debilidad en estas áreas.

## Casos de uso

- Pruebas de eficiencia de tokens en pipelines de razonamiento: sirve para medir cuánto se reduce el consumo de tokens frente a un modelo base en consultas triviales, tal como reporta el autor (hasta un 97,6 % de reducción en cinco prompts de ejemplo).
- Respuestas rápidas a preguntas factuales cortas en local: adecuado para asistentes ligeros que solo necesitan contestaciones directas sin elaboración.
- Cálculo aritmético elemental en aplicaciones de escritorio o embebidas: con cuantización GGUF puede ejecutarse en CPU o GPU de consumo para operaciones simples.
- Experimentación académica sobre razonamiento en idioma distinto al de la respuesta: permite estudiar el efecto del idioma de la traza en la longitud de razonamiento y en la legibilidad de logs.
- Entornos con restricción de latencia y volumen: el autor reporta más de 50 tokens por segundo en BF16 en local, útil para demostraciones de alta tasa de salida en respuestas cortas.
- Base para aceptación o anotación de datos: su salida concisa y directa puede servir como entrada a revisión humana en tareas de anotación factual, siempre con verificación.

## Benchmarks y rendimiento

El autor reporta una evaluación informal de 40 prompts centrada en aritmética básica y consultas generales. Se muestran cinco ejemplos representativos:

| Prompt | Astral-2B-Math (RU) | Qwen3.5 base (EN) | Reducción de tokens |
|---|---|---|---|
| `hi` | ~8 tokens | ~110 tokens | 92,7 % |
| `whats the capital of France` | ~7 tokens | ~184 tokens | 96,2 % |
| `what is 8 x 8` | ~13 tokens | ~174 tokens | 92,5 % |
| `if john has 8 apples...` | ~34 tokens | ~222 tokens | 84,7 % |
| `if 8 + 8 is 16 then...` | ~17 tokens | ~2.570 tokens* | 99,3 % |
| Total (5 prompts) | ~79 tokens | ~3.260 tokens | 97,6 % |

\*El modelo base alcanzó su límite máximo de tokens y truncó en el último prompt.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandarizados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. El artefacto BF16 ocupa 3,9 GB, por lo que en BF16 se necesitan al menos ~4-5 GB de memoria para los pesos más el proyector y el estado de KV; con cuantizaciones GGUF más agresivas (no detalladas) el consumo sería menor.
- GPU recomendadas: no se indican en la información disponible. Dado el tamaño de los pesos, cabría en GPU de consumo con 8-12 GB o más de VRAM en BF16; con cuantización GGUF de menor precisión también podría ejecutarse en GPU de 6-8 GB, aunque no hay datos confirmados.
- Cabe en GPU de consumo: previsiblemente sí en modelos como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, y posiblemente en GPU de 8 GB con cuantización; no confirmado por el autor.
- Opciones de despliegue: llama.cpp, llama-cpp, llama.zig (etiquetas del repositorio) y compatibilidad con endpoints; también vLLM o TGI no están confirmados en la información.
- Latencia y throughput estimados: el autor reporta más de 50 tokens por segundo en BF16 en pruebas locales. No se adjuntan mediciones para cuantizaciones GGUF.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Astral-2B-Math | 1,94 B (metadatos) | no disponible | Evaluación informal de tokens (40 prompts) | MIT | Hugging Face, GGUF |
| Qwen3.5-2B (base) | ~2 B | no disponible | Mismo benchmark informal de tokens, más verboso | Según modelo base (no detallada en la información) | Hugging Face |
| Qwen3.5-4B-GGUF (modelo base etiquetado) | ~4 B | no disponible | no disponible | Según repositorio de Unsloth | Hugging Face |

Comparaciones adicionales con otros modelos de razonamiento conciso o de tamaño similar no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Olvido catastrófico notable: entrenado solo con 2.400 ejemplos, según el autor pierde capacidades generales.
- Débil en ingeniería de software: en una prueba de Pygame Snake el resultado renderizó una pantalla en blanco con movimiento invertido.
- Poco fiable en problemas de lógica multi-paso, como problemas de palabras de velocidad relativa.
- No apto para composición de textos largos: las salidas suelen limitarse a una o dos frases.
- Riesgo de alucinación no cuantificado; al ser un ajuste pequeño y específico, las respuestas factuales deben verificarse.
- La traza interna en ruso puede dificultar las auditorías humanas si se depende de leer los logs; el autor lo presenta como ventaja de privacidad pero es un caveat para supervisión.
- Inconsistencia entre metadatos y model card: los metadatos indican como base unsloth/Qwen3.5-4B-GGUF y 1,94 B de parámetros, mientras que la model card describe un ajuste de Qwen3.5-2B; conviene verificar la versión antes de usar en producción.
- Licencia MIT del repositorio, pero el uso comercial puede estar condicionado por la licencia del modelo base (Qwen3.5); consultar los términos originales.
- Es una prueba de concepto de la versión 1; el autor anuncia una versión 2 con 20.000 ejemplos y recuperación de capacidades de programación.

## Enlaces

- Hugging Face: https://huggingface.co/Astral4Provider/Astral-2B-Math
- Modelo base indicado en metadatos: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
