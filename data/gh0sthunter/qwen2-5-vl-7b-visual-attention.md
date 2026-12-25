# gh0stHunter/Qwen2.5-VL-7B-Visual-Attention

## Resumen

Qwen2.5-VL-7B-Visual-Attention es un checkpoint experimental publicado por el usuario gh0stHunter que aplica la técnica DLMR (un mecanismo de enrutado de atención visual) sobre el backbone congelado Qwen/Qwen2.5-VL-7B-Instruct. El objetivo no es crear un modelo nuevo desde cero, sino demostrar de forma reproducible que es posible redirigir la atención del modelo hacia la imagen original durante la generación, reduciendo el número de tokens de salida necesarios sin degradar la respuesta.

La propuesta se apoya en cinco casos empíricos (MathVerse-MINI 606, MathVision 433, MathVision 703 y MathVision 2156) en los que la variante DLMR genera entre un 35,5 % y un 59,9 % menos de tokens que el modelo original, manteniendo respuestas correctas y alcanzando el token de fin de secuencia de forma natural. Además, la atención tardía a la imagen original es entre 1,43× y 2,25× mayor que en la línea base.

Es relevante ahora porque toca dos problemas candentes en modelos visión-lenguaje: la eficiencia computacional de la decodificación y la fidelidad de la memoria visual en razonamiento multimodal. El repositorio es pequeño (0,1 GB) y su licencia no está declarada, por lo que debe tratarse como material de investigación reproducible más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer visión-lenguaje (vía Qwen2.5-VL-7B-Instruct) con componentes adicionales DLMR: injector, router, latent queries y proyecciones |
| Parametros totales | 35.897.350 según metadatos del Hub (corresponden al checkpoint DLMR sobre el backbone congelado; los pesos completos del backbone Qwen2.5-VL-7B no se reflejan en ese recuento) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (límite de generación en los experimentos: 2.048 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo no es un backbone entrenado de nuevo: mantiene congelado el Qwen2.5-VL-7B-Instruct (revisión cc594898137f460bfe9f0759e9844b3ce807cfb5) e incorpora un checkpoint DLMR con cuatro módulos: un injector, un router, latent queries y proyecciones. El router decide en qué pasos de decodificación redirigir la atención hacia las posiciones originales de la imagen, y la atención tardía se monitoriza sumando la atención a las posiciones de la imagen original a lo largo de 28 cabezas y las últimas cuatro capas del modelo de lenguaje.

La etapa final de entrenamiento del router utilizó 1.024 ejemplos: 384 de WeMath y 640 de OpenVLThinker-sft-iter3, con presupuestos de acción de 4, 8 y 16. La decodificación usada en los experimentos es voraz (seed 42, batch size 1, EOS 151645). No se informa de RLHF, DPO ni de composición detallada del corpus más allá de esos dos conjuntos de datos.

## Capacidades

- Generación de texto multimodal condicionada por imagen (vía el backbone Qwen2.5-VL-7B-Instruct).
- Razonamiento matemático sobre figuras: los cinco casos verificados incluyen MathVerse-MINI 606, MathVision 433, MathVision 703 y MathVision 2156, con respuestas como «D, 4√2», «28 + 58 = 86» o «22 dm».
- Control de la atención visual en tiempo de decodificación mediante enrutado DLMR, con recuento de tokens y trazas de atención registrables.
- Reproducibilidad byte a byte: el repositorio incluye scripts (`infer_cases.py`, `verify.py`, `inference.py`) que comprueban completions, trazas de tokens y atención por cabeza.
- Soporte de tool calling, function calling, uso agéntico, capacidades multilingües y modos especiales (thinking, audio, visión avanzada): no disponible en la información proporcionada; el único idioma declarado es inglés.

## Casos de uso

- Validación académica de técnicas de eficiencia multimodal: investigadores que quieran reproducir la reducción de tokens (35,5 %–59,9 %) y el aumento de atención tardía (1,43×–2,25×) sobre un backbone congelado.
- Comparación controlada de decodificación: usar los mismos pares imagen+prompt con el modelo original y la variante DLMR para medir número de tokens, atención a la imagen y exactitud de respuesta.
- Análisis de la asignación de atención por cabeza y capa: el registro (`sdpa_capture.py`) permite trazar la atención a la imagen original a lo largo de la generación y detectar en qué pasos el router interviene (por ejemplo, en los pasos 13, 26, 28, 34 y 57 del caso MathVision 703 adaptado).
- Investigación sobre planificación de presupuestos de cómputo: los presupuestos de acción 4, 8 y 16 del entrenamiento pueden extrapolarse a experiments de enrutado dinámico en otros dominios.
- Reproducción offline de resultados de evaluación: los cinco casos se pueden verificar sin GPU ejecutando `python infer_cases.py --verify-only` y `python verify.py`.
- Estudio de robustez de razonamiento matemático visual: los conjuntos WeMath y OpenVLThinker-sft-iter3 utilizados en el entrenamiento sirven como base para diseñar pruebas adicionales de fidelidad visual en problemas de matemáticas sobre figuras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni equivalentes). Los únicos datos cuantitativos son los del estudio de casos:

| Caso | Pregunta | Respuesta | Vanilla → DLMR (tokens) | Reducción de tokens | Atención tardía (ratio) |
|---|---|---|---:|---:|---:|
| MathVerse-MINI 606 | Original | D, 4√2 | 498 → 307 | 38,4 % | 1,43× |
| MathVision 433 | Adaptada | 28 + 58 = 86 | 391 → 252 | 35,5 % | 1,87× |
| MathVision 703 | Original | 22 dm | 516 → 224 | 56,6 % | 1,58× |
| MathVision 2156 | Adaptada | 4 | 410 → 262 | 36,1 % | 2,15× |
| MathVision 703 | Adaptada | 22 dm | 481 → 193 | 59,9 % | 2,25× |

La atención tardía se calcula comparando la atención media a la imagen original en el último tercio de los pasos compartidos por ambas salidas (DLMR dividido por Vanilla), excluyendo EOS.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Por el tamaño del backbone (Qwen2.5-VL-7B-Instruct) en BF16, serían necesarios del orden de 14–16 GB solo para pesos, aunque la model card no ofrece cifras propias.
- GPU utilizadas en los experimentos registrados: NVIDIA H200 con precisión BF16 (Python 3.11, PyTorch 2.9.0, CUDA, Transformers 4.55.4).
- Requisito mínimo declarado: una GPU CUDA capaz de BF16.
- Cabeza en GPU de consumo: no confirmado en la documentación; lógicamente un backbone de 7B en BF16 no arranca en GPUs de menos de 16 GB.
- Opciones de despliegue: el repositorio proporciona scripts basados en Hugging Face Transformers; no se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Los datos de eficiencia reportados son solo de número de tokens generados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gh0stHunter/Qwen2.5-VL-7B-Visual-Attention | 35,9 M (checkpoint DLMR) sobre Qwen2.5-VL-7B congelado | no disponible | no disponible | Hugging Face |
| Qwen/Qwen2.5-VL-7B-Instruct (línea base) | ~7B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (revisión cc594898137f460bfe9f0759e9844b3ce807cfb5) |
| Otros modelos comparables de la misma categoría | no disponible | no disponible | no disponible | no disponible |

El único punto de comparación explícito es la línea base Qwen2.5-VL-7B-Instruct: en los cinco casos estudiados ambos aciertan la respuesta, pero la variante DLMR emite entre un 35,5 % y un 59,9 % menos de tokens y mantiene entre 1,43× y 2,25× más atención a la imagen original en la fase tardía.

## Limitaciones y advertencias

- Es un checkpoint experimental de investigación: la licencia no está declarada, por lo que no puede asumirse uso comercial sin consultar al autor.
- El backbone base (Qwen2.5-VL-7B-Instruct) está congelado y el recuento de parámetros del Hub (35,9 M) solo refleja los módulos DLMR, no los ~7B del modelo principal; no debe interpretarse como el tamaño total desplegado.
- Los resultados se apoyan en cinco ejemplos seleccionados tras la generación; no hay una evaluación exhaustiva de benchmarks.
- Un caso (MathVision 703, adaptado) fue elegido entre 930 pares por criterios de atención similar, picos posteriores y respuesta correcta más corta, lo que introduce un sesgo de selección reconocido por el propio autor.
- Idioma declarado únicamente inglés (en); comportamiento en otros idiomas no documentado.
- No se documentan sesgos conocidos, pero tampoco evaluaciones de seguridad ni de alucinación.
- La DEMO de rendimiento usa decodificación voraz, batch 1 y límite de 2.048 tokens; los números pueden variar con muestreo, mayor longitud o distintos prompts.
- La reproducibilidad requiere seguir los scripts y checksums ofrecidos; la documentación advierte de usar directorios de salida nuevos y comprobar byte a byte.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gh0stHunter/Qwen2.5-VL-7B-Visual-Attention
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct/tree/cc594898137f460bfe9f0759e9844b3ce807cfb5
- Repositorio DLMR (revisión usada): https://github.com/Hunter-Wrynn/DLMR/tree/0511c21850733dbe377fac334588f7c798b6c6af
- Checksums: https://huggingface.co/gh0stHunter/Qwen2.5-VL-7B-Visual-Attention/blob/main/SHA256SUMS
- Ficheros referenciados en la model card: `./config.json`, `./records.json`, `./runtime.zip`, `./sdpa_capture.py`, `./infer_cases.py`, `./verify.py`, `./inference.py`, `./messages.json`, `./cases.json`, `./figure.png`, `./figure.pdf`, `./vanilla.csv`, `./routed.csv`, `./viewer.html`
