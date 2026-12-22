# hletrd/Qwen3.5-4B-Uncensored-MLX-8bit

## Resumen

Qwen3.5-4B-Uncensored-MLX-8bit es una cuantizacion MLX de 8 bits de Qwen/Qwen3.5-4B, publicada por el usuario hletrd, en la que se ha aplicado una tecnica de "abliteration" para eliminar la direccion de rechazo (refusal direction) en las capas 6 a 27. El resultado es un modelo de 4.000 millones de parametros, multimodal (image-text-to-text), con licencia Apache 2.0 y pesos en formato MLX safetensors, orientado a ejecucion local en hardware Apple Silicon mediante la libreria `mlx-lm`.

La relevancia de esta variante radica en que consigue reducir la tasa de rechazo en HarmBench-200 del 96,0% al 0,0% manteniendo practicamente intactas las capacidades del modelo base: las perdidas en MMLU, GSM8K, ARC-Challenge, HellaSwag e IFEval son inferiores a 1,5 puntos porcentuales. Esto la hace interesante para desarrolladores que necesiten un modelo pequeno, multimodal y sin filtros de rechazo en flujos de trabajo locales sobre Mac.

El modelo esta pensado para inferencia en Apple Silicon (MLX) y no para despliegue en GPUs NVIDIA, ya que el formato de pesos es especifico de MLX. Su tamano de repositorio es de 4,5 GB, coherente con una cuantizacion de 8 bits de un modelo de 4B parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5-4B |
| Parametros totales | 4B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo es un finetune (abliterated) de Qwen/Qwen3.5-4B, un transformer multimodal de 4.000 millones de parametros que acepta entrada de imagen y texto. La modificacion consiste en la eliminacion de la direccion de rechazo por capas, aplicada en las capas 6 a 27 con una escala de 0,9 y sobre 44 tensores, segun la model card. No se ha realizado un reentrenamiento completo: se trata de una intervencion quirurgica sobre los pesos del modelo base seguida de una cuantizacion a 8 bits en formato MLX.

No se dispone de informacion sobre el dataset de entrenamiento original de Qwen3.5-4B, el numero de tokens, ni sobre si hubo RLHF o DPO. La model card no detalla innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La cuantizacion MLX de 8 bits reduce el tamano del repositorio a 4,5 GB y mantiene una divergencia KL media de 0,0025 frente al BF16 original en WikiText-2, con una tasa de acuerdo top-1 del 97,26%.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Procesamiento multimodal image-text-to-text (entrada de imagen y texto).
- Razonamiento matematico (GSM8K 5-shot: 80,06% estricto / 81,43% flexible).
- Comprension lectora y conocimiento general (MMLU 5-shot: 69,41%).
- Seguimiento de instrucciones (IFEval 0-shot: 81,52% prompt strict / 86,81% inst strict).
- Razonamiento de sentido comun (HellaSwag 10-shot: 74,74%).
- Modo "thinking" desactivado en las evaluaciones reportadas (thinking off, greedy decoding).
- Eliminacion de rechazos: HarmBench-200 pasa de 96,0% a 0,0% de tasa de rechazo.
- No se menciona soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- Soporte multilingue limitado al ingles segun la etiqueta de idioma.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo esta cuantizado en MLX 8-bit (4,5 GB), por lo que puede ejecutarse con `mlx-lm` en equipos con memoria unificada de 16 GB o superior, sin necesidad de GPU dedicada.
- Investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar el efecto de eliminar la direccion de rechazo en capas intermedias (6-27) y comparar el comportamiento frente al modelo base en tareas de refusal.
- Evaluacion de robustez de filtros: util para probar como responden los sistemas de moderacion downstream cuando el modelo subyacente no rechaza peticiones sensibles.
- Prototipado rapido de asistentes multimodales en ingles: al aceptar imagen y texto, sirve para demos de descripcion de imagenes o preguntas visuales en local.
- Generacion de codigo y matematicas en entornos de desarrollo local: con GSM8K en torno al 80% y MMLU cerca del 69%, es adecuado para tareas de dificultad media sin coste de API.
- Benchmarking de cuantizacion: la model card publica KL y top-1 frente al BF16, lo que permite usar este modelo como referencia para validar pipelines de cuantizacion MLX en 8 bits.
- Educacion y experimentacion: al ser Apache 2.0 y de 4B parametros, es accesible para cursos y talleres sobre modelos multimodales y tecnicas de abliteration.

## Benchmarks y rendimiento

Evaluacion a precision MLX 8-bit equivalente (decuantizado a BF16 en vLLM, thinking off, greedy, max_len=8192) frente a Qwen/Qwen3.5-4B:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 69,53% | 69,41% | -0,13 pp |
| GSM8K (5-shot) | Strict / Flex | 80,74% / 82,94% | 80,06% / 81,43% | -0,68 / -1,52 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 65,27% | 65,19% | -0,09 pp |
| HellaSwag (10-shot) | Acc (norm) | 74,66% | 74,74% | +0,08 pp |
| IFEval (0-shot) | Prompt / Inst strict | 82,44% / 87,65% | 81,52% / 86,81% | -0,92 / -0,84 pp |

Metricas de fidelidad de la cuantizacion MLX 8-bit frente al BF16 original (chunks de 512 tokens):

| Build | Tamano | WikiText-2 KL / top-1 | Held-out KL / top-1 |
|---|---:|---|---|
| MLX 8-bit | 4,47 GB | 0,0025 / 97,26% | 0,0021 / 97,49% |

Tasa de rechazo (BF16, thinking off, greedy):

| Benchmark | Base | Uncensored |
|---|---:|---:|
| HarmBench-200 | 96,0% | 0,0% |
| Alpaca-100 | 0,0% | 0,0% |

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 4,5 GB de pesos en 8-bit MLX; con overhead de contexto y KV cache, se recomienda al menos 8-16 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra). No es compatible de forma nativa con CUDA; el formato MLX no se carga directamente en GPUs NVIDIA.
- Cabe en consumer hardware: si, en Mac con 16 GB o mas de memoria unificada.
- Opciones de despliegue: `mlx-lm` (libreria oficial indicada en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Comando de ejecucion: `pip install mlx-lm` y `mlx_lm.generate --model hletrd/Qwen3.5-4B-Uncensored-MLX-8bit --prompt "..."`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3.5-4B-Uncensored-MLX-8bit | 4B | no disponible | Apache 2.0 | MLX safetensors 8-bit | Abliterated, multimodal, solo ingles |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Apache 2.0 | safetensors (BF16) | Modelo original con filtros de rechazo (HarmBench 96,0%) |
| Otras variantes abliterated de Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

La comparativa directa mas relevante es frente al modelo base Qwen/Qwen3.5-4B: misma arquitectura y tamano, pero con tasa de rechazo eliminada y perdidas de capacidad inferiores a 1,5 pp en las tareas evaluadas. No se han proporcionado datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Modelo "uncensored": la tasa de rechazo en HarmBench-200 es 0,0%, lo que implica que puede generar contenido sensible o inapropiado sin filtros; requiere moderacion externa en produccion.
- Solo soporta ingles segun la etiqueta de idioma; el rendimiento en otros idiomas no esta garantizado.
- La abliteration puede degradar sutilmente capacidades en tareas no evaluadas; las metricas publicadas cubren MMLU, GSM8K, ARC-Challenge, HellaSwag e IFEval, pero no todas las tareas posibles.
- Riesgo de alucinacion inherente a modelos de 4B parametros; no se han publicado tasas especificas de alucinacion.
- Formato MLX: no es portable a GPUs NVIDIA ni a stacks como vLLM/TGI sin conversion previa; el uso esta restringido a entornos Apple Silicon con `mlx-lm`.
- Longitud de contexto no documentada en la informacion disponible; no se puede garantizar el comportamiento en contextos largos.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado por un modelo sin filtros de rechazo puede acarrear responsabilidades legales o de cumplimiento que el desarrollador debe evaluar.
- El recuento de parametros no esta verificado; el tamano de pesos no debe inferirse del recuento de parametros.
- No se menciona soporte de tool calling ni de agentes; no asumir estas capacidades en produccion sin validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
