# cbrigance/Qwen3-0.6B-heretic-FP8

## Resumen

Qwen3-0.6B-heretic-FP8 es una variante "abliterated" (sin mecanismos de rechazo) del modelo Qwen3-0.6B de Alibaba, publicada por el usuario cbrigance en Hugging Face y cuantizada a FP8 mediante NVIDIA ModelOpt. El modelo base pertenece a la familia Qwen3, una arquitectura transformer densa de 0,6 mil millones de parametros con ventana de contexto nativa de 32.768 tokens ampliable hasta 131.072, disenada para generacion de texto y razonamiento ligero.

La particularidad de esta ficha es doble: por un lado, el proceso "heretic/abliterated" elimina las capas de rechazo del modelo ajustado original, lo que permite respuestas sin filtros de contenido; por otro lado, la cuantizacion FP8 reduce el peso del repositorio a 0,8 GB, facilitando su despliegue en GPUs de gama media y entornos de inferencia con TensorRT-LLM o vLLM. El acceso esta restringido (gated) y el autor la etiqueta como "not-for-all-audiences", lo que limita su uso a entornos controlados y con evaluacion previa de riesgos.

Su relevancia actual radica en que combina un modelo muy pequeno (apto para edge y CPU/GPU de consumo) con una ventana de contexto amplia y soporte de tool calling heredado de Qwen3, lo que lo hace atractivo para prototipado rapido de agentes y pipelines de generacion donde el coste por token es critico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 596.049.920 (~0,6 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; ampliable a 131.072 (segun Qwen3-0.6B) |
| Tipos de cuantizacion | FP8 (ModelOpt); el modelo base admite GGUF, AWQ, GPTQ y otras |
| Idiomas soportados | Ingles (segun metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizado FP8) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-0.6B: un transformer decoder-only denso con atencion por query/key/value agrupada (GQA), normalizacion RMSNorm y embeddings rotatorios (RoPE). Qwen3-0.6B fue entrenado por Alibaba con un corpus multilingue masivo (no se detalla la composicion exacta en la informacion disponible) y posteriormente sometido a fases de ajuste supervisado y preferencia (RLHF/DPO) para alinear el comportamiento conversacional y el razonamiento.

Sobre esa base, el autor aplica un proceso "abliterated/heretic" que, segun la practica habitual de esta tecnica, identifica y neutraliza las direcciones de activacion asociadas al rechazo de contenido, manteniendo el resto de capacidades. Posteriormente se cuantiza a FP8 con NVIDIA ModelOpt, lo que reduce el tamano de los pesos a la mitad aproximadamente respecto a BF16. No se dispone de detalles sobre el dataset usado en el proceso de abliteracion ni sobre hiperparametros de la cuantizacion.

## Capacidades

- Generacion de texto conversacional en ingles con contexto de hasta 32.768 tokens (ampliable a 131.072).
- Razonamiento ligero y resolucion de problemas sencillos, heredado del modelo base Qwen3-0.6B.
- Generacion de codigo basico y completado de fragmentos, aunque limitada por el tamano del modelo.
- Soporte de tool calling / function calling (heredado de Qwen3).
- Capacidad de modo "thinking" (etiquetas think) propia de la familia Qwen3, aunque su utilidad en un modelo de 0,6 B es limitada.
- Capacidades multilingues reducidas: los metadatos solo declaran ingles, aunque el modelo base Qwen3 soporta mas idiomas.
- Comportamiento sin filtros de rechazo gracias al proceso de abliteracion, lo que permite respuestas directas en dominios sensibles.

## Casos de uso

- Prototipado de agentes conversacionales en local: el modelo cabe en una GPU de consumo y soporta tool calling, por lo que se puede usar para validar flujos de agente con llamadas a funciones antes de escalar a modelos mayores.
- Generacion de texto en entornos con recursos limitados: con 0,8 GB de pesos FP8, es viable desplegarlo en GPUs como RTX 3060 o incluso en CPU con cuantizacion adicional, para tareas de resumen o clasificacion.
- Investigacion sobre seguridad y alineacion: la version abliterated permite estudiar el comportamiento de modelos sin capas de rechazo, util para analisis de jailbreaks y evaluacion de sesgos.
- Generacion de codigo asistida en editores ligeros: su contexto de 32.768 tokens permite mantener archivos completos en memoria y completar funciones sencillas con baja latencia.
- Filtrado y moderacion inversa: en pipelines de investigacion donde se necesita que el modelo no rechace contenido sensible para analizarlo, esta variante evita los bloqueos del modelo alineado.
- Despliegue en edge o dispositivos embebidos: el tamano reducido y la cuantizacion FP8 permiten integrarlo en dispositivos con poca VRAM para asistentes offline.
- Experimentos de destilacion o evaluacion comparativa: sirve como baseline pequeno para medir el impacto de la abliteracion y la cuantizacion frente al Qwen3-0.6B original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8-1,2 GB en FP8 (pesos) mas overhead de activaciones y KV cache; en BF16 el modelo base ronda 1,2-1,5 GB.
- GPU recomendadas: cualquier GPU con soporte FP8 (Ada Lovelace o superior, como RTX 4090, L40S, H100) para aprovechar la cuantizacion; en GPUs sin FP8 nativo se puede ejecutar en BF16/FP16 con mayor consumo.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 y superiores; tambien en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: vLLM, TensorRT-LLM (via ModelOpt), TGI (text-generation-inference), transformers con accelerate; llama.cpp y Ollama requieren conversion a GGUF, no incluida en el repo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera baja latencia (decenas de milisegundos por token en GPU moderna) y throughput alto en batch, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-0.6B-heretic-FP8 (este) | 0,6 B | 32.768 (131.072 ampliable) | Apache 2.0 | Gated en HF | Abliterated, FP8, solo ingles declarado |
| Qwen/Qwen3-0.6B | 0,6 B | 32.768 (131.072 ampliable) | Apache 2.0 | Publico | Modelo base alineado, BF16 |
| Llama-3.2-1B | 1,2 B | 131.072 | Llama 3.2 Community | Gated en HF | Mas grande, multilingue, alineado |
| SmolLM2-360M | 0,36 B | 8.192 | Apache 2.0 | Publico | Mas pequeno, contexto menor |

## Limitaciones y advertencias

- El proceso de abliteracion elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido danino, ofensivo o ilegal sin filtros; el autor lo etiqueta como "not-for-all-audiences".
- Riesgo elevado de alucinacion por el tamano reducido (0,6 B) y por la cuantizacion FP8, que puede degradar ligeramente la calidad respecto al modelo base.
- Los metadatos solo declaran soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su distribucion automatica en pipelines.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado por una variante abliterated puede incumplir politicas de plataformas o legislacion local; se recomienda evaluacion legal antes de produccion.
- No se han publicado benchmarks que cuantifiquen el impacto de la abliteracion ni de la cuantizacion FP8 en tareas estandar.
- El contexto ampliado a 131.072 tokens requiere configuracion adicional (RoPE scaling) y puede degradar la calidad en el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/cbrigance/Qwen3-0.6B-heretic-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Paper referenciado en tags (arxiv:2406.11717): https://arxiv.org/abs/2406.11717
- Repositorio de Qwen3 (familia): https://github.com/QwenLM/Qwen3
- NVIDIA ModelOpt (cuantizacion FP8): https://github.com/NVIDIA/TensorRT-Model-Optimizer
