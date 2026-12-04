# 11-47/WIUAI-GPT-75M-Adaptive

## Resumen

WIUAI-GPT-75M-Adaptive es un modelo de lenguaje causal decoder-only publicado por el desarrollador 11-47 bajo el paraguas de "Within Us AI". A pesar del sufijo "75M" en su nombre, los pesos en safetensors suman 116.370.054 parametros reales. Se trata de un modelo base (no instruido) disenado explicitamente para pretraining de conocimiento y posterior destilacion, segun declara el autor en la model card. No es un modelo listo para produccion: es un punto de partida sobre el que el usuario debe realizar el entrenamiento.

Tecnicamente combina una columna vertebral transformer pre-norm con GQA y SwiGLU, un tokenizer sincronizado con `openai/gpt-oss-20b` (vocabulario de 200.019 tokens) y una ventana de contexto de 131.072 tokens mediante escalado YaRN NTK-by-parts sobre una base original de 4.096 posiciones. Sobre esa columna se anaden mecanismos poco habituales en modelos de este tamano: un bucle de auto-refinamiento siempre activo, una cabeza de evaluacion de confianza interna, un controlador adaptativo de parada, un meta-controlador que modula hiperparametros y un banco de memoria persistente con replay verificado.

Su relevancia es fundamentalmente experimental: propone una arquitectura de "compute adaptativo" y meta-aprendizaje en un modelo pequeno, con licencia Apache 2.0. No obstante, el modelo no tiene descargas ni likes, no publica benchmarks y su model card advierte que el entrenamiento corre a cargo del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only pre-norm con GQA, SwiGLU, RMSNorm y YaRN RoPE |
| Parametros totales | 116.370.054 (pesos safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (base original 4.096, factor YaRN 32.0) |
| Tipos de cuantizacion | no disponible (solo pesos PyTorch/safetensors; no se publican GGUF) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y pytorch_model.bin |

Detalles adicionales de configuracion: `HIDDEN_SIZE = 512`, embedding de 256 proyectado a 512, 24 capas decoder, 8 cabezas de query y 2 de KV (`head_dim=64`), `intermediate_size=1280`, `rope_theta=150000.0`, `yarn_beta_fast=32.0`, `yarn_beta_slow=1.0`, `vocab_size=200.019`.

## Arquitectura y entrenamiento

La columna vertebral es un transformer decoder-only pre-norm de 24 bloques con RMSNorm (`eps=1e-6`), atencion con grouped-query attention (8 cabezas de query, 2 de KV, `head_dim=64`, mascara causal explicita) y feed-forward SwiGLU de dimension intermedia 1280. La entrada pasa por `nn.Embedding(vocab_size, 256)` y se proyecta a 512 mediante `input_projection`; la salida se reproyecta a 256 y se multiplica por la matriz de embeddings (`F.linear(projected, self.token_embedding.weight)`). El contexto largo se logra con YaRN NTK-by-parts: mezcla de frecuencias con `yarn_beta_fast=32.0` y `yarn_beta_slow=1.0`, mas escalado de magnitud de atencion (`mscale`) desde 4.096 hasta 131.072 posiciones.

Sobre esa base se anaden varios modulos entrenables. El bucle de auto-refinamiento se ejecuta por defecto (`enable_refinement=True`, `max_refinement_steps=4`), actualiza un embedding de paso (`refinement_step_emb`) y mezcla `0.1 * state_refine_proj(prev_hidden)` entre iteraciones; la parada es autonoma por muestra cuando `confidence >= meta_threshold` o `stop_probability > 0.55`. La cabeza de evaluacion (`evaluation_head`) lee el ultimo estado oculto via RMSNorm y un MLP SiLU de 3 capas (512 -> 256 -> 64 -> 1) entrenado con `BCEWithLogitsLoss` contra el acierto top-1. El controlador adaptativo (`controller`) emite `[stop_prob, continue_prob]` mediante un MLP (512 -> 128 -> 2) con penalizacion de coste por paso (`REFINEMENT_STEP_PENALTY = 0.15`). El meta-controlador ajusta por pase `lr_scale` en [0.25, 2.0], `meta_threshold` en [0.35, 0.90] y `replay_ratio` en [0.0, 1.0].

El banco de memoria persistente (`fast_memory`) mantiene hasta 256 slots clave-valor como buffers registrados que se guardan con el checkpoint, con recuperacion top-4 por similitud coseno y suma de `0.1 * retrieved` en `forward_core`. El pipeline de actualizacion verificado (`apply_verified_optimizer_update`) anade ejemplos verificados al `VerifiedReplayBuffer` (capacidad 512, en CPU), aplica `base_lr * lr_scale` temporalmente, calcula perdida primaria mas `replay_ratio * replay_loss`, recorta gradientes (`max_norm=1.0`) y escribe estados verificados en la memoria. No se publican datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO; la model card indica que el pretraining y el entrenamiento posterior debe realizarlos el usuario.

## Capacidades

- Generacion de texto causal en ingles (modelo base, no instruido).
- Ventana de contexto de 131.072 tokens gracias al escalado YaRN sobre base de 4.096.
- Auto-refinamiento iterativo siempre activo con hasta 4 pasos por defecto.
- Evaluacion interna de confianza por muestra y parada autonoma temprana.
- Meta-control dinamico de tasa de aprendizaje, umbral de confianza y proporcion de replay.
- Memoria persistente de clave-valor con recuperacion por similitud coseno (top-4).
- Replay verificado con buffer circular y actualizaciones de optimizador condicionadas.
- Tokenizer compatible con `openai/gpt-oss-20b` (vocabulario de 200.019 tokens).
- Soporte de tool calling: no disponible.
- Soporte de agentes o razonamiento multi-paso explicito: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Investigacion en compute adaptativo: el modelo permite estudiar en un tamano manejable (116M parametros) como afectan el auto-refinamiento iterativo y la parada por confianza al coste computacional y a la calidad, sin necesidad de infraestructura de gran escala.
- Experimentos de meta-aprendizaje: el `meta_controller` que modula `lr_scale`, `meta_threshold` y `replay_ratio` sirve como banco de pruebas para tecnicas de ajuste dinamico de hiperparametros en entrenamiento continuo.
- Pretraining de dominio especifico en ingles: al ser un modelo base con tokenizer compatible con gpt-oss-20b, se puede continuar el pretraining sobre corpus tecnicos o cientificos y evaluar el efecto del replay verificado.
- Destilacion desde modelos frontera: la model card lo plantea como base para destilar desde GPT-5, GPT-6 y GPT-OSS; util para equipos que quieran reproducir pipelines de destilacion a pequena escala.
- Estudio de memoria persistente en LLM: el banco `fast_memory` con 256 slots y recuperacion top-4 permite investigar mecanismos de memoria externa integrada en el propio modelo, sin RAG externo.
- Prototipado de agentes con memoria a corto plazo: el buffer de replay y la memoria persistente pueden servir para experimentos de aprendizaje en linea con ejemplos verificados, aunque sin soporte nativo de tool calling.
- Educacion y docencia: su tamano reducido y su codigo de modulos auxiliares (cabeza de evaluacion, controlador, memoria) lo hacen util para explicar tecnicas avanzadas de arquitectura transformer en cursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,47 GB solo de pesos (116,4M x 4 bytes), mas activaciones y buffers de memoria; en la practica, menos de 2 GB.
- VRAM estimada en fp16/bf16: aproximadamente 0,23 GB de pesos; holgado por debajo de 1 GB con overhead.
- GPU recomendadas: cualquier GPU consumer moderna sirve; RTX 3060, RTX 4060, RTX 4090 o superiores son mas que suficientes. Tambien cabe en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 2-4 GB de VRAM.
- Opciones de despliegue: PyTorch nativo (el repo es `pytorch`); no se publican pesos GGUF, por lo que llama.cpp u Ollama requeririan conversion manual. vLLM y TGI no estan soportados de forma nativa por los modulos personalizados (auto-refinamiento, memoria, meta-controlador).
- Latencia y throughput: no disponible. El bucle de auto-refinamiento (hasta 4 pasos) multiplica el coste de inferencia respecto a un forward unico, aunque el modelo es lo bastante pequeno para que siga siendo bajo en terminos absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| WIUAI-GPT-75M-Adaptive | 116,4M | 131.072 | Apache 2.0 | Modelo base con auto-refinamiento, memoria y meta-control; sin benchmarks publicados |
| GPT-2 small (OpenAI) | 124M | 1.024 | MIT | Modelo base clasico, sin mecanismos adaptativos; ampliamente evaluado |
| GPT-2 medium (OpenAI) | 355M | 1.024 | MIT | Mayor capacidad pero contexto mucho menor |
| SmolLM-135M (HuggingFace) | 135M | 2.048 | Apache 2.0 | Modelo pequeno moderno con entrenamiento publicado y benchmarks disponibles |

La comparacion es aproximada: WIUAI-GPT-75M-Adaptive se distingue por su contexto de 128K y sus modulos adaptativos, pero carece de evaluacion publica que permita situarlo frente a alternativas establecidas en calidad de generacion.

## Limitaciones y advertencias

- Modelo base sin instruir: no sigue instrucciones ni mantiene formato conversacional de forma fiable sin ajuste posterior.
- Solo ingles declarado; no hay soporte multilingue verificado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad, razonamiento o codigo.
- Sin descargas ni likes: no existe validacion por parte de la comunidad.
- El autor advierte explicitamente que el pretraining y el entrenamiento posterior corren a cargo del usuario; los pesos publicados no constituyen un modelo funcional listo para uso.
- El bucle de auto-refinamiento esta activo por defecto y multiplica el coste de inferencia; en produccion habria que desactivarlo o ajustarlo.
- Los modulos personalizados (memoria persistente, meta-controlador, replay) no son compatibles de serie con frameworks de serving estandar como vLLM o TGI.
- Riesgo de alucinacion: inherente a cualquier modelo de lenguaje; sin evaluacion no puede acotarse.
- Sesgos conocidos: no disponible; al entrenarse presumiblemente sobre corpus en ingles, heredara sesgos de dichos datos.
- Licencia Apache 2.0 permite uso comercial, pero al no haber modelo entrenado ni evaluado, la responsabilidad recae integramente en quien lo entrene y despliegue.
- El nombre "75M" no coincide con los 116,4M de parametros reales, lo que puede inducir a error en estimaciones de coste.

## Enlaces

- Hugging Face: https://huggingface.co/11-47/WIUAI-GPT-75M-Adaptive
- Tokenizer de referencia: https://huggingface.co/openai/gpt-oss-20b
- Paper de YaRN (NTK-by-parts): https://arxiv.org/abs/2309.00071
- Paper de GQA: https://arxiv.org/abs/2305.13245
- Paper de SwiGLU: https://arxiv.org/abs/2002.05202
