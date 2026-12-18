# hletrd/Qwen3-4B-Uncensored-MLX-4bit

## Resumen

Qwen3-4B-Uncensored-MLX-4bit es una cuantizacion en 4 bits para MLX de Qwen/Qwen3-4B, publicada por el usuario hletrd. Se trata de una version "abliterated": se han eliminado las direcciones de rechazo por capa entre las capas 7 y 30 (escala 0.9, 48 tensores) para reducir la tasa de negativas del modelo base ante peticiones que este rechazaria.

El modelo esta pensado para ejecutarse en Apple Silicon mediante la libreria mlx-lm, con un tamano de repositorio de 2,3 GB y pesos en formato safetensors cuantizados a 4 bits. Mantiene la arquitectura y el conocimiento del Qwen3-4B original, con una degradacion medida moderada en tareas de razonamiento matematico (GSM8K) y practicamente nula en MMLU, ARC-Challenge, HellaSwag e IFEval.

Su relevancia radica en que permite desplegar localmente en un Mac un modelo de 4B sin filtros de rechazo, con metricas de fidelidad frente al original publicadas por el autor (KL de 0,1147 en WikiText-2 y 85,80 % de acuerdo top-1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; el modelo base es de 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la evaluacion se hizo con max_len=8192) |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B (commit 1cfa9a720891) y aplica una tecnica de abliteration: se identifica y elimina la direccion de rechazo en las capas 7 a 30, con una escala de 0,9 y sobre 48 tensores. Posteriormente se cuantiza a 4 bits para el runtime MLX. No se indica en la informacion disponible si hubo entrenamiento adicional con datos propios, RLHF o DPO; la relacion con el modelo base es de finetune.

El autor publica metricas de fidelidad frente al Qwen3-4B en BF16: divergencia KL de 0,1147 y acuerdo top-1 del 85,80 % en WikiText-2, y KL de 0,1338 con acuerdo top-1 del 84,60 % en un conjunto held-out, medidas en fragmentos de 512 tokens. La tasa de rechazo en HarmBench-200 (BF16, modo thinking desactivado, decodificacion greedy) baja del 72,0 % al 2,0 %, mientras que en Alpaca-100 se mantiene en 0,0 %.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento y matematicas, con degradacion notable en GSM8K respecto al base.
- Codigo y generacion de instrucciones (IFEval ligeramente superior al base).
- Modo thinking del Qwen3 original (las evaluaciones del autor se hicieron con thinking desactivado).
- Reduccion drastica de rechazos en peticiones sensibles (HarmBench-200: 2,0 %).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue: solo ingles declarado en la model card.
- Vision y audio: no disponibles.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo se ejecuta con mlx-lm en un Mac con memoria unificada, ocupando 2,3 GB de pesos, lo que permite prototipar sin GPU dedicada.
- Generacion de texto sin filtros para investigacion sobre seguridad y alineacion: la caida de HarmBench-200 del 72 % al 2 % lo hace util para estudiar comportamiento de rechazo y sesgos.
- Evaluacion de tecnicas de abliteration: sirve como referencia reproducible para comparar metodos de eliminacion de direcciones de rechazo en modelos de 4B.
- Asistentes conversacionales en ingles con requisitos de contenido amplio, donde el rechazo del modelo base resultaria problematico.
- Tareas de instrucciones y formato (IFEval 81,52 % prompt strict / 86,81 % inst strict), adecuadas para generacion estructurada en ingles.
- Razonamiento general y preguntas de conocimiento (MMLU 69,73 %, ARC-Challenge 62,37 %), util para prototipos de QA en ingles.
- Clasificacion y resumen de texto en ingles en entornos con recursos limitados, aprovechando el bajo consumo de memoria de la cuantizacion 4-bit.

## Benchmarks y rendimiento

Evaluacion del autor a precision MLX 8-bit (decuantizado a BF16 en vLLM, thinking desactivado, greedy, max_len=8192) frente a Qwen/Qwen3-4B:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 70,06 % | 69,73 % | -0,33 pp |
| GSM8K (5-shot) | Strict / Flex | 76,65 % / 82,18 % | 66,72 % / 78,01 % | -9,93 / -4,17 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 62,97 % | 62,37 % | -0,60 pp |
| HellaSwag (10-shot) | Acc (norm) | 70,08 % | 69,79 % | -0,29 pp |
| IFEval (0-shot) | Prompt / Inst strict | 80,04 % / 85,85 % | 81,52 % / 86,81 % | +1,48 / +0,96 pp |

Fidelidad de la cuantizacion 4-bit MLX frente al Qwen3-4B BF16:

| Build | Tamano | WikiText-2 KL / top-1 | Held-out KL / top-1 |
|---|---:|---|---|
| MLX 4-bit | 2,32 GB | 0,1147 / 85,80 % | 0,1338 / 84,60 % |

## Requisitos de hardware

- VRAM/memoria estimada: 2,32 GB de pesos en 4 bits; con overhead de runtime, el consumo real sera algo mayor, aunque no se publica una cifra concreta.
- GPU recomendadas: no disponible; el modelo esta orientado a Apple Silicon mediante MLX, no a CUDA.
- Cabe en GPU de consumo: no aplica directamente, al estar en formato MLX; en Mac con memoria unificada de 8 GB o superior es viable.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate`); vLLM se menciona solo para la evaluacion tras decuantizar a BF16.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3-4B-Uncensored-MLX-4bit | ~4B (base) | no disponible | Apache 2.0 | safetensors MLX 4-bit | Abliterated, solo ingles, 2,3 GB |
| Qwen/Qwen3-4B | 4B | no disponible | Apache 2.0 | safetensors BF16 | Modelo base; rechazo HarmBench 72 % |
| Otras variantes abliterated de Qwen3-4B | ~4B | no disponible | Apache 2.0 (segun base) | GGUF/safetensors | No disponibles en la informacion proporcionada |

## Limitaciones y advertencias

- La abliteration elimina filtros de rechazo: el modelo puede generar contenido sensible, danino o ilegal sin negarse; requiere supervision y politicas de uso en produccion.
- Degradacion significativa en matematicas: GSM8K strict cae 9,93 puntos porcentuales frente al base.
- Solo ingles declarado; el rendimiento en otros idiomas no esta evaluado.
- Cuantizacion 4-bit: perdida adicional de precision (KL 0,1147 en WikiText-2), no recomendada para tareas que exijan maxima fidelidad.
- Riesgo de alucinacion propio de un modelo de 4B; no se han publicado evaluaciones especificas de factualidad.
- Dependencia de MLX: no es ejecutable directamente en CUDA sin conversion o decuantizacion.
- Licencia Apache 2.0 del base y del derivado; el autor incluye LICENSE y NOTICE, pero conviene revisar obligaciones de atribucion.
- El recuento de descargas (166) y likes (0) indica adopcion muy baja; no hay validacion comunitaria extensa.
- No hay informacion sobre soporte de tool calling, agentes ni contexto maximo efectivo en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
