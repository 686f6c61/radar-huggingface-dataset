# nabshah/Gemma-4-31B-MLX-14G

## Resumen

Gemma-4-31B-MLX-14G es una cuantización de precisión mixta en formato MLX del modelo multimodal google/gemma-4-31b-it, publicada por el usuario nabshah. Su objetivo es hacer viable la inferencia de un modelo de 31.000 millones de parámetros con componente de visión en Macs con Apple Silicon de 18 GB o 24 GB de memoria unificada, comprimiendo los pesos a 14,17 GiB (3,6 bits por peso de media) mediante cuantización por grupos de tamaño 64.

El checkpoint conserva la pipeline image-text-to-text del modelo base, por lo que admite entradas de imagen y texto, y se integra con la librería mlx-lm. El autor documenta evaluaciones del propio checkpoint cuantizado (reconstruido a BF16 para vLLM en un H200), con resultados de HumanEval del 96,34 % y GPQA Diamond del 80,30 % en modo de razonamiento.

Su relevancia práctica es doble: permite ejecutar un modelo de clase 31B en hardware de consumo Apple, y al mismo tiempo deja explícitos los límites de memoria (la caché KV en 16 bits a 81.920 tokens ronda los 7 GiB), lo que ayuda a planificar despliegues realistas. El repositorio es de 15,3 GB y tiene un uso todavía muy bajo (48 descargas, 0 likes), por lo que conviene tratarlo como un checkpoint experimental de comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión); detalles internos del base no disponibles |
| Parametros totales | No disponible de forma verificada; etiqueta de repositorio indica 31B (recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 81.920 tokens citados en las pruebas del autor; la configuración base no se detalla |
| Tipos de cuantizacion | MLX de precisión mixta sub-4-bit, grupo de tamaño 64, media de 3,6 bpw (14,17 GiB de pesos) |
| Idiomas soportados | No disponible |
| Licencia | Gemma (Gemma Terms of Use), heredada del modelo base |
| Formato de pesos | safetensors en formato MLX (librería mlx/mlx-lm) |
| Modelo base | google/gemma-4-31b-it |
| Tamaño del repositorio | 15,3 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El checkpoint deriva de google/gemma-4-31b-it y hereda su arquitectura multimodal, pero la model card no describe en detalle la arquitectura interna del base ni su proceso de entrenamiento. Lo único que el autor especifica es un detalle de la pila de atención: diez capas globales y cincuenta ventanas deslizantes de 1.024 tokens, dato que utiliza para calcular el tamaño de la caché KV.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre fases de RLHF, DPO o razonamiento por refuerzo en el modelo base. La innovación técnica destacable de esta publicación es la cuantización de precisión mixta a 3,6 bpw en MLX, aplicada también al componente de visión, que reduce el peso a 14,17 GiB y permite carga en Macs de 18 GB y 24 GB. El autor no mide rendimiento nativo en Mac; las evaluaciones se hicieron reconstruyendo los pesos a BF16 y sirviéndolos con vLLM en una H200.

## Capacidades

- Generación de texto y razonamiento en modo explícito de pensamiento, con un presupuesto de salida ampliable hasta 81.920 tokens.
- Comprensión de imagen combinada con texto (pipeline image-text-to-text).
- Generación de código, con HumanEval al 96,34 % en la evaluación del autor.
- Razonamiento matemático y científico, con MATH-500 al 81,00 % (91,80 % con una rescoring heurística adicional) y AIME 2025 al 70,00 % en modo thinking.
- Seguimiento de instrucciones evaluado con IFEval (84,47 %, con un verificador local que puede inflar la puntuación).
- Conversación multiturno, según la etiqueta "conversational" del repositorio.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling y uso de agentes: no documentado en la model card; no se puede confirmar.

## Casos de uso

- Asistente local en Mac para preguntas y respuestas documentales: el checkpoint cabe en 14,17 GiB de pesos, por lo que puede cargarse en un Mac de 18 GB con prompts cortos y en un Mac de 24 GB con mayor margen, ofreciendo respuestas de un modelo de clase 31B sin conexión a la nube.
- Análisis de capturas de pantalla y documentos escaneados: la pipeline image-text-to-text permite describir imágenes, extraer información de formularios o resumir contenido visual en un flujo local de escritorio.
- Generación y revisión de código en el editor: el 96,34 % en HumanEval indica un nivel alto para autocompletado, refactorización y explicación de código ejecutados con mlx-lm en una máquina de desarrollo.
- Prototipado de agentes con razonamiento largo: el modo thinking con presupuesto de hasta 81.920 tokens sirve para tareas de planificación y depuración, aunque en Mac conviene limitar la salida por el coste de la caché KV.
- Evaluación comparativa de cuantizaciones: al estar cuantizado a 3,6 bpw y con resultados medidos frente al base, es útil como referencia para estudiar la degradación de precisión de 16 a 3,6 bits en modelos de 31B.
- Tutoría de problemas de matemáticas y ciencias: los resultados en MATH-500 y GPQA Diamond (80,30 % en modo thinking) lo hacen apto para explicaciones paso a paso en un entorno privado.
- Aplicaciones educativas o de investigación con datos sensibles: la licencia Gemma y la ejecución local permiten procesar información que no debe salir del equipo.
- Prototipos de asistentes multimodales en Apple Silicon: gracias a mlx-lm se puede integrar en scripts y apps nativas con la API de Apple MLX sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos sobre el checkpoint cuantizado reconstruido a BF16 y servido con vLLM (temperatura 0,6, top-p 0,95 salvo que se indique lo contrario):

| Benchmark | Default | Thinking | Notas |
|---|---:|---:|---|
| GPQA Diamond | 134/198 (67,68 %) | 159/198 (80,30 %) | El run default tenía límite de 16.384 tokens |
| AIME 2025 | 20/30 (66,67 %) | 21/30 (70,00 %) | Seis fallos en thinking terminaron exactamente en 30.720 tokens |
| HumanEval | 158/164 (96,34 %) | — | Evaluación completa |
| MMLU-Pro | 120/140 (85,71 %) | — | Muestra de 14 categorías |
| LiveCodeBench v6 | 132/175 (75,43 %) | — | 175 tareas |
| LiveCodeBench v6 (muestra estratificada) | 27/30 (90,00 %) | — | Muestra estratificada |
| IFEval | 457/541 (84,47 %) | — | Verificador local; puede estar inflado |
| MATH-500 | 405/500 (81,00 %) | — | Rescoring heurístico adicional: 459/500 (91,80 %) |

Prueba específica sobre los 16 casos que alcanzaron el límite de 30.720 tokens, resampleados en una H200 con caché KV en FP8, semilla 42:

| Elementos seleccionados | Original | Nueva muestra a 30.720 | Misma muestra a 81.920 |
|---|---:|---:|---:|
| GPQA Diamond | 3/10 | 6/10 | 6/10 |
| AIME 2025 | 0/6 | 0/6 | 0/6 |

El autor indica que los 334.513 tokens adicionales no cambiaron ninguna respuesta parseada, y que las tres mejoras de GPQA ya estaban presentes en el límite corto. No se proporcionan comparativas con otros modelos en la model card.

## Requisitos de hardware

- VRAM/memoria para pesos: 14,17 GiB de pesos cuantizados, incluido el componente de visión.
- Caché KV: a 81.920 tokens, la caché estándar en 16 bits ocupa aproximadamente 7 GiB según el autor (con diez capas globales y cincuenta ventanas deslizantes de 1.024 tokens).
- Mac de 18 GB: cabe en memoria para prompts cortos, pero no con la caché completa a 81.920 tokens; es necesario mantener entradas cortas y vigilar la presión de memoria de macOS.
- Mac de 24 GB: espacio más holgado, pero el autor recomienda igualmente empezar con prompts cortos y controlar la presión de memoria.
- Evaluaciones de referencia: las pruebas de contexto largo en el modo thinking se ejecutaron en una H200, no en Apple Silicon.
- GPU no Apple: no aplica directamente, ya que el checkpoint está en formato MLX; el propio autor lo reconstruyó a BF16 para vLLM como método de evaluación.
- Despliegue: mlx-lm vía `mlx_lm.generate`; vLLM solo tras reconvertir pesos a BF16/FP8. Ollama, llama.cpp y TGI no están documentados para este checkpoint.
- Latencia y throughput: no disponibles para MLX nativo en Mac. En la prueba con vLLM en H200 se generaron respuestas de hasta 81.920 tokens, pero sin cifras de throughput publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Gemma-4-31B-MLX-14G (este) | 31B (recuento no verificado) | Hasta 81.920 tokens en pruebas del autor | HumanEval 96,34 %; GPQA Diamond 80,30 % (thinking) | Gemma | Hugging Face, formato MLX, 48 descargas |
| google/gemma-4-31b-it | 31B (base) | No disponible | No disponible en la información | Gemma | Hugging Face (modelo base oficial) |
| Otras cuantizaciones 4-bit de Gemma-4-31B-it | 31B | No disponible | No disponible | Gemma | No disponible en la información |
| Alternativas de clase 30B en formato MLX | No disponible | No disponible | No disponible | Diversas | No disponible en la información |

La model card no incluye comparativas con otros modelos; la tabla anterior solo recoge lo que se puede inferir de la información proporcionada.

## Limitaciones y advertencias

- Alucinación: como cualquier modelo de 31B, puede generar contenido plausible pero incorrecto, especialmente en razonamiento largo; el autor documenta que seis respuestas de AIME incorrectas alcanzaron exactamente el límite de 30.720 tokens, lo que sugiere que ampliar el presupuesto de salida no siempre corrige el error.
- Sesgos: no hay información sobre sesgos del checkpoint ni del modelo base en la model card.
- Idiomas: no disponibles; no se confirma el soporte multilingüe ni la calidad por idioma.
- Límite de memoria en Mac: el propio autor advierte de que un Mac de 18 GB no puede sostener la caché KV de 16 bits a 81.920 tokens junto con los pesos; en 24 GB hay que vigilar la presión de memoria.
- Evaluaciones indirectas: los resultados publicados se obtuvieron con vLLM sobre pesos reconstruidos a BF16, no con MLX nativo, por lo que no reflejan el rendimiento real de Apple Silicon.
- Metodologías discutibles: el verificador local de IFEval cuenta como aprobadas instrucciones no soportadas, lo que puede inflar la puntuación; la rescoring de MATH-500 simplifica LaTeX y elimina texto antes del último signo igual, y puede aceptar respuestas no equivalentes.
- Cobertura parcial de benchmarks: MMLU-Pro y LiveCodeBench v6 se evaluaron sobre muestras, no sobre el conjunto completo.
- Licencia: Gemma Terms of Use, con condiciones que deben revisarse antes de uso comercial; no es una licencia permisiva tipo MIT o Apache 2.0.
- Madurez del artefacto: 48 descargas y 0 likes, publicado el 24 de diciembre de 2026 y actualizado el 31 de diciembre de 2026; sin garantías de mantenimiento ni de reproducción de los resultados.
- Tool calling y agentes: no documentados, por lo que no deben asumirse en producción sin pruebas propias.
- El recuento de parámetros del repositorio no está verificado; no debe usarse para estimar el tamaño de los pesos ni la VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/nabshah/Gemma-4-31B-MLX-14G
- Modelo base: https://huggingface.co/google/gemma-4-31b-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Repositorio de mlx-lm: https://github.com/ml-explore/mlx-lm
- Resultados de evaluación citados en la model card (rutas relativas al repositorio): ./results/eval_gemma4_31b_v2_THINKING.json, ./results/eval_full_gemma4_31b_vllm.json, ./results/eval_gemma4_31b_vllm.json, ./results/capped_replay_81920.json, ./results/rescore_math500.py
- Gráfica de benchmarks: assets/gemma4_31b_mlx_bench.svg
