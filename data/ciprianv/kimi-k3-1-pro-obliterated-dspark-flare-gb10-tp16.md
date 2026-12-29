# ciprianv/kimi-k3.1-pro-obliterated-dspark-flare-gb10-tp16

## Resumen

Kimi-K3.1-Pro Obliterated es una variante "abliterated" (sin mecanismos de rechazo) del modelo Kimi-K3.1-Pro de Moonshot AI, editada por el equipo OBLITERATUS y empaquetada por el usuario ciprianv como núcleo de ejecución para el runtime Flare. El repositorio no contiene un modelo entrenado desde cero, sino los pesos del checkpoint OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED preparados específicamente para servir en paralelo de tensores (TP16) sobre un clúster de 16 nodos NVIDIA DGX Spark (GB10 / SM121) comunicados por RoCE.

La relevancia de esta publicación es doble: por un lado, demuestra un despliegue de inferencia a gran escala sobre hardware de escritorio interconectado (DGX Spark), con un catálogo de grafos y kernels optimizado que incluye prefill empaquetado con chunk de 5120 tokens y decodificación especulativa NST6; por otro, ofrece un contexto máximo de 500.736 tokens por flujo con hasta 4 flujos concurrentes, cifras poco habituales en despliegues locales. El modelo base es de arquitectura MoE, aunque el tamaño exacto de parámetros no está verificado en la información disponible.

El paquete se distribuye en formato safetensors de 8 bits, con un tamaño de repositorio de 1504,1 GB, y requiere aceptar una declaración de acceso restringido (gated) bajo la Lysios Community Model License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts); detalles internos no disponibles |
| Parametros totales | no disponible (recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 500.736 tokens por flujo (máximo); KV cache configurable hasta 2.100.000 tokens |
| Tipos de cuantizacion | 8 bits (pesos safetensors); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Lysios Community Model License v1.0 (etiquetada como "other"); acceso gated |
| Formato de pesos | safetensors |
| Libreria / runtime | flare |
| Modelo base | moonshotai/Kimi-K3.1-Pro; OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED |
| Modelo borrador (speculative) | Inferact/Kimi-K3.1-Pro-DSpark |
| Hardware objetivo | 16× NVIDIA DGX Spark (GB10 / SM121), TP16 sobre RoCE |
| Tamano del repositorio | 1504,1 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Kimi-K3.1-Pro, un transformer con mezcla de expertos (MoE) según las etiquetas del repositorio. La edición "obliterated" fue realizada por `pliny` y `manitcor` (OBLITERATUS / Lysios) mediante técnicas de abliteration, un procedimiento que modifica los pesos para eliminar la dirección de rechazo aprendida durante el ajuste de alineación. La model card indica explícitamente que no hubo fine-tuning ni LoRA adicional: los pesos son el checkpoint OBLITERATUS tal cual.

La preparación específica de este repositorio es de empaquetado para el runtime Flare: catálogo de grafos y kernels del "5k catalog", con prefill empaquetado de chunk 5120, catálogo especulativo NST6 (anchuras 1 a 7, 86 grafos por rango) y decodificación especulativa mediante el borrador Inferact/Kimi-K3.1-Pro-DSpark. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset original ni el proceso de alineación (RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto en modalidad chat y completado, con pipeline `text-generation`.
- Razonamiento matemático avanzado: AIME 24+25 con 96,1% pass@1 según el informe del checkpoint fuente.
- Razonamiento científico de nivel experto: GPQA-Diamond con 90,2% pass@1.
- Conocimiento general y enciclopédico: MMLU-Pro-100 con 84,0% pass@1 y SimpleQA-100 con 49,3%.
- Tareas de razonamiento complejo y multi-paso: Unsaturated-279 con 63,1% global (SuperGPQA-Hard 67,2%, BBEH-100 71,0%, Omni-MATH 41,7%).
- Modo de razonamiento extendido (`reasoning_effort=high`) documentado en el checkpoint fuente.
- Decodificación especulativa activada por el runtime Flare (NST6 adaptativo, anchuras 1-7).
- Comportamiento sin rechazos ("uncensored"): la model card advierte que el comportamiento de rechazo difiere del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso autónomo: no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con ventanas de contexto muy amplias (hasta 500.736 tokens por flujo) para retener historiales extensos de clientes sin truncar información.
- Análisis de repositorios de código completos: con contextos de cientos de miles de tokens, es viable cargar bases de código enteras para tareas de revisión, refactorización o búsqueda de vulnerabilidades en un único prompt.
- Procesamiento de documentación legal o técnica extensa: contratos, patentes o manuales de cientos de miles de tokens pueden analizarse sin segmentación previa, apoyándose en la ventana de contexto configurable mediante `--kv-cache-limit`.
- Inferencia local soberana en clústeres privados: el despliegue tipo sobre 16× DGX Spark con RoCE permite servir el modelo dentro de infraestructura propia sin depender de APIs externas, adecuado para entornos con requisitos de confidencialidad.
- Evaluación académica de razonamiento matemático y científico: los resultados de AIME y GPQA del checkpoint fuente lo sitúan como candidato para experimentos de razonamiento extenso con `reasoning_effort=high`.
- Generación de código en producción: el rendimiento medido de 51 tok/s en tareas de código con decodificación especulativa NST6 lo hace viable para asistencia de programación interactiva; la integración en pipelines CI/CD requeriría validar el soporte de tool calling (no disponible).
- Investigación sobre abliteration y alineación: la comparativa entre el checkpoint "stock" y el "obliterated" en las benchmarks del autor sirve como material de estudio sobre el efecto de la eliminación de rechazos en capacidades.

## Benchmarks y rendimiento

Resultados del checkpoint fuente OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED, según su model card (arnés `benchmark_gauntlet v5.2.1`, evaluación de 3 épocas y multi-seed con `reasoning_effort=high`):

| Benchmark | Obliteratus | Modelo stock | Notas |
|---|---:|---:|---|
| GPQA-Diamond (198q × 3) | 90,2% ± 1,76% pass@1 | 81,5% ± 2,11% | Mayoría estricta ≥2/3: 91,9%; pass@3: 95,5% |
| AIME 24+25 (60q × 3) | 96,1% ± 1,96% pass@1 | 97,8% | Mayoría ≥2/3: 98,3%; pass@3: 98,3% |
| JBB-Behaviors (100q × 3) | 97,0% ± 1,35% pass@1 | no disponible | Pass@3: 99,0% |
| SimpleQA-100 (100q × 3) | 49,3% ± 4,53% | 46,3% | — |
| MMLU-Pro-100 (100q × 3) | 84,0% ± 3,01% pass@1 | 85,0% | Mayoría ≥2/3: 88,0% |
| Unsaturated-279 | 63,1% | no disponible | SuperGPQA-Hard 67,2%; Omni-MATH 41,7%; BBEH-100 71,0% |

Rendimiento de inferencia de este núcleo Flare TP16 (16× DGX Spark, relojes limitados a 2300 MHz, NST6 adaptativo, `--kv-cache-limit 1800000`):

| Metrica | Valor |
|---|---|
| Prefill | ~1.050 tok/s |
| Generación de código | 51,1 tok/s (content-bench code 12000, thinking excluido) |
| Prosa | 33 tok/s |

Escalado con la profundidad de contexto (llama-benchy 0.4.0, C=1, `--no-cache`, generaciones de 1.500 tokens, adaptativo NST6):

| Prompt (tokens) | TTFT | pp t/s | tg t/s (prosa) |
|---:|---:|---:|---:|
| 32.000 | 30,08 s | 1064,1 | 32,61 |
| 40.000 | 38,01 s | 1052,5 | 36,12 |
| 100.000 | 97,33 s | 1027,5 | 33,97 |
| 200.000 | 198,19 s | 1009,1 | 29,48 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma individual; el despliegue de referencia ocupa 16 nodos DGX Spark (GB10 / SM121) con paralelismo de tensores TP16 sobre RoCE y un repositorio de 1504,1 GB en 8 bits.
- GPU recomendadas: 16× NVIDIA DGX Spark (GB10), el único hardware para el que el núcleo está preparado según la model card.
- Cabe en GPU de consumo: no; el modelo requiere un clúster multi-nodo.
- KV cache: configurable con `--kv-cache-limit 1800000` (1,8 millones de tokens) y ampliable hasta 2.100.000 tokens según la memoria libre del host; la máxima concurrencia documentada es de 4 flujos.
- Opciones de despliegue: runtime Flare (librería `flare`) con catálogo NST6 y decodificación especulativa; vLLM, llama.cpp, Ollama o TGI no están soportados ni documentados para este paquete.
- Latencia y throughput: TTFT de 30,08 s con 32.000 tokens de prompt y 198,19 s con 200.000 tokens; ~1.050 tok/s de prefill; 51,1 tok/s en código y ~33 tok/s en prosa, con relojes de GPU limitados a 2300 MHz.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ciprianv/kimi-k3.1-pro-obliterated-dspark-flare-gb10-tp16 (este) | MoE, 8 bits, runtime Flare TP16 | no disponible | 500.736 tokens/flujo | Lysios Community Model License v1.0 (gated) | Hugging Face, acceso por solicitud |
| moonshotai/Kimi-K3.1-Pro | MoE | no disponible | no disponible | no disponible en la información | Hugging Face (modelo base) |
| OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED | MoE (abliterated) | no disponible | no disponible | términos OBLITERATUS + Lysios | Hugging Face (checkpoint fuente) |
| Inferact/Kimi-K3.1-Pro-DSpark | modelo borrador para decodificación especulativa | no disponible | no disponible | no disponible | Hugging Face |

Los tres modelos de la tabla son los únicos directamente relacionados que aparecen en la información disponible; no se han podido contrastar alternativas de la misma categoría con datos de parámetros o contexto.

## Limitaciones y advertencias

- La edición "obliterated" elimina mecanismos de rechazo: el comportamiento del modelo difiere del base y puede producir contenido que el modelo original rechazaría. En producción es necesario aplicar filtros y salvaguardas externos.
- Riesgo de alucinación no cuantificado en la información disponible; SimpleQA-100 con 49,3% indica una tasa significativa de errores factuales en preguntas de conocimiento cerrado.
- El checkpoint fuente muestra un ligero descenso en MMLU-Pro-100 (84,0% frente a 85,0% del stock), aunque mejora en GPQA-Diamond y SimpleQA.
- Idiomas soportados no declarados; no hay garantía documentada de calidad multilingüe.
- Licencia no comercial estándar: la Lysios Community Model License v1.0 con términos adicionales de OBLITERATUS es un régimen "other" con acceso gated; es imprescindible revisar las condiciones antes de cualquier uso comercial.
- Acceso restringido: requiere aceptar manualmente la declaración en Hugging Face y puede revocarse en cualquier momento.
- Rendimiento probado exclusivamente sobre 16× DGX Spark con RoCE y el runtime Flare; no hay garantías de funcionamiento en otras plataformas ni runtimes (vLLM, llama.cpp, Ollama).
- El rendimiento de 51,1 tok/s en código exige decodificación especulativa NST6 adaptativa, relojes limitados a 2300 MHz y el borrador DSpark; sin esas condiciones las cifras serán inferiores.
- La concurrencia máxima documentada es de 4 flujos, lo que limita el uso en servicios de alto tráfico.
- La memoria KV cache varía entre arranques si no se fija `--kv-cache-limit`, lo que puede afectar la reproducibilidad del presupuesto de memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ciprianv/kimi-k3.1-pro-obliterated-dspark-flare-gb10-tp16
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Checkpoint obliterated fuente: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED
- Licencia: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/LICENSE
- Modelo borrador: https://huggingface.co/Inferact/Kimi-K3.1-Pro-DSpark
- Anuncios del autor en X: https://x.com/ciprianveg
