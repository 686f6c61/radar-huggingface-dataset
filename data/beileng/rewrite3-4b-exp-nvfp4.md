# beileng/rewrite3-4b-exp-nvfp4

## Resumen

`beileng/rewrite3-4b-exp-nvfp4` es un modelo de lenguaje de 4B parámetros derivado de Qwen3.5-4B, especializado en reescritura de texto generado por IA ("AIGC") para que se lea como escritura humana en el contexto de novelas web. Lo desarrolla el autor independiente bei-leng y forma parte de la serie rewrite, cuya tercera generación introduce un modo de razonamiento (etiquetas think) entrenado de forma nativa: el modelo analiza cada frase antes de reescribirla.

La tarea objetivo es eliminar los patrones típicos de texto generado por IA (estructuras formulaicas, relleno explicativo, exceso de paralelismos, intensidad emocional forzada) manteniendo el significado original. El modelo acepta como entrada el texto con puntuaciones por frase de un modelo auxiliar (jevnovel) y produce un análisis seguido del texto reescrito. Esta versión concreta es una cuantización ModelOpt NVFP4 (W4A4, calibración AWQ) de un checkpoint experimental ("exp") de la serie, pensada para minimizar el uso de VRAM.

El repositorio ocupa 4,2 GB e incluye un cabezal MTP (multi-token prediction) en bf16 para decodificación especulativa, con una tasa de aceptación reportada de 83,7% (accept_proxy). Es una versión experimental congelada, sin actualizaciones previstas, y el autor recomienda usar la versión formal de rewrite3 cuando esté disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, basada en Qwen3.5-4B, con cabezal MTP para decodificación especulativa |
| Parametros totales | 4B (modelo base); recuento exacto del checkpoint no verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32768 tokens (según el comando de despliegue de la model card) |
| Tipos de cuantizacion | NVFP4 W4A4 (ModelOpt, calibración AWQ); cabezal MTP en bf16 sin cuantizar |
| Idiomas soportados | No disponible (el modelo está orientado a texto en chino) |
| Licencia | Sujeta a la licencia del modelo base Qwen3.5; licencia específica no disponible |
| Formato de pesos | safetensors (cuantización 8-bit según tags; NVFP4 W4A4 según la model card) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B como base y se ha ajustado mediante LoRA SFT seguido de fusión de pesos. Adicionalmente se entrenó de forma independiente un cabezal MTP (multi-token prediction) que se ha integrado en los pesos para acelerar la inferencia mediante decodificación especulativa; el autor reporta una tasa de acierto top-1 forzada por el profesor del 72,8% y un `accept_proxy` del 83,7%. El cabezal MTP permanece en bf16 y no se cuantiza, mientras que el resto del modelo se ha cuantizado a NVFP4 W4A4.

Los datos de entrenamiento provienen de 20.000 textos originales de novelas web escritas por humanos (SFW y NSFW), a los que se aplicó un proceso de "degradación" con `deepseek v4.1 flash 1017` siguiendo más de 100 patrones de estilo AIGC catalogados, generando pares (texto bueno, texto degradado). Cada texto degradado se puntuó frase a frase con el modelo profesor `jevnovel3 27B`, obteniendo probabilidades de "mala calidad" por oración. Finalmente, con `gemini 4 argon` se construyó una cadena de análisis que vincula texto degradado, tipo de patrón AIGC, puntuación jevnovel y texto original, produciendo las trazas de razonamiento (etiquetas think) que se usan como objetivo de entrenamiento junto con el texto reescrito.

## Capacidades

- Reescritura de texto en chino orientada a eliminar patrones de estilo generado por IA, manteniendo el significado original.
- Modo de razonamiento nativo (etiquetas think): el modelo analiza cada frase, identifica el tipo de patrón y decide cómo reescribirla antes de emitir el texto final.
- Comprensión de puntuaciones auxiliares por frase (formato `【0.04】` o `【NA】`) para calibrar la agresividad de la reescritura.
- Reducción controlada de longitud: la tarea de esta versión "exp" es de "acortamiento", con objetivo de salida entre 0,4 y 1,0 veces la longitud de entrada (mediana ~0,7).
- Generación de texto en general y razonamiento, heredados del modelo base Qwen3.5-4B.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües específicas.

## Casos de uso

- Limpieza de manuscritos de novela web generados con IA: el autor introduce el texto con puntuaciones jevnovel por frase y obtiene una versión reescrita con menor "sabor AIGC", lista para revisión humana antes de publicación.
- Integración en el backend `bei-leng/rewrite`: el repositorio GitHub del autor incluye localización de cuerpo de texto (`locate`), puntuación por frase (`JEVnovel`) y exposición de API, de modo que el modelo se puede desplegar como servicio de reescritura sin desarrollo adicional.
- Edición interactiva en navegador: el backend permite reescribir texto "en vivo" desde una interfaz web, usando el modelo como motor de sugerencias de reescritura por frase.
- Integración con SillyTavern (酒馆): el backend admite conexión directa con el cliente de roleplay, aplicando el modelo para reescribir respuestas generadas por otros LLM antes de mostrarlas.
- Servicio de reescritura como API: el backend puede exponer un puerto HTTP, permitiendo que pipelines editoriales envíen lotes de capítulos y reciban las versiones reescritas.
- Detección y corrección de relleno explicativo: el modelo está entrenado con pares de textos con patrones de "explicación excesiva" y sus versiones humanas más densas, lo que lo hace útil para condensar párrafos redundantes manteniendo la información.
- Aceleración en hardware modesto: la cuantización NVFP4 W4A4 y el cabezal MTP integrado permiten desplegar el modelo en GPU de gama media o consumer con decodificación especulativa activada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato cuantitativo reportado por el autor es la tasa de acierto del cabezal MTP para decodificación especulativa: teacher-forced top-1 del 72,8% y `accept_proxy` del 83,7%. No se reportan métricas de calidad de la reescritura (por ejemplo, comparaciones de puntuaciones jevnovel antes y después, ni evaluaciones humanas).

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,2 GB en disco con cuantización NVFP4 W4A4. El autor indica que es "la opción que menos VRAM consume de las de 4B", pero no proporciona cifras exactas de VRAM en ejecución; el comando de despliegue usa `--gpu-memory-utilization 0.85` con `--max-model-len 32768`.
- GPU recomendadas: no se indica una GPU concreta. El autor menciona que en "tarjetas de gama baja" la decodificación especulativa con el cabezal MTP acelera notablemente la inferencia.
- Compatibilidad con GPU consumer: plausible por el tamaño del checkpoint (4,2 GB) y la cuantización de 4 bits, pero no se confirma en la model card.
- Opciones de despliegue: `vllm serve` con `vllm >= 0.28` (necesario para el MTP de Qwen3.5) y `--speculative-config '{"method":"mtp","num_speculative_tokens":2}'`. El autor menciona además que `llama.cpp server` expone la salida en los campos `reasoning_content` (análisis) y `content` (texto reescrito).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beileng/rewrite3-4b-exp-nvfp4 | 4B (base Qwen3.5-4B) | 32768 | NVFP4 W4A4 | Sujeta a Qwen3.5 | Hugging Face |
| beileng/rewrite2-4b-gguf | 4B | No disponible | GGUF | No disponible | Hugging Face |
| beileng/jev-novel-3-0.8b-fp8 | 0,8B | No disponible | FP8 | No disponible | Hugging Face |

El modelo `rewrite2-4b` no incorpora modo de razonamiento y, según el autor, tiene peor generalización de longitud, requiriendo trocear la entrada; `rewrite3-exp` mejora ambos aspectos. El modelo `jev-novel-3-0.8b-fp8` no es un comparador directo: es el modelo auxiliar que produce las puntuaciones por frase que consume `rewrite3-exp`. No se dispone de datos comparativos de rendimiento entre estos modelos.

## Limitaciones y advertencias

- Es una versión experimental ("exp") congelada, sin actualizaciones previstas; el autor recomienda usar la versión formal de rewrite3, que reporta mejoras significativas.
- La tarea de esta versión es de acortamiento: la salida es siempre igual o más corta que la entrada (0,4–1,0×, mediana ~0,7). No es posible conservar la longitud original.
- El modelo está orientado a texto en chino; no se documenta rendimiento en otros idiomas.
- Requiere puntuaciones jevnovel por frase para funcionar de forma óptima; si se alimenta con `【NA】` en todas las frases, la reescritura es menos agresiva.
- El modo de razonamiento consume entre 3000 y 4000 tokens habitualmente; `max_tokens` debe configurarse en al menos 6144 para evitar salidas truncadas sin texto final.
- La licencia hereda la del modelo base Qwen3.5; no se ha confirmado si permite uso comercial en este checkpoint concreto.
- Riesgo de alucinación y de alteración del significado original no cuantificado en la información disponible.
- Los datos de entrenamiento incluyen contenido NSFW; el modelo puede reproducir ese registro si se le solicita.
- La cuantización NVFP4 W4A4 puede degradar la calidad respecto al checkpoint original en bf16; no se han publicado comparativas de calidad entre cuantizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/beileng/rewrite3-4b-exp-nvfp4
- Backend de reescritura (GitHub): https://github.com/bei-leng/rewrite
- Modelo auxiliar de puntuación jevnovel: https://huggingface.co/beileng/jev-novel-3-0.8b-fp8
- Versión anterior rewrite2-4b (GGUF): https://huggingface.co/beileng/rewrite2-4b-gguf
