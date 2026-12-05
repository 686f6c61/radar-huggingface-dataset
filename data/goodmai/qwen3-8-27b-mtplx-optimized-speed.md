# goodmai/Qwen3.8-27B-MTPLX-Optimized-Speed

## Resumen

Qwen3.8-27B-MTPLX-Optimized-Speed es un empaquetado cuantizado en 4 bits dinámicos del modelo Qwen3.8-27B de Alibaba, publicado por el usuario goodmai y orientado específicamente a la inferencia local acelerada en Apple Silicon mediante MTPLX, un runtime nativo para macOS que implementa decodificación especulativa por predicción multi-token (MTP). El modelo conserva el cabezal MTP nativo del checkpoint original, lo que permite al runtime generar varios tokens candidatos por paso y verificarlos en una sola pasada, manteniendo la distribución de salida del modelo base.

El artefacto pesa 20,4 GB en descarga y requiere 23,6 GB de memoria unificada en pico, por lo que está pensado para Macs con 32 GB o más (36 GB para la variante de 8 bits). La ventana de contexto es de 262.144 tokens y el modelo está etiquetado para generación de texto, conversación y tareas de programación. La licencia es Apache 2.0, heredada del modelo base.

Su relevancia actual radica en que demuestra una vía práctica para ejecutar un modelo de 27.000 millones de parámetros en hardware de consumo Apple con velocidades de decodificación de entre 55 y 88 tokens por segundo, algo que con decodificación estándar sería considerablemente más lento. Es un artefacto de despliegue, no un modelo entrenado desde cero: no introduce nuevos pesos, sino una política de cuantización y un formato optimizado para un runtime concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabezal MTP nativo (base Qwen3.8-27B); runtime MTPLX con decodificación especulativa multi-token |
| Parametros totales | 27.356.723.952 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 4 bits dinámicos (grupos de 32 pesos) con capas selectivas en 8 y 16 bits; variante Optimized Quality en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado MLX para MTPLX) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-27B, un transformer denso de 27.356 millones de parámetros con un cabezal de predicción multi-token (MTP) integrado, que el runtime MTPLX aprovecha para decodificación especulativa: el cabezal redacta varios tokens por adelantado y el modelo principal los verifica en una sola pasada. Según la model card, esto produce de dos a tres veces la velocidad de la decodificación simple y es exacto a cualquier temperatura, con profundidad MTP de 3 y una tasa de aceptación de borradores por profundidad de 0,95, 0,88 y 0,80 en tareas de código, con un coste de verificación de 50 a 53 ms por ronda.

El empaquetado no reentrena ni ajusta el modelo: aplica una cuantización dinámica de 4 bits con grupos de 32 pesos en el grueso de la red, mantiene en 8 bits las partes más sensibles (embeddings, cabezal de salida, las 48 proyecciones de salida GDN y los últimos 8 bloques MLP) y preserva en 16 bits los núcleos de convolución GDN, los parámetros de estado recurrente, todas las normas y el cabezal MTP completo. Frente al checkpoint original en bf16, la divergencia KL medida en la batería de código del autor es de 0,0220, y la concordancia top-1 es del 96,0 % sobre 2.389 posiciones de código, prosa, JSON y un aviso multilingüe; la variante de 8 bits alcanza 99,3 % y KL 0,0005. No se detalla en la información disponible la composición del dataset de entrenamiento original ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno con ventana de 262.144 tokens.
- Razonamiento con niveles de esfuerzo configurables (la model card menciona modos medium y xhigh, con respuestas de 20.000 a 28.000 tokens en razonamiento largo).
- Programación: el autor lo recomienda explícitamente para tareas de código en Macs modernas, con integración mencionada para opencode y claude-code.
- Decodificación especulativa multi-token con exactitud declarada a cualquier temperatura (verificada a temperature 1, top-p 0,95, top-k 20).
- Ejecución local nativa en Apple Silicon sin Python, mediante la app y la CLI de Basalt o el servidor `mtplx serve`.
- Servidor REST para integración con herramientas externas (`basalt serve --model ... --rest`).
- Capacidades multilingües: no disponible en detalle; la evaluación de calidad incluye un aviso multilingüe pero no se enumeran idiomas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de programación en local: con 58,7 tok/s en tareas de código de razonamiento medio en un M5 Max, el modelo puede sostener sesiones interactivas de autocompletado, refactorización y explicación de código sin enviar el código a la nube, lo que resulta adecuado para repositorios con requisitos de confidencialidad.
- Agentes de código integrados en terminal: la model card menciona compatibilidad con opencode y claude-code, de modo que puede actuar como backend local de un agente que lee archivos, propone parches y ejecuta comandos en el propio Mac.
- Razonamiento largo sobre documentación: con 262.144 tokens de contexto y velocidades de 35 a 37 tok/s en respuestas de 20.000 a 28.000 tokens, sirve para analizar bases de código extensas o expedientes completos en una sola sesión.
- Prototipado offline en portátil: al requerir solo 23,6 GB de memoria unificada y no necesitar Python, permite trabajar en un MacBook Pro sin conexión con un servidor REST local que otras herramientas consumen.
- Generación y reescritura de documentos técnicos: la prueba de calidad del pack cubre prosa y JSON, y la velocidad de 64,3 tok/s en respuestas de chat de 3.000 tokens lo hace viable para redacción asistida por lotes.
- Evaluación de cuantizaciones: al publicar métricas de KL y concordancia top-1 frente al bf16, el artefacto sirve como referencia para comparar políticas de cuantización en pipelines de investigación sobre eficiencia de inferencia.
- Servicio local para equipos pequeños: un Mac Studio con 32 GB o más puede exponer el modelo vía REST como endpoint compartido en una red interna, con coste energético y de hardware muy inferior al de GPUs dedicadas.

## Benchmarks y rendimiento

Rendimiento medido por el autor en un MacBook Pro M5 Max con ventiladores al máximo, un solo flujo y muestreo oficial de Qwen 3.8 (temperature 1,0, top-p 0,95, top-k 20):

| Ejecucion | tok/s |
|---|---|
| Optimized Speed reescribiendo un archivo, ajustes de stock (MTPLX 2.10.0) | 87,6 |
| Bare Speed en tarea de código nueva con muestreo oficial (MTPLX 2.7.0) | 65,2 |
| Optimized Speed en respuesta de chat de 3.000 tokens (MTPLX 2.10.0) | 64,3 |
| Récord de 27B en generación nueva: Qwen 3.6 27B Optimized Speed, bench de 192 tokens (2 de julio de 2026) | 81,74 |
| Tarea de código, razonamiento medio, `mtplx serve` | 58,7 |
| Misma tarea en la app de Mac de MTPLX | 55,5 |
| Razonamiento largo en xhigh, respuestas de 28.000 y 20.000 tokens | 35,1 y 37,3 |

Comparativas del mismo autor en la misma noche y tarea: Qwen 3.6 27B Optimized Speed V2 alcanzó 59,9 a 60,1 tok/s, oMLX 0.5.7 con su propio cuantizado MTP de Qwen 3.8 en 4 bits llegó a 63,3 tok/s y MTPLX Bare Speed a 65,2 tok/s.

Calidad del pack frente al checkpoint bf16 de Qwen3.8-27B, evaluada con teacher forcing sobre 2.389 posiciones:

| Variante | Concordancia top-1 | KL |
|---|---|---|
| Optimized Speed (4 bits dinámicos) | 96,0 % | 0,012 |
| Optimized Quality (8 bits dinámicos) | 99,3 % | 0,0005 |
| Bare Speed (4 bits planos, referencia) | no disponible | 0,0220 (frente a bf16 en batería de código) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria unificada: 32 GB o más para la variante de 4 bits (pico medido de 23,6 GB); 36 GB para Optimized Quality de 8 bits.
- Hardware compatible: Macs con Apple Silicon de M1 a M5, incluyendo MacBook Pro, MacBook Air, Mac mini y Mac Studio.
- GPU dedicadas: no aplica; el artefacto está empaquetado para MLX y Apple Silicon, no para CUDA.
- Despliegue: runtime MTPLX (`mtplx serve`), app y CLI de Basalt v0.11.0 (macOS 27+, Swift 6.4, sin Python) y servidor REST con `basalt serve --rest`.
- Alternativas como vLLM, llama.cpp, Ollama o TGI: no disponibles para este formato; la model card compara MTPLX con mlx-serve, oMLX, LM Studio y Ollama en páginas separadas.
- Latencia y throughput: 55,5 a 87,6 tok/s en generación según tarea y modo; 35,1 a 37,3 tok/s en razonamiento largo; coste de verificación de 50 a 53 ms por ronda especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-MTPLX-Optimized-Speed (este) | 27,36 B | 262.144 | 58,7 tok/s en código; 96,0 % top-1 y KL 0,012 frente a bf16 | Apache 2.0 | Hugging Face, runtime MTPLX y Basalt |
| Qwen3.8-27B-MTPLX-Bare Speed | 27,36 B (4 bits planos) | 262.144 | 65,2 tok/s en código; KL 0,0220 en batería de código | Apache 2.0 | Hugging Face |
| Qwen3.6 27B Optimized Speed V2 | no disponible | no disponible | 59,9 a 60,1 tok/s en la misma tarea | no disponible | Hugging Face |
| oMLX 0.5.7 con cuantizado MTP de Qwen 3.8 en 4 bits | 27,36 B (aprox.) | no disponible | 63,3 tok/s en la misma tarea | no disponible | runtime oMLX |

La comparación se limita a velocidades de decodificación y calidad de cuantización publicadas por el autor; no hay datos de benchmarks de conocimiento o razonamiento que permitan comparar capacidad intrínseca entre estos artefactos.

## Limitaciones y advertencias

- Artefacto de cuantización, no un modelo nuevo: la calidad está acotada por el checkpoint Qwen3.8-27B y por la pérdida de la cuantización de 4 bits (96,0 % de concordancia top-1, KL 0,012 frente a bf16).
- Dependencia de plataforma: solo funciona en Apple Silicon con el runtime MTPLX o Basalt; no es utilizable en GPUs NVIDIA ni en entornos Linux con CUDA.
- Requisito de memoria elevado para hardware de consumo: 23,6 GB en pico impiden su uso en Macs de 16 GB.
- Las cifras de velocidad proceden del autor y de un único equipo (MacBook Pro M5 Max); el rendimiento en M1, M2 o M3 será sustancialmente menor y no se publican datos para esos chips.
- Riesgo de alucinación: no se documentan evaluaciones de veracidad ni de sesgos en la información disponible.
- Idiomas soportados no especificados; la evaluación multilingüe se limita a un aviso sin detallar cobertura.
- Soporte de tool calling y de agentes multi-paso no confirmado en la documentación del artefacto.
- La licencia Apache 2.0 se hereda del modelo base, pero el uso comercial del runtime MTPLX y de Basalt puede estar sujeto a condiciones propias que no se detallan.
- El repositorio tiene 185 descargas y 0 likes en el momento de la consulta, con publicación en noviembre de 2026; se trata de un artefacto reciente y con validación externa limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodmai/Qwen3.8-27B-MTPLX-Optimized-Speed
- Modelo upstream citado: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Optimized-Speed
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Sitio de MTPLX: https://mtplx.com
- Benchmarks de MTPLX: https://mtplx.com/benchmarks/
- Notas de la versión MTPLX 2.11.3: https://mtplx.com/releases/2.11.3/
- Guía para ejecutar Qwen 3.8 27B en un Mac: https://mtplx.com/models/qwen3.8-27b/
- Comparativa MTPLX vs mlx-serve: https://mtplx.com/compare/mtplx-vs-mlx-serve/
- Comparativa MTPLX vs oMLX: https://mtplx.com/compare/mtplx-vs-omlx/
- Comparativa MTPLX vs LM Studio: https://mtplx.com/compare/mtplx-vs-lm-studio/
- Comparativa MTPLX vs Ollama: https://mtplx.com/compare/mtplx-vs-ollama/
- Repositorio de Basalt: https://github.com/goodmai/basalt
- Versión Basalt v0.11.0: https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Sitio de Basalt: https://bas-alt.vercel.app
- Lanzador Basalt en Hugging Face Spaces: https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2FQwen3.8-27B-MTPLX-Optimized-Speed&role=chat
