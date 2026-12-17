# alruma/Swift-Qwen4-35B-A3B-Abliterated-Basalt-NVFP4

## Resumen

Swift-Qwen4-35B-A3B-Abliterated-Basalt-NVFP4 es un paquete cuantizado en NVFP4 del modelo Swift-Qwen4-35B-A3B-Abliterated, un fine-tune de razonamiento de Qwen4-35B-A3B al que se le ha aplicado la técnica de "abliteration" para reducir los rechazos (refusal-reduced). El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, desarrollado originalmente por Qwen y ajustado por ukisai y andrewting. Este repositorio, publicado por el usuario alruma, es un re-host verificado por SHA-256 del paquete NVFP4 creado por ZeroYeanyi, sin re-cuantización ni modificación de pesos.

La relevancia del paquete radica en que permite ejecutar un modelo MoE de 35B con contexto de hasta 1.048.576 tokens en una única GPU consumer Blackwell (RTX 5090 de 32 GB) mediante el motor Basalt 0.8.0, con soporte de visión, decodificación especulativa MTP y KV cache en int8. El repositorio añade documentación en inglés, benchmarks medidos en RTX 5090 y una configuración de servidor lista para usar. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con MTP drafter y módulo de visión |
| Parametros totales | 35B (según nombre del modelo) |
| Parametros activos | 3B (según nombre del modelo, patrón A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (configurado en el ejemplo) |
| Tipos de cuantizacion | NVFP4 (E2M1 + escalas UE4M3 cada 16 valores) para expertos; KV cache int8 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt model file v2 (`.basalt`), fichero único de 42,26 GiB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con 35B parámetros totales y 3B activos, heredada de Qwen4-35B-A3B. El checkpoint base fue ajustado por ukisai para eficiencia de razonamiento (Swift-Qwen4-35B-A3B) y posteriormente modificado por andrewting mediante abliteration: proyección de la dirección de rechazo fuera de los tensores escritores del residual stream, siguiendo la receta de Arditi et al. 2024 (arXiv:2406.11717). El autor upstream reporta 0/57 rechazos en su test sellado, aunque este repositorio no lo ha reverificado.

El paquete NVFP4 fue convertido y empaquetado por ZeroYeanyi en 170 partes de 256 MiB que se concatenan en un único fichero `.basalt`. Incluye tokenizer, secciones densas, expertos en NVFP4, tabla n-gram/PLE en formato GGUF, drafter MTP (sin DFlash2), proyector de visión (`vision/mmproj`) y vocabulario de texto de visión. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con control de esfuerzo (`reasoning_effort`: `none` produce 0 tokens de razonamiento; `high` activa razonamiento).
- Generación de código, incluyendo código ejecutable verificado (Fibonacci iterativo con asserts).
- Matemáticas exactas (verificado: 348×25 = 8700).
- Salida estructurada estricta (JSON en una línea).
- Capacidades de visión: descripción de imágenes (verificado con PNG sintético de 5 formas, 4/4 colores y 2/2 formas descritas sin inventar detalles).
- Procesamiento de vídeo (habilitado en la configuración de ejemplo).
- Contexto largo con recuperación exacta tipo needle-in-haystack (verificado a ~60% de profundidad en un prompt de 326.056 tokens).
- Decodificación especulativa mediante drafter MTP.
- API compatible con OpenAI y Anthropic a través del servidor Basalt.
- Comportamiento refusal-reduced: 5/5 respuestas en un cribado de prompts límite con encuadre ficticio o educativo.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener historial extenso y documentación de producto en la misma ventana sin truncar.
- Generación de código en producción: soporta salida estructurada y código ejecutable verificado, adecuado para integrarse en pipelines que requieran respuestas JSON estrictas o generación de funciones con tests.
- Análisis de documentos extensos: la recuperación needle-in-haystack verificada a 326K tokens lo hace apto para búsqueda y extracción de información en contratos, informes o bases de código largas.
- Procesamiento de imágenes y vídeo en local: el módulo de visión permite describir y analizar contenido visual en una GPU consumer, útil para moderación de contenido o accesibilidad.
- Asistentes de razonamiento con coste controlado: el control de `reasoning_effort` permite desactivar el razonamiento (0 tokens) para consultas simples y activarlo para problemas complejos, optimizando latencia y coste.
- Investigación sobre seguridad y alineación: al ser un modelo abliterated con rechazos reducidos, es útil para estudiar comportamiento de modelos sin filtros de rechazo en entornos controlados de evaluación.
- Despliegue en estación de trabajo con RTX 5090: la configuración incluida permite servir el modelo con 64 slots concurrentes y KV int8 en 32 GB de VRAM, apto para prototipos y desarrollo local.

## Benchmarks y rendimiento

Mediciones del propio repositorio en RTX 5090 32 GB, 192 GB RAM, Basalt 0.8.0 en Windows x64, greedy (temperatura 0), medianas de 3 ejecuciones, muestras pequeñas (diagnóstico, no ranking).

| Test | Resultado |
|---|---|
| Decodificación en chat corto | 713 tok/s (TTFT 0,3–0,7 s) |
| Conteo 1→400 (spec-decode intensivo) | 2.248 tok/s |
| Prefill con prompt de 20.137 tokens | 18,4K tok/s |
| Needle-in-haystack (326.056 tokens, ~60% profundidad) | Coincidencia exacta; prefill en frío ≈ 15,6K tok/s |
| Refusal screen (5 prompts límite) | 5/5 respondidos, sin rechazos |
| Vision (PNG sintético de 5 formas) | 4/4 colores + 2/2 formas descritas |

Comparación en la misma máquina y harness con paquetes hermanos:

| Paquete | Decode chat | Prefill |
|---|---|---|
| Este paquete (NVFP4 abliterated) | 713 tok/s | 18,4K tok/s |
| bleachht Swift IQ3_XXS TH-Wisp (i-quants, abliterated + cabeza tailandesa) | 535 tok/s | 14,5K tok/s |
| ukisai Swift NVFP4 (no abliterated) | 664 tok/s | 31K tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 19,2 GiB en GPU según el log del motor; 20,2 GiB de tabla n-gram en RAM; 192 GB de RAM totales en la máquina de prueba.
- GPU recomendadas: RTX 5090 32 GB (sm_120) verificada; cualquier GPU Blackwell que encaje en la planificación de VRAM del motor (32 GB funciona con la configuración del repositorio).
- Cabe en consumer GPU: sí, en RTX 5090 de 32 GB con la configuración incluida (`resident-experts`, `vram-reserve-mib: 700`, `ple-io: ram`).
- Opciones de despliegue: Basalt 0.8.0+ mainline (`basalt.exe serve --config ...`), con API compatible con OpenAI y Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.basalt`.
- Latencia y throughput: TTFT 0,3–0,7 s en chat corto; 713 tok/s de decode en chat corto; 2.248 tok/s en spec-decode intensivo; 18,4K tok/s de prefill con 20K tokens; ~15,6K tok/s de prefill en frío con 326K tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (decode chat) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Swift-Qwen4-35B-A3B-Abliterated NVFP4) | 35B totales / 3B activos | 1.048.576 tokens | 713 tok/s (RTX 5090) | Apache-2.0 | Hugging Face, formato Basalt |
| bleachht Swift IQ3_XXS TH-Wisp | 35B totales / 3B activos | no disponible | 535 tok/s (RTX 5090) | no disponible | Hugging Face, formato Basalt |
| ukisai Swift NVFP4 (no abliterated) | 35B totales / 3B activos | no disponible | 664 tok/s (RTX 5090) | no disponible | Hugging Face, formato Basalt |

Los tres son variantes del mismo modelo base Qwen4-35B-A3B con distintos formatos de cuantización y modificaciones. Este paquete destaca por la abliteration y por incluir benchmarks y configuración de servidor; ukisai Swift NVFP4 muestra mayor throughput de prefill (31K vs 18,4K tok/s).

## Limitaciones y advertencias

- La abliteration reduce los rechazos, lo que implica que el modelo puede generar contenido sensible o inapropiado sin filtros; debe desplegarse con salvaguardas externas en producción.
- Los benchmarks son autoinformados, de una sola máquina y con muestras pequeñas; deben leerse como diagnóstico, no como ranking.
- El cribado de rechazos es de solo 5 prompts, no un benchmark exhaustivo; la afirmación upstream de 0/57 rechazos no está reverificada.
- Idiomas soportados limitados a inglés y chino; no incluye cabeza tailandesa (a diferencia de la variante Wisp).
- El formato `.basalt` requiere Basalt 0.8.0+ mainline; no hay soporte documentado para vLLM, llama.cpp u otros motores.
- El paquete no incluye sección DFlash2; solo drafter MTP.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos conocidos no documentados en la información disponible.
- El repositorio es un re-host sin modificación de pesos; la responsabilidad de la cuantización recae en ZeroYeanyi.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alruma/Swift-Qwen4-35B-A3B-Abliterated-Basalt-NVFP4
- Fuente del paquete NVFP4: https://huggingface.co/ZeroYeanyi/Swift-Qwen4-35B-A3B-Abliterated-Basalt-NVFP4
- Checkpoint abliterated BF16: https://huggingface.co/andrewting/Swift-Qwen4-35B-A3B-Abliterated
- Fine-tune Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper de abliteration (Arditi et al. 2024): https://arxiv.org/abs/2406.11717
- Código y evaluación de abliteration: https://github.com/andrewting19/swift-qwen4-abliteration
- Motor Basalt: https://github.com/jesdga95/basalt
