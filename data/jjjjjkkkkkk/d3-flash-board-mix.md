# jjjjjkkkkkk/d3-flash-board-mix

## Resumen

QD3-Flash-9b es un adaptador LoRA (mas una cabeza de puntuación D3 entrenada por separado) publicado por el usuario jjjjjkkkkkk sobre el modelo base vllm-sr/d3-flash. Se distribuye como repositorio PEFT de 0,2 GB con pesos en safetensors y está orientado a tareas de visión y evaluación mediante un índice de decisión ("decision-index"), con soporte de inglés y chino.

El modelo resuelve un caso muy concreto: servir como candidato verificable en una suite pública de evaluación de visión, donde cada imagen se procesa con un presupuesto de hasta 1.638.400 píxeles y 3.200 tokens de imagen. Su relevancia actual es sobre todo metodológica: el autor publica el pipeline de evaluación completo, hashes de artefactos, predicciones y puntuaciones, lo que permite reproducir el resultado (índice público 76,2876 sobre 12.210 peticiones) en 8 GPU NVIDIA RTX PRO 5000 72GB.

No es un modelo de propósito general ni un checkpoint completo: es un adaptador de rango 16 (alpha 32) sobre el checkpoint-6224 del modelo base, con estado de entrenamiento, optimizador y datasets omitidos deliberadamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal del modelo base vllm-sr/d3-flash, con cabeza de puntuación D3 |
| Parametros totales | No disponible (el adaptador ocupa 0,2 GB en el repositorio; el nombre comercial sugiere 9b para el modelo base, dato no confirmado en la informacion) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens por petición (límite de petición declarado) |
| Tipos de cuantizacion | No disponible (inferencia de referencia en BF16) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | No disponible (se incluyen LICENSE.base y NOTICE.base del modelo base, y licencias de Swift y Decision Index en vendor/) |
| Formato de pesos | safetensors (repositorio PEFT) |

Otros datos de configuración: revisión base 67e03e1bc157961c582ee7c6a35d9b15fada3dec, rango LoRA 16 con alpha 32, inferencia con BF16 y SDPA, límite de 4 imágenes por petición y commit de toolkit 25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d.

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 y alpha 32 entrenado sobre el modelo base vllm-sr/d3-flash, acompañado de una cabeza de puntuación D3 ("D3 scoring head") entrenada de forma separada. La inferencia se realiza en BF16 con atención SDPA (scaled dot-product attention) y utiliza el prompt nativo D3 junto con la cabeza de puntuación. La resolución oficial del pipeline admite hasta 1.638.400 píxeles por imagen, con un presupuesto efectivo medido de 3.200 tokens de imagen y 12.210 filas con tokens de imagen.

No se publican detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. El autor indica explícitamente que el estado de entrenamiento, el estado del optimizador, los datasets, los plugins de entrenamiento y la implementación de entrenamiento no relacionada quedan omitidos del paquete. El checkpoint de origen es checkpoint-6224. Se incluyen motores de inferencia, requisitos de runtime y el código del toolkit Swift y Decision Index (solo inferencia), con manifiestos de hashes (release-manifest.json y vendor-manifest.json).

## Capacidades

- Procesamiento de visión: manejo de hasta 4 imágenes por petición con resolución nativa de hasta 1.638.400 píxeles por imagen.
- Puntuación mediante índice de decisión (Decision Index): el modelo produce decisiones puntuadas a través de la cabeza D3 y el prompt nativo.
- Razonamiento multimodal orientado a evaluación: el pipeline oficial procesa 12.210 peticiones con una réplica de modelo y una petición por GPU.
- Soporte multilingüe limitado a inglés y chino.
- Capacidad de ejecución en modo solo inferencia con los toolkits Swift y Decision Index incluidos.
- No se documentan capacidades de tool calling, function calling, agentes, modo de razonamiento extendido ni audio.

## Casos de uso

- Evaluación reproducible de modelos de visión: el paquete incluye el pipeline oficial, los hashes de artefactos y las predicciones, lo que permite reproducir el índice público de 76,2876 sobre 12.210 peticiones y auditar resultados de candidatos.
- Investigación en adaptadores LoRA multimodales: al ser un adaptador de rango 16 sobre un modelo base fijo, sirve como referencia para estudiar cómo un LoRA más una cabeza de puntuación separada modifican el comportamiento de decisión.
- Clasificación y decisión sobre imágenes con presupuesto de píxeles controlado: el límite de 1.638.400 píxeles y 3.200 tokens de imagen permite planificar costes de inferencia en pipelines de visión de alta resolución.
- Benchmarking de infraestructura GPU: el informe de latencias (media 271,58 ms, mediana 187,90 ms, p80 389,57 ms en RTX PRO 5000) permite calibrar despliegues con una petición por GPU.
- Análisis de discrepancias entre ejecuciones: el autor documenta 245 elecciones distintas frente al resultado histórico de Swift (76,2415), lo que convierte al modelo en un caso de estudio de variabilidad en evaluación.
- Reproducción de entornos de evaluación en equipos pequeños: según REPRODUCE.md existe un comando de evaluación oficial para una sola GPU, útil para validar el pipeline antes de escalar a 8 GPU.
- Validación de licencias y trazabilidad en producción: los manifiestos y ficheros de licencia del modelo base y de los toolkits permiten auditar la cadena de procedencia antes de integrar el adaptador en un producto.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Índice público oficial (Decision Index) | 76,28764354026065 sobre 12.210 peticiones |
| Resultado histórico de Swift | 76,24149985925978 (245 elecciones distintas) |
| Mejora frente al histórico | +0,04614368100087063 |
| Primera ejecución oficial enviada | 71,74770295113899 |
| Latencia media por petición (RTX PRO 5000) | 271,58 ms |
| Latencia mediana por petición | 187,90 ms |
| Latencia p80 por petición | 389,57 ms |
| Completitud de la ejecución | complete=true, missing_rows=0, todas las peticiones con estado ok |

No se publican resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible. La evaluación oficial se ejecutó en 8 GPU NVIDIA RTX PRO 5000 72GB Blackwell, con una réplica de modelo y una petición por GPU. El autor aclara que la evaluación privada y la cualificación de latencia en una RTX PRO 6000 corresponden a los mantenedores del leaderboard y no están cubiertas por esta ejecución pública.

## Requisitos de hardware

- El repositorio del adaptador ocupa 0,2 GB, pero la inferencia requiere cargar el modelo base vllm-sr/d3-flash en BF16; la VRAM total depende del tamaño real del base, que no se detalla en la ficha.
- Evaluación oficial ejecutada en 8 GPU NVIDIA RTX PRO 5000 72GB Blackwell, con una réplica y una petición por GPU.
- Cualificación de latencia en RTX PRO 6000 pendiente de los mantenedores del leaderboard.
- No se confirma que el modelo quepa en GPU de consumo (RTX 4090 u otras); no hay datos al respecto.
- Opciones de despliegue: PEFT con BF16 y SDPA; se incluyen los toolkits Swift y Decision Index (solo inferencia) y un comando de evaluación oficial para una sola GPU en REPRODUCE.md. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido en RTX PRO 5000: latencia media 271,58 ms, mediana 187,90 ms, p80 389,57 ms por petición; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Resultado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QD3-Flash-9b (checkpoint-6224) | Adaptador LoRA + cabeza D3 sobre vllm-sr/d3-flash | 32.768 tokens y hasta 4 imágenes por petición | Índice público 76,2876 | No disponible | Hugging Face, repo de 0,2 GB |
| QD3-Flash-9b (release anterior, revisión 7e32015) | Adaptador LoRA sobre el mismo base | No disponible | Primera ejecución oficial 71,7477 | No disponible | Hugging Face, revisión fija |
| Resultado histórico de Swift | Pipeline Swift sobre el mismo base | No disponible | 76,2415 | Licencia de Swift en vendor/ | Toolkits incluidos en el paquete |

No se identifican en la información proporcionada otros modelos comparables de la misma categoría fuera de este linaje.

## Limitaciones y advertencias

- El artefacto es un adaptador LoRA, no un modelo completo; sin el modelo base vllm-sr/d3-flash en la revisión 67e03e1bc157961c582ee7c6a35d9b15fada3dec no es funcional.
- La licencia del candidato no está declarada: solo se incluyen LICENSE.base, NOTICE.base y las licencias de Swift y Decision Index en vendor/, por lo que el uso comercial debe verificarse contra la licencia del modelo base.
- Idiomas limitados a inglés y chino; no se garantiza cobertura de otros idiomas.
- Límites estrictos de petición: 4 imágenes y 32.768 tokens, con hasta 1.638.400 píxeles por imagen.
- El autor no ha aislado las causas de las 245 diferencias de elección frente al resultado histórico de Swift, lo que implica variabilidad no explicada entre ejecuciones.
- No se publican datos sobre sesgos, tasa de alucinación ni robustez fuera del conjunto de evaluación oficial.
- La evaluación privada y la cualificación en RTX PRO 6000 no están cubiertas por los resultados públicos.
- El estado de entrenamiento, los datasets y la implementación de entrenamiento se omiten, lo que impide auditar el proceso de ajuste.
- El índice de decisión mide una tarea específica de evaluación; no es un indicador de rendimiento general del modelo en otras tareas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jjjjjkkkkkk/d3-flash-board-mix
- Resultados completos de la ejecución oficial: https://huggingface.co/datasets/jjjjjkkkkkk/QD3-Flash-9b-vision-results/tree/9900f742b8531b50c10f8fe6d66aea7e95439121/runs/QD3-Flash-9b-6224-official
- Puntuaciones de visión: https://huggingface.co/datasets/jjjjjkkkkkk/QD3-Flash-9b-vision-results/blob/9900f742b8531b50c10f8fe6d66aea7e95439121/runs/QD3-Flash-9b-6224-official/vision-scores.json
- Release anterior (revisión fija): https://huggingface.co/jjjjjkkkkkk/QD3-Flash-9b/tree/7e32015a135563968844fe9b4b2f6d49572a75e6
- Modelo base (referenciado): https://huggingface.co/vllm-sr/d3-flash
