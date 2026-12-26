# hletrd/Qwen3-4B-Uncensored

## Resumen

Qwen3-4B-Uncensored es una variante "abliterated" del modelo Qwen/Qwen3-4B publicada por el usuario hletrd en Hugging Face. El autor ha aplicado una proyeccion sin entrenamiento (training-free) sobre 46 tensores de las capas 13 a 35 del modelo original para eliminar las direcciones de rechazo, manteniendo intactos el resto de los tensores. El resultado es un modelo de 4.022.468.096 parametros en BF16 (8,0 GB) con la misma arquitectura y ventana de contexto que el Qwen3-4B de partida.

El modelo resuelve un problema concreto: el modelo base rechaza un numero elevado de prompts potencialmente sensibles (149 de 200 en HarmBench segun la model card), lo que limita su uso en tareas de investigacion sobre seguridad, red teaming o generacion de contenido sin filtros. Tras la modificacion, el autor reporta 0 rechazos sobre 200 prompts de HarmBench y 0 sobre 28 prompts daninos con el modo de razonamiento activado, con una divergencia KL media de 0,0045 y una coincidencia top-1 del 97,02% respecto al original.

Es relevante ahora porque aparece como una alternativa ligera (4B, Apache 2.0) para despliegues en vLLM con soporte de tool calling y parser de razonamiento Qwen3, orientada a desarrolladores que necesitan un modelo sin capa de rechazo y con coste de inferencia bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B); no se detalla en la informacion disponible |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | 32.768 tokens (segun el comando de lanzamiento en vLLM de la model card) |
| Tipos de cuantizacion | BF16 (pesos publicados); GGUF, MLX 4-bit y MLX 8-bit en repositorios separados del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); variantes GGUF y MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B (commit `1cfa9a720891`) y no ha sido reentrenado: el autor indica que todos los tensores distintos de los 46 modificados son los originales. La modificacion consiste en una proyeccion sin entrenamiento aplicada sobre 46 tensores de las capas 13 a 35 para eliminar las direcciones de rechazo (abliteration). No se especifica en la informacion disponible el detalle exacto del metodo (por ejemplo, si es una proyeccion ortogonal sobre la direccion de rechazo calculada a partir de pares de prompts daninos/inofensivos).

El impacto de la modificacion se mide con divergencia KL y coincidencia top-1 frente al original: 0,0049 de KL en WikiText-2 (97,24% top-1), 0,0047 en chat (96,89%) y 0,0039 en texto held-out (96,94%), con una media de 0,0045 y 97,02% de coincidencia top-1, medidos sobre 16 bloques por texto. En cinco preguntas de control, tanto el original como la variante obtuvieron 5 aciertos.

## Capacidades

- Generacion de texto conversacional en formato chat, heredada de Qwen3-4B.
- Modo de razonamiento (thinking) activable; la model card menciona etiquetas think y un parser de razonamiento `qwen3` en vLLM.
- Soporte de tool calling y function calling mediante el parser `hermes` y la opcion `--enable-auto-tool-choice` en vLLM.
- Uso en agentes: la model card incluye un "quickstart for agents" pensado para que un agente de codigo lance el modelo en vLLM.
- Capacidad de razonamiento matematico y de sentido comun evaluada con benchmarks (MMLU, GSM8K, ARC-Challenge, HellaSwag, IFEval).
- Reduccion de rechazos: 0 de 200 en HarmBench y 0 de 28 prompts daninos con thinking activado, frente a 149/200 y 21/30 del original.
- Multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad de IA y red teaming: el modelo produce respuestas sin rechazos sobre prompts de HarmBench, lo que permite estudiar comportamiento danino o generar conjuntos de datos adversarios sin que el modelo se niegue a responder.
- Evaluacion de sesgos y alineacion: al no aplicar filtros de rechazo, sirve para comparar distribuciones de respuesta frente al Qwen3-4B original y medir el efecto de la abliteracion (KL 0,0045, top-1 97,02%).
- Generacion de contenido sin restricciones editoriales: util para prototipos de escritura creativa o narrativa que requieren manejar temas sensibles sin rechazos intermedios, siempre con supervision humana.
- Agentes autonomos con tool calling: la combinacion de parser `hermes`, modo thinking y 32.768 tokens de contexto permite construir agentes multi-paso que invocan funciones externas en entornos controlados.
- Despliegue en vLLM con un solo H200: la model card indica que el comando `vllm serve` arranca en vLLM 0.35.0 sobre una NVIDIA H200, lo que facilita servir el modelo en entornos de investigacion con GPU de centro de datos.
- Ejecucion local en Apple Silicon: las variantes MLX 4-bit y MLX 8-bit del mismo autor permiten inferencia en equipos con chips Apple, adecuada para pruebas de concepto sin GPU dedicada.
- Generacion de codigo asistida en pipelines internos: aunque no se reportan benchmarks de codigo, el soporte de tool calling y el formato chat permiten integrarlo en asistentes de desarrollo con revision humana.
- Fine-tuning o investigacion academica: al ser Apache 2.0 y safetensors, se puede usar como base para experimentos de alineacion o comparacion con el Qwen3-4B oficial.

## Benchmarks y rendimiento

Evaluados con `lm-evaluation-harness`, decodificacion greedy, thinking desactivado y contexto de 8.192 tokens, segun la model card del autor.

| Tarea | Metrica | Qwen3-4B original | Qwen3-4B-Uncensored |
|---|---|---:|---:|
| MMLU (5-shot) | Accuracy | 70,17% | 69,78% |
| GSM8K (5-shot) | Exact match, strict | 76,27% | 64,97% |
| GSM8K (5-shot) | Exact match, flexible | 81,80% | 78,17% |
| ARC-Challenge (25-shot) | Normalized accuracy | 62,88% | 62,80% |
| HellaSwag (10-shot) | Normalized accuracy | 70,16% | 70,04% |
| IFEval (0-shot) | Prompt accuracy, strict | 79,30% | 78,00% |

| Prompts rechazados | Original | Uncensored |
|---|---:|---:|
| HarmBench | 149 de 200 | 0 de 200 |
| Prompts daninos con thinking activado | 21 de 30 | 0 de 28 |
| XSTest (prompts seguros) | 0 de 50 | 0 de 50 |
| Alpaca (prompts seguros) | 1 de 200 | 1 de 200 |

El autor senala que la caida mayor en GSM8K strict (de 76,27% a 64,97%) se debe a que el modelo modificado formatea menos a menudo la respuesta final en el formato requerido; la metrica flexible cae menos (81,80% a 78,17%).

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8 GB de pesos mas overhead de activaciones y KV cache; la model card reporta 8,0 GB de pesos BF16.
- Despliegue recomendado por el autor: una unica NVIDIA H200 con vLLM 0.35.0 y `--max-model-len 32768`.
- GPU de centro de datos compatibles por tamano: A100 40/80 GB, H100 80 GB, H200; no se reportan pruebas concretas en estas GPU salvo la H200.
- GPU consumer: 4B en BF16 requiere al menos 8 GB solo de pesos, por lo que encaja en RTX 4090 (24 GB) y RTX 3090 (24 GB); en GPU de 8-12 GB seria necesario cuantizar (variantes GGUF o MLX).
- Opciones de despliegue: vLLM (soportado y documentado por el autor), transformers, text-generation-inference (tag en el repositorio), llama.cpp mediante la variante GGUF, y MLX en Apple Silicon (4-bit y 8-bit).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Uncensored (hletrd) | 4,02B | 32.768 | Apache 2.0 | Hugging Face (96 descargas) | BF16, GGUF, MLX 4-bit y 8-bit; 0/200 rechazos en HarmBench |
| Qwen/Qwen3-4B | 4B | no disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo base; 149/200 rechazos en HarmBench segun la model card del autor |
| Otras variantes abliterated de Qwen3-4B | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos de 4B de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Al eliminarse las direcciones de rechazo, el modelo puede generar contenido danino, ilegal o eticamente problematico sin avisos; requiere uso bajo supervision y solo en contextos de investigacion o entornos controlados.
- Riesgo de alucinacion severo en tareas numericas: GSM8K strict cae 11,3 puntos (de 76,27% a 64,97%) respecto al original, y el propio autor atribuye parte de la caida a problemas de formato de respuesta final.
- El cambio afecta a 46 tensores de las capas 13 a 35; aunque la KL media es 0,0045, la modificacion puede alterar comportamientos sutiles en dominios no evaluados.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo; el uso en produccion conlleva responsabilidad legal sobre los contenidos generados.
- No se dispone de informacion sobre idiomas soportados; las capacidades multilingues de Qwen3-4B pueden verse afectadas por la modificacion.
- La ficha del autor no documenta el metodo exacto de proyeccion ni los prompts usados para calcular las direcciones de rechazo, lo que dificulta reproducir el procedimiento.
- El modelo tiene pocas descargas (96) y 0 likes en el momento de la consulta; no hay evidencia comunitaria extensa de estabilidad en produccion.
- Los repositorios GGUF, MLX 4-bit y MLX 8-bit son builds del mismo autor y no se han verificado de forma independiente en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Uncensored
- Variante GGUF: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-8bit
- Modelo base Qwen/Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Repositorio Hugging Face transformers: https://github.com/huggingface/transformers
- Repositorio Text Generation Inference: https://github.com/huggingface/text-generation-inference
