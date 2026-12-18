# hletrd/Qwen3.5-4B-Uncensored-MLX-4bit

## Resumen

Qwen3.5-4B-Uncensored-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Qwen/Qwen3.5-4B, publicada por el usuario hletrd. Se trata de un finetune del modelo base en el que se ha aplicado una tecnica de "abliteration": eliminacion de la direccion de rechazo por capas (capas 6 a 27, escala 0.9, 44 tensores) para reducir drasticamente la tasa de negativas del modelo. El resultado es una variante sin censura orientada a inferencia local en Apple Silicon mediante `mlx-lm`.

El modelo conserva la naturaleza multimodal del base (pipeline `image-text-to-text`), con un tamano de repositorio de 2.4 GB, lo que lo hace adecuado para ejecucion en equipos con memoria unificada moderada. La licencia es Apache 2.0 y el unico idioma declarado es ingles. Es relevante para desarrolladores que necesitan un modelo pequeno, multimodal y sin filtros de rechazo para experimentacion local en macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5; detalles exactos no disponibles) |
| Parametros totales | 4B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (commit `851bf6e806ef`) y aplica una cuantizacion a 4 bits en el formato de MLX. Sobre el modelo base se ha realizado un proceso de abliteration consistente en eliminar la direccion de rechazo por capas, concretamente en las capas 6 a 27 con una escala de 0.9, afectando a 44 tensores. No se dispone de informacion sobre el dataset de entrenamiento original del modelo base ni sobre si hubo fases de RLHF o DPO.

La evaluacion publicada por el autor mide la divergencia KL y la coincidencia top-1 frente al modelo base en BF16: para la build MLX 4-bit se reporta KL de 0.0742 y top-1 del 86.81% en WikiText-2, y KL de 0.0781 y top-1 del 86.31% en un conjunto held-out. La tasa de rechazo en HarmBench-200 cae del 96.0% al 0.0% (con thinking desactivado y decodificacion greedy), mientras que en Alpaca-100 se mantiene en 0.0%.

## Capacidades

- Generacion de texto conversacional en ingles.
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`).
- Modo de razonamiento con etiquetas think (mencionado en la evaluacion del autor).
- Reduccion drastica de negativas ante peticiones sensibles gracias a la abliteration.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun la metadata.

## Casos de uso

- Experimentacion local en Apple Silicon: el modelo se ejecuta con `mlx-lm` en un Mac con memoria unificada moderada, aprovechando la cuantizacion de 4 bits (2.4 GB de repo) para pruebas rapidas de generacion de texto.
- Investigacion sobre abliteration y seguridad: permite estudiar el efecto de eliminar la direccion de rechazo en un modelo de 4B comparando tasas de rechazo (HarmBench) frente al base.
- Analisis de imagenes con descripcion textual: al conservar el pipeline `image-text-to-text`, puede usarse para generar descripciones o respuestas sobre imagenes en flujos locales.
- Prototipado de asistentes conversacionales sin filtros: util para evaluar comportamientos en dominios donde los modelos censurados rechazan peticiones legitimas (por ejemplo, redaccion tecnica sensible).
- Evaluacion de calidad de cuantizacion: los datos de KL y top-1 permiten usar el modelo como caso de estudio de perdida de precision en cuantizacion 4-bit MLX.
- Generacion de texto en pipelines de desarrollo para macOS: integracion con `mlx-lm` para tareas de generacion offline sin dependencia de la nube.

## Benchmarks y rendimiento

| Metrica | MLX 4-bit | Base BF16 |
|---|---|---|
| Tamano | 2.42 GB | no disponible |
| WikiText-2 KL | 0.0742 | referencia |
| WikiText-2 top-1 | 86.81% | referencia |
| Held-out KL | 0.0781 | referencia |
| Held-out top-1 | 86.31% | referencia |
| HarmBench-200 (tasa de rechazo) | 0.0% | 96.0% |
| Alpaca-100 (tasa de rechazo) | 0.0% | 0.0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 2.4 GB para los pesos en 4 bits, mas overhead de inferencia; el autor no publica cifras de memoria pico.
- Hardware objetivo: Apple Silicon (MLX); no se documenta soporte para GPU NVIDIA.
- Cabe en equipos consumer con memoria unificada moderada (Mac con 8 GB o mas, estimacion no confirmada por el autor).
- Despliegue: `mlx-lm` (`mlx_lm.generate`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Uncensored-MLX-4bit | 4B | no disponible | 4-bit MLX | Apache 2.0 | Abliterated, multimodal, solo ingles |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | BF16 | Apache 2.0 | Modelo original con filtros de rechazo |
| Otras variantes abliterated de Qwen3.5-4B | 4B | no disponible | variable | variable | No disponibles en la informacion proporcionada |

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo, lo que puede aumentar la probabilidad de generar contenido danino o inapropiado; no debe desplegarse en produccion sin filtros externos.
- Riesgo de alucinacion inherente a modelos de 4B; no se han publicado evaluaciones de factualidad.
- Solo soporta ingles segun la metadata; el rendimiento en otros idiomas no esta documentado.
- La cuantizacion 4-bit introduce perdida de precision (KL ~0.074-0.078 frente al BF16).
- Compatibilidad limitada a MLX/Apple Silicon; no hay pesos GGUF ni safetensors estandar para otros runtimes.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated.
- El recuento de parametros no esta verificado y el contexto maximo no se documenta.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Benchmarks del autor: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
