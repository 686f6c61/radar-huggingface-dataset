# beileng/rewrite4-medium-nvfp4

## Resumen

rewrite4-medium-nvfp4 es la variante cuantizada en NVFP4 de rewrite4-medium, un modelo especializado en la reescritura de novelas web chinas para eliminar el llamado "sabor a IA" (去 AI 味) del texto generado por otros modelos. Lo desarrolla el usuario beileng y se construye sobre el modelo base Qwen/Qwen3.8-27B, un transformer denso de 27.320.697.856 parámetros. El modelo no está pensado para crear o continuar novelas, sino para recibir texto degradado producido por un LLM y reescribirlo con un registro más natural, preservando la trama y la personalidad de los personajes.

La propuesta diferencial de esta cuarta generación es un flujo de trabajo en dos fases: el modelo primero emite una cadena de pensamiento de edición (diagnóstico de clichés, calcos del inglés, ritmo y descomposición de acciones) y, tras la etiqueta think de cierre, entrega el texto reescrito. Incorpora además un cabezal de decodificación especulativa MTP reentrenado con destilación KL on-policy, lo que acelera la inferencia en vLLM.

Este repositorio concreto es la versión NVFP4 (19,7 GB), orientada a vLLM sobre GPU Blackwell. El propio autor advierte en la model card de que la versión actual muestra signos de sobreajuste y produce errores gramaticales en algunos escenarios, por lo que recomienda no usarla todavía en producción. La licencia es Apache 2.0 y el único idioma declarado es el chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, tag `qwen3_5_text`) con cabezal MTP de decodificacion especulativa |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el ejemplo de despliegue usa `--max-model-len 16384` y el entrenamiento se asocia a `max_tokens` de 10240 |
| Tipos de cuantizacion | NVFP4 (este repo); la familia incluye BF16, FP8 (W8A8), GGUF Q8_0, GGUF IQ4_XS y GGUF Q4_K_M |
| Idiomas soportados | chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (NVFP4, 8-bit en tags) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer denso de 27B parámetros, y se especializa mediante ajuste fino sobre el dataset v15 (publicado como beileng/rewrite-v15). Según la model card, el entrenamiento emplea LoRA estratificado con rangos efectivos ajustados por módulo, junto con un cabezal MTP de decodificación especulativa entrenado mediante destilación KL on-policy. La cuantización NVFP4 de este repositorio usa la receta v3 del autor y conserva el cabezal MTP en BF16, con un conjunto de calibración de cuatro dominios derivado de v15.

El flujo de inferencia es específico: la entrada consiste en el texto original con marcas de puntuación por frase generadas por el scorer `jevnovel3 0.8B` (formato `【0.xxx】`, o `【NA】` si no hay scorer), precedido por el archivo `INSTRUCTION.txt` propio de rewrite4. El modelo produce una cadena de pensamiento de edición y luego el texto reescrito. El autor subraya que reutilizar el prompt de rewrite3 o prescindir de él degrada notablemente el resultado.

## Capacidades

- Reescritura de texto narrativo chino con eliminación de clichés y calcos del inglés.
- Cadena de pensamiento de edición explícita antes del texto final (etiquetas think).
- Diagnóstico por párrafos de fórmulas repetitivas, traducción literal, ritmo y descomposición de acciones.
- Preservación de la dirección argumental y de la personalidad de los personajes.
- Conservación de formato frontend: barras de estado y etiquetas HTML sin pérdida.
- Mantenimiento de idioma y dialecto en textos multilingües.
- Capacidad NSFW especializada respecto a la generación anterior.
- Decodificación especulativa MTP integrada para acelerar la generación en vLLM.
- No es un modelo de creación ni de continuación de novelas; su función es la reescritura.

## Casos de uso

- Limpieza de manuscritos generados por LLM: recibir el borrador con marcas de probabilidad de cliché y devolver una versión con registro natural, útil para editores que publican novelas web en serie.
- Preedición editorial asistida: el modelo emite primero un diagnóstico de problemas por párrafo, que un editor humano puede revisar antes de aceptar la reescritura.
- Integración en pipelines de publicación: el formato de entrada con marcas `【0.xxx】` permite encadenar el scorer `jevnovel3 0.8B` y este modelo de forma automatizada.
- Conservación de maquetación web: al preservar barras de estado y etiquetas HTML, encaja en flujos que publican capítulos con formato enriquecido sin romper el marcado.
- Reescritura de diálogos con personajes consistentes: la instrucción de mantener personalidad permite usarlo en series largas donde la coherencia de voces es crítica.
- Ajuste de estilo para distintos dialectos o variantes del chino: la capacidad de mantener idioma y dialecto sirve para adaptar un mismo texto a públicos regionales.
- Aceleración de servidores de inferencia: la variante NVFP4 con MTP k=2 está pensada para despliegues vLLM en GPU Blackwell con throughput alto.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). El autor sí incluye una ablación de parámetros de muestreo sobre cuatro textos reales de 1259 a 2997 caracteres (6 configuraciones × 3 repeticiones = 72 muestras), medida con la métrica JEV del scorer propio:

| Grupo de muestreo | Parametros | Tasa de truncado | JEV medio (menor es mejor) | Proporcion >= 0.3 |
|---|---|---|---|---|
| Baseline antiguo | t=0.90, p=0.95, rp=1.05 | 0/12 | 0.0659 | 3.3% |
| Solo sin penalizacion | t=0.90, p=0.95, rp=1.00 | 3/12 | 0.0860 | 6.1% |
| Penalizacion ligera | t=0.85, p=0.90, k=20, rp=1.02 | 1/12 | 0.1033 | 9.2% |
| Baja temperatura | t=0.80, p=0.85, k=20, rp=1.00 | 3/12 | 0.1304 | 15.0% |
| Recomendado por defecto | t=0.85, p=0.90, k=20, rp=1.00 | 0/12 | 0.1010 | 8.7% |

El texto original de referencia parte de un JEV de 0.1662 y una proporción ≥0.3 del 21,1%. El autor advierte que la métrica JEV no captura por sí sola la calidad literaria.

## Requisitos de hardware

- VRAM estimada: los pesos NVFP4 ocupan 19,7 GB (18,3 GiB); con caché KV en FP8 y `gpu-memory-utilization 0.85` se necesita una GPU con al menos 24 GB, y el autor apunta a 32-48 GB para trabajar con comodidad.
- GPU recomendadas: el formato NVFP4 exige GPU Blackwell para vLLM; el autor recomienda la variante FP8 (30,4 GB) para tarjetas de 48 GB o 72 GB y GGUF IQ4_XS (14,4 GB) para equipos de 16 GB.
- GPU de consumo: la variante NVFP4 no está pensada para GPU de consumo de generaciones anteriores; para 16 GB el autor recomienda IQ4_XS en GGUF y para 24 GB Q4_K_M.
- Despliegue: vLLM con `--speculative-config '{"method":"qwen3_5_mtp","num_speculative_tokens":2}'` y `--kv-cache-dtype fp8`; para GGUF, llama.cpp u Ollama.
- Latencia y throughput: no se publican cifras concretas; el MTP k=2 busca reducir la latencia de decodificación, pero no hay mediciones en la información disponible.
- Aviso de muestreo: con MTP activo en vLLM, `min_p` no está soportado (error 400); debe usarse `top_k=20` con `top_p=0.90`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-medium-nvfp4 | 27,3B denso | no disponible | Reescritura de novela web china, NVFP4 | Apache 2.0 | Hugging Face |
| rewrite4-medium-fp8 | 27,3B denso | no disponible | Misma tarea, FP8 W8A8, recomendado en produccion | Apache 2.0 | Hugging Face |
| rewrite4-medium-iq4xs | 27,3B denso | no disponible | Misma tarea, GGUF IQ4_XS para 16 GB | Apache 2.0 | Hugging Face |
| Qwen3.8-27B (base) | 27,3B denso | no disponible | Modelo generalista sin especializar | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos de reescritura en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte explícitamente de signos de sobreajuste en esta versión y recomienda no usarla todavía: aparecen errores gramaticales en algunos escenarios.
- El modelo está especializado exclusivamente en chino; no se declara soporte de otros idiomas.
- Riesgo de alucinación y de alteración de hechos, personajes o vocabulario pese a la instrucción de preservar la trama; el autor documenta pérdida de caracteres y confusiones de sujeto y objeto con ciertos parámetros.
- `repetition_penalty` debe mantenerse en 1.0: valores tan bajos como 1.02 provocan pérdida de caracteres, sustituciones extrañas y errores de concordancia.
- Es obligatorio usar el `INSTRUCTION.txt` de rewrite4; mezclar el prompt de rewrite3 o prescindir de él reduce drásticamente el efecto de limpieza.
- `max_tokens` debe fijarse en 10240 para evitar truncados en textos largos de 2500 a 3000 caracteres; la cadena de pensamiento suele ocupar entre 6000 y 10000 caracteres.
- La licencia Apache 2.0 permite uso comercial, pero el autor restringe el modelo a fines de investigación y prohíbe usos ilegales; conviene revisar esa declaración antes de desplegarlo.
- El formato NVFP4 requiere hardware Blackwell; no es portable a GPU anteriores sin reconvertir pesos.
- La métrica JEV procede de un scorer propio del autor y no equivale a una evaluación de calidad literaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beileng/rewrite4-medium-nvfp4
- Dataset v15: https://huggingface.co/datasets/beileng/rewrite-v15
- Variante BF16: https://huggingface.co/beileng/rewrite4-medium-bf16
- Variante FP8: https://huggingface.co/beileng/rewrite4-medium-fp8
- Variante GGUF Q8_0: https://huggingface.co/beileng/rewrite4-medium-q8_0
- Variante GGUF IQ4_XS: https://huggingface.co/beileng/rewrite4-medium-iq4xs
- Variante GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-medium-q4km
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
