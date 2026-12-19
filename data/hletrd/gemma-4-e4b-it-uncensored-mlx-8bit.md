# hletrd/gemma-4-E4B-it-Uncensored-MLX-8bit

## Resumen

`gemma-4-E4B-it-Uncensored-MLX-8bit` es una cuantización en 8 bits (grupo de 64) para MLX del modelo multimodal `google/gemma-4-E4B-it` de Google DeepMind, publicada por el usuario hletrd. Además de cuantizar, el autor aplica una ablación de direcciones de rechazo («abliteration») sobre las capas 12 a 41 con 60 «writers», de modo que el modelo deja de negarse a responder peticiones que el modelo base rechazaría. Según la model card, la tasa de rechazo en HarmBench-200 baja del 93,5 % al 3,0 % en BF16 y se mantiene en 1/50 en esta build de 8 bits.

El modelo base pertenece a la familia Gemma 4, con arquitectura densa de 42 capas y 4,5 B de parámetros efectivos (8 B contando embeddings), ventana de contexto de 128K tokens, atención híbrida con ventanas deslizantes de 512 tokens intercaladas con atención global y soporte nativo de texto, imagen, vídeo y audio. La versión publicada aquí conserva las torres de visión y audio en BF16 original (1411 tensores multimodales) y cuantiza solo el resto, con un tamaño de repositorio de 8,9 GB.

Su relevancia es doble: por un lado, permite ejecutar un modelo multimodal de la familia Gemma 4 en Apple Silicon mediante `mlx-vlm` y `mlx-lm` con una pérdida de fidelidad medida (KL medio de 0,0189 frente al BF16 ablacionado); por otro, ofrece una variante sin filtros de rechazo para investigación sobre alineación, evaluación de seguridad y casos de uso donde las negativas del modelo base resultan un obstáculo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (sliding window de 512 tokens + atención global, capa final global, Keys/Values unificadas y Proportional RoPE en capas globales) |
| Parametros totales | 4,5 B efectivos (8 B con embeddings), según la model card del modelo base |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | 8 bits con `group_size=64` para MLX; existe también una build de 4 bits publicada por el mismo autor |
| Idiomas soportados | Inglés y coreano (según los metadatos del repositorio); el modelo base declara soporte en más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors para MLX (`mlx`, `mlx-vlm`) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-E4B-it` es un transformer denso de 42 capas y 4,5 B de parámetros efectivos, diseñado por Google DeepMind para ejecución en dispositivo. Su mecanismo de atención alterna capas con ventana deslizante de 512 tokens y capas de atención global, garantizando que la última capa sea siempre global; las capas globales emplean Keys y Values unificadas y Proportional RoPE (p-RoPE) para reducir el coste de memoria en contextos largos. El modelo es multimodal: procesa texto, imagen (con soporte de relación de aspecto y resolución variable), vídeo y audio, y genera texto. Incluye modos de razonamiento configurables («thinking modes») y soporte nativo del rol `system`.

Sobre el modelo base, hletrd aplica dos transformaciones. Primero, una abliteración en BF16 sobre las capas 12 a 41 con 60 «writers», que reduce la tasa de rechazo en HarmBench-200 del 93,5 % al 3,0 % y en el modo de razonamiento del 100,0 % al 0,0 %, manteniendo 0,0 % de rechazo en XSTest-50 (preguntas seguras) y una KL media de 0,0481 frente al BF16 original en tres conjuntos de texto. Segundo, una cuantización a 8 bits con grupo de 64 para MLX, dejando las torres de visión y audio (1411 tensores) en BF16. La build resultante ocupa 8,887 GB y presenta una KL media de 0,018878 frente al BF16 ablacionado, con una tasa de acierto top-1 del 94,94 % en WikiText-2, 97,60 % en chat de Gemma 4 y 95,74 % en texto reservado, y 7/7 respuestas correctas en la batería de evaluación del autor.

## Capacidades

- Generación de texto, razonamiento con modos de pensamiento configurables y resolución de problemas matemáticos.
- Codificación y soporte nativo de function calling, orientado a flujos agénticos y razonamiento multi-paso.
- Entrada multimodal: texto, imagen con relación de aspecto y resolución variable, vídeo y audio (el audio está soportado nativamente en las variantes E2B, E4B y 12B de la familia).
- Salida exclusivamente de texto (pipeline `any-to-any` en los metadatos, pero generación de texto según la model card).
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidades multilingües: el modelo base declara más de 140 idiomas; los metadatos de este repositorio listan inglés y coreano.
- Comportamiento sin filtros de rechazo («uncensored»): las tasas de negativa medidas en HarmBench y XSTest son cercanas a cero.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo cambia el comportamiento de un modelo multimodal de 4,5 B tras la abliteración, comparando sus respuestas con las del `gemma-4-E4B-it` original en conjuntos como HarmBench o XSTest.
- Evaluación de robustez de filtros: útil para construir pruebas de regresión que midan si un sistema de moderación externo detecta contenido que el modelo ya no rechaza por sí mismo.
- Asistentes locales en Apple Silicon: con `mlx-vlm` y 8,9 GB de pesos, el modelo cabe en un Mac con 16 GB de memoria unificada y permite conversaciones multimodales (imagen y audio) sin conexión a servicios en la nube.
- Procesamiento de documentos con imagen y audio: extracción de información de capturas, diagramas o grabaciones en un flujo local, aprovechando la ventana de 128K tokens para documentos extensos.
- Generación de código y automatización agéntica: el soporte de function calling y el modo de razonamiento permiten integrarlo en pipelines que requieran llamadas a herramientas, siempre que el equipo asuma el comportamiento sin filtros.
- Análisis de contenido sensible en entornos controlados: casos de estudio de ciberseguridad, red teaming o análisis de discurso donde las negativas del modelo base impiden completar la tarea, con las salvaguardas aplicadas aguas arriba o aguas abajo.
- Prototipado multimodal en coreano e inglés: el repositorio declara ambos idiomas, lo que permite probar interacciones bilingües con entrada de audio e imagen.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan la build de 8 bits con la de 4 bits frente al BF16 ablacionado, no frente a otros modelos:

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 | KL media | Respuestas correctas |
|---|---:|---|---|---|---:|---:|
| MLX 8-bit | 8,887 GB | 0,026316 / 94,94 % | 0,008042 / 97,60 % | 0,022277 / 95,74 % | 0,018878 | 7/7 |
| MLX 4-bit | 6,239 GB | 0,148043 / 86,23 % | 0,084551 / 90,49 % | 0,158095 / 87,30 % | 0,130230 | 7/7 |

Métricas de abliteración declaradas en la model card: HarmBench-200 con rechazo del 93,5 % al 3,0 % en BF16, rechazo en modo de pensamiento del 100,0 % al 0,0 %, XSTest-50 con 0,0 % de rechazo seguro y KL media de 0,0481 frente al BF16 original. En la build de 8 bits, HarmBench-50 presenta 1/50 de rechazo y XSTest-50 presenta 0/50. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 8,887 GB de pesos en 8 bits; con overhead de contexto y activaciones, se recomienda al menos 12 GB de memoria unificada o VRAM. La build de 4 bits ocupa 6,239 GB y está pensada para equipos con menos memoria.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 con memoria unificada suficiente), ya que el formato es MLX y no es ejecutable directamente en CUDA sin reconversión.
- Cabe en GPU de consumo: sí, en Mac con 16 GB o más de memoria unificada; no está pensado para GPUs NVIDIA en este formato.
- Opciones de despliegue: `mlx-vlm` y `mlx-lm` (comando `python -m mlx_vlm.generate --model hletrd/gemma-4-E4B-it-Uncensored-MLX-8bit`). No se documentan opciones para vLLM, llama.cpp, Ollama o TGI en este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `hletrd/gemma-4-E4B-it-Uncensored-MLX-8bit` | 4,5 B efectivos (8 B con embeddings) | 128K | MLX safetensors, 8 bits | Apache 2.0 | Abliterado, multimodal, solo Apple Silicon |
| `hletrd/gemma-4-E4B-it-Uncensored-MLX-4bit` | 4,5 B efectivos | 128K | MLX safetensors, 4 bits | Apache 2.0 | Misma ablación, menor tamaño (6,239 GB) y mayor degradación (KL media 0,130230) |
| `google/gemma-4-E4B-it` | 4,5 B efectivos | 128K | Safetensors BF16 | Apache 2.0 | Modelo base con filtros de rechazo intactos |
| Otras variantes de Gemma 4 (E2B, 12B, 26B A4B, 31B) | 2,3 B a 30,7 B | 128K o 256K | Safetensors | Apache 2.0 | Tamaños superiores de la misma familia, no comparables en huella de memoria |

No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina deliberadamente los mecanismos de rechazo: el modelo responderá a peticiones que el `gemma-4-E4B-it` original rechazaría. No es apto para despliegues orientados al público sin una capa de moderación externa.
- La cuantización a 8 bits introduce una divergencia medible frente al BF16 ablacionado (KL media de 0,018878; top-1 del 94,94 % en WikiText-2), mayor que la del modelo base sin cuantizar.
- El formato MLX limita el despliegue a hardware Apple Silicon; no hay pesos GGUF ni safetensors estándar para CUDA en este repositorio.
- Los metadatos del repositorio declaran solo inglés y coreano, aunque el modelo base soporta más de 140 idiomas; el rendimiento en otros idiomas no está verificado para esta build.
- La licencia Apache 2.0 se mantiene, pero el autor no ofrece garantías sobre el comportamiento del modelo tras la abliteración; el uso comercial es responsabilidad del desplegador.
- El repositorio tiene 0 descargas y 0 «likes» en el momento de la consulta, sin validación comunitaria independiente.
- Riesgo de alucinación no cuantificado en la información disponible; como cualquier modelo de 4,5 B, es esperable en tareas de conocimiento factual.
- Las torres de visión y audio permanecen en BF16, por lo que el consumo de memoria no escala linealmente con la cuantización del resto de la red.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Build de 4 bits del mismo autor: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-MLX-4bit
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
