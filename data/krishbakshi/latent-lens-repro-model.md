# KrishBakshi/latent-lens-repro-model

## Resumen

Latent-Lens reproduction model es un conjunto de pesos entrenados como reproducción independiente del artículo "Latent-Lens: Visual Perception in Small Language Models Through Latent Communication" (Shahdloo, Sardari y Salvaris, NeurIPS 2026). El modelo implementa un esquema de comunicación latente entre dos modelos congelados: SmolVLM-256M-Instruct extrae representaciones visuales de la imagen y la pregunta, y un pequeño proyector MLP las traduce al espacio de embeddings de Qwen2.5-0.5B, que genera la respuesta final. El objetivo es demostrar que un modelo de lenguaje pequeño puede resolver tareas de percepción visual sin entrenamiento visual directo, recibiendo información a través de estados ocultos en lugar de texto.

El modelo lo publica KrishBakshi como parte del hackathon "Reproduce with ML Intern" de Hugging Face para NeurIPS 2026, tras no liberarse ni código ni pesos por parte de los autores originales. La arquitectura combina un VLM congelado de 256M de parámetros, un transcoder MLP compartido de 1.320.704 parámetros y un LoRA de rango 4 sobre Qwen2.5-0.5B con 270.336 parámetros entrenables, sumando 1.591.040 parámetros ajustables, en línea con el "1.6M" que declara el artículo.

La relevancia actual es doble: por un lado, valida cualitativamente la hipótesis del artículo (la comunicación latente supera a la comunicación textual con LoRA), y por otro documenta con rigor que las cifras absolutas no se reproducen (70,2 % frente a 81,0 % en CLEVR). Es un caso de estudio útil sobre reproducibilidad en investigación de IA y sobre técnicas de acoplamiento entre modelos heterogéneos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Comunicación latente entre VLM congelado (SmolVLM-256M-Instruct) y SLM congelado (Qwen2.5-0.5B) con transcoder MLP y LoRA |
| Parametros totales | 1.591.040 parámetros entrenables (MLP 1.320.704 + LoRA 270.336); modelos base congelados |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de los modelos base; no especificada) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponibles (evaluado únicamente en CLEVR, en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA) y `projector.pt` (PyTorch) |

## Arquitectura y entrenamiento

El flujo de inferencia consta de cinco pasos. SmolVLM-256M-Instruct (congelado) procesa la imagen y la pregunta mediante su plantilla de chat; se extrae el estado oculto del último token de cada una de sus 30 capas (`hidden_states[1:31]`) y se promedian en tres bandas (capas 0-9, 10-19 y 20-29), generando tres vectores de 576 dimensiones. Un MLP compartido (576 → 896, activación GELU, → 896), denominado "domain transcoder", proyecta cada vector al espacio de embeddings de Qwen2.5-0.5B. Los tres vectores proyectados se anteponen al prompt de Qwen como tokens de prefijo suaves. Finalmente, Qwen2.5-0.5B (base, congelado) con un LoRA de rango 4 sobre `q_proj` y `v_proj` de sus 24 capas genera la respuesta.

El entrenamiento usa el dataset `MMInstruction/Clevr_CoGenT_ValA` (5.000 ejemplos, split aleatorio con semilla de 4.000 entrenamiento / 1.000 test), con AdamW, learning rate 2e-4, schedule coseno, weight decay 1e-4, gradient clipping 1.0, batch efectivo 16 (4 × 4 de acumulación) y 5 épocas. Las posiciones de prefijo se excluyen de la pérdida. Cuando el artículo no especifica un ajuste, la reproducción elige: Qwen base (no instruct), LoRA alpha 8, dropout 0, sin warmup, autocast bf16 sobre pesos fp32, decodificación greedy con 16 tokens nuevos y conservación de la primera línea. Se realizaron 3 ejecuciones por brazo en una Modal A10 (24 GB), con unas 445 s y 0,12 USD por ejecución.

## Capacidades

- Respuesta a preguntas visuales (VQA) sobre imágenes tipo CLEVR: conteo, atributos de objetos (color, forma, material, tamaño) y relaciones espaciales.
- Comunicación latente entre modelos: transfiere información visual a un SLM sin pasar por texto intermedio.
- Generación de texto corto condicionada a un prefijo latente (respuestas de una palabra o frase breve).
- Funciona con dos modelos base congelados, por lo que solo se entrena el transcoder y el LoRA.
- No soporta tool calling ni function calling (no documentado).
- No soporta agentes ni razonamiento multi-paso (no documentado).
- Capacidades multilingües no documentadas; la evaluación se limita a preguntas en inglés sobre CLEVR.
- No dispone de modo thinking, visión nativa en el SLM ni audio.

## Casos de uso

- Investigación en reproducibilidad: sirve como referencia verificable para comparar la implementación propia con la del artículo, ya que incluye predicciones, métricas y logs de cada ejecución en el dataset companion.
- Estudio de comunicación latente entre modelos: permite experimentar con transferencia de representaciones de un VLM a un SLM sin reentrenar los modelos base, útil en líneas de investigación sobre interfaces entre modelos.
- Prototipado de VQA de bajo coste: con 1,6M de parámetros entrenables y una GPU de 24 GB, es viable iterar rápidamente en tareas de conteo y atributos sobre imágenes sintéticas tipo CLEVR.
- Docencia y formación: ejemplo compacto y completo de un pipeline VLM + proyector + LoRA para explicar conceptos de representaciones ocultas, prefix tuning y alineamiento de espacios de embeddings.
- Benchmark de metodologías de reproducción: el repositorio documenta decisiones donde el artículo es ambiguo (alpha, dropout, warmup, elección de Qwen base), lo que lo convierte en material para estudiar buenas prácticas de reproducibilidad.
- Base para extensiones a otros dominios visuales: el diseño del transcoder es genérico y podría reentrenarse sobre otros datasets de VQA manteniendo los modelos base congelados.

## Benchmarks y rendimiento

Precisión en CLEVR (%), 1.000 preguntas, media ± desviación típica sobre 3 ejecuciones por brazo:

| Condición | Params entrenados | Artículo | Reproducción | Diferencia |
|---|---:|---:|---:|---:|
| Latent-Lens | 1,6M | 81,0 ± 7,9 | 70,2 ± 0,7 | −10,8 |
| Comunicación textual + LoRA | 1,6M | 58,3 ± 5,7 | 62,3 ± 0,0 | +4,0 |
| VLM solo (SmolVLM-256M congelado) | 0 | 58,6 | 56,0 | −2,6 |
| SLM solo (Qwen2.5-0.5B congelado) | 0 | 1,5 | 1,0 | −0,5 |
| Comunicación textual congelada | 0 | 11,2 | 26,3 | +15,1 |

La mejora de Latent-Lens sobre comunicación textual + LoRA se confirma cualitativamente (+7,9 puntos, presente en las 3 ejecuciones), pero no en magnitud (el artículo reporta +22,7). La mejor ejecución individual alcanzó 70,8 % (semilla 1).

## Requisitos de hardware

- VRAM estimada para inferencia: no documentada explícitamente; los modelos base suman aproximadamente 0,75B de parámetros (SmolVLM-256M + Qwen2.5-0.5B), por lo que en bf16 se estiman del orden de 1,5-2 GB de pesos más activaciones y caché.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; el entrenamiento se realizó en una Modal A10 de 24 GB.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: el repositorio proporciona `load_latent_lens.py` con PyTorch 2.6.0, transformers 4.57.1 y peft 0.17.1. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no documentados; el entrenamiento tardó unos 445 s por ejecución en una A10, pero no se reportan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Params entrenables | Contexto | CLEVR (test) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Latent-Lens (esta reproducción) | 1,6M | No disponible | 70,2 ± 0,7 | Apache 2.0 | Pesos y código en HF |
| Latent-Lens (artículo original) | 1,6M | No disponible | 81,0 ± 7,9 | No publicada | Sin código ni pesos |
| Comunicación textual + LoRA (esta reproducción) | 1,6M | No disponible | 62,3 ± 0,0 | Apache 2.0 | Pesos en HF |
| SmolVLM-256M-Instruct (solo) | 0 | No disponible | 56,0 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El resultado absoluto del artículo no se reproduce: 70,2 % frente a 81,0 %, una diferencia de 10,8 puntos.
- La magnitud de la mejora sobre comunicación textual + LoRA es aproximadamente un tercio de la reportada (+7,9 frente a +22,7).
- El alcance es muy restringido: solo CLEVR (imágenes sintéticas, preguntas en inglés, respuestas de una palabra o frase breve).
- No se documentan sesgos, comportamientos multilingües ni robustez fuera del dominio CLEVR.
- Riesgo de alucinación no evaluado; el modelo está diseñado para respuestas cortas y podría fallar en preguntas abiertas.
- El script de carga procesa una imagen a la vez, mientras que la evaluación usó lotes de 16 con padding izquierdo en bf16; en 20 preguntas de test el loader coincidió con la respuesta registrada en 19 de 20, por lo que puede haber discrepancias puntuales.
- La licencia Apache 2.0 permite uso comercial, pero los pesos dependen de los modelos base (SmolVLM-256M-Instruct y Qwen2.5-0.5B), cuyas licencias deben verificarse por separado.
- No hay soporte documentado para cuantización, servidores de inferencia de alto rendimiento ni despliegue en producción.
- El modelo base Qwen2.5-0.5B elegido es la versión base (no instruct), una decisión de la reproducción ante la ambigüedad del artículo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KrishBakshi/latent-lens-repro-model
- Dataset companion con resultados y logs: https://huggingface.co/datasets/KrishBakshi/latent-lens-repro
- Resultados detallados: https://huggingface.co/datasets/KrishBakshi/latent-lens-repro/blob/main/RESULTS.md
- Artículo (arXiv): https://arxiv.org/abs/2610.41751
- Artículo (HTML): https://arxiv.org/html/2610.41751
- Artículo (PDF): https://arxiv.org/pdf/2610.41751
- Página del póster en NeurIPS 2026: https://neurips.cc/virtual/2026/poster/155307
- Modelo base VLM: https://huggingface.co/HuggingFaceTB/SmolVLM-256M-Instruct
- Modelo base SLM: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset CLEVR usado: https://huggingface.co/datasets/MMInstruction/Clevr_CoGenT_ValA
