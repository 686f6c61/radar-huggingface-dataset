# 96kevinli29/Qwen3-8B-SFT-Math-90k-ep3

## Resumen

Qwen3-8B-SFT-Math-90k-ep3 es un checkpoint de investigación creado por 96kevinli29 junto con la comunidad Sea-Fill. Se trata de Qwen3-8B-Base, el modelo base de 8 mil millones de parámetros de Qwen, tras tres épocas de fine-tuning supervisado (SFT) a nivel de parámetros completos sobre un subconjunto matemático de 90.000 filas del dataset OpenR1-Math-220k. El formato de entrenamiento sigue el patrón de razonamiento largo: cadenas de pensamiento delimitadas por etiquetas think seguidas de una respuesta final en formato "boxed".

El propósito del modelo es de reproducibilidad: el checkpoint documentado de esta receta, con los números de benchmarks publicados, es Qwen3-8B-SFT (SeaFill2025/Qwen3-8B-SFT), mientras que esta versión conserva los pesos de la época 3. No es un asistente generalista, sino un modelo especializado en razonamiento matemático con chain-of-thought, útil para investigadores que estudian recetas de SFT sobre modelos base. El entrenamiento se realizó con verl y FSDP en el superordenador MeluXina (LuxProvide).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (causal-lm), familia Qwen3 |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos en bf16/fp16; repo de 16,4 GB) |
| Idiomas soportados | Ingles (entrenamiento y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B-Base, un transformer decoder-only de la familia Qwen3. Sobre él se aplicó un fine-tuning supervisado de parámetros completos (full-parameter SFT, sin LoRA ni otras técnicas parametrizadas) durante tres épocas sobre 90.000 filas matemáticas del dataset OpenR1-Math-220k, el corpus de razonamiento matemático destilado de DeepSeek-R1 del proyecto OpenR1 de Hugging Face. Cada ejemplo de entrenamiento consiste en un razonamiento largo delimitado por etiquetas think seguido de una respuesta final en formato `\boxed{}`.

El entrenamiento se llevó a cabo con el framework verl (volcengine) sobre FSDP (Fully Sharded Data Parallel) en MeluXina, el superordenador de LuxProvide en Luxemburgo. El código de entrenamiento está disponible en el repositorio base-model-sft-verl. No se aplicó ninguna etapa posterior de RL (RLHF, DPO, GRPO), por lo que el comportamiento del modelo procede exclusivamente del SFT. La receta equivalente de 4B parámetros se publicó como Qwen3-4B-SFT-Math por el mismo autor.

## Capacidades

- Razonamiento matemático con chain-of-thought largo: genera primero una cadena de razonamiento extensa (entre etiquetas think) y después una respuesta final en formato boxed.
- Resolución de problemas matemáticos de estilo competición (el dataset OpenR1-Math-220k procede de problemas con soluciones destiladas de DeepSeek-R1).
- Generación de texto conversacional en inglés mediante la plantilla de chat de Qwen (tokens `<|im_end|>`, id 151645, para terminar las respuestas).
- No se anuncia soporte de tool calling, function calling, visión, audio ni modo de agentes.
- Al ser un SFT puramente matemático, no está pensado como asistente generalista: capacidades fuera del dominio matemático pueden haberse degradado respecto al modelo base.

## Casos de uso

- Investigación en recetas de SFT matemático: sirve como checkpoint de la época 3 para estudiar la evolución del rendimiento a lo largo de las épocas, comparar con otros checkpoints y reproducir los experimentos de la comunidad Sea-Fill.
- Punto de partida para RL posterior: al tratarse de un modelo base + SFT sin etapa de RL, es un candidato natural para inicializar entrenamientos de RL tipo GRPO/PPO sobre razonamiento matemático con verl.
- Resolución de problemas de matemáticas de competición: dado un problema difícil en inglés, el modelo produce un razonamiento largo paso a paso; la propia model card recomienda asignar un valor grande de `max_new_tokens` para los problemas más duros.
- Evaluación de destilación de razonamiento: permite analizar cómo el SFT sobre datos destilados de DeepSeek-R1 transfiere patrones de razonamiento largo a un modelo base de 8B.
- Generación de soluciones matemáticas sintéticas: puede usarse para generar cadenas de razonamiento y respuestas boxed que alimenten nuevos datasets de entrenamiento.
- Pipeline de investigación académica: la licencia Apache 2.0 y el código de entrenamiento público (base-model-sft-verl) permiten integrarlo en flujos de trabajo de laboratorio sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este checkpoint. La model card remite explícitamente a Qwen3-8B-SFT (SeaFill2025/Qwen3-8B-SFT), el checkpoint documentado de esta misma receta, como la versión que contiene los números de evaluación. No se han incluido esos datos al no formar parte de la información proporcionada y no poder verificarse su correspondencia exacta con esta época 3.

## Requisitos de hardware

- El repo ocupa 16,4 GB en safetensors, lo que sugiere pesos en bf16/fp16: se estiman unos 16-17 GB de VRAM para inferencia en precisión completa, más margen para el KV cache (relevante si se usan valores altos de `max_new_tokens`, recomendados para problemas difíciles).
- Con cuantización a 4 bits, el modelo cabría en GPUs de consumo de 12-16 GB (RTX 4090, RTX 3090), aunque no hay pesos cuantizados oficiales publicados; habría que cuantizarlos por cuenta propia.
- Para inferencia en precisión completa: una RTX 4090 (24 GB) o una A100/H100 de 40-80 GB son opciones adecuadas.
- Para servir el modelo: al estar en formato transformers/safetensors es compatible con vLLM, TGI y las pipelines de transformers; la conversión a GGUF para llama.cpp u Ollama sería necesaria de forma manual (no disponible en el repo).
- Latencia y throughput: no disponible. Ten en cuenta que el estilo de razonamiento largo implica respuestas con muchos tokens, lo que aumenta el tiempo por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Etapa | Datos/Dominio | RL posterior | Licencia |
|---|---|---|---|---|---|
| Qwen3-8B-SFT-Math-90k-ep3 (este) | 8,19B | SFT, epoca 3 | 90k filas OpenR1-Math-220k | No | Apache 2.0 |
| Qwen3-8B-SFT (SeaFill2025) | 8,19B | SFT (release documentado) | Misma receta 90k | No | Apache 2.0 |
| Qwen3-4B-SFT-Math (96kevinli29) | ~4B | SFT | Receta equivalente en 4B | No | no disponible |
| Qwen/Qwen3-8B-Base | 8,19B | Modelo base preentrenado | Preentrenamiento general | No | Apache 2.0 |

Este checkpoint se distingue del release documentado (Qwen3-8B-SFT) únicamente por corresponder a la época 3 del entrenamiento, conservado con fines de reproducibilidad; los benchmarks oficiales de la receta están en aquel. Frente al modelo base, añade la capacidad de razonamiento matemático con cadenas de pensamiento largas.

## Limitaciones y advertencias

- SFT puramente matemático sin etapa de RL: la model card lo declara explícitamente como checkpoint de investigación, no como asistente generalista. El comportamiento en conversación general, código o tareas no matemáticas puede ser pobre o errático.
- Riesgo de alucinación elevado fuera del dominio matemático: al no haber alineación con preferencias humanas (RLHF/DPO), el modelo puede generar respuestas incorrectas con apariencia de razonamiento riguroso.
- Las cadenas de razonamiento largas consumen muchos tokens: sin un `max_new_tokens` generoso, las respuestas a problemas difíciles pueden cortarse antes de llegar a la solución final.
- Idioma: entrenado y documentado en inglés; el rendimiento en castellano no está garantizado ni evaluado.
- Sesgos conocidos: no disponibles; al heredar de OpenR1-Math-220k (datos destilados de DeepSeek-R1), el estilo y posibles errores del modelo profesor pueden transferirse a las salidas.
- Contexto: la longitud de contexto no está documentada en la model card; consulta la ficha de Qwen3-8B-Base para el valor original de la familia Qwen3.
- Licencia: Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigación sin evaluación publicada propia, se desaconseja su uso en producción sin validación previa.
- Descargas muy bajas (117) y sin likes: comunidad de usuarios reducida, lo que implica menos feedback y menos residuos de problemas detectados.

## Enlaces

- Model card: https://huggingface.co/96kevinli29/Qwen3-8B-SFT-Math-90k-ep3
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Checkpoint documentado de la receta (con benchmarks): https://huggingface.co/SeaFill2025/Qwen3-8B-SFT
- Contraparte 4B: https://huggingface.co/96kevinli29/Qwen3-4B-SFT-Math
- Código de entrenamiento: https://github.com/96kevinli29/base-model-sft-verl
- Framework verl: https://github.com/volcengine/verl
- Comunidad Sea-Fill: https://huggingface.co/SeaFill2025
