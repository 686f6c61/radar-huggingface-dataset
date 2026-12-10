# aspect-ratio-scaling/preln-muon-lr1e-2-llama-400M-L28-pretrain

## Resumen

`preln-muon-lr1e-2-llama-400M-L28-pretrain` es un checkpoint de investigación publicado por el usuario `aspect-ratio-scaling` en Hugging Face. Se trata de un modelo de lenguaje causal de aproximadamente 400 millones de parámetros, con 28 capas (L28), entrenado desde cero mediante el framework OLMo-core. El nombre indica una configuración Pre-LN (normalización previa a la atención), optimizador Muon con tasa de aprendizaje 1e-2, y una arquitectura tipo Llama.

El modelo no es un artefacto listo para producción: es un checkpoint distribuido "en bruto" (raw checkpoint) exportado directamente del directorio de entrenamiento original, en el paso 7600. No incluye un export `from_pretrained()` de Hugging Face ni pesos en safetensors estándar, sino el formato nativo de OLMo-core, que debe cargarse con utilidades específicas (`load_model_and_optim_state()`).

Su relevancia es fundamentalmente experimental. Forma parte de un estudio sobre escalado de aspect ratio en arquitecturas transformer, y sirve como referencia reproducible para investigar dinámicas de entrenamiento con el optimizador Muon y configuraciones Pre-LN. No está pensado para uso comercial ni para inferencia directa sin conversión previa.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama, Pre-LN |
| Parametros totales | ~400M (según nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint raw, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoint distribuido OLMo-core (no safetensors estándar, no GGUF) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer causal tipo Llama con 28 capas y normalización Pre-LN, es decir, la normalización se aplica antes de los subbloques de atención y feed-forward. El entrenamiento emplea el optimizador Muon con una tasa de aprendizaje de 1e-2, una elección poco habitual frente a AdamW que ha ganado tracción en la literatura reciente por su eficiencia en el entrenamiento de redes neuronales. El framework utilizado es OLMo-core, la infraestructura de entrenamiento del Allen Institute for AI.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO o SFT posteriores. El checkpoint corresponde al paso 7600 de un entrenamiento de preentrenamiento (pretrain), sin indicios de ajuste fino posterior. El nombre "aspect-ratio-scaling" sugiere que el experimento estudia cómo varía el rendimiento al escalar la relación de aspecto (profundidad vs. anchura) manteniendo el número de parámetros, con 28 capas como configuración concreta.

## Capacidades

- Generación de texto causal autoregresiva, como modelo de lenguaje base.
- Razonamiento y conocimiento general limitados por su tamaño (~400M) y por ser un checkpoint de preentrenamiento sin ajuste instructivo.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas; el tokenizador incluido en el repo podría permitir inferencia, pero no hay evaluación publicada.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación sobre optimizadores: permite reproducir y analizar el comportamiento de Muon frente a AdamW en un transformer de 400M, comparando curvas de pérdida y estabilidad del entrenamiento.
- Estudios de escalado de aspect ratio: sirve como punto de referencia para experimentos que varían la relación profundidad/anchura manteniendo el presupuesto de parámetros.
- Reproducibilidad de checkpoints OLMo-core: útil para validar pipelines de carga con `load_model_and_optim_state()` y conversión a formatos estándar.
- Base para ajuste fino experimental: puede servir como inicialización para tareas downstream en entornos de investigación, previa conversión de pesos.
- Análisis de normalización Pre-LN: permite estudiar estabilidad y gradientes en arquitecturas con normalización previa a los subbloques.
- Docencia y formación: ejemplo práctico de checkpoint distribuido y de flujo de trabajo con OLMo-core para investigadores que aprenden a manejar artefactos de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~1,6 GB para 400M parámetros; en fp16/bf16: ~0,8 GB; en int8: ~0,4 GB (estimación teórica, no verificada).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp32, incluyendo RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, en la mayoría de GPU modernas con 4 GB o más.
- Opciones de despliegue: no hay soporte directo en vLLM, llama.cpp, Ollama o TGI sin conversión previa de pesos; requiere OLMo-core para carga nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| preln-muon-lr1e-2-llama-400M-L28-pretrain | ~400M | no disponible | no disponible | checkpoint raw OLMo-core |
| Llama 3.2 1B | 1,2B | 128k | Llama 3.2 Community License | pesos safetensors, amplio ecosistema |
| Qwen2.5 0.5B | 0,5B | 32k | Apache 2.0 | safetensors, GGUF, amplio ecosistema |
| SmolLM2 360M | 360M | 8k | Apache 2.0 | safetensors, GGUF |

La comparación directa es limitada: los modelos alternativos son artefactos listos para producción con licencias claras y ecosistema de despliegue, mientras que este checkpoint es un artefacto de investigación sin licencia declarada ni formatos estándar.

## Limitaciones y advertencias

- No es un modelo listo para producción: requiere conversión y carga mediante OLMo-core.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Sin ajuste instructivo: no sigue instrucciones ni mantiene diálogos de forma fiable.
- Riesgo elevado de alucinación y salidas incoherentes por su tamaño y falta de alineación.
- Idiomas soportados no documentados; el tokenizador incluido no garantiza cobertura multilingüe.
- Longitud de contexto no especificada; no se debe asumir una ventana amplia.
- Sin benchmarks publicados: no hay evidencia de rendimiento frente a alternativas.
- El checkpoint incluye solo el paso 7600; no hay garantía de convergencia ni de calidad final.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/aspect-ratio-scaling/preln-muon-lr1e-2-llama-400M-L28-pretrain
- OLMo-core (repositorio del framework): https://github.com/allenai/OLMo-core
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
