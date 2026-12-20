# legeriergeek/trime-3.00-v2

## Resumen

trime-3.00-v2 es un modelo de lenguaje de 99,6 millones de parametros entrenado desde cero por un agente de codigo autonomo (Nexus Auto, ejecutado en OpenCode) bajo la direccion de legeriergeek. Su proposito explicito no es competir en rendimiento, sino documentar el suelo de coste de un preentrenamiento completo y reproducible: 3,00 dolares de preentrenamiento y 3,38 dolares totales, ejecutado en una RTX 3080 de 20 GB alquilada a 0,127 dolares/hora durante unas 19 horas, con una continuacion posterior hasta 9,46B de tokens financiada con creditos gratuitos en una H100.

El modelo emplea una arquitectura transformer de estilo LLaMA con 16 capas, dimension 640, 10 cabezas de atencion de 64 dimensiones, vocabulario BPE de 32.768 tokens y una longitud maxima de secuencia de 2048. Incorpora innovaciones tomadas de la linea modded-nanogpt (QK-RMSNorm, MLP ReLU², embeddings atados, soft-capping de logits a 30) y un esquema de optimizacion dividido entre Muon y AdamW con decaimiento WSD.

Es relevante como referencia metodologica y como caso de estudio de entrenamiento de bajo coste: demuestra que un run completo con hiperparametros canonicos puede ejecutarse por el precio de una comida, y documenta ingenieria de bajo nivel (stream de datos determinista y reanudable, DDP que preserva el stream de una sola GPU, perdida chunked que reduce el pico de memoria de 17 GB a 9,7 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo LLaMA (pre-RMSNorm, RoPE, sin biases, QK-RMSNorm, MLP ReLU², embeddings atados, softcap de logits a 30) |
| Parametros totales | 99.637.888 (78,7M sin contar embeddings) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2048 tokens (seq 1024 en el run original, 2048 en la continuacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (segun tags de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El backbone sigue la receta LLaMA: pre-RMSNorm, RoPE, sin biases, 16 capas de 640 dimensiones, 10 cabezas de 64 dimensiones, vocabulario BPE de 32.768 tokens y embeddings de entrada/salida atados (Press & Wolf 2017). Sobre esa base incorpora QK-RMSNorm (normalizacion RMS por cabeza de queries y keys antes de RoPE, presente en ViT-22B, Chameleon y los records de modded-nanogpt), MLP ReLU² con expansion 4x y dos matmuls, inicializacion a cero de las proyecciones residuales de salida y soft-capping de logits con tanh a 30 (estilo Gemma 2) para estabilidad en fp16.

El entrenamiento uso una mezcla de datos tipo SmolLM/SmolLM2 (FineWeb-Edu, Cosmopedia, matematicas y codigo) con pesos 72/15/8/5. La optimizacion combina Muon (momentum 0.95, Nesterov, 5 iteraciones Newton-Schulz) en matrices ocultas y AdamW (beta 0.9/0.95) en embeddings y normas. El schedule WSD cubre 36.100 pasos: 250 de warmup, fase estable larga y decaimiento lineal a 0,1x en el ultimo 10% (3.610 pasos, 0,946B tokens). El batch es de 262.144 tokens por paso (128 ventanas), en bf16 con pesos maestros en fp32. El run canonico original entreno 3,2B tokens a seq 1024 con Muon lr 0.03 y AdamW lr 1.5e-3 (12.207 pasos); la continuacion v2 reanudo desde esos pesos hasta 9,46B tokens / 36.100 pasos con Muon lr 0.02, AdamW lr 1e-3 y seq 2048, alcanzando una perdida de validacion final de 2,6853 (perplejidad 14,66) frente a 2,7396 antes de iniciar el decaimiento en el paso 32.200.

## Capacidades

- Generacion de texto en ingles con gramatica correcta a nivel de frase.
- Conocimiento factual muy limitado: la model card cita explicitamente que conoce la capital de Francia, pero admite que sus opiniones sobre la Luna son incorrectas aunque gramaticales.
- Razonamiento basico y conversacion de un solo turno o multi-turno corto, limitado por su tamano y por la ausencia de un post-entrenamiento extenso.
- Capacidad de codigo y matematicas muy limitada, derivada de la mezcla de datos (8% matematicas, 5% codigo) y del bajo numero de tokens por parametro.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.
- Multilingue: no; el modelo esta etiquetado como ingles.

## Casos de uso

- Investigacion sobre coste de entrenamiento: reproducir el run completo en una unica GPU consumer para validar metodologias de preentrenamiento de bajo presupuesto y comparar curvas de perdida con hiperparametros canonicos.
- Docencia y formacion en LLMs: usar el modelo como ejemplo practico de arquitectura LLaMA modificada (QK-RMSNorm, ReLU², embeddings atados) y de optimizadores Muon+AdamW, con un coste de replicacion de unos pocos dolares.
- Banco de pruebas de infraestructura de entrenamiento: validar streams de datos deterministas y reanudables, DDP que preserva el stream de una sola GPU y perdida chunked con embeddings atados, util para depurar pipelines antes de escalar a modelos mayores.
- Generacion de texto de relleno o sintetico en ingles: producir texto gramatical para pruebas de pipelines de NLP, aumento de datos o tests de integracion donde no se requiere precision factual.
- Evaluacion de herramientas de inferencia: servir el modelo con transformers, vLLM o llama.cpp para medir latencia y throughput en GPUs consumer y comparar backends con un modelo de 99,6M parametros.
- Estudio de escalado y leyes de escala: analizar el efecto de 95 tokens por parametro (4,7x Chinchilla) sobre la perdida de validacion en un modelo pequeno con receta fija, como referencia empirica para discusiones sobre asignacion de presupuesto de computo.
- Base para fine-tuning experimental: partir de los pesos publicados para probar SFT ligero (el autor menciona un hermano de chat SFT por 0,38 dolares) o LoRA en tareas concretas de ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida de validacion final de 2,6853 (perplejidad 14,66) tras 9,46B tokens, frente a 2,7396 antes del decaimiento WSD en el paso 32.200. No hay resultados de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion estandar en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,2 GB para los pesos (99,6M parametros x 2 bytes), mas KV cache de 16 capas x 10 cabezas x 64 dim x 2048 tokens x 2 (K y V) x 2 bytes, del orden de 84 MB a contexto completo; en la practica cabe en cualquier GPU con 1 GB o mas.
- En cuantizacion de 8 bits o 4 bits el modelo ocupa menos de 100 MB, por lo que es viable en CPU y en GPUs integradas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobrada; el entrenamiento original se hizo en una RTX 3080 de 20 GB y la continuacion en una H100.
- Cabe en GPU consumer sin problema; tambien en portatiles con GPU discreta de gama baja.
- Opciones de despliegue: transformers (libreria declarada en el Hub), vLLM, llama.cpp u Ollama si se convierte a GGUF (no se proporcionan pesos GGUF en el repo), TGI.
- Latencia y throughput: no se han publicado mediciones de inferencia. Como referencia de entrenamiento, el run original proceso 42,9k tokens/s en una RTX 3080 y la continuacion unos 325k tokens/s en una H100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokens de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trime-3.00-v2 | 99,6M (78,7M sin embeddings) | 2048 | 9,46B | Apache 2.0 | Hugging Face (legeriergeek/trime-3.00-v2) |
| SmolLM2-135M | 135M | 8192 (segun documentacion publica de SmolLM2) | 2T | Apache 2.0 | Hugging Face (HuggingFaceTB) |
| GPT-2 small | 124M | 1024 | ~40 GB de texto (aprox. 10B tokens) | MIT (pesos publicados por OpenAI) | Hugging Face (openai-community) |
| Qwen2.5-0.5B | ~494M | 32.768 | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face (Qwen) |

La comparativa de rendimiento no esta disponible: no hay benchmarks publicados para trime-3.00-v2 que permitan situarlo frente a SmolLM2-135M, GPT-2 small o Qwen2.5-0.5B. La diferencia clave frente a SmolLM2-135M es el presupuesto de computo: trime uso 0,35% del computo de SmolLM2-135M segun la propia model card.

## Limitaciones y advertencias

- Conocimiento factual muy pobre: el autor admite que el modelo tiene opiniones incorrectas sobre la Luna; no debe usarse para consultas factuales sin verificacion.
- Riesgo alto de alucinacion: con 99,6M de parametros y 9,46B tokens de entrenamiento (95 tokens por parametro), la capacidad de memorizar y razonar es muy limitada.
- Contexto maximo de 2048 tokens: insuficiente para documentos largos, conversaciones extensas o tareas de recuperacion sobre corpus grandes.
- Solo ingles: no hay soporte multilingue documentado; el espanol no esta cubierto.
- Sin post-entrenamiento extenso documentado en esta version (el autor menciona un hermano de chat SFT separado, no incluido en estos pesos): el modelo base no esta alineado para uso conversacional seguro.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no es adecuado para produccion en tareas que requieran precision factual o razonamiento complejo.
- Entrenado por un agente autonomo con supervision humana minima en la ejecucion: la model card documenta un cuelgue silencioso de GPU durante la continuacion, lo que sugiere que la reproducibilidad exacta del run no esta garantizada al 100%.
- El modelo no ha sido evaluado con benchmarks estandar, por lo que no hay evidencia cuantitativa de su calidad fuera de la perdida de validacion reportada.
- Descargas y likes en el Hub: 0 en el momento de la consulta; no hay comunidad que haya validado el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/legeriergeek/trime-3.00-v2
- Perfil del autor: https://huggingface.co/legeriergeek
- Paper referenciado en tags (arxiv:2502.02737): https://arxiv.org/abs/2502.02737
- Nexus Auto (Fireworks AI): https://fireworks.ai
- OpenCode: https://opencode.ai
