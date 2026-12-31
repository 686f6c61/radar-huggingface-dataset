# chenxiaoyang893/Loop-CoT-Qwen3.5-2B-LoopRes-Shared

## Resumen
Loop-CoT-Qwen3.5-2B-LoopRes-Shared es un checkpoint de 1.882.201.920 parámetros publicado por Xiaoyang Chen y colaboradores como parte de un conjunto de 16 modelos de ajuste supervisado (SFT) de cadena de pensamiento larga (long-CoT) asociados al artículo "Does Looping Really Reduce Chain-of-Thought Length in Reasoning LLMs?" (arXiv:2612.45939). El modelo parte de Qwen3.5-2B-Base y aplica una modificación arquitectónica denominada LoopRes (Method 2: LoopRes Retrofit con bucle compartido con pesos atados), que convierte un transformer de 2B en una red con 48 capas efectivas: 6 capas de prelude, 12 capas de núcleo compartido ejecutadas en 3 pasadas y 6 capas de coda.

El interés del checkpoint es metodológico: forma parte de un estudio controlado que evalúa si el "looping" (reutilizar capas) reduce la longitud de las cadenas de razonamiento en modelos de razonamiento matemático. Se entrena exclusivamente sobre el subconjunto de matemáticas del dataset SII-GAIR-NLP/801 (13.324 ejemplos de entrenamiento, 656 de validación, 1.304 de test, con separación por problema), en inglés y con licencia Apache 2.0. Su relevancia actual reside en que permite reproducir experimentos de eficiencia de razonamiento y comparar directamente contra los otros 15 checkpoints del mismo estudio.

El modelo está orientado a generación de razonamiento matemático verbalizado extenso, con una longitud media declarada de 23.918 tokens en los seis benchmarks evaluados y una precisión macro del 36,24 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle compartido (looped transformer) LoopRes: 6 capas de prelude + 12 capas de núcleo compartido x 3 pasadas + 6 capas de coda = 48 capas efectivas |
| Parametros totales | 1.882.201.920 (aprox. 1,88 B) |
| Parametros activos | no disponible (no es MoE; el bucle reutiliza pesos atados) |
| Longitud de contexto | no disponible de forma explícita; el entrenamiento y la evaluación usan secuencias de hasta 32.768 tokens |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bfloat16; no se documentan variantes GGUF ni AWQ/GPTQ) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), 3,8 GB de tamaño de repositorio |

## Arquitectura y entrenamiento
El modelo es un retrofit de Qwen3.5-2B-Base a la arquitectura LoopRes del repositorio oficial Lankshdj/Loop. En lugar de apilar 48 capas independientes, el bloque central de 12 capas se ejecuta tres veces compartiendo los mismos pesos (weight-tied shared loop), de modo que el número de parámetros únicos permanece en torno a 1,88 B mientras que la profundidad efectiva se duplica respecto a un modelo de 24 capas de tamaño comparable. Para cargarlo es necesario clonar el repositorio Lankshdj/Loop y registrar la clase de modelo LoopRes antes de la carga, ya que el guardado no es directamente compatible con una carga estándar de AutoModel.

El entrenamiento consiste en SFT sobre el subconjunto de matemáticas del dataset SII-GAIR-NLP/801, filtrado a longitudes L <= 32.768 y con partición disjunta por problema (13.324 de entrenamiento, 656 de validación y 1.304 de test). Se ejecutan 5 épocas con tamaño de lote global 128, optimizador AdamW con programación coseno de tasa de aprendizaje de 4e-5 a 4e-6 y warmup de 10 pasos, semilla 42. No se documentan fases de RLHF, DPO ni RL con verificación, ni detalles sobre la composición completa del corpus original más allá de su dominio matemático.

## Capacidades
- Generación de razonamiento matemático verbalizado con cadenas de pensamiento largas (hasta 32.768 tokens generados).
- Resolución de problemas de competición matemática: AIME, HMMT e IMO (modo respuesta).
- Razonamiento científico de nivel universitario en el dominio de GPQA-Diamond.
- Decodificación de respuesta final con plantillas de prompt unificadas proporcionadas en el repositorio Lankshdj/Loop.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso explícito: no disponible; el bucle arquitectónico es interno, no un modo agente.
- Capacidades multilingües: únicamente inglés según los metadatos del Hub.
- Capacidades especiales: no se documentan modos de "thinking" con etiquetas think, visión, audio ni decodificación especulativa.

## Casos de uso
- Reproducción de experimentos de eficiencia de razonamiento: permite verificar si la arquitectura con bucle compartido reduce la longitud media de la cadena de pensamiento (23.918 tokens de media) frente a los checkpoints no looped del mismo estudio, reejecutando los scripts del repositorio.
- Evaluación comparativa de checkpoints de SFT long-CoT: al formar parte de un conjunto controlado de 16 modelos con el mismo recipe y partición de datos, sirve para aislar el efecto de la arquitectura en benchmarks como AIME26 o HMMT 25F con `avg@32`.
- Investigación académica en arquitecturas reutilizantes: base para estudiar la relación entre profundidad efectiva, número de pasadas del bucle y precisión en problemas de matemáticas de competición.
- Generación de soluciones matemáticas extensas con verificación posterior: útil cuando el flujo aguas abajo valida la respuesta con herramientas como `math-verify`, dado que el modelo solo garantiza la respuesta final de forma estructurada.
- Punto de partida para ajuste fino en dominios STEM en inglés: con 1,88 B de parámetros únicos y licencia Apache 2.0, se puede adaptar a corpus propios de matemáticas o física con recursos modestos.
- Estudio de degradación con secuencias de 32.000 tokens: el modelo está entrenado y evaluado en ese rango, por lo que es adecuado para analizar coste de atención y latencia en inferencia de CoT muy largo.

## Benchmarks y rendimiento

Evaluación con `temperature=1.0`, `top_p=0.7`, `max_tokens=32,768`, 8.720 trayectorias sobre 6 benchmarks y corrección con `math-verify==0.8.0`:

| Metrica | AIME26 (avg@32) | HMMT 25F (avg@32) | HMMT 25N (avg@32) | HMMT 26F (avg@32) | IMO-Ans (avg@8) | GPQA-D (avg@8) | Macro 6 benchmarks |
|---|---:|---:|---:|---:|---:|---:|---:|
| Precision (%) | 47,71 | 32,81 | 39,17 | 32,48 | 22,09 | 43,18 | 36,24 |
| Longitud media (tokens) | 21.067 | 25.048 | 24.545 | 24.873 | 28.775 | 19.200 | 23.918 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numéricas con los otros 15 checkpoints del estudio.

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: aproximadamente 4 GB solo para pesos (1,88 B x 2 bytes) más caché KV; con 32.768 tokens de contexto y 48 capas efectivas la caché KV dominará el consumo y no se dispone de cifra oficial en la model card.
- Cuantización: no se documentan variantes GGUF, AWQ ni GPTQ oficiales; habría que generarlas a partir del checkpoint safetensors.
- GPU recomendadas: no hay recomendaciones oficiales; por tamaño de pesos, una GPU consumer con 16 GB (RTX 4060 Ti 16 GB, RTX 4080/4090) permitiría cargarlo en bfloat16 con contexto corto, mientras que contextos de 32 K requieren previsiblemente GPUs con 24 GB o más (RTX 4090, A6000) o aceleradores de datacenter (A100, H100).
- Opciones de despliegue: no se documenta soporte en vLLM, llama.cpp, Ollama o TGI; el uso oficial exige clonar el repositorio Lankshdj/Loop y registrar la clase LoopRes, lo que limita el despliegue a los scripts de inferencia y evaluación del repo.
- Latencia y throughput: no disponibles. El coste computacional es, como mínimo, el de tres pasadas por el núcleo compartido para cada token generado, lo que encarece la generación frente a un modelo denso de profundidad equivalente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loop-CoT-Qwen3.5-2B-LoopRes-Shared | 1,88 B (48 capas efectivas con bucle) | hasta 32.768 tokens en entrenamiento y evaluación | Macro 36,24 % en 6 benchmarks (AIME26, HMMT 25F/N, HMMT 26F, IMO-Ans, GPQA-D) | Apache 2.0 | Hugging Face y repositorio Lankshdj/Loop |
| Qwen3.5-2B-Base (modelo base) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | checkpoint citado como base del retrofit |
| Otros 15 checkpoints long-CoT del estudio Loop-CoT | no disponible | no disponible | no disponible en la información proporcionada | no disponible | publicados junto al artículo arXiv:2612.45939 |

No se dispone de datos comparativos con modelos de razonamiento de tamaño similar (por ejemplo, en el rango de 1 a 3 B) en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados; el entrenamiento se restringe a matemáticas en inglés del dataset SII-GAIR-NLP/801, por lo que el comportamiento fuera de ese dominio no está caracterizado.
- Riesgo de alucinación: los benchmarks reportados (máximo 47,71 % en AIME26 y 22,09 % en IMO-Ans) indican una tasa alta de respuestas incorrectas en problemas de competición; las cadenas de pensamiento largas no garantizan corrección.
- Limitaciones de contexto e idioma: solo inglés en los metadatos, aunque el ajuste matemático sea mayoritariamente simbólico; no hay garantías más allá de 32.768 tokens.
- Carga no estándar: el checkpoint exige registrar la clase LoopRes del repositorio Lankshdj/Loop, por lo que no funcionará directamente con `AutoModel.from_pretrained` ni con servidores estándar sin adaptación.
- Coste de inferencia: 23.918 tokens de media por respuesta implican un coste muy elevado por consulta en contexto largo; no es un modelo adecuado para interacción de baja latencia.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no se especifican términos adicionales del dataset SII-GAIR-NLP/801 ni del checkpoint base Qwen3.5-2B-Base en la información consultada; conviene revisar la licencia del dataset antes de producción.
- Advertencia de madurez: 0 descargas y 0 likes en el Hub, creado el 2026-12-31, con una única actualización; es un artefacto de investigación sin validación comunitaria.
- Los resultados de la model card son del propio trabajo que introduce el modelo y no han sido replicados de forma independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/chenxiaoyang893/Loop-CoT-Qwen3.5-2B-LoopRes-Shared
- Paper: https://arxiv.org/abs/2612.45939
- Código: https://github.com/Lankshdj/Loop
- Dataset: SII-GAIR-NLP/801 (referenciado en la model card; no se proporciona URL directa)
