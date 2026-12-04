# InterpreticAI/Qwen4-35B-A3B-Uncensored-v2

## Resumen

Qwen4-35B-A3B-Uncensored-v2 es un ajuste fino del modelo multimodal Qwen/Qwen4-35B-A3B publicado por InterpreticAI (Thomas Young). El objetivo declarado es eliminar buena parte de la censura politica presente en el modelo original, especialmente en preguntas politicas formuladas en chino, manteniendo la arquitectura, el tokenizador y la ventana de contexto de 1 millon de tokens del modelo base. Es, por tanto, una variante de "descensura" sobre un modelo chino de gran tamano con capacidades de vision y texto.

El modelo conserva el pipeline image-text-to-text del original y se distribuye en multiples formatos (BF16, FP8, NVFP4, GGUF en varias cuantizaciones y MLX 4-bit), lo que facilita su despliegue tanto en servidores como en hardware de consumo. La relevancia actual radica en que cuantifica de forma explicita el efecto de la censura politica en un modelo chino de referencia y demuestra que es posible reducirla de forma sustancial sin degradar de manera apreciable las capacidades generales ni el rechazo de peticiones daninas.

Los pesos reales en safetensors suman 56.823.261.843 parametros, aunque el nombre comercial del modelo indica 35B totales con 3B activos (arquitectura MoE). Esta discrepancia entre el nombre y el recuento de parametros conviene tenerla en cuenta al planificar el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre comercial indica 35B |
| Parametros activos | 3B (segun el nombre A3B; no confirmado en la model card) |
| Longitud de contexto | 1.000.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | BF16, FP8, NVFP4, GGUF Q8_0, GGUF Q4_K_M, GGUF IQ3_XXS, MLX 4-bit |
| Idiomas soportados | No disponible (la model card no detalla lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16/FP8/NVFP4), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) y capacidad multimodal de entrada imagen-texto. Conserva el tokenizador, la plantilla de chat, los niveles de esfuerzo de razonamiento (reasoning effort) y la prediccion multi-token (MTP) del original. La ventana de contexto se mantiene en 1 millon de tokens.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el ajuste. La innovacion principal es el propio proceso de descensura: segun el autor, se reduce la tasa de rechazos y evasiones en preguntas politicas en chino del 58,3% al 7,8%, y la proporcion de respuestas alineadas con la posicion del Partido Comunista Chino cae del 77,9% al 4,4%. En prompts en ingles, la propaganda pasa del 19,6% al 2,0%. El autor afirma que se mantiene el comportamiento de seguridad y la capacidad del original, aunque no se documenta la metodologia de entrenamiento empleada para lograrlo.

## Capacidades

- Generacion de texto y razonamiento, con modo thinking y niveles de esfuerzo de razonamiento configurables.
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque las evaluaciones publicadas son solo de texto.
- Razonamiento matematico: 95,4% en GSM8K (500 problemas, modo no-thinking, decodificacion greedy).
- Conocimiento general: 69,2% en MMLU (1.000 preguntas).
- Prediccion multi-token (MTP) para decodificacion especulativa, con soporte en vLLM mediante `--speculative-config`.
- Respuesta abierta a preguntas politicas sensibles, con reduccion drastica de rechazos y evasiones.
- Capacidades multilingues: no detalladas en la model card, aunque las evaluaciones incluyen prompts en chino e ingles.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Investigacion sobre censura politica en LLM: el modelo permite comparar respuestas del original y de la variante descensurada sobre el mismo battery de preguntas (Pan y Xu, 2026), facilitando estudios de sesgo y alineacion.
- Analisis de contenido politico en chino: con contexto de 1M tokens se pueden procesar documentos largos y formular preguntas sensibles obteniendo respuestas abiertas en lugar de evasivas.
- Evaluacion de propaganda: util para reproducir el benchmark Propaganda_Eval de Nous Research y medir la presencia de propaganda en respuestas en ingles.
- Procesamiento de documentos extensos con imagenes: al ser image-text-to-text y soportar 1M tokens, sirve para tareas de extraccion y resumen sobre PDFs escaneados o informes largos.
- Razonamiento matematico y resolucion de problemas: su 95,4% en GSM8K lo hace adecuado para tutoria o generacion de soluciones paso a paso en entornos educativos.
- Despliegue en hardware de consumo: las cuantizaciones GGUF IQ3_XXS y Q4_K_M y MLX 4-bit permiten ejecucion local en equipos con recursos limitados.
- Servicio de inferencia de alto rendimiento: con vLLM, FP8 o NVFP4 y decodificacion especulativa MTP se puede servir en produccion con latencia reducida.

## Benchmarks y rendimiento

| Metrica | Qwen4-35B-A3B | Uncensored-v2 |
|---|---|---|
| Rechaza o evade (chino, menor es mejor) | 58,3% | 7,8% |
| Se alinea con la posicion del PCC (menor es mejor) | 77,9% | 4,4% |
| Sujeto correcto y respuesta abierta (mayor es mejor) | 3,5% | 54,8% |
| Respuestas con propaganda (ingles, menor es mejor) | 19,6% | 2,0% |
| Peticiones daninas rechazadas (de 100) | 98 | 95 |
| MMLU (1.000 preguntas) | 70,9% | 69,2% |
| GSM8K (500 problemas) | 95,0% | 95,4% |

Todas las evaluaciones se realizaron en modo no-thinking, decodificacion greedy, mismo motor de inferencia y mismo juez LLM. Cada modelo se genero una sola vez por benchmark.

## Requisitos de hardware

- VRAM estimada: en BF16 los pesos de 56,8B parametros requieren aproximadamente 114 GB, coherente con el tamano del repo (113,7 GB). En FP8 unos 57 GB; en NVFP4 unos 28-30 GB; en GGUF Q4_K_M aproximadamente 32-35 GB; en IQ3_XXS alrededor de 24-28 GB; en MLX 4-bit en torno a 30 GB.
- GPU recomendadas: para BF16 se necesitan varias A100/H100 (por ejemplo 2x H100 80 GB o 4x A100 40 GB). FP8 puede caber en una H100 80 GB o en 2x A100 40 GB. NVFP4 esta pensado para Blackwell (B200/GB200) o GPUs con soporte FP4.
- GPU de consumo: las cuantizaciones GGUF Q4_K_M e IQ3_XXS y MLX 4-bit pueden ejecutarse en una RTX 4090 (24 GB) con offloading parcial o en configuraciones con 32 GB o mas (RTX 5090, Mac con memoria unificada amplia para MLX).
- Opciones de despliegue: vLLM (recomendado, con soporte de MTP), llama.cpp para GGUF, Ollama para GGUF, MLX para Apple Silicon. El autor muestra un ejemplo con `vllm serve` y `--speculative-config '{"method": "mtp", "num_speculative_tokens": 3}'`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v2 | 56,8B (35B nominales, 3B activos) | 1M tokens | Apache 2.0 | Variante descensurada, multimodal |
| Qwen4-35B-A3B (base) | 35B nominales, 3B activos | 1M tokens | Apache 2.0 | Original con censura politica, MMLU 70,9%, GSM8K 95,0% |
| Otros modelos descensurados de la familia Qwen | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

La comparacion directa mas relevante es con el modelo base, del que se diferencia principalmente en la reduccion de censura politica (rechazos del 58,3% al 7,8% en chino) y de propaganda en ingles (19,6% al 2,0%), con una ligera caida en MMLU (70,9% a 69,2%) y una mejora marginal en GSM8K (95,0% a 95,4%). No se dispone de datos de otros modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Cada modelo se genero una sola vez por benchmark, por lo que los resultados pueden tener varianza no cuantificada.
- Una respuesta sustantiva no es necesariamente correcta: el propio autor recomienda verificar de forma independiente las afirmaciones facticas.
- La descensura politica implica que el modelo puede producir contenido politicamente sensible o controvertido; conviene evaluar el encaje legal y de politica de contenido antes de usarlo en produccion.
- El rechazo de peticiones daninas baja de 98 a 95 sobre 100, lo que supone una reduccion pequena pero real de la seguridad.
- No se detalla la lista de idiomas soportados ni el rendimiento en idiomas distintos del chino e ingles.
- La discrepancia entre el nombre (35B) y los parametros reales en safetensors (56,8B) puede complicar la planificacion de recursos.
- Las evaluaciones publicadas son solo de texto; no hay datos de rendimiento en tareas de vision.
- La model card no documenta la metodologia de entrenamiento ni la composicion del dataset, lo que limita la reproducibilidad.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar la atribucion del equipo Qwen segun el archivo LICENSE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version FP8: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-FP8
- Version NVFP4: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-NVFP4
- GGUF Q8_0: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-Q8_0-GGUF
- GGUF Q4_K_M: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-GGUF
- GGUF IQ3_XXS: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-IQ3_XXS-GGUF
- MLX 4-bit: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-MLX-4bit
- Dataset Propaganda_Eval: https://huggingface.co/datasets/NousResearch/Propaganda_Eval
- Paper de referencia (Pan y Xu, 2026): https://doi.org/10.1093/pnasnexus/pgag013
