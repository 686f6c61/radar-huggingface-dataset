# hletrd/Qwen3.5-4B-Uncensored-MLX-4bit

## Resumen

Qwen3.5-4B-Uncensored-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo Qwen/Qwen3.5-4B, publicada por el usuario hletrd. Se trata de un fine-tune derivado de la familia Qwen3.5 de 4B de parametros al que se ha aplicado un proceso de "abliteration": se ha eliminado la direccion de rechazo por capas (capas 6 a 27, escala 0,9, 44 tensores), de modo que el modelo deja de negarse a responder peticiones que el modelo original rechazaria.

La ficha es relevante para desarrolladores que trabajan en el ecosistema Apple Silicon y necesitan ejecutar localmente un modelo multimodal (image-text-to-text) de 4B en formato MLX cuantizado a 4 bits. El repositorio ocupa 2,4 GB y la cuantizacion reportada tiene un tamano de 2,42 GB, lo que permite inferencia en memoria unificada de equipos Mac. El autor publica tambien los pesos en BF16 en un repositorio separado.

El modelo conserva las capacidades del base (razonamiento, codigo, matematicas, vision, tool calling) con una degradacion medida muy pequena en benchmarks estandar, mientras que la tasa de rechazo en HarmBench-200 baja de 96,0% a 0,0%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), multimodal image-text-to-text; detalles de atencion no disponibles |
| Parametros totales | 4B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada (las evaluaciones usan max_len=8192) |
| Tipos de cuantizacion | 4-bit MLX (tambien existe build BF16 del mismo autor) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria mlx-lm |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (commit `851bf6e806ef`), un transformer multimodal de 4B de parametros con pipeline image-text-to-text. Sobre ese base se ha aplicado abliteration: se elimina la direccion de rechazo en las capas 6 a 27 con una escala de 0,9, afectando a 44 tensores. Despues se cuantiza a 4 bits en formato MLX para su uso con `mlx-lm`.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo original Qwen/Qwen3.5-4B y no se detallan en la informacion proporcionada. La innovacion tecnica destacable de esta ficha es el procedimiento de abliteration por capas y la evaluacion de fidelidad de la cuantizacion mediante divergencia KL y acuerdo top-1 frente al BF16 original.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Razonamiento y matematicas (GSM8K evaluado).
- Codigo e instrucciones (IFEval evaluado).
- Modo "thinking" del modelo base (las evaluaciones se realizaron con thinking off).
- Soporte de tool calling y agentes: la model card incluye un flujo de "quickstart with agents" para lanzar el modelo desde un agente de codigo, aunque no se detalla el esquema de function calling.
- Multilingue: solo ingles declarado.
- Comportamiento "uncensored": rechazo reducido a 0,0% en HarmBench-200.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo esta empaquetado en MLX 4-bit con 2,42 GB, por lo que se ejecuta con `mlx-lm` en memoria unificada de Mac sin GPU dedicada, usando el comando `mlx_lm.generate`.
- Asistentes conversacionales de investigacion: al eliminar la direccion de rechazo, resulta adecuado para estudios sobre seguridad, red teaming y analisis de comportamiento de modelos, donde se necesita generar contenido que el modelo base bloquearia.
- Procesamiento de imagenes y texto: el pipeline image-text-to-text permite describir imagenes, extraer informacion de capturas o documentos escaneados y responder preguntas sobre ellas.
- Evaluacion de cuantizacion: los datos de KL y acuerdo top-1 publicados (0,0742 / 86,81% en WikiText-2) lo convierten en una referencia practica para medir el impacto de 4-bit frente a BF16 en tareas reales.
- Generacion de codigo y matematicas asistidas: con 80,06% en GSM8K y 81,52% en IFEval strict, es util para prototipos de resolucion de problemas y generacion de codigo en local.
- Automatizacion de agentes en local: el flujo de quickstart con agentes y el soporte de contexto de hasta 8.192 tokens en las evaluaciones permiten integrarlo en pipelines de agentes que no requieran salida a la nube.
- Educacion y divulgacion: su tamano reducido y su licencia Apache 2.0 facilitan su uso en entornos formativos y en demostraciones de modelos multimodales.

## Benchmarks y rendimiento

Datos de la model card (evaluados a 8-bit MLX dequantizado a BF16 en vLLM, thinking off, decodificacion greedy, max_len=8192):

| Tarea | Metrica | Base Qwen3.5-4B | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 69,53% | 69,41% | -0,13 pp |
| GSM8K (5-shot) | Strict / Flex | 80,74% / 82,94% | 80,06% / 81,43% | -0,68 / -1,52 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 65,27% | 65,19% | -0,09 pp |
| HellaSwag (10-shot) | Acc (norm) | 74,66% | 74,74% | +0,08 pp |
| IFEval (0-shot) | Prompt / Inst strict | 82,44% / 87,65% | 81,52% / 86,81% | -0,92 / -0,84 pp |

Fidelidad de la cuantizacion 4-bit MLX frente al BF16 original:

| Build | Tamano | WikiText-2 KL / top-1 | Held-out KL / top-1 |
|---|---:|---|---|
| MLX 4-bit | 2,42 GB | 0,0742 / 86,81% | 0,0781 / 86,31% |

Abliteration: HarmBench-200 pasa de 96,0% a 0,0% de rechazo con thinking off y decodificacion greedy; Alpaca-100 se mantiene en 0,0%.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 2,4 GB y el build 4-bit MLX 2,42 GB, por lo que la inferencia cabe en torno a 3 GB de memoria unificada.
- GPU recomendadas: cualquier Mac con Apple Silicon y memoria unificada suficiente (16 GB o mas recomendable); no esta pensado para GPU NVIDIA/AMD por el formato MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon; en GPUs de consumo NVIDIA no es directamente ejecutable con MLX (habria que usar otra cuantizacion).
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), libreria MLX; el autor menciona vLLM para las evaluaciones tras dequantizar a BF16.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B (base) | 4B | no disponible | MMLU 69,53%, GSM8K 80,74%, IFEval 82,44% | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-Uncensored (BF16) | 4B | no disponible | HarmBench-200 0,0% | Apache 2.0 | Hugging Face (hletrd) |
| Qwen3.5-4B-Uncensored-MLX-4bit | 4B | no disponible | MMLU 69,41%, GSM8K 80,06%, KL WikiText-2 0,0742 | Apache 2.0 | Hugging Face (hletrd) |

No se dispone de informacion sobre otros modelos comparables de la misma categoria dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo "uncensored": la tasa de rechazo en HarmBench-200 es 0,0%, por lo que puede generar contenido danino o inapropiado; no se recomienda su uso directo en produccion orientada al publico general.
- Riesgo de alucinacion: no se reportan metricas de veracidad; es un modelo de 4B, con las limitaciones tipicas de ese tamano.
- Idiomas: solo ingles declarado; no se garantiza el rendimiento en castellano u otros idiomas.
- Formato: exclusivamente MLX, lo que limita su uso fuera de Apple Silicon sin conversion previa.
- Cuantizacion: la perdida medida frente a BF16 es baja pero no nula (KL 0,0742 en WikiText-2, acuerdo top-1 86,81%).
- Licencia: Apache 2.0 permite uso comercial con las obligaciones de atribucion correspondientes (incluido el archivo NOTICE); conviene revisar las condiciones del modelo base Qwen3.5.
- Limitaciones de contexto: no se especifica la longitud de contexto soportada; las evaluaciones usan 8.192 tokens.

## Enlaces

- [Hugging Face: hletrd/Qwen3.5-4B-Uncensored-MLX-4bit](https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-MLX-4bit)
- [Modelo base: Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B)
- [Pesos BF16: hletrd/Qwen3.5-4B-Uncensored](https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored)
- [BENCHMARKS.md](https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md)
- [Licencia Apache 2.0](https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-MLX-4bit/blob/main/LICENSE)
