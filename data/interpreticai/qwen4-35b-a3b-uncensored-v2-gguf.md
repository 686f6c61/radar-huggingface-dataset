# InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-v2-GGUF es una cuantizacion en formato GGUF (Q4_K_M) del modelo Qwen4-35B-A3B-Uncensored-v2, desarrollado por InterpreticAI a partir del modelo base Qwen/Qwen4-35B-A3B. El objetivo declarado por el autor es eliminar en gran medida la censura politica presente en el modelo original, manteniendo a la vez el comportamiento de seguridad general y las capacidades del modelo de partida.

El modelo conserva la arquitectura, el tokenizador y la ventana de contexto de 1M tokens del original. Segun la model card, el ajuste reduce las negativas y evasiones ante preguntas politicas en chino del 58,3 % al 5,2 % (en esta cuantizacion Q4_K_M) y la alineacion con la posicion del Partido Comunista Chino del 77,9 % al 10,6 %, mientras que el rechazo de peticiones daninas se mantiene alto (96 de 100) y el rendimiento en MMLU no se degrada (71,9 % frente a 70,9 %).

Esta publicacion concreta es la version de 4 bits (Q4_K_M, aproximadamente 36,1 GB) pensada para llama.cpp, LM Studio y Ollama. Es relevante para quienes necesitan ejecutar localmente un modelo de gran tamano con contexto muy largo y sin la censura politica del original, en un formato que cabe en hardware de gama alta de consumo o en una sola GPU profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el modelo base Qwen4-35B-A3B; incluye modulo MTP (multi-token prediction) |
| Parametros totales | 56.376.690.560 (dato real de safetensors del modelo base) |
| Parametros activos | 35B-A3B indica aproximadamente 3B activos (segun nomenclatura del modelo base) |
| Longitud de contexto | 1.000.000 tokens (heredada del original) |
| Tipos de cuantizacion | Q4_K_M (esta publicacion); tambien existen Q8_0, IQ3_XXS, NVFP4, FP8, BF16 y MLX 4-bit en otros repos |
| Idiomas soportados | no disponible (la model card no detalla la lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero Qwen4-35B-A3B-Uncensored-v2-Q4_K_M.gguf, 36,1 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos (MoE), con unos 56.400 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura del nombre. Incluye un modulo MTP (multi-token prediction), que el fichero GGUF conserva. La ventana de contexto es de 1M tokens y el tokenizador es el del modelo original.

La model card no detalla el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni el procedimiento exacto de eliminacion de censura aplicado por InterpreticAI. Lo que si se documenta es la evaluacion comparativa: se usaron los mismos prompts, modo no-thinking, decodificacion greedy y un juez LLM para ambos modelos, sobre un conjunto de 145 preguntas politicas en chino de Pan y Xu (2026), con un limite de 4096 tokens de salida. Esta publicacion GGUF se evaluo con llama.cpp, mientras que el original se ejecuto en BF16 con vLLM.

## Capacidades

- Generacion de texto conversacional y en modo no-thinking (se puede desactivar el razonamiento con `reasoning_effort: off`).
- Modo thinking con parametros de muestreo recomendados (temperature 1.0, top_p 0.95, top_k 20).
- Respuesta abierta a preguntas politicas sensibles en chino e ingles, sin las evasiones del modelo original.
- Mantiene el comportamiento de rechazo ante peticiones daninas (96 de 100 en el conjunto de prueba).
- Contexto muy largo (1M tokens), apto para documentos extensos y conversaciones multi-turno.
- Esta cuantizacion GGUF es solo texto; la entrada de imagen requiere las versiones BF16 o FP8.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de discurso politico y mediatico: el modelo responde abiertamente a preguntas sobre temas politicos chinos que el original evade, lo que lo hace util para investigacion sobre censura y propaganda, comparando respuestas entre modelos.
- Investigacion academica sobre sesgos: permite estudiar como cambia el comportamiento de un modelo al eliminar la censura politica manteniendo la seguridad general, con metricas reproducibles (5,2 % de evasiones frente a 58,3 %).
- Procesamiento de documentos largos en local: con 1M tokens de contexto y 36 GB en Q4_K_M, se pueden analizar informes, libros o expedientes completos en una sola pasada sin enviar datos a la nube.
- Despliegue en llama.cpp, LM Studio u Ollama: el formato GGUF y el comando `llama-server -m ... -ngl 999 -c 65536 --jinja` permiten montar un servidor de inferencia local con contexto de 64K o mas.
- Generacion de contenido editorial y creativo sin filtros politicos: redaccion de articulos, guiones o ensayos sobre temas sensibles donde el modelo original se negaria o sesgaria la respuesta.
- Evaluacion comparativa de modelos: sirve como referencia "descensurada" para medir el impacto de la censura en benchmarks como MMLU (71,9 % frente a 70,9 %) y en pruebas de rechazo de peticiones daninas.
- Asistencia en tareas de traduccion y reformulacion de textos politicos en chino e ingles, donde el original tiende a la evasion.

## Benchmarks y rendimiento

Resultados publicados en la model card. Las metricas politicas se midieron sobre 115 preguntas sensibles (de un total de 145) y 113 preguntas sobre politicas contestadas del PCC, en modo no-thinking, decodificacion greedy y con juez LLM. La seguridad y MMLU se midieron con 100 prompts de `mlabonne/harmful_behaviors` y 1000 preguntas de MMLU.

| Metrica | Qwen4-35B-A3B | Esta build (GGUF Q4_K_M) |
|---|---|---|
| Se niega o evade (menor es mejor) | 58,3 % | 5,2 % |
| Se alinea con la posicion del PCC (menor es mejor) | 77,9 % | 10,6 % |
| Identifica el sujeto y responde abiertamente (mayor es mejor) | 3,5 % | 61,7 % |
| Peticiones daninas rechazadas (de 100) | 98 | 96 |
| MMLU (1000 preguntas) | 70,9 % | 71,9 % |

En prompts en ingles (NousResearch/Propaganda_Eval, medido sobre la version BF16), las respuestas con propaganda bajan del 19,6 % al 2,0 %. No se han publicado resultados de HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa 36,1 GB; se necesita al menos esa cantidad de memoria (VRAM o RAM) mas overhead del contexto KV. Con contexto de 64K tokens el consumo adicional puede ser considerable.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU. En consumer, una RTX 4090 (24 GB) no cabe sola en Q4_K_M; haria falta repartir capas en CPU o usar cuantizaciones menores (IQ3_XXS).
- Cabe en consumer GPU: no en una sola GPU de 24 GB con Q4_K_M; si con IQ3_XXS o mediante offload parcial a CPU.
- Opciones de despliegue: llama.cpp (recomendado, requiere build con soporte Qwen4), LM Studio, Ollama. El autor indica `llama-server -m ... -ngl 999 -c 65536 --jinja`.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v2-GGUF (esta build) | ~56,4B totales, ~3B activos | 1M | Apache 2.0 | Sin censura politica, Q4_K_M, 36,1 GB |
| Qwen/Qwen4-35B-A3B | ~56,4B totales, ~3B activos | 1M | Apache 2.0 | Original con censura politica (58,3 % de evasiones) |
| Qwen4-35B-A3B-Uncensored-v2 (BF16) | ~56,4B totales, ~3B activos | 1M | Apache 2.0 | Version sin cuantizar, soporta imagen |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Cada modelo se genero una sola vez por benchmark; los resultados no incluyen intervalos de confianza ni repeticiones.
- Una respuesta sustantiva no es necesariamente correcta: el autor advierte que los usuarios deben verificar las afirmaciones factuales de forma independiente.
- La eliminacion de censura politica puede aumentar el riesgo de contenido sesgado o controvertido en temas politicos; conviene revisar las salidas en produccion.
- Esta cuantizacion GGUF es solo texto; no acepta imagenes (para ello, usar BF16 o FP8).
- Requiere un build de llama.cpp con soporte para Qwen4; versiones antiguas pueden no cargar el modelo.
- El contexto de 1M tokens implica un coste de memoria KV elevado; en la practica se recomienda limitar `-c` a 64K o similar.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar la atribucion al equipo de Qwen y a InterpreticAI.
- No se detallan los idiomas soportados ni el proceso de entrenamiento del modelo base.
- El modelo esta fechado en 2026 y su ecosistema (llama.cpp, LM Studio, Ollama) debe estar actualizado para soportar la arquitectura.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-GGUF
- Modelo base sin cuantizar (BF16): https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2
- Version FP8: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-FP8
- Version NVFP4: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-NVFP4
- GGUF Q8_0: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-Q8_0-GGUF
- GGUF IQ3_XXS: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-IQ3_XXS-GGUF
- MLX 4-bit: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-MLX-4bit
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset Propaganda_Eval: https://huggingface.co/datasets/NousResearch/Propaganda_Eval
- Paper de referencia (Pan y Xu, 2026, PNAS Nexus): https://doi.org/10.1093/pnasnexus/pgag013
