# master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-MLX-6bit

## Resumen

Jumping-Omni-Qwen3.5-9B-Uncensored-MLX-6bit es una conversión cuantizada a 6 bits en formato MLX del modelo base master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored, un modelo de aproximadamente 9.400 millones de parámetros derivado de la familia Qwen3.5. El autor, master-is-six, publica esta variante optimizada específicamente para Apple Silicon, con cuantización afín de grupo 64 (group_size=64), lo que reduce el peso del repositorio hasta 7,66 GiB.

El modelo se distribuye exclusivamente en formato MLX (safetensors con metadatos de cuantización MLX), pensado para ejecutarse en macOS sobre chips de la serie M mediante runtimes como mlx-lm, mlx-vlm, LM Studio con backend MLX o servidores locales compatibles con la API de OpenAI. La etiqueta "uncensored" indica que el modelo base ha sido desprovisto de las capas de alineación y rechazo habituales, lo que lo orienta a usos de investigación y generación sin filtros.

La relevancia de esta ficha es doble: por un lado documenta un caso concreto de cuantización MLX de un modelo de ~9B para hardware de consumo Apple; por otro, advierte de que la información pública disponible es muy escasa (0 descargas, 0 likes, sin licencia declarada, sin idiomas declarados y sin benchmarks), por lo que muchas especificaciones deben tratarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, según el nombre del modelo base); detalles no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits, afín, group_size=64 (formato MLX) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors con cuantización MLX |
| Tamano del repositorio | 8,2 GB (7,66 GiB según la model card) |
| Libreria / runtime | mlx (mlx-lm, mlx-vlm, LM Studio backend MLX) |
| Modelo base | master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored |

## Arquitectura y entrenamiento

El nombre del modelo base (Qwen3.5) sugiere una arquitectura transformer decoder-only de la familia Qwen, pero la model card de esta conversión no aporta detalles sobre la arquitectura interna, el número de capas, la dimensión oculta, el tipo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa. Tampoco se documenta el proceso de entrenamiento del modelo base: no hay información sobre volumen de tokens, composición del dataset, fases de preentrenamiento, ajuste supervisado, RLHF o DPO.

Lo único verificable técnicamente es el proceso de cuantización: conversión a 6 bits en formato MLX con cuantización afín y tamaño de grupo 64, realizada sobre los pesos del modelo base y validada, según el autor, mediante una prueba de carga y decodificación en vivo con mlx antes de la subida. No se especifica qué herramienta de conversión se empleó ni si se calibró con datos.

## Capacidades

- Generación de texto autoregresiva en formato MLX sobre Apple Silicon.
- El nombre "Omni" en el modelo base sugiere capacidades multimodales (posiblemente visión), y la model card menciona compatibilidad con mlx-vlm, lo que apunta a entrada de imágenes; sin embargo, no se detalla qué modalidades cubre exactamente.
- Al estar etiquetado como "uncensored", el modelo base ha sido modificado para eliminar o reducir los rechazos por contenido, lo que cambia el comportamiento en prompts sensibles.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Modo thinking explícito: no disponible.
- Integración con servidores locales compatibles con la API de OpenAI (LM Studio, mlx_lm.server, Open WebUI, SillyTavern, Claude Code / OpenCode según la model card).

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo está empaquetado en MLX 6 bits con un peso de 7,66 GiB, por lo que puede cargarse en equipos con memoria unificada de 16 GB o más mediante mlx-lm o LM Studio, sin necesidad de GPU dedicada.
- Experimentación con modelos sin alineación: investigadores que estudian el comportamiento de modelos "uncensored" pueden usar esta variante para comparar respuestas frente a la versión alineada, siempre en entornos controlados y con las salvaguardas adecuadas.
- Prototipado de asistentes conversacionales en local: gracias al servidor compatible con OpenAI que ofrece mlx_lm.server, se puede conectar a Open WebUI o SillyTavern para probar flujos de chat multi-turno sin salir del equipo.
- Generación de texto creativo y roleplay: la combinación de modelo sin filtros y compatibilidad con SillyTavern lo hace adecuado para escenarios de escritura creativa y personajes, con la advertencia de que el contenido no está moderado.
- Evaluación de pipelines multimodales: si el modelo base conserva capacidades de visión, mlx-vlm permite probar tareas de descripción de imágenes o VQA en hardware Apple; conviene verificar primero qué modalidades soporta realmente.
- Integración en flujos de desarrollo asistido: la model card menciona compatibilidad con Claude Code y OpenCode a través de un servidor MLX local, lo que permitiría usar el modelo como backend de autocompletado o generación de código en local, aunque no hay benchmarks que respalden su calidad en esta tarea.
- Despliegue de bajo coste para pruebas internas: al no requerir GPU en la nube, sirve para validar prompts y flujos antes de migrar a un modelo mayor o a un proveedor externo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 7,66 GiB en 6 bits; para inferencia conviene disponer de al menos 10-12 GB de memoria unificada para pesos, caché KV y overhead del runtime.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4 y variantes Pro/Max/Ultra). No está pensado para CUDA; el formato MLX no es directamente utilizable en GPUs NVIDIA.
- ¿Cabe en hardware de consumo? Sí, en Mac con memoria unificada de 16 GB o superior; en equipos de 8 GB puede ser ajustado y requerir límites de contexto reducidos.
- Opciones de despliegue: mlx-lm (`python -m mlx_lm.server`), mlx-vlm, LM Studio con backend MLX, Open WebUI y clientes compatibles con la API de OpenAI.
- Latencia y throughput estimados: no disponibles; dependen del chip concreto (M1 vs M4 Max) y del contexto utilizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen3.5-9B-Uncensored-MLX-6bit | ~9,4B | no disponible | MLX 6-bit | no disponible | Hugging Face (0 descargas) |
| Modelo base Jumping-Omni-Qwen3.5-9B-Uncensored | ~9,4B (presumiblemente) | no disponible | safetensors | no disponible | Hugging Face |
| Otras conversiones MLX de modelos Qwen de ~9B | variable | variable | MLX 4/6/8-bit | variable según modelo | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no se puede asumir permiso para uso comercial; es imprescindible contactar con el autor o consultar el modelo base antes de cualquier despliegue en producción.
- El modelo está etiquetado como "uncensored": no incorpora salvaguardas de contenido, lo que implica riesgo de generar material ofensivo, ilegal o dañino; debe usarse con moderación externa y en entornos controlados.
- Riesgo elevado de alucinación: no hay benchmarks ni evaluaciones publicadas que permitan estimar su fiabilidad factual.
- Idiomas no declarados: no se puede garantizar un rendimiento correcto en castellano ni en ningún otro idioma concreto.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas de contexto largo sin verificar experimentalmente el límite real.
- Formato exclusivamente MLX: no es utilizable en GPUs NVIDIA ni en ecosistemas CUDA/vLLM/TGI sin reconversión previa.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación independiente de la calidad de la cuantización.
- Posible pérdida de calidad frente al modelo base por la cuantización a 6 bits, aunque el impacto suele ser moderado en este rango.
- La model card no documenta el proceso de conversión ni pruebas de perplejidad; la única validación mencionada es una prueba de carga y decodificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- LM Studio: https://lmstudio.ai
- Open WebUI: https://github.com/open-webui/open-webui
- SillyTavern: https://github.com/SillyTavern/SillyTavern
