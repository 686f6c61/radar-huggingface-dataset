# lugman/Qwen2.5-1.5B-KK-SGR-Sol-GPT-OSS

## Resumen

Qwen2.5-1.5B-KK-SGR-Sol-GPT-OSS es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct de Alibaba, publicado por el usuario independiente lugman bajo licencia Apache 2.0. El modelo está especializado en la resolución de puzles lógicos del tipo "caballeros y bribones" (Knights and Knaves), un problema clásico de razonamiento deductivo en el que cada personaje miente siempre o dice siempre la verdad. Sobre la base de 1.500 millones de parámetros se ha entrenado con 3.000 puzles de entre 3 y 5 personas cuyas soluciones docentes fueron reescritas por gpt-oss-120b.

La particularidad técnica del ajuste es el uso de Surprisal-Guided Rewriting (SGR): las reescrituras del profesor se guiaron para acercarse al estilo que el propio modelo estudiante generaría, reduciendo la discrepancia de distribución entre profesor y alumno. Según la model card, la instrucción de reescritura fue diseñada por "GPT-6.2 Sol". El modelo es relevante como caso de estudio de destilación de razonamiento sobre un modelo pequeño (1.5B) y de cómo el currículo sintético afecta al rendimiento en tareas de lógica formal frente a benchmarks generales.

La ventana de contexto y la arquitectura subyacente corresponden a las de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 28 capas. El modelo solo declara soporte de inglés y su propósito es acotado: razonamiento lógico estructurado, no uso generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parametros totales | 1.543.714.304 (1,54 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-1.5B-Instruct: 32.768 tokens segun la familia base, no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar via GPTQ/AWQ/GGUF, no documentada por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con normalizacion RMSNorm, atencion con RoPE y capas MLP tipo SwiGLU. El ajuste fino se realizo sobre 3.000 puzles Knights-and-Knaves de 3 a 5 personas, con soluciones docentes generadas por gpt-oss-120b y posteriormente reescritas mediante Surprisal-Guided Rewriting (SGR). La semilla de entrenamiento fue 3407 y el proceso consta de tres epocas; las ramas `epoch-1` y `epoch-2` del repositorio contienen los pesos tras la primera y la segunda epoca respectivamente.

La innovacion destacable es el propio esquema SGR: en lugar de destilar directamente las respuestas del profesor, se reescriben para minimizar la sorpresa (surprisal) que el modelo estudiante tendria al generarlas, alineando la distribucion del dato sintetico con la del alumno. No se documentan datos sobre numero total de tokens de entrenamiento, composicion del dataset mas alla de los puzles, ni si hubo RLHF o DPO adicionales.

## Capacidades

- Razonamiento logico deductivo sobre puzles de caballeros y bribones de 3 a 5 personas, con rendimiento aceptable (67,6 % de acierto).
- Generacion de texto conversacional heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento matematico basico (23,8 % en MATH).
- Generacion de codigo limitada (37,8 % de pass rate en MBPP).
- Seguimiento de instrucciones moderado (36,9 % en IFEval).
- Capacidad multilingue restringida al ingles segun la model card.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Evaluacion de destilacion de razonamiento: util como referencia para estudiar como el currículo sintetico reescrito (SGR) afecta al rendimiento de un modelo de 1,5B en tareas de logica formal frente a su base.
- Investigacion en puzles logicos: permite reproducir y comparar resultados en Knights-and-Knaves de 3 a 5 personas, donde el modelo alcanza 67,6 % de acierto.
- Generacion de datos sinteticos de logica: puede emplearse para producir ejemplos de razonamiento paso a paso en dominios acotados, con revision posterior.
- Prototipado rapido en entornos con recursos limitados: sus 1,54B de parametros permiten ejecucion en GPU de consumo para experimentos de razonamiento.
- Educacion y divulgacion: demostraciones interactivas de resolucion de acertijos logicos en ingles.
- Baseline para fine-tuning posterior: punto de partida para tareas de logica o matematicas basicas donde se quiera partir de un modelo ya expuesto a razonamiento estructurado.
- Analisis de robustez: comparar su caida de rendimiento al pasar de 3-5 a 6-8 personas (67,6 % a 26,3 %) para estudiar generalizacion fuera de distribucion.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de tres ejecuciones, en porcentaje):

| Benchmark | Resultado |
|---|---|
| Knights and Knaves, 3-5 personas (accuracy) | 67,6 |
| Knights and Knaves, 6-8 personas (accuracy) | 26,3 |
| MATH (accuracy) | 23,8 |
| IFEval (accuracy) | 36,9 |
| ARC-Challenge (accuracy) | 66,0 |
| MBPP (pass rate) | 37,8 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica unos 4-6 GB.
- En cuantizacion de 8 bits: alrededor de 1,6 GB de pesos; en 4 bits: alrededor de 0,8 GB.
- Cabe holgadamente en GPU de consumo: RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4090 (24 GB) e incluso en GPUs de 8 GB en cuantizacion.
- GPU de datacenter (A100, H100) no necesarias; utiles solo para alto throughput por lotes.
- Opciones de despliegue: transformers, text-generation-inference (el modelo tiene tag `endpoints_compatible`), vLLM, llama.cpp u Ollama previa conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia |
|---|---|---|---|---|
| Qwen2.5-1.5B-KK-SGR-Sol-GPT-OSS | 1,54 B | no disponible | Puzles logicos (Knights and Knaves) | Apache 2.0 |
| Qwen2.5-1.5B-Instruct (base) | 1,54 B | 32.768 (familia base) | Instrucciones generales | Apache 2.0 |
| Modelos de razonamiento de 1-3B (p. ej. variantes destiladas de la familia Qwen/Llama) | 1-3 B | variable | Razonamiento general | variable |

No se dispone de datos de rendimiento de los modelos alternativos en la informacion proporcionada para establecer una comparacion cuantitativa directa.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el uso en castellano no esta garantizado.
- Fuerte sobreajuste a la tarea: el rendimiento cae de 67,6 % a 26,3 % al pasar de puzles de 3-5 a 6-8 personas, lo que indica escasa generalizacion fuera de distribucion.
- Riesgo de alucinacion alto en tareas generales: los resultados en MATH (23,8 %), IFEval (36,9 %) y MBPP (37,8 %) son bajos para uso en produccion.
- Entrenado con datos sinteticos generados por gpt-oss-120b y reescritos; puede heredar sesgos y errores del profesor.
- No se documentan evaluaciones de sesgo, toxicidad ni seguridad.
- El repositorio ocupa 9,3 GB, muy superior a lo esperable para 1,54B en fp16 (unos 3 GB), probablemente por incluir multiples ramas o checkpoints; conviene revisar los archivos antes de descargar.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo tiene 130 descargas y 0 likes, sin validacion de la comunidad.
- No se documenta soporte de tool calling ni de agentes; no debe asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-SGR-Sol-GPT-OSS
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites (config `sgr-sol-run1`)
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
