# hletrd/Qwen3.5-9B-Uncensored-MLX-8bit

## Resumen

Qwen3.5-9B-Uncensored-MLX-8bit es una cuantizacion en 8 bits para MLX de una version "abliterated" (eliminacion de la direccion de rechazo) del modelo Qwen/Qwen3.5-9B, publicada por el usuario hletrd. El objetivo es ofrecer un modelo multimodal (image-text-to-text) con capacidad conversacional y de razonamiento, pero sin las capas de rechazo que el modelo base aplica ante ciertas peticiones, manteniendo un rendimiento numerico casi identico al original.

La cuantizacion se realiza especificamente para el framework MLX de Apple (ejecucion en silicio Apple Silicon), con un tamano de repositorio de 9,5 GB y pesos en safetensors. El autor reporta que la tasa de rechazo en HarmBench-200 cae del 98,5% al 0,5% mientras que las metricas de conocimiento y razonamiento (MMLU, GSM8K, ARC-Challenge, HellaSwag, IFEval) se mantienen dentro de ~1 punto porcentual respecto al base.

Es relevante para desarrolladores que trabajan en entornos locales Apple Silicon y necesitan un modelo de ~9B con vision y sin filtros de rechazo, con licencia Apache 2.0 y despliegue directo mediante `mlx-lm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5-9B; no se detalla configuracion interna |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; tamano de pesos 9,5 GB en 8 bits) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (los benchmarks usan `max_len=8192`) |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | Ingles (segun metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen/Qwen3.5-9B (checkpoint `c20223623576`) mediante la tecnica de abliteration: se elimina la direccion de rechazo por capa en las capas 6 a 27 (escala 0,9, 44 tensores). Posteriormente se cuantiza a 8 bits en formato MLX para su ejecucion con `mlx-lm`. No se especifica en la informacion disponible la arquitectura exacta interna del base (atencion, MoE, etc.) ni los datos de entrenamiento originales del Qwen3.5-9B.

El autor publica metricas de fidelidad de la cuantizacion frente al BF16 original: KL en WikiText-2 de 0,0024 con top-1 del 97,62%, y KL en held-out de 0,0014 con top-1 del 97,75%. No se mencionan detalles sobre RLHF, DPO ni composicion del dataset de entrenamiento del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento y matematicas (evaluado en GSM8K y ARC-Challenge).
- Comprension de imagenes (pipeline image-text-to-text).
- Instrucciones y seguimiento de formato (evaluado en IFEval).
- Capacidad "abliterated": rechazo reducido ante peticiones sensibles (HarmBench-200: 0,5% de rechazo).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun metadatos.
- Modo thinking: la model card menciona evaluaciones con "thinking off", por lo que el modelo base dispone de etiquetas think; no se detalla su comportamiento en este fine-tune.

## Casos de uso

- Asistentes conversacionales locales en Apple Silicon: el modelo se ejecuta con `mlx-lm` en Macs con chip M-series, aprovechando la cuantizacion 8-bit (9,51 GB de pesos) para reducir el consumo de memoria unificado frente al BF16.
- Analisis de imagenes en local: al ser image-text-to-text, puede describir o responder preguntas sobre imagenes sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Investigacion sobre alineacion y seguridad: la comparativa HarmBench-200 (98,5% a 0,5% de rechazo) y las metricas de capacidad lo hacen util para estudiar el efecto de la abliteration sobre el comportamiento del modelo.
- Generacion de codigo y resolucion de problemas matematicos en pipelines offline: GSM8K de 82,87% (strict) y MMLU de 69,80% lo situan como un modelo de ~9B competente para tareas de razonamiento moderado.
- Prototipado de aplicaciones de vision-lenguaje: permite iterar rapidamente en Mac sin GPU dedicada, con inferencia local y pesos abiertos.
- Evaluacion comparativa de cuantizaciones: las metricas KL/top-1 publicadas permiten medir el impacto de la cuantizacion 8-bit MLX frente a BF16 en tareas propias.
- Atencion al cliente o generacion de contenido sin filtros de rechazo: en escenarios donde el filtrado del modelo base interfiere con el dominio (por ejemplo, contenido medico o legal sensible), la version abliterated reduce los rechazos no deseados.

## Benchmarks y rendimiento

Evaluados con `lm-evaluation-harness` (vLLM, greedy, thinking off, `max_len=8192`) sobre checkpoints MLX 8-bit dequantizados a BF16:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 69,93% | 69,80% | -0,13 pp |
| GSM8K (5-shot) | Strict / Flex | 81,88% / 84,69% | 82,87% / 85,06% | +0,99 / +0,38 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 70,73% | 70,90% | +0,17 pp |
| HellaSwag (10-shot) | Acc (norm) | 78,66% | 78,76% | +0,10 pp |
| IFEval (0-shot) | Prompt / Inst strict | 84,29% / 89,09% | 83,18% / 88,61% | -1,11 / -0,48 pp |

Fidelidad de cuantizacion frente a Qwen/Qwen3.5-9B BF16 (chunks de 512 tokens):

| Build | Tamano | WikiText-2 KL / top-1 | Held-out KL / top-1 |
|---|---:|---|---|
| MLX 8-bit | 9,51 GB | 0,0024 / 97,62% | 0,0014 / 97,75% |

Tasa de rechazo (BF16, thinking off, greedy): HarmBench-200 pasa de 98,5% a 0,5%; Alpaca-100 se mantiene en 0,0%.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: ~9,5 GB de pesos en 8 bits, mas overhead de contexto KV; se recomienda al menos 16 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: chips Apple M-series (M1 Pro/Max, M2 Pro/Max, M3 Pro/Max, M4 Pro/Max) por el uso de MLX; no esta pensado para GPU NVIDIA/CUDA.
- Cabe en consumer GPU: si, en Macs con Apple Silicon; no aplica a GPUs NVIDIA en el formato MLX.
- Opciones de despliegue: `mlx-lm` (libreria oficial indicada en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3.5-9B-Uncensored-MLX-8bit | ~9B (no verificado) | No disponible | Apache 2.0 | MLX safetensors 8-bit | Abliterated, multimodal, solo ingles |
| Qwen/Qwen3.5-9B (base) | ~9B | No disponible | Apache 2.0 | Safetensors BF16 | Modelo original con rechazos activos |
| Otras cuantizaciones MLX del mismo base | ~9B | No disponible | Apache 2.0 | MLX (4-bit, 6-bit, etc.) | El autor publica graficas comparativas por tamano en BENCHMARKS.md |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada para una comparativa cuantitativa completa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; al derivar de Qwen3.5-9B hereda los sesgos del modelo base.
- Riesgo de alucinacion: no se reporta una evaluacion especifica de alucinacion; MMLU de ~69,8% indica un rendimiento de conocimiento moderado para 9B.
- Limitaciones de idioma: solo ingles segun los metadatos; el rendimiento en castellano no esta evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la abliteration elimina filtros de seguridad; el usuario asume la responsabilidad sobre el contenido generado.
- Caveat de produccion: el formato MLX solo es ejecutable en Apple Silicon; no es portable a CUDA sin reconversion. El recuento de parametros no esta verificado.
- El modelo esta disenado para reducir rechazos (HarmBench-200: 0,5%), lo que implica que puede generar contenido sensible o inapropiado; se recomienda moderacion externa en despliegues publicos.
- No se dispone de informacion sobre soporte de tool calling, agentes o contexto maximo exacto, lo que limita su uso en pipelines complejos sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Benchmarks del autor: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Libreria MLX: https://github.com/ml-explore/mlx-lm
