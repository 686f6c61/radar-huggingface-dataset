# Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-ROCmFPX-StrixHalo-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-ROCmFPX-StrixHalo-GGUF es una cuantización GGUF del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario Harsha001 y optimizada específicamente para ejecutarse en un único equipo AMD Strix Halo con 128 GB de memoria unificada. El modelo base es un transformer de arquitectura MoE (mixture of experts) con 646.558.342.704 parámetros totales según los metadatos del Hub, y esta versión aplica poda de expertos (se conservan 312 de los 384 expertos por capa) junto con cuantización de baja precisión (1 a 2 bits en los expertos) para que el modelo completo quepa en 93,5–94,9 GiB de memoria de GPU.

El modelo incorpora además una modificación "uncensored" mediante abliteración, que elimina la mayoría de los rechazos del modelo original, y mantiene capacidades de visión según la model card. El interés actual radica en que permite ejecutar un modelo de 646 000 millones de parámetros en hardware de consumo profesional (AMD Strix Halo, 128 GB) a velocidades de 28 a 45 tokens por segundo, con una mejora de rendimiento del 50 % respecto a la primera versión publicada una semana antes. La licencia es MIT y el formato es GGUF, orientado a inferencia local con ROCmFPX/llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), con poda de expertos (312 de 384 por capa) |
| Parametros totales | 646.558.342.704 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF de baja precisión: IQ1_S (Q5) y ROCMIQ_STRIX_FAST (Q4), con expertos a 1-2 bits; imatrix |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors no disponible en el repo) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de 646.558.342.704 parámetros totales. La versión publicada en este repositorio es una cuantización GGUF con poda de expertos: se conservan 312 de los 384 expertos por capa, y los expertos restantes se cuantizan a 1-2 bits. Se utilizó imatrix para la cuantización. La model card menciona además que el modelo incorpora visión y que se ha aplicado abliteración para eliminar la mayoría de los rechazos ("uncensored").

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF, DPO u otras técnicas de alineación en el modelo base. Tampoco se detallan innovaciones técnicas como decodificación especulativa en el modelo original; la model card sí describe una optimización de inferencia en ROCmFPX que predice tokens a partir del texto ya presente en el chat (de tipo n-gram adaptativo, con el indicador `--spec-type ngram-adapt`), sin archivo drafter adicional.

## Capacidades

- Generación de texto en formato conversacional y de prosa.
- Generación y edición de código: la model card reporta 58 de 60 tareas de HumanEval resueltas con la versión Strix Fast y el parche de velocidad.
- Capacidades de visión (mencionadas en la model card: "Vision included").
- Razonamiento de múltiples pasos mediante modo "thinking" (la model card menciona detener el thinking a 16 000 tokens).
- Generación de páginas web y contenido para agentes (según los comentarios de la model card).
- Multilingüe: la model card menciona una variante Q5 orientada a "idiomas y texto general", aunque no se listan los idiomas soportados.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: parcialmente mencionado como caso de uso (edición de archivos, tareas de código), sin detalles de API.

## Casos de uso

- Inferencia local en un único equipo AMD Strix Halo de 128 GB: el modelo cabe en 93,5–94,9 GiB de memoria unificada y ofrece 28–30 tok/s en chat y prosa, lo que permite ejecutar un MoE de 646 000 millones de parámetros sin clúster.
- Edición de código asistida a alta velocidad: con el parche de speedup basado en n-gram se alcanzan 45,8 tok/s en edición de archivos y 34,8 tok/s en chats de 59 000 tokens; adecuado para tareas de refactorización y parcheo iterativo.
- Generación de nuevo código en pipelines de desarrollo: 27,8–28,6 tok/s en código nuevo y 58/60 en HumanEval, suficiente para integración en flujos de CI/CD locales o asistentes de editor en estaciones de trabajo.
- Conversaciones largas y análisis de documentos largos: el modelo mantiene capacidad en chats de 59 000 tokens (34,8 tok/s con el parche), lo que permite resúmenes y análisis sobre documentos extensos sin segmentar.
- Generación de páginas web y prototipos: la model card destaca este uso en concreto (4 de 4 páginas funcionando con las configuraciones indicadas), útil para prototipado rápido en entornos sin conexión.
- Investigación sobre alineación y abliteración: al estar liberado como variante "uncensored", sirve para estudiar el efecto de la abliteración sobre capacidades y sesgos frente al modelo original.
- Experimentación con cuantización de baja precisión en MoE: la receta (poda de expertos a 1-2 bits con imatrix) es reproducible mediante los presets de ROCmFPX, útil para investigar técnicas de compresión.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| HumanEval (60 tareas) | 58/60 con parche, 57/60 sin parche | Strix Fast, MS-S1 MAX 128 GB |
| Perplejidad | 3,056 con parche, 3,055 sin parche | mismo test |
| Velocidad prosa | 28,1 tok/s (22 diciembre) → 28,7 tok/s | Linux, Vulkan RADV |
| Velocidad código nuevo | 27,8 → 28,6 tok/s | Linux, Vulkan RADV |
| Velocidad edición de archivo | 27,1 → 45,8 tok/s | con parche n-gram |
| Velocidad edición en chat de 59 000 tokens | 24,5 → 34,8 tok/s | con parche |
| 60 tareas de código en un chat | 23,4 → 30,3 tok/s | con parche |
| Respuestas largas (media 40 000 tokens) | ~25 tok/s | promedio |

No se han publicado resultados de MMLU, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM / memoria unificada: 93,5 GiB para `ROCMIQ_STRIX_FAST` (Q4) y 94,9 GiB para `IQ1_S_ROCMIQ-E312` (Q5); el equipo de referencia tiene 128 GB de memoria unificada (Minisforum MS-S1 MAX y portátil Strix Halo).
- GPU recomendadas: AMD Strix Halo con 128 GB de memoria unificada. No se reportan resultados en A100, H100 ni RTX 4090.
- ¿Cabe en GPU de consumo? No en GPUs de consumo estándar (24 GB o menos); requiere 128 GB de memoria unificada.
- Opciones de despliegue: ROCmFPX (fork/adaptación de llama.cpp con kernels específicos para Strix Halo), con soporte de Vulkan RADV y ROCm. Se menciona `LLAMA_GRAPH_SLOTS=1` y `--spec-type ngram-adapt` para el speedup. No se documenta vLLM, Ollama ni TGI.
- Latencia y throughput estimados: 28–30 tok/s en chat, prosa y código nuevo; hasta 45,8 tok/s en edición de archivos; ~25 tok/s en respuestas largas de 40 000 tokens; ~24,7 tok/s en la variante Q5 (31 de diciembre). El tamaño del repo es de 547,8 GB.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye datos de modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Alucinación: como cualquier modelo de lenguaje, puede generar contenido incorrecto; la model card no reporta tasas de alucinación medidas.
- Sesgos: la versión ha sido sometida a abliteración ("uncensored"), lo que puede aumentar la probabilidad de respuestas sesgadas, ofensivas o inseguras en producción; se recomienda evaluar antes de usar en aplicaciones orientadas al público.
- Idiomas: no se listan los idiomas soportados; la model card menciona una variante Q5 específica para "idiomas y texto general" sin detallar cuáles.
- Contexto: la longitud máxima de contexto no está documentada; la model card aporta datos de rendimiento con chats de 59 000 tokens, pero no el límite técnico.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial con atribución; no obstante, el modelo base puede tener condiciones propias que conviene revisar.
- Hardware: requiere ROCmFPX con kernels actualizados (main del 23 de diciembre o posterior); versiones anteriores de ROCmFPX no aprovechan los nuevos kernels y pierden rendimiento.
- Versión: la model card advierte de que quienes descargaron antes del 22 de diciembre de 2026 deben actualizar pesos y recompilar ROCmFPX.
- Madurez: el modelo tiene solo unas semanas de vida (primera versión el 15 de diciembre de 2026) y las métricas provienen de pruebas comunitarias (usuario blueandhack), no de una evaluación formal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-ROCmFPX-StrixHalo-GGUF
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214
- ROCmFPX (repositorio): https://github.com/HV3002/ROCmFPX
- Receta de cuantización (RECIPES.md): https://github.com/HV3002/ROCmFPX/blob/main/tools/strix-bed/RECIPES.md
- Commit del speedup: https://github.com/HV3002/ROCmFPX/commit/dc91524c2
- Discusión comunitaria (runs y velocidades): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-ROCmFPX-StrixHalo-GGUF/discussions/2
- Dataset de runs: https://huggingface.co/datasets/blueandhack/strix-fast-pelican-runs/tree/main/speed-patch
- Referencias arXiv citadas en tags: arxiv:2604.18556, arxiv:2605.00649
