# kazako5er/Qwen3-SuperMathTies-0.6B

## Resumen

Qwen3-SuperMathTies-0.6B es un modelo de lenguaje causal de 0,6B parámetros (751.632.384 pesos según los metadatos del Hub) obtenido mediante la fusión de tres modelos con la técnica TIES-Merging, implementada con mergekit. Lo publica el usuario kazako5er y combina Qwen/Qwen3-0.6B como base con dos especializaciones: suayptalha/Qwen3-0.6B-Math-Expert (matemáticas) y kilian-group/PhantomReasoning-Qwen3-0.6B-gsminf (razonamiento, entrenado con GRPO sobre GSM8K). El objetivo declarado es mejorar el rendimiento en problemas matemáticos de nivel de instituto, grado universitario y posgrado manteniendo el formato conversacional de Qwen3.

La relevancia de esta ficha radica en que demuestra una vía de bajo coste para especializar modelos pequeños: en lugar de reentrenar, se fusionan checkpoints ya ajustados (SFT + GRPO) con un método de fusión que resuelve interferencias entre parámetros (TIES). El resultado es un modelo de 0,6B con ventana de contexto de 32.768 tokens (40.960 posiciones máximas en los embeddings), licencia MIT y soporte multilingüe (inglés, chino, árabe, amárico y otros), pensado para ejecutarse en hardware muy modesto.

El modelo está disponible en precisión bfloat16 y cuenta con una versión cuantizada GGUF Q6_K publicada por el mismo autor. Su perfil de uso es el de un asistente matemático conversacional con modo de razonamiento activable, apto para despliegue en GPU de consumo y en entornos de inferencia ligeros como vLLM o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3), 28 capas (layer_range [0, 28] en la configuración de fusión) |
| Parametros totales | 751.632.384 (0,6B según el autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (40.960 posiciones máximas en los embeddings) |
| Tipos de cuantizacion | bfloat16 (bf16) original; GGUF Q6_K publicado aparte |
| Idiomas soportados | Inglés, chino, árabe, amárico y otros (multilingüe) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers); GGUF en el repo cuantizado |

## Arquitectura y entrenamiento

El modelo es una fusión TIES (TIES-Merging, arXiv:2306.01708) de tres checkpoints con la misma arquitectura Qwen3-0.6B. La configuración YAML publicada indica `merge_method: ties`, `int8_mask: true` y `normalize: true`, con tres fuentes que cubren el rango de capas [0, 28]: Qwen3-0.6B-Math-Expert (densidad 0,5, peso 0,5), PhantomReasoning-Qwen3-0.6B-gsminf (densidad 0,5, peso 0,5) y el Qwen3-0.6B original como base. TIES poda los parámetros menos relevantes de cada fuente (densidad 0,5), resuelve los signos conflictivos entre modelos y normaliza los pesos resultantes antes de combinarlos.

Los modelos de origen aportan especializaciones complementarias: Math-Expert está orientado a matemáticas y PhantomReasoning fue entrenado con SFT y GRPO sobre GSM8K (según la descripción del autor, "SFT + GRPO"). El modelo resultante se optimiza en bfloat16 y hereda el tokenizador y la plantilla de chat de Qwen3, incluyendo la opción `enable_thinking` para activar el modo de razonamiento paso a paso. No se dispone de datos sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO en el modelo final: la fusión no añade entrenamiento adicional más allá de los checkpoints de origen.

## Capacidades

- Generación de texto y razonamiento matemático paso a paso, con salida de respuesta final en formato `\boxed{}` según el ejemplo de la model card.
- Modo de razonamiento activable mediante la plantilla de chat de Qwen3 (`enable_thinking=True`), con etiquetas think en la salida.
- Resolución de problemas de matemáticas de nivel de instituto, grado universitario y posgrado (objetivo declarado del autor).
- Conversación multi-turno con plantilla de chat (rol user/assistant).
- Capacidades multilingües: inglés, chino, árabe, amárico y otros idiomas.
- Compatible con text-generation-inference y endpoints de Hugging Face.
- Soporte de inferencia con vLLM usando `--enable-reasoning --reasoning-parser deepseek_r1`.
- No se documenta soporte explícito de tool calling, function calling, visión, audio ni agentes multi-paso en la información disponible.

## Casos de uso

- Asistente matemático para estudiantes: el modelo resuelve ecuaciones y problemas de álgebra, cálculo o estadística con razonamiento paso a paso y respuesta final en `\boxed{}`, adecuado para un tutor conversacional que explica el procedimiento en lugar de solo dar el resultado.
- Generación de ejercicios y soluciones: con 32.768 tokens de contexto se pueden pasar enunciados largos o varios problemas encadenados y obtener desarrollos completos, útil para plataformas de práctica matemática.
- Corrección y verificación de soluciones: el modo de razonamiento permite pedir al modelo que revise un desarrollo dado y señale el paso erróneo, integrándolo en un pipeline de feedback automático.
- Despliegue en hardware de consumo: al ser un modelo de 0,6B en bf16 (aproximadamente 1,5 GB de pesos) o en GGUF Q6_K, puede ejecutarse en una GPU de gama media o incluso en CPU con llama.cpp, lo que lo hace viable para demos locales y prototipos.
- Servicio de inferencia ligero con vLLM: la model card incluye el comando `vllm serve` con parser de razonamiento, pensado para exponer el modelo como API compatible con OpenAI en un servidor modesto.
- Filtrado y preprocesado de datos matemáticos: el modelo puede clasificar o reformular enunciados y soluciones dentro de un pipeline de curación de datasets, aprovechando su contexto largo y su especialización.
- Investigación sobre fusión de modelos: sirve como caso reproducible de TIES-Merging con configuración YAML pública, útil para estudiar cómo se comportan las fusiones de checkpoints SFT y GRPO en modelos pequeños.

## Benchmarks y rendimiento

La model card incluye una comparativa gráfica (`bench.png`) y las tablas originales de `lm-eval` (`txt.txt`), pero los valores numéricos no están disponibles en la información proporcionada. Los modelos comparados en la imagen son: SuperMathTies, Math-Expert, PhantomReasoning, RSI Iteration 1, Qwen3-0.6B original, GanitLLM SFT+CGRPO, OpenR1 Math SFT, OPD Distill TeacherSFT, Math and Code Reasoning, R1-SFT, Qwen3-8B-SFT, Kimina-Prover-RL y Kimina-Prover-Distill.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en bfloat16 (tamaño del repo: 1,5 GB); alrededor de 0,6-0,7 GB en GGUF Q6_K.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente; funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problemas de memoria.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna; también es viable en CPU con llama.cpp.
- Opciones de despliegue: transformers, vLLM (`vllm serve kazako5er/Qwen3-SuperMathTies-0.6B --max-model-len 32768 --enable-reasoning --reasoning-parser deepseek_r1`), llama.cpp/Ollama con la versión GGUF Q6_K, y text-generation-inference (etiqueta `text-generation-inference` en el Hub).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-SuperMathTies-0.6B | 0,6B | 32.768 (40.960 máx.) | Fusión TIES de Math-Expert + PhantomReasoning + Qwen3 | MIT | Hugging Face (bf16 y GGUF Q6_K) |
| Qwen/Qwen3-0.6B | 0,6B | 32.768 (40.960 máx.) | Modelo base generalista de Qwen | Apache 2.0 (según Qwen3) | Hugging Face |
| suayptalha/Qwen3-0.6B-Math-Expert | 0,6B | 32.768 (heredado de Qwen3) | SFT especializado en matemáticas | No disponible en la información | Hugging Face |
| kilian-group/PhantomReasoning-Qwen3-0.6B-gsminf | 0,6B | 32.768 (heredado de Qwen3) | SFT + GRPO sobre GSM8K | No disponible en la información | Hugging Face |

Los datos de rendimiento comparativo entre estos modelos no están disponibles en la información proporcionada, por lo que no se puede afirmar cuantitativamente la mejora de la fusión frente a sus componentes.

## Limitaciones y advertencias

- Riesgo de alucinación: al ser un modelo de 0,6B, la fiabilidad en problemas matemáticos complejos es limitada; conviene verificar las soluciones en entornos de producción.
- Sesgos conocidos: no se documentan sesgos específicos, pero hereda los del modelo base Qwen3-0.6B y de los datasets de entrenamiento de los checkpoints fusionados.
- Limitaciones de contexto e idioma: el contexto efectivo es de 32.768 tokens (aunque los embeddings admiten 40.960 posiciones); el soporte multilingüe está declarado para inglés, chino, árabe y amárico, sin garantías de calidad en otros idiomas.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero los modelos de origen pueden tener condiciones propias que conviene revisar antes de un despliegue comercial.
- Caveats para producción: el modelo se distribuye sin garantías de calidad; la fusión TIES con densidad 0,5 puede degradar capacidades generales del modelo base no relacionadas con matemáticas. El modo de razonamiento consume muchos tokens de salida (el ejemplo usa `max_new_tokens=4096`), lo que afecta a coste y latencia.
- El modelo no documenta soporte de tool calling ni de agentes, por lo que no es adecuado para flujos que requieran function calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kazako5er/Qwen3-SuperMathTies-0.6B
- Versión GGUF Q6_K: https://huggingface.co/kazako5er/Qwen3-SuperMathTies-0.6B-GGUF
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Qwen3-0.6B-Math-Expert: https://huggingface.co/suayptalha/Qwen3-0.6B-Math-Expert
- PhantomReasoning-Qwen3-0.6B-gsminf: https://huggingface.co/kilian-group/PhantomReasoning-Qwen3-0.6B-gsminf
- Paper TIES-Merging: https://arxiv.org/abs/2306.01708
- Paper Qwen2 Technical Report: https://arxiv.org/abs/2407.10671
- Paper Qwen3 Technical Report: https://arxiv.org/abs/2505.09388
- mergekit: https://github.com/arcee-ai/mergekit
- LM Evaluation Harness: https://github.com/EleutherAI/lm-evaluation-harness
- Demo en vídeo: https://huggingface.co/kazako5er/Qwen3-SuperMathTies-0.6B/resolve/main/demo.mp4
- Benchmarks en imagen: https://huggingface.co/kazako5er/Qwen3-SuperMathTies-0.6B/resolve/main/bench.png
- Tablas de benchmarks sin procesar: https://huggingface.co/kazako5er/Qwen3-SuperMathTies-0.6B/resolve/main/txt.txt
