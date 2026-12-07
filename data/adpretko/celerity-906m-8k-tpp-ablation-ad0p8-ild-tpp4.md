# adpretko/celerity-906m-8k-tpp-ablation-ad0p8-ild-tpp4

## Resumen

Celerity 906M 8K es un checkpoint de investigación de la familia Celerity, entrenado en hardware Cerebras y convertido al formato de Hugging Face por el usuario adpretko. Se trata de un modelo de lenguaje de aproximadamente 906 millones de parámetros con una ventana de contexto de 8192 tokens, pensado para experimentos de ablación sobre técnicas de entrenamiento a gran escala. Su nombre codifica la configuración del experimento: `ad0.8_ild_tpp4` indica un endpoint de dropout de atención de 0.8 con escalado lineal por capa y un ratio de 4 tokens por parámetro nominal.

El modelo no es un lanzamiento de producción, sino una pieza dentro de una campaña de ablación que explora cómo afectan variables como el dropout de atención, la tasa de aprendizaje o el weight decay al entrenamiento de transformers. Se entrenó sobre CommonPile con un pool de 103.000 millones de tokens globalmente mezclado, lo que lo sitúa en la estela de los modelos abiertos de tamaño medio orientados a investigación reproducible.

Su relevancia actual es limitada para uso práctico, pero alta para quienes estudian dinámicas de entrenamiento: permite inspeccionar el efecto de un schedule de dropout de atención agresivo (hasta 0.8 en las capas finales) sobre un modelo de 906M con contexto de 8K y posiciones ALiBi. No hay pipeline declarado, ni licencia, ni idiomas especificados, lo que refuerza su carácter de artefacto de investigación más que de modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Celerity), posiciones ALiBi |
| Parametros totales | ~906M (por nombre del checkpoint) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch con `custom_code` (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder de tipo Celerity con embeddings posicionales ALiBi en lugar de posiciones aprendidas o RoPE, lo que permite extrapolación relativa de contexto y es coherente con la ventana de 8192 tokens. El checkpoint se entrenó en 4 sistemas CSX de Cerebras con un batch global de 40, una tasa de aprendizaje pico de 0.15, weight decay de 0.00154 y un `tau_ema` de 0.390, durante 11.064 pasos que suman 3.625 millones de tokens vistos. El ratio nominal de 4 tokens por parámetro se cumple aproximadamente (906M × 4 ≈ 3.62B).

La innovación destacable es el schedule de dropout de atención dependiente de la capa: el valor 0.8 es el endpoint de una rampa lineal, no una probabilidad uniforme. Esto significa que las capas profundas ven dropout de atención muy alto durante el entrenamiento, un régimen poco habitual que busca regularizar la atención en modelos pequeños con muchos tokens por parámetro. El dataset es CommonPile con un pool TPP de 103.000 millones de tokens globalmente mezclado, con posible repetición limitada en Pressbooks. No se documenta RLHF, DPO ni ajuste por instrucciones: es un modelo base.

## Capacidades

- Generación de texto autoregresiva como modelo base, sin ajuste por instrucciones.
- Razonamiento y continuación de texto en contexto largo gracias a ALiBi y 8192 tokens de ventana.
- Capacidad multilingüe no documentada; el dataset CommonPile es mayoritariamente inglés.
- Tool calling / function calling: no disponible de forma nativa.
- Soporte de agentes y razonamiento multi-paso: no disponible sin post-entrenamiento.
- Modo thinking: no disponible.
- Visión o audio: no disponible.
- Capacidades especiales: ninguna declarada; el interés está en su configuración de entrenamiento, no en habilidades emergentes.

## Casos de uso

- Estudio de ablación de dropout de atención: comparar este checkpoint con variantes de menor `ad` para medir el impacto del schedule lineal en la perplejidad y la estabilidad del entrenamiento.
- Reproducción de experimentos Cerebras: servir como referencia para validar pipelines de conversión de `checkpoint_11064.mdl` a formato Hugging Face con `custom_code`.
- Evaluación de ALiBi en contexto de 8K: analizar degradación de perplejidad a distintas longitudes para modelos pequeños con posiciones relativas.
- Fine-tuning de bajo rango sobre tareas concretas: usar el modelo como base de 906M para adaptaciones con LoRA en clasificación o generación controlada.
- Investigación sobre tokens por parámetro: comparar el régimen de 4 TPP frente a checkpoints con más pasos para estudiar leyes de escalado a pequeña escala.
- Docencia y divulgación: ejemplo manejable en una sola GPU consumer para explicar schedules de dropout, ALiBi y entrenamiento en hardware no convencional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16: ~1.8 GB para pesos (coherente con el tamaño del repo); ~2.5-3 GB con overhead de activaciones para contexto corto.
- VRAM estimada en fp32: ~3.6 GB solo pesos; ~4.5-5 GB en inferencia con contexto moderado.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB, como RTX 3060, RTX 4060, RTX 4090; A100/H100 innecesarias para inferencia.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 8 GB o más.
- Opciones de despliegue: requiere `trust_remote_code=True` por el `custom_code`; no hay GGUF ni integración declarada con llama.cpp u Ollama. vLLM y TGI no están verificados para esta arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 906M 8K (este) | ~906M | 8192 | no disponible | HF, requiere custom code |
| TinyLlama 1.1B | 1.1B | 2048 | Apache 2.0 | HF, ampliamente soportado |
| Phi-1.5 | 1.3B | 2048 | MIT | HF, transformers estándar |
| Qwen2.5 0.5B | 0.5B | 32768 | Apache 2.0 | HF, ecosistema completo |

La comparativa es estructural, no de rendimiento: no hay benchmarks publicados de este checkpoint que permitan situarlo frente a alternativas. La diferencia clave es que los modelos de la tabla son desplegables con tooling estándar, mientras que este exige código personalizado y carece de licencia declarada.

## Limitaciones y advertencias

- Sin licencia declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor.
- Modelo base sin ajuste por instrucciones: no sigue instrucciones ni conversa de forma fiable sin fine-tuning.
- Riesgo de alucinación alto por su tamaño y por el régimen de dropout agresivo durante el entrenamiento.
- Idiomas no documentados; probable sesgo hacia inglés por CommonPile.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor en el entorno de carga.
- No hay GGUF ni soporte verificado en vLLM, TGI u Ollama; el despliegue en producción es inviable sin trabajo adicional.
- El nombre del checkpoint sugiere una configuración de ablación; no debe tratarse como un modelo final optimizado.
- Fecha de creación futura en los metadatos (2026) y cero descargas: sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-906m-8k-tpp-ablation-ad0p8-ild-tpp4
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion disponible.
