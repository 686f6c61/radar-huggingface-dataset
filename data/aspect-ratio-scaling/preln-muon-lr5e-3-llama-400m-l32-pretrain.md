# aspect-ratio-scaling/preln-muon-lr5e-3-llama-400M-L32-pretrain

## Resumen

`preln-muon-lr5e-3-llama-400M-L32-pretrain` es un checkpoint de investigación publicado por el usuario `aspect-ratio-scaling` en Hugging Face. Se trata de un modelo de lenguaje causal de aproximadamente 400 millones de parámetros, con 32 capas (L32), entrenado desde cero con el framework OLMo-core y el optimizador Muon con una tasa de aprendizaje de 5e-3. Forma parte de un estudio sobre escalado de aspecto (aspect-ratio scaling) y profundidad de redes, no de un modelo orientado a producción.

El repositorio no contiene un export listo para `from_pretrained()`, sino los ficheros de checkpoint distribuido tal cual salieron del directorio de entrenamiento (paso `step7600`), junto con el tokenizador. Esto lo convierte en material para reproducibilidad e investigación, no en un modelo desplegable directamente con las herramientas habituales.

Su relevancia es acotada: sirve para estudiar el efecto de la profundidad y del optimizador Muon en modelos pequeños, y como punto de partida para conversiones a formatos estándar. No hay model card con detalles de entrenamiento, datos, benchmarks ni licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (causal-lm), pre-LN (prefijo `preln`), 32 capas |
| Parámetros totales | ~400M (según nombre del modelo; cifra exacta no disponible) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (checkpoint sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoint distribuido OLMo-core (no safetensors de HF, no GGUF) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal tipo LLaMA con normalización previa a la atención y al MLP (pre-LN), 32 capas y aproximadamente 400M de parámetros. El nombre indica que el entrenamiento se realizó con el optimizador Muon (variante con actualizaciones ortogonalizadas para matrices) con tasa de aprendizaje 5e-3, dentro de un estudio de escalado de la relación de aspecto (aspect-ratio scaling) y la profundidad. El entrenamiento se ejecutó con OLMo-core, la librería de entrenamiento del proyecto OLMo de AI2.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo fases de RLHF/DPO o ajuste fino, ni sobre innovaciones técnicas adicionales. El checkpoint corresponde al paso 7600 y conserva el layout original del directorio de entrenamiento para permitir su reproducción y una eventual conversión posterior. No se incluye el directorio `wandb/` con los registros de entrenamiento.

## Capacidades

- Generación de texto causal autoregresiva (modelo base, sin ajuste de instrucciones).
- Razonamiento y generación de código solo en la medida en que emerjan de un modelo base de 400M parámetros; no hay evaluación publicada.
- Soporte de tool calling / function calling: no disponible (no es un modelo instruido).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el tokenizador incluido no está documentado.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación sobre optimizadores: comparar Muon frente a AdamW en modelos de ~400M parámetros y 32 capas, usando este checkpoint como referencia reproducible del paso 7600.
- Estudios de escalado de profundidad y relación de aspecto: analizar cómo varía la pérdida y la dinámica de entrenamiento al cambiar el número de capas y el ancho del modelo.
- Reproducción de experimentos: cargar el checkpoint con `load_model_and_optim_state()` de OLMo-core para continuar el entrenamiento o inspeccionar el estado del optimizador.
- Conversión y publicación de modelos: servir de base para exportar los pesos a safetensors o GGUF y publicar una versión consumible con `transformers` o `llama.cpp`.
- Evaluación comparativa de checkpoints intermedios: medir perplejidad y métricas downstream en el paso 7600 frente a otros pasos del mismo barrido.
- Docencia y experimentación con OLMo-core: ejemplo práctico de estructura de checkpoint distribuido y de carga con las utilidades del framework.
- Análisis de tokenizador: estudiar el tokenizador incluido en `tokenizer/` como parte del pipeline de preentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 0,8-1 GB para los pesos (~400M parámetros), más overhead de activaciones y KV cache según contexto.
- VRAM estimada en fp32: aproximadamente 1,6 GB solo para pesos.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia; A100/H100 no son necesarias para un modelo de este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti, RTX 4090, entre otras.
- Opciones de despliegue: no es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin conversión previa; requiere OLMo-core para cargar el checkpoint distribuido y una exportación a safetensors/GGUF antes de usar esos motores.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| preln-muon-lr5e-3-llama-400M-L32-pretrain | ~400M | no disponible | no disponible | checkpoint OLMo-core, sin export HF |
| OLMo 1B (AI2) | ~1B | 2048 | Apache 2.0 | pesos safetensors en HF, `transformers` |
| TinyLlama 1.1B | ~1,1B | 2048 | Apache 2.0 | pesos safetensors y GGUF, amplia adopción |
| Pythia 410M (EleutherAI) | ~410M | 2048 | Apache 2.0 | pesos safetensors en HF, suite de checkpoints |

La comparación con estos modelos es aproximada: comparten orden de magnitud en parámetros, pero este checkpoint no ofrece pesos listos para uso, licencia declarada ni evaluaciones publicadas, a diferencia de las alternativas citadas.

## Limitaciones y advertencias

- No es un modelo listo para producción: es un checkpoint distribuido que requiere OLMo-core y utilidades específicas para cargarse.
- Sin licencia declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor.
- Sin model card detallada: se desconocen datos de entrenamiento, composición del corpus y posibles sesgos.
- Riesgo de alucinación alto y comportamiento no alineado, al ser un modelo base sin ajuste de instrucciones.
- Idiomas y cobertura del tokenizador no documentados.
- Longitud de contexto no especificada; no se debe asumir una ventana concreta.
- Solo contiene el paso 7600; no hay checkpoints intermedios ni registro de entrenamiento (`wandb/` excluido).
- El prefijo `preln` y el uso de Muon implican diferencias frente a arquitecturas LLaMA estándar que pueden complicar la conversión a `transformers`.

## Enlaces

- Hugging Face: https://huggingface.co/aspect-ratio-scaling/preln-muon-lr5e-3-llama-400M-L32-pretrain
- Repositorio OLMo-core (framework de entrenamiento): https://github.com/allenai/OLMo-core
- Proyecto OLMo (AI2): https://allenai.org/olmo
