# latentport/LPCombine-Qwen3.8-27b

## Resumen

LPCombine-Qwen3.8-27b es un artefacto de investigación publicado por latentport (Simon P. Villani) que no constituye un modelo de lenguaje completo, sino un mecanismo de combinación de estados de caché (KV cache) para el modelo base Qwen/Qwen3.8-27B. El repositorio contiene únicamente los pesos de un módulo de lectura (readout) de tipo FP32, con 10.490.880 parámetros reales en safetensors, que se aplica sobre las activaciones del modelo Qwen congelado. La operación que implementa, denominada "combine", fusiona dos snapshots de contexto (izquierdo y derecho) en un nuevo estado reanudable, preservando ambos inputs originales.

El problema que aborda es la concatenación eficiente de contextos en inferencia con caché de atención: en lugar de reprocesar tokens, el sistema recupera las activaciones de embedding del snapshot derecho, las contrasta contra la tabla de embeddings del modelo activo y reproduce ese contexto sobre el estado izquierdo. Esto permite construir conversaciones multi-turno o contextos compuestos sin recalcular el prefijo completo, algo relevante para pipelines de agentes y sesiones largas.

Es relevante ahora porque introduce una capa de portabilidad de estado (state ABI, position policy) compatible con backends BF16, NF4 y GGUF bajo una licencia Apache-2.0, lo que facilita integrar la técnica en despliegues cuantizados existentes. No obstante, el artefacto no es autónomo: requiere `latentport>=0.4.11` y los pesos de Qwen3.8-27B cargados por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Readout lineal sobre estados de caché de Qwen3.8-27B (transformer base) |
| Parametros totales | 10.490.880 (solo el readout; el modelo base Qwen3.8-27B se carga aparte) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende de la política de posición del estado capturado y del modelo base) |
| Tipos de cuantizacion | BF16, NF4, GGUF (Q4_K_M validado en smoke test) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (readout y runtime); el checkpoint base Qwen y el GGUF externo se rigen por sus términos upstream |
| Formato de pesos | safetensors (FP32 para peso y sesgo del readout); GGUF solo para el modelo base externo |

## Arquitectura y entrenamiento

El componente publicado es un readout entrenado que opera sobre activaciones de embedding del modelo Qwen3.8-27B congelado. No se trata de un transformer adicional ni de un adaptador LoRA: es un módulo de proyección que permite mapear activaciones almacenadas en un snapshot contra la tabla de embeddings del checkpoint activo, de modo que el contexto derecho pueda reproducirse (replay) sobre el estado izquierdo. La operación `combine` mantiene ambos snapshots de entrada disponibles y devuelve un estado nuevo y reanudable.

El entrenamiento se realizó con Qwen congelado en cuantización NF4 sobre una NVIDIA L40S, usando 18.432 tokens sintéticos de entrenamiento. La versión 0.4.11 del runtime introduce almacenamiento de activaciones de embedding en los snapshots nuevos, lo que habilita el modo "cache-only" (sin tokens retenidos). El sistema exige que ambos inputs compartan modelo, pesos, tokenizer, backend, state ABI y política de posición. La innovación técnica principal es la verificación token a token durante el replay: el runtime rechaza cualquier token que no pueda verificar, lo que acota el riesgo de recuperaciones espurias.

## Capacidades

- Combinación de estados de caché: fusiona dos contextos precalculados en un estado reanudable, preservando los snapshots originales.
- Recuperación de contexto en modo cache-only: reconstruye el contexto derecho a partir de activaciones de embedding, sin retener tokens.
- Compatibilidad multi-backend: BF16, NF4 y GGUF, con soporte de tokens retenidos y cache-only en los tres.
- Integración con sesiones: `session.combine(...)` instala el estado combinado en la sesión activa para consultas posteriores.
- Persistencia de estados: permite guardar y reanudar snapshots, con CLI (`latentport combine`) para operar sobre ficheros de estado.
- Verificación de tokens: el runtime rechaza tokens no verificables, lo que da una garantía explícita de fidelidad del replay.
- No incluye por sí mismo capacidades de generación, razonamiento, código o visión: estas dependen del modelo base Qwen3.8-27B subyacente.

## Casos de uso

- Sesiones de agente con memoria persistente: capturar el estado tras cada turno y combinar snapshots para reconstruir el historial sin reprocesar el prefijo completo, reduciendo cómputo en conversaciones largas.
- Composición de contextos de múltiples fuentes: fusionar un estado con instrucciones de sistema y otro con documentos recuperados por RAG, generando un contexto único reanudable antes de la consulta.
- Despliegue en GPUs de consumo con NF4: al operar sobre Qwen cuantizado en 4 bits, permite mantener estados de contexto en tarjetas con VRAM limitada, útil para prototipos y demos.
- Pipelines con GGUF y llama.cpp-like runtime: integrar la combinación de estados en entornos de inferencia local ya basados en GGUF Q4_K_M, validado en el smoke test con el fichero de Bartowski.
- Evaluación de recuperación de contexto: usar los estados combinados como banco de pruebas para medir fidelidad de replay (el autor reporta 9.504 tokens recuperados en el conjunto held-out).
- Orquestación de workflows multi-etapa: guardar estados intermedios en disco y reanudarlos en fases posteriores del pipeline mediante la CLI, útil en procesamiento por lotes.
- Investigación sobre portabilidad de KV cache: servir como referencia reproducible para estudiar state ABI y políticas de posición entre backends.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Recuperación de tokens derechos en suite held-out (NF4) | 9.504 de 9.504 tokens recuperados |
| Intervenciones de tres vías (122/128) | Coincidencia exacta con append nativo en 122 de 128 |
| Pruebas de recall de dos turnos | 72 de 72 correctas |
| Comparación corta de código y matemáticas (recuperación) | 1.302 de 1.302 tokens derechos recuperados; coincidencia con completación nativa en 16 de 16 |
| HumanEval (8 casos) | 6 de 8 correctos (una generación alcanzó el límite de salida) |
| GSM8K (8 casos) | 3 de 8 correctos |
| Validación cache-only 0.4.11 | Comprueba recuperación exacta y logits nativos de siguiente token tras eliminar metadatos de token y texto |

Estos datos provienen de la model card y de los ficheros `evaluation.json`, `runtime-validation.json` y `cache-only-validation.json`. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- El readout en sí ocupa unos 42 MB en FP32 (10,49 M de parámetros), por lo que su huella es despreciable frente al modelo base.
- El requisito real lo impone Qwen3.8-27B: en BF16 requiere del orden de 54 GB de VRAM; en NF4, aproximadamente 14-16 GB; en GGUF Q4_K_M, en torno a 16-17 GB.
- GPU validadas en el desarrollo: NVIDIA L40S (48 GB) para el ajuste del readout con Qwen en NF4.
- GPU recomendadas para producción: A100 80 GB o H100 para BF16; RTX 4090 (24 GB) o L40S para NF4 y GGUF Q4_K_M.
- Cabe en GPU de consumo (RTX 4090, 3090) usando NF4 o GGUF Q4_K_M; en BF16 no cabe en consumer.
- Opciones de despliegue: runtime nativo de LatentPort (`latentport install-native`) para GGUF, backend PyTorch CUDA para BF16/NF4. No se documenta integración con vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LPCombine-Qwen3.8-27b | 10,49 M (readout) + Qwen3.8-27B | no disponible | Combinación de estados de caché | Apache-2.0 (readout) | Hugging Face, 138 descargas |
| Qwen/Qwen3.8-27B (base) | 27 B | no disponible | LLM generativo | términos upstream | Hugging Face |
| Adaptadores LoRA típicos sobre Qwen | variable (típicamente 10-100 M) | heredado del base | Fine-tuning de comportamiento | según autor | Hugging Face |
| Herramientas de KV cache reutilization (p. ej. prompt caching de vLLM) | no aplica | dependiente del backend | Reutilización de prefijo | Apache-2.0 (vLLM) | open source |

La comparación directa con otros modelos no es posible en sentido estricto, ya que LPCombine no es un LLM sino un componente de manipulación de estado. Frente a soluciones de prompt caching, la diferencia es que aquí se combinan dos estados independientes, no solo se reutiliza un prefijo.

## Limitaciones y advertencias

- El artefacto no funciona de forma autónoma: requiere `latentport>=0.4.11` y los pesos de Qwen3.8-27B cargados por separado.
- La operación reproduce el contexto derecho, por lo que cada activación almacenada debe mapear a un token único en el checkpoint activo; snapshots antiguos deben recapturarse para disponer del embedding cache.
- El runtime liberado usa un único readout y rechaza tokens no verificables, lo que puede producir fallos donde el verificador de investigación (con búsqueda más amplia) sí acertaba.
- Los benchmarks publicados son de escala muy reducida (8 casos de HumanEval, 8 de GSM8K) y no permiten extrapolar rendimiento en producción.
- No se declaran idiomas soportados; la cobertura lingüística depende enteramente de Qwen3.8-27B.
- La licencia Apache-2.0 cubre solo el readout y el runtime; el checkpoint base Qwen y cualquier GGUF externo están sujetos a sus propios términos, que deben revisarse para uso comercial.
- No hay datos publicados sobre sesgos, tasas de alucinación ni robustez en dominios específicos.
- La verificación de tokens añade coste y puede rechazar recuperaciones válidas en casos límite.
- No se documenta integración con frameworks de serving estándar (vLLM, TGI), lo que limita su adopción en stacks existentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/latentport/LPCombine-Qwen3.8-27b
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B/tree/37561816e66b5b9153b1b64c10968c18c1e6f4a0
- GGUF de referencia (Bartowski Q4_K_M): https://huggingface.co/bartowski/Qwen3.8-27B-GGUF/blob/87410e7b9a5c21e6ca70c0c9cc5237de909fe621/Qwen3.8-27B-Q4_K_M.gguf
- Web de LatentPort: https://latentport.com
- Repositorio fuente: https://github.com/LatentPort/latentport
- Paquete PyPI: https://pypi.org/project/latentport/
- Perfil del autor: https://au.linkedin.com/in/simon-villani
