# divinetribe/MiMo-V2.6-9B-MLX-8bit

## Resumen

MiMo-V2.6-9B-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo multimodal MiMo-V2.6-Distill-Qwen-9B, desarrollado por el equipo Xiaomi MiMo a partir de Qwen3.5-9B mediante ajuste supervisado (SFT) con datos generados por MiMo que cubren programación, tareas de agente, programación visual y ciberseguridad. La arquitectura es `Qwen3_5ForConditionalGeneration`, con una torre de visión `qwen3_5_vision` alimentando el decodificador de texto `qwen3_5_text`, y dispone de 9.400 millones de parámetros. Resuelve tareas de razonamiento multimodal y agentes de código (image-text-to-text) y es relevante porque permite ejecutar un modelo de 9B con capacidad visual y de agente íntegramente en Apple Silicon, uso al que apunta su librería `mlx-vlm`.

Esta conversión, realizada por `divinetribe` con cuantización de 8 bits (media de 8,864 bits por peso), mantiene la torre de visión intacta para conservar la lectura de imágenes. El resultado ocupa 9,7 GB en dos shards con group size 64, aproximadamente la mitad que la versión bf16 del mismo autor, y está orientada a máquinas con 16 GB de memoria unificada. La licencia MIT permite uso comercial sin restricciones, y el modelo se apoya en la versión completa original publicada por Xiaomi.

Con 789 descargas y una actualización reciente (diciembre de 2026), la ficha no aporta resultados de benchmarking de la propia cuantización. Los datos de evaluación citados en la model card proceden del informe técnico de MiMo-V2.6 y corresponden al checkpoint SFT original, no a esta cuantización.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration`: torre de visión `qwen3_5_vision` + decodificador de texto `qwen3_5_text` |
| Parámetros totales | 9,4B (9.400 millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits MLX (8,864 bits por peso, group size 64); también existe versión bf16 del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (8 bits, dos shards, 9,7 GB) |
| Modelo base | XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (a su vez sobre Qwen/Qwen3.5-9B) |
| Librería | mlx-vlm |
| Tamaño del repositorio | 10,4 GB |
| Pipeline | image-text-to-text |
| Autor de la conversión | divinetribe |
| Fecha de creación / actualización | 2026-10-28 / 2026-12-28 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3.5 para visión-lenguaje: una torre de visión `qwen3_5_vision` que procesa imágenes y un decodificador de texto `qwen3_5_text` que integra la información visual con el texto. El checkpoint original de Xiaomi se construyó mediante ajuste supervisado (SFT) de Qwen3.5-9B sobre datos generados por MiMo, abarcando programación, tareas generales de agente, programación visual y ciberseguridad. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; el informe técnico de MiMo-V2.6 hace referencia a una escala de aprendizaje por refuerzo orientada a la auto-mejora, pero no se ofrecen cifras de consolidación en la información disponible.

La conversión de `divinetribe` no modifica la arquitectura: aplica cuantización de 8 bits en MLX con group size 64 (8,864 bits por peso) y mantiene la torre de visión sin cuantizar, según indica el propio autor. El resultado se empaqueta en dos shards safetensors para ejecución con `mlx-vlm`. No se describen innovaciones adicionales (decodificación especulativa, atención lineal u otras) ni datos que permitan confirmar técnicas de entrenamiento específicas más allá del SFT mencionado.

## Capacidades

- Generación de texto y razonamiento general, orientado a tareas de agente y código.
- Programación y tareas de ingeniería de software (el modelo se evalúa con SWE-bench Verified).
- Comprensión de imágenes y texto (image-text-to-text): lectura de escenas, figuras y objetos, generación de texto alternativo (alt-text) para imágenes de producto e interfaz.
- Lectura de capturas de pantalla y conversión de su contenido en código ("programación visual").
- Contexto de conversación multi-turno (la model card lo etiqueta como "conversational").
- Capacidades de agente y tareas multi-paso, según los tags `agentic` y `code`.
- Uso en modo solo texto: la model card indica que se ejecuta con `num_images=0` y sin argumento `image`.
- Capacidades multilingües: no disponible (no se especifican idiomas).

## Casos de uso

- Control de calidad de pose en imágenes: el ejemplo documentado en la model card introduce un fotograma de un juego de movimiento con un avatar superpuesto y pregunta si la figura humana tiene miembros correctos, postura coherente o artefactos (cuatro piernas, rodillas cruzadas). El modelo detectó un único siluetón, dos brazos y dos piernas en postura de boxeo, sin artefactos; este flujo sería aplicable a sistemas de validación automática de ejercicios o training deportivo.
- Generación de texto alternativo para catálogos y interfaces: el mismo recorrido de visión permite describir imágenes de producto y elementos de UI, un caso útil en plataformas de comercio electrónico o de accesibilidad donde se generan descripciones automáticas.
- Conversión de capturas de pantalla a código: al leer interfaces gráficas y devolver código, el modelo se puede utilizar en prototipado rápido de UI o en migración de diseños a componentes (for example, en un asistente de desarrollo integrado en el flujo local).
- Asistente de programación local y agentes de código en Apple Silicon: por sus capacidades de agente y su puntuación en SWE-bench Verified (61,1 en el checkpoint original), es adecuado para resolución de incidencias en repositorios gestionadas desde una máquina Mac sin conexión a servicios en la nube, integrándose mediante `mlx-vlm` o el servidor MLX nativo de Anthropic-API que menciona el proyecto asociado.
- Tareas de ciberseguridad asistida: la model card indica que el ajuste SFT incluyó datos de ciberseguridad; se podría emplear como asistente de análisis y revisión de código en entornos locales donde no se quiera enviar código a una API externa.
- Automatización de agentes en entornos con restricción de privacidad: al ocupar 9,7 GB y ser ejecutable en un Mac con 16 GB de memoria unificada, permite despliegues de razonamiento multimodal sin salida de datos, útil en entornos sanitarios, legales o industriales con requisitos de soberanía de datos.
- Evaluación y comparación de cuantizaciones: para equipos de investigación, sirve como referencia de hasta qué punto la cuantización de 8 bits MLX conserva la calidad de la versión bf16 (el autor documenta una respuesta idéntica en la prueba de visión).

## Benchmarks y rendimiento

Los únicos datos de benchmark citados en la model card proceden del informe técnico de MiMo-V2.6 y corresponden al checkpoint SFT original, no a la cuantización de 8 bits:

| Benchmark | MiMo-V2.6-Distill-Qwen-9B (SFT) | Qwen3.5-9B (base) |
|---|---|---|
| SWE-bench Verified (avg@3) | 61,1 | 60,0 |

No se han publicado resultados de benchmarks de la cuantización de 8 bits en la información disponible. El autor señala que las demás cifras del informe (MiMo Code, MiMo Visual Coding y otras) corresponden a conjuntos de evaluación internos de los autores; no se presentan en esta ficha. Tampoco hay datos de latencia o throughput.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 10,4 GB y los pesos cuantizados suponen 9,7 GB en dos shards; la model card indica que está pensada para máquinas con 16 GB de memoria unificada.
- GPU compatibles: no disponible para CUDA; la model card la destina a Apple Silicon con Apple MLX. El bf16 ocupa aproximadamente el doble y no tiene cifras concretas detalladas.
- ¿Cabe en GPU de consumo? Sí, en Apple Silicon con 16 GB o más de memoria unificada; no se ofrecen requisitos para tarjetas gráficas dedicadas.
- Opciones de despliegue: `mlx-vlm` (librería oficial del repo) y el servidor MLX nativo de Anthropic-API del proyecto `claude-code-local`. Las opciones vLLM, llama.cpp, Ollama y TGI no están indicadas para este formato MLX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Estado |
|---|---|---|---|---|---|
| divinetribe/MiMo-V2.6-9B-MLX-8bit | 9,4B (8,864 bits/peso) | no disponible | SWE-bench Verified 61,1 (checkpoint original; no se indica dato de esta cuantización) | MIT | Disponible, 789 descargas |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9,4B | no disponible | SWE-bench Verified 61,1 (avg@3) | MIT | Checkpoint original |
| Qwen/Qwen3.5-9B | 9B | no disponible | SWE-bench Verified 60,0 | no disponible en la información | Base del ajuste |
| divinetribe/MiMo-V2.6-9B-MLX-bf16 | 9,4B (bf16) | no disponible | Calidad completa; misma respuesta de visión que la 8-bit según la model card | MIT | Versión de referencia del mismo autor |

## Limitaciones y advertencias

- La cuantización de 8 bits puede alterar las puntuaciones exactas en benchmarks; el autor advierte de que el efecto de una cuantización pequeña sobre las métricas es esperable.
- Los benchmarks citados corresponden al checkpoint original y no se han medido sobre esta conversión.
- No se especifican idiomas soportados ni longitud de contexto, lo que impide garantizar el rendimiento en castellano o en ventanas largas sin pruebas propias.
- Riesgo de alucinación no documentado, como en cualquier modelo de lenguaje; no hay datos de tasas de error ni de calibración.
- El ejemplo de visión de la model card reconoce que el modelo colocó los brazos en posición baja en lugar de en guardia alta; conviene validar la precisión en tareas de posicionamiento fino antes de usarlo en producción.
- La licencia MIT permite uso comercial amplio, pero al ser un repackaging conviene verificar las condiciones de la licencia de Qwen3.5-9B, que la model card no detalla.
- El modelo está empaquetado para `mlx-vlm` en Apple Silicon; su despliegue en flotas Linux con CUDA no está documentado ni verificado en la información disponible.
- La model card no aporta cifras de sesgos ni evaluaciones de seguridad; la inclusión de datos de ciberseguridad en el SFT exige precaución si se usa como asistente de seguridad sin supervisión humana.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-8bit
- Versión bf16 del mismo autor: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-bf16
- Checkpoint original de Xiaomi: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Organización Xiaomi MiMo: https://huggingface.co/XiaomiMiMo
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Proyecto mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil GitHub del autor de la conversión: https://github.com/nicedreamzapp
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- SWE-bench: https://www.swebench.com/
- Libro del autor en Hugging Face: https://huggingface.co/divinetribe
