# hletrd/Qwen3.5-9B-Uncensored-MLX-8bit

## Resumen

Qwen3.5-9B-Uncensored-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen/Qwen3.5-9B, publicada por el usuario hletrd en Hugging Face. Se trata de un finetune "abliterated" (eliminacion de la direccion de rechazo por capas) sobre el modelo base, orientado a ejecucion local en hardware Apple Silicon mediante la libreria mlx-lm. El pipeline declarado es image-text-to-text, lo que indica que el modelo base tiene capacidad multimodal de entrada de imagen y texto, aunque la model card no detalla las capacidades de vision.

La relevancia de esta variante radica en dos factores: por un lado, ofrece una version cuantizada a 8 bits (9,51 GB) que reduce los requisitos de memoria frente al BF16 original; por otro, elimina el comportamiento de rechazo del modelo base, segun el autor, reduciendo la tasa de rechazo en HarmBench-200 del 98,5% al 0,5%. El modelo conserva la licencia Apache 2.0 del original y esta pensado para despliegue local en macOS con chips Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun el modelo base) |
| Parametros totales | 9B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX quantized) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B (revision c20223623576) y aplica una modificacion de tipo "abliterated": se elimina la direccion de rechazo por capa en las capas 6 a 27, con una escala de 0,9 y un total de 44 tensores afectados. Esta tecnica consiste en identificar la direccion en el espacio de activaciones que induce el comportamiento de rechazo y proyectarla fuera, de modo que el modelo deja de negarse a responder ciertas peticiones sin necesidad de reentrenamiento completo.

Posteriormente, el modelo se cuantiza a 8 bits en formato MLX para su uso con mlx-lm. El autor reporta metricas de fidelidad frente al BF16 original: una divergencia KL de 0,0024 y una coincidencia top-1 del 97,62% en WikiText-2, y una KL de 0,0014 con coincidencia top-1 del 97,75% en un conjunto held-out, medidas sobre fragmentos de 512 tokens. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Capacidad multimodal de entrada imagen-texto segun el pipeline declarado (image-text-to-text), aunque la model card no detalla el alcance de las capacidades de vision.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.5-9B (no verificados en esta variante).
- Modo "thinking" del modelo base: la model card menciona que las metricas de rechazo se midieron con thinking off, lo que implica que el modelo base soporta etiquetas think.
- Comportamiento "uncensored": el autor reporta una reduccion de la tasa de rechazo en HarmBench-200 del 98,5% al 0,5%.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Ejecucion local en Apple Silicon: el formato MLX y la cuantizacion a 8 bits (9,51 GB) permiten ejecutar el modelo en Macs con chips M-series mediante mlx-lm, sin necesidad de GPU dedicada.
- Investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar el comportamiento de modelos sin mecanismos de rechazo, comparando tasas de rechazo en benchmarks como HarmBench-200.
- Generacion de texto creativo sin restricciones: para aplicaciones donde se requiere contenido sin filtros de rechazo, como escritura de ficcion o guiones.
- Prototipado de aplicaciones conversacionales en local: el modelo puede servir como backend de chat en entornos de desarrollo con mlx-lm.
- Evaluacion de cuantizacion: las metricas de KL y top-1 frente al BF16 permiten estudiar el impacto de la cuantizacion a 8 bits en la fidelidad del modelo.
- Procesamiento de entradas imagen-texto: segun el pipeline declarado, el modelo podria usarse en tareas que combinen imagen y texto, aunque no se detallan las capacidades concretas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| HarmBench-200 (tasa de rechazo, thinking off, greedy) | 0,5% (BF16 original: 98,5%) |
| Alpaca-100 (tasa de rechazo) | 0,0% (BF16 original: 0,0%) |
| WikiText-2 KL / top-1 vs BF16 | 0,0024 / 97,62% |
| Held-out KL / top-1 vs BF16 | 0,0014 / 97,75% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 9,5 GB, por lo que se requiere aproximadamente esa cantidad de memoria unificada en Apple Silicon para cargar los pesos en 8 bits.
- GPU recomendadas: chips Apple Silicon (M-series) con al menos 16 GB de memoria unificada; el modelo esta disenado para mlx-lm, no para CUDA.
- Cabe en consumer GPU: si, en Macs con Apple Silicon de 16 GB o mas; no esta pensado para GPUs NVIDIA.
- Opciones de despliegue: mlx-lm (libreria declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-Uncensored-MLX-8bit | 9B (no verificado) | no disponible | apache-2.0 | safetensors (MLX) | Abliterated, 8-bit, solo ingles |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | apache-2.0 | safetensors | Modelo original con rechazo intacto |
| Otras variantes abliterated de Qwen | no disponible | no disponible | no disponible | no disponible | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- La eliminacion del comportamiento de rechazo (abliteration) implica que el modelo puede generar contenido danino o inapropiado; no es adecuado para aplicaciones de produccion sin filtros adicionales.
- El modelo solo declara soporte para ingles (en).
- La longitud de contexto no esta documentada en la informacion disponible.
- El recuento de parametros no esta verificado y no debe inferirse del tamano de los pesos.
- La cuantizacion a 8 bits introduce una divergencia respecto al BF16 original (KL de 0,0024 en WikiText-2), aunque el autor la reporta como baja.
- El modelo esta orientado exclusivamente a mlx-lm y hardware Apple Silicon; no es directamente desplegable en entornos CUDA.
- Riesgo de alucinacion: no documentado en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado por un modelo abliterated puede conllevar riesgos legales o eticos.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Benchmarks del autor: BENCHMARKS.md (referenciado en la model card, sin URL directa disponible)
