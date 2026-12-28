# nabshah/Gemma-4-31B-MLX-14G

## Resumen

Gemma-4-31B-MLX-14G es una cuantización mixta en formato MLX del modelo `google/gemma-4-31b-it`, publicada por el usuario nabshah el 24 de diciembre de 2026. El checkpoint ocupa 14,17 GiB de pesos, componente de visión incluido, y está pensado para ejecutarse en Apple Silicon con `mlx-lm`. El objetivo declarado es permitir la inferencia de un modelo multimodal de 31.000 millones de parámetros en Macs de 18 GB y 24 GB de memoria unificada mediante cuantización de 3 bits con precisión mixta y un promedio de 3,6 bits por peso (bpw).

El modelo es relevante porque combina dos factores poco habituales: una cuantización sub-4-bit con grupo de 64 que preserva el módulo de visión, y una evaluación publicada del checkpoint cuantizado (reconstruido a BF16 para ejecutarlo en vLLM) con resultados medibles en razonamiento, código e instrucciones. Los datos de la model card muestran que la cuantización no degrada de forma severa el rendimiento en codificación y matemáticas, aunque sí acarreta limitaciones de memoria de contexto en Macs pequeños y una falta total de mediciones de rendimiento nativo en Apple Silicon.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) del modelo base Gemma 4; q: grupos de 10 capas globales y 50 ventanas deslizantes de 1.024 tokens segun la model card |
| Parametros totales | 31.000 millones (por nombre del modelo base; recuento de parametros del repo sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 81.920 tokens segun la model card (planificacion de cache como referencia); el limite efectivo depende de la memoria disponible |
| Tipos de cuantizacion | MLX quantization con group size 64, precision mixta, 3-bit / sub-4-bit, ~3,6 bits por peso (bpw) |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors en formato MLX; tamaño del repositorio 15,3 GB |

## Arquitectura y entrenamiento

El checkpoint es una transformación de pesos del modelo `google/gemma-4-31b-it`. La model card describe una estructura de atención híbrida con diez capas de atención global y cincuenta ventanas deslizantes de 1.024 tokens, dato que se usa para calcular la cache de atención a 81.920 tokens (aproximadamente 7 GiB con cache estándar en 16 bits). La cuantización es la implementación estándar de MLX, sin modificaciones personalizadas, aplicada con group size 64 y configuración de precisión mixta que resulta en un promedio de 3,6 bpw. El componente de visión se incluye dentro de los 14,17 GiB de pesos.

No hay información en la model card sobre datos de entrenamiento, número de tokens, composición del dataset ni sobre procesos de RLHF, DPO o instruction tuning: esos detalles corresponden al modelo base y no se reproducen en esta ficha. La innovación técnica del repositorio es exclusivamente la cuantización: 14,17 GiB en lugar de los ~62 GB que ocuparían los pesos en BF16, un factor de compresión de aproximadamente 4,4 veces.

## Capacidades

- Generación de texto multimodal: el pipeline declarado es `image-text-to-text`, por lo que acepta entradas de imagen y texto.
- Razonamiento matemático: AIME 2025 (21/30) y MATH-500 (405/500) evaluados sobre el checkpoint cuantizado.
- Razonamiento científico: GPQA Diamond con 159/198 en modo thinking.
- Generación de código: HumanEval 158/164 y LiveCodeBench v6 con 132/175.
- Seguimiento de instrucciones: IFEval con 457/541 evaluado con verificador local.
- Modo thinking: la evaluación incluye una ejecución "Thinking" con presupuesto de hasta 30.720 tokens por respuesta que mejora GPQA Diamond de 67,68 % a 80,30 %. La model card menciona etiquetas think, pero no detalla el mecanismo de activación.
- Conocimiento general: MMLU-Pro con 120/140 en una muestra estratificada de 14 categorías.
- Capacidades de tool calling, agentes y multi-turno: no se documentan en la información disponible.

## Casos de uso

- **Razonamiento científico offline en portátil Mac:** ejecutar GPQA Diamond con modo thinking en un Mac de 24 GB para preguntas de química, física y biología. Es adecuado porque el checkpointThinking alcanza 80,30 % y se pueda lanzar con `mlx-lm` sin servicios en la nube, aceptando que las respuestas largas truncadas a 30.720 tokens no mejoran con más presupuesto.
- **Asistente de código local en Apple Silicon:** autocompletar y resolver tareas LiveCodeBench o HumanEval en un Mac de 24 GB con `mlx_lm.generate`. El modelo alcanza 96,34 % en HumanEval, aunque la model card no reporta velocidad nativa en Mac, por lo que se debe medir antes de usarlo en producción.
- **Agente de documentos con imagen:** procesar capturas de pantalla, diagramas o páginas escaneadas y extraer texto razonado, gracias al pipeline image-text-to-text y al componente de visión cuantizado. Adecuado en Macs de 18 GB con prompts cortos.
- **Generación de explicaciones técnicas y matemáticas:** resolver problemas de MATH-500 y explicar la fórmula paso a paso. El modelo consigue 81,00 % en la evaluación original; el rescore heurístico (91,80 %) conviene tratarlo con cautela porque acepta respuestas no equivalentes.
- **Evaluación local de instrucciones complejas:** validar prompts IFEval antes de desplegarlos, ya que el modelo alcanza 84,47 % con verificador local. El propio autor advierte que el verificador cuenta como acierto las instrucciones no soportadas, así que el score puede estar inflado.
- **Investigación de cuantización:** reproducir los experimentos del autor comparando presupuestos de salida (16.384 frente a 30.720 frente a 81.920 tokens) y estudiando cómo la cuantización a 3,6 bpw afecta al razonamiento largo. Adecuado para investigadores que necesitan un checkpoint pequeño y reproducible en una sola H200 o en Mac.

## Benchmarks y rendimiento

| Benchmark | Default | Thinking | Alcance |
|---|---:|---:|---|
| GPQA Diamond | 134/198 (67,68 %) | 159/198 (80,30 %) | 198 preguntas |
| AIME 2025 | 20/30 (66,67 %) | 21/30 (70,00 %) | 30 problemas |
| HumanEval | 158/164 (96,34 %) | — | Completo |
| MMLU-Pro | 120/140 (85,71 %) | — | Muestra de 14 categorías |
| LiveCodeBench v6 | 132/175 (75,43 %) | — | 175 tareas |
| IFEval | 457/541 (84,47 %) | — | Verificador local |
| MATH-500 | 405/500 (81,00 %) | — | Evaluación original |
| MATH-500 (rescore) | 459/500 (91,80 %) | — | Heurística de LaTeX |

Los resultados evaluados con temperatura 0,6 y top-p 0,95. Los benchmarks de razonamiento se reconstruyeron en BF16 para vLLM, por lo que miden la fidelidad del checkpoint cuantizado, no la velocidad nativa en MLX. En el experimento de replay con presupuesto de 81.920 tokens, 334.513 tokens extra no cambiaron ninguna respuesta parseada, y las seis respuestas que alcanzaron los 81.920 tokens fueron incorrectas. Las seis respuestas incorrectas de AIME que terminaron exactamente a 30.720 tokens se cuentan como probables truncamientos por límite. No se han publicado comparaciones frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estándar: 14,17 GiB de pesos, más overhead de macOS, buffers de trabajo y cache de atención. No cabe en Macs de 16 GB.
- Mac de 18 GB: riesgo real de memoria insuficiente. La cache estándar a 81.920 tokens supone unos 7 GiB adicionales, por lo que el autor recomienda no ejecutar contexto largo y empezar por prompts cortos.
- Mac de 24 GB: viable con prompts cortos y monitorización de memoria. No se recomienda exceder presupuestos de contexto largos sin vigilancia.
- GPU NVIDIA: el ejemplo de salida larga se ejecutó en una H200; los benchmarks del checkpoint se reejecutaron en vLLM con BF16 y cache KV FP8, también en una H200. No se documenta rendimiento en GPUs de consumo.
- Opciones de despliegue: `mlx-lm` (método oficial del repositorio) y vLLM aplicable tras reconstruir los pesos en BF16. No se confirma soporte de llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible en Mac. El autor indica explícitamente que no tiene mediciones nativas de throughput en Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Pesos | Contexto | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Gemma-4-31B-MLX-14G | 31.000 M | 3-bit MLX, 3,6 bpw | 14,17 GiB | hasta 81.920 tokens | Gemma Terms | Hugging Face, 45 descargas |
| `google/gemma-4-31b-it` | 31.000 M | BF16 original | ~62 GB (estimado) | no disponible en la info | Gemma Terms | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se encontraron en la información proporcionada versiones comparables cuantizadas (GGUF Q4, AWQ, GPTQ) del mismo modelo base, ni alternativas de la misma categoría (multimodales de ~30.000 millones de parámetros) con datos de licencia y contexto verificables. La comparación se limita al modelo base y a la ausencia de referencias externas disponibles.

## Limitaciones y advertencias

- La cuantización a 3,6 bpw introduce pérdida de precisión no cuantificada en la model card; los benchmarks se hicieron sobre pesos reconstruidos en BF16, no sobre la ejecución real en MLX.
- No hay mediciones de velocidad ni latencia nativa en Apple Silicon: el autor lo declara explícitamente.
- La memoria de contexto es el cuello de botella real: la cache estándar a 81.920 tokens ronda los 7 GiB, inviable en Macs de 18 GB y ajustada en 24 GB.
- Los resultados de GPQA Default (16.384 tokens de límite) no son directamente comparables con Thinking (30.720 tokens); la diferencia mezcla calidad y presupuesto de salida.
- El IFEval se evaluó con un verificador local que cuenta instrucciones no soportadas como aprobadas, por lo que el 84,47 % puede estar inflado.
- El rescore de MATH-500 (91,80 %) usa una heurística de LaTeX que puede aceptar respuestas no equivalentes; el 81,00 % original es la cifra conservadora.
- Las seis respuestas AIME que terminaron exactamente a 30.720 tokens son probablemente truncamientos por límite, no errores de razonamiento, pero se cuentan como incorrectas.
- La model card no especifica idiomas soportados; la conversación multilingüe no está garantizada.
- Licencia Gemma Terms of Use: impone condiciones específicas de uso comercial y distribución de derivados, distintas de una licencia Apache o MIT. Revisar antes de un despliegue comercial.
- Riesgo de alucinación no cuantificado; los benchmarks no evalúan atribución de fuentes ni fidelidad a contexto.
- El repositorio tiene 45 descargas y 0 likes: es un artefacto reciente y poco validado por la comunidad. Conviene reproducir los benchmarks antes de confiar en él en producción.

## Enlaces

- Hugging Face: https://huggingface.co/nabshah/Gemma-4-31B-MLX-14G
- Modelo base: https://huggingface.co/google/gemma-4-31b-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Resultados de evaluación del autor: `results/eval_gemma4_31b_vllm.json`, `results/eval_full_gemma4_31b_vllm.json`, `results/eval_gemma4_31b_v2_THINKING.json`, `results/capped_replay_81920.json` y `results/rescore_math500.py` (rutas relativas al repositorio del autor; no se proporcionan URLs absolutas)
