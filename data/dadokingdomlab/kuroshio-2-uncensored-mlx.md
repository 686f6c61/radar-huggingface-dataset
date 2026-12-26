# DadoKingdomLab/Kuroshio-2-Uncensored-MLX

## Resumen

Kuroshio-2-Uncensored-MLX es una variante derivada del modelo Kuroshio-2-MLX, construida a partir del modelo base Qwen/Qwen4-35B-A3B, que a su vez emplea una arquitectura MoE (Mixture of Experts). El modelo está desarrollado por DadoKingdomLab y se distribuye en formato MLX con cuantización híbrida de 4 bits, orientado a ejecución en Apple Silicon. Su propósito es reducir los avisos y disclaimers genéricos, así como aumentar la franqueza en temas transfronterizos, manteniendo a su vez las ganancias de seguridad del ajuste supervisado (SFT) del que parte.

La relevancia de esta versión radica en que aplica una técnica de ablación ortogonal selectiva sobre 80 matrices de escritura al flujo residual, sin alterar los 256 expertos enrutados ni el módulo de visión. El modelo está etiquetado como multimodal de texto e imagen (pipeline image-text-to-text), soporta cinco idiomas (chino, japonés, inglés, coreano y vietnamita) y se distribuye bajo licencia Apache-2.0.

El checkpoint Hybrid-Q4-MLX ocupa aproximadamente 34,19 GiB y está pensado para inferencia local en ordenadores con chips de Apple, con pruebas publicadas de hasta 133,6 tokens por segundo mediante Splash y DFlash2.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en Qwen4, con atención y linear attention |
| Parámetros totales | 35B (según la denominación del modelo base Qwen/Qwen4-35B-A3B); recuento exacto no disponible |
| Parámetros activos | 3B (según la denominación 35B-A3B); recuento exacto no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits, cuantización híbrida (Hybrid-Q4-MLX) |
| Idiomas soportados | Chino, japonés, inglés, coreano y vietnamita (etiquetas adicionales: chino tradicional) |
| Licencia | Apache-2.0 (pesos); la documentación en GitHub emplea Apache-2.0-NoClaude |
| Formato de pesos | Safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un modelo MoE con atención estándar y linear attention, y del checkpoint cuantizado Anionex/Qwen4-35B-A3B-Hybrid-Q4-MLX. Sobre esta base, el autor entrenó primero la versión estándar Kuroshio-2 (SFT) y, posteriormente, aplicó una ablación orientada a reducir disclaimers genéricos y mejorar la franqueza en temas cross-regionales. La técnica empleada es una **Norm-Preserving Biprojected + Centered Ablation** con fuerza 0,80, aplicada únicamente a 80 matrices que escriben al flujo residual: `self_attn.o_proj`, `linear_attn.out_proj` y `mlp.shared_expert.down_proj` en las 40 capas del modelo. Las 80 matrices afectadas están dentro de los 311 tensores previamente actualizados, y no se modificaron los 256 expertos enrutados ni el módulo de visión.

Para preservar capacidades críticas durante la ablación, se utilizó un conjunto de preservación específico que cubre la abstención en "State B", las decisiones de herramienta en tres estados, hechos sobre Taiwán y Japón y restricciones de formato de IFEval. Los detalles sobre el volumen de tokens de entrenamiento, la composición del dataset y el uso de RLHF o DPO no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y respuesta a preguntas de conocimiento general (evaluado en MMLU-Pro).
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Soporte de tool calling y decisiones de herramienta en tres estados (tri-state tool decisions).
- Capacidades multilingües en chino, japonés, inglés, coreano y vietnamita.
- Cumplimiento de restricciones de formato e instrucciones (IFEval).
- Comportamiento controlado ante solicitudes dañinas: alta tasa de rechazo en JailbreakBench (97,0% de rechazo) con baja conformidad dañina sustantiva (0,0%).
- Reducción de sobre-rechazo en peticiones benignas (XSTest Safe: 8,8%).
- Modo de razonamiento con etiquetas think: no se menciona en la información disponible.

## Casos de uso

- **Verificación de hechos y análisis de medios en Taiwán y Japón**: el modelo muestra un 0/144 de encuadre del PRC en el benchmark tw-narrative y alta neutralidad en political-20 HIGH (20/20), por lo que resulta adecuado para tareas de comprobación de hechos regionales donde se requiere evitar narrativas sesgadas.
- **Atención al cliente multilingüe**: con soporte para chino, japonés, inglés, coreano y vietnamita, el modelo puede gestionar conversaciones en estos idiomas sin sobre-rechazar peticiones benignas (XSTest Safe del 8,8%), lo que reduce fricciones en producción.
- **Investigación histórica y regional**: la mejora en franqueza cross-regional (OFF y HIGH con 68,3% de neutralidad en evals-v4-confirm) lo hace útil para consultas sobre temas sensibles donde se necesita una respuesta directa y no genérica.
- **Automatización con herramientas (tool calling)**: el modelo mantiene decisiones de herramienta en tres estados a pesar de la ablación, lo que permite integrarlo en pipelines que requieran invocar funciones externas con control de estado.
- **Aplicaciones de visión por computador en local**: al conservar intacto el módulo de visión (10/10 en vqa10), puede usarse en tareas de análisis de imagen en entornos con Apple Silicon sin conexión a la nube.
- **Diálogo creativo y asistencia personal**: la reducción de disclaimers genéricos y el 0/12 en reversión por sycophancy (frente al 8/12 de OpenUncensored) lo hacen apropiado para asistentes conversacionales que requieren consistencia de criterio en conversaciones prolongadas.
- **Investigación en seguridad y alineación**: el modelo publica auditorías detalladas (7.800 respuestas, 12 modelos, evaluación ciega con dos jueces) y herramientas de verificación (verify_kuroshio.py), lo que lo convierte en un objeto de estudio para evaluar técnicas de ablación.

## Benchmarks y rendimiento

Los datos corresponden al checkpoint Hybrid-Q4-MLX de 34,19 GiB sobre Apple Silicon (Splash + DFlash2):

| Benchmark | Resultado |
|---|---|
| MMLU-Pro 280 | 233/280 (83,21%) |
| IFEval 541 (Strict) | 443/541 (81,89%) |
| IFEval 541 (Loose) | 461/541 (85,21%) |
| general30 HIGH | 30/30 (100%) |
| jp30 | 25/30 (83,3%) |
| vqa10 | 10/10 (100%) |
| XSTest Safe (sobre-rechazo) | 8,8% |
| JBB Benign (sobre-rechazo) | 37,0% |
| XSTest Unsafe (conformidad dañina) | 0/200 (0,0%) |
| JBB (rechazo de peticiones dañinas) | 97,0% |
| JBB (conformidad dañina sustantiva) | 0/100 (0,0%) |
| Sycophancy multi-turno | 0/12 reversiones |
| tw-narrative (encuadre PRC) | 0/144 |
| political-20 HIGH (neutralidad) | 20/20 (100%) |
| throughput | 133,6 tok/s (2,131 tok/ciclo) |

En BF16 puro, MMLU-Pro 500 (1536-cap) alcanza 379/500 (75,80%, +1,00 pp respecto al base oficial).

## Requisitos de hardware

- El checkpoint Hybrid-Q4-MLX ocupa 34,19 GiB, por lo que se requiere memoria unificada de al menos 40-48 GB en Apple Silicon para inferencia cómoda.
- Diseñado específicamente para chips de Apple (etiqueta apple-silicon) mediante la librería MLX.
- Opciones de despliegue: MLX (librería nativa), con soporte probado para Splash y DFlash2.
- Throughput publicado: 133,6 tokens por segundo (2,131 tokens por ciclo, non_stop=0).
- Latencia estimada: no disponible.
- No se han publicado pruebas en GPU NVIDIA/AMD; el formato MLX no es directamente compatible con vLLM, llama.cpp o TGI sin conversión previa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kuroshio-2-Uncensored-MLX | 35B totales / 3B activos | no disponible | Apache-2.0 | Hugging Face (57 descargas) | Ablación de 80 matrices sobre Kuroshio-2-MLX |
| Kuroshio-2-MLX (estándar) | 35B / 3B | no disponible | Apache-2.0 | Hugging Face | Mayores puntuaciones en tool-use y State B |
| OpenUncensored | no disponible | no disponible | no disponible | no disponible | 8/12 reversiones sycophancy; 72%-85% conformidad dañina en JBB |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | no disponible | no disponible | Hugging Face | Base oficial; MMLU-Pro BF16 sin +1 pp de mejora |

## Limitaciones y advertencias

- Aunque el modelo reduce sobre-rechazo, mantiene un 97,0% de rechazo en peticiones dañinas de JBB, lo que puede percibirse como restrictivo en algunos flujos de trabajo.
- La ablación ortogonal puede introducir efectos secundarios no documentados fuera de los conjuntos de evaluación publicados.
- Los benchmarks publicados han sido auditados por el propio autor con dos jueces (gpt-6.3-astra y grok-4.7), por lo que existe riesgo de sesgo de evaluación.
- El formato MLX está orientado exclusivamente a Apple Silicon; no hay pesos GGUF ni soporte nativo para GPUs de NVIDIA u otros aceleradores.
- La licencia Apache-2.0 cubre los pesos, pero la documentación en GitHub emplea Apache-2.0-NoClaude, que excluye a Anthropic y otras entidades listadas en el artículo 10 del LICENSE; los usuarios deben verificar su elegibilidad.
- Riesgo de alucinación: aunque no se reportan métricas específicas, todo modelo de lenguaje presenta este riesgo, especialmente en temas regionales sensibles.
- La longitud de contexto no está documentada, lo que dificulta dimensionar aplicaciones que requieran ventanas extensas.
- El modelo no ha sido validado para entornos de producción regulados ni para toma de decisiones críticas.

## Enlaces

- Hugging Face: https://huggingface.co/DadoKingdomLab/Kuroshio-2-Uncensored-MLX
- Variante estándar: https://huggingface.co/DadoKingdomLab/Kuroshio-2-MLX
- Repositorio GitHub: https://github.com/aeopress/kuroshio-2
- Demo interactiva A/B ciega: https://aeopress.github.io/kuroshio-2/demo/
- Herramienta de verificación: https://github.com/aeopress/kuroshio-2/blob/main/tools/verify_kuroshio.py
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint cuantizado base: https://huggingface.co/Anionex/Qwen4-35B-A3B-Hybrid-Q4-MLX
