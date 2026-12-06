# ilsp/CoRM-182M-top1

## Resumen

CoRM-182M-top1 es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por el ILSP (Institute for Language and Speech Processing, centro de investigación griego adscrito a Athena RC). Forma parte de la colección CoRM, presentada en el artículo "Beyond Magnitude: Contrastive Routing for Modular Mixture-of-Experts", y su principal aportación es metodológica: propone un mecanismo de enrutamiento contrastivo entre expertos en lugar del enrutamiento basado en la magnitud de los logits, habitual en arquitecturas MoE.

El checkpoint es un modelo base (no instruction-tuned) de 777 millones de parámetros totales, de los cuales 182 millones están activos por token gracias a un enrutamiento top-1 sobre 8 expertos. La arquitectura es un transformer decoder de 12 capas con hidden size 768, GQA con 12 cabezas de atención y 4 cabezas KV, y una ventana de contexto máxima de 1024 tokens. Se entrenó sobre The Pile durante aproximadamente 31.000 millones de tokens en bf16 con 4 GPUs.

Su relevancia es fundamentalmente de investigación: sirve como referencia reproducible y de código abierto (Apache 2.0) para estudiar el comportamiento del enrutamiento en MoE de escala pequeña, no como modelo de producción. El tamaño reducido del contexto y la ausencia de ajuste por instrucciones lo sitúan en el terreno de la experimentación académica más que en el de aplicaciones finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder MoE (8 expertos, enrutamiento top-1 contrastivo) |
| Parametros totales | 782.331.660 (según safetensors); la model card indica 777M |
| Parametros activos | 182M por token |
| Longitud de contexto | 1024 tokens (max_position_embeddings) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible (entrenado sobre The Pile, predominantemente inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True`) |

Otros datos técnicos: hidden size 768, 12 capas, 12 cabezas de atención con 4 cabezas KV (GQA), intermediate size 3072, vocab size 51200, dtype bfloat16, tamaño del repositorio 1,6 GB.

## Arquitectura y entrenamiento

El modelo es un transformer decoder con capas de mezcla de expertos. Cada bloque MoE contiene 8 expertos con enrutamiento top-1, es decir, cada token activa un único experto. La innovación central del artículo es el enrutamiento contrastivo ("contrastive routing"), que sustituye la selección basada en la magnitud de los logits del router por una señal de tipo contrastivo entre expertos; el artículo se titula precisamente "Beyond Magnitude: Contrastive Routing for Modular Mixture-of-Experts". La atención usa GQA (12 cabezas de consulta, 4 de clave/valor), lo que reduce el coste de memoria de la caché KV en comparación con atención multi-cabeza completa.

El entrenamiento se realizó sobre The Pile (versión `monology/pile-uncopyrighted`) con el tokenizador BPE de GPT-2, durante aproximadamente 31.000 millones de tokens (60.000 pasos × 512 secuencias × 1024 tokens), con learning rate 5e-4 con decaimiento coseno hasta 5e-5 y un 1% de warmup, coeficiente de pérdida de balanceo de carga de 1e-2, precisión bf16 y 4 GPUs. No se menciona RLHF, DPO ni ajuste por instrucciones: es un modelo exclusivamente preentrenado. El código de entrenamiento y los scripts de lanzamiento están publicados en el repositorio de GitHub del proyecto.

## Capacidades

- Generación de texto autoregresiva en modo base (continuación de secuencias), sin ajuste por instrucciones.
- Razonamiento y conocimiento factual limitados al preentrenamiento sobre The Pile; el artículo reporta evaluación zero-shot en nueve benchmarks de razonamiento.
- Capacidad multilingüe no documentada; el corpus de entrenamiento es mayoritariamente anglófono.
- No soporta tool calling ni function calling de forma nativa.
- No está diseñado para agentes ni razonamiento multi-paso con planificación explícita.
- No dispone de modo thinking, visión ni audio.
- El enrutamiento top-1 con 8 expertos permite inspeccionar qué experto se activa por token, lo que resulta útil para investigación sobre modularidad y especialización de expertos.

## Casos de uso

- Investigación sobre enrutamiento en MoE: comparar el enrutamiento contrastivo propuesto con enrutamiento basado en magnitud en un modelo pequeño y reproducible, usando el código de entrenamiento publicado.
- Reproducción de experimentos académicos: el checkpoint permite replicar los resultados zero-shot del artículo sin necesidad de reentrenar, gracias a que los pesos y el código están disponibles bajo Apache 2.0.
- Análisis de especialización de expertos: instrumentar el router para medir la distribución de activaciones por experto y por tipo de token o dominio, un caso de uso típico en investigación de interpretabilidad de MoE.
- Generación de texto de dominio general en entornos con recursos limitados: con 182M parámetros activos, la inferencia es viable en una única GPU de consumo, útil para prototipos y demos de continuación de texto.
- Docencia y formación: ejemplo didáctico de arquitectura MoE con GQA, tokenizador GPT-2 y pipeline de entrenamiento completo documentado.
- Baseline para ablaciones: punto de partida para estudiar variantes de pérdida de balanceo de carga (el coeficiente 1e-2 está documentado) o de número de expertos.
- Evaluación de robustez de routers: probar cómo se comporta el enrutamiento contrastivo ante distribuciones fuera de dominio, dado que el modelo es pequeño y el coste de experimentación es bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al artículo (arXiv:2609.01100) para los resultados zero-shot en nueve benchmarks de razonamiento, pero no incluye cifras en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1,6 GB para los pesos (782M parámetros × 2 bytes); con overhead de activaciones y contexto de 1024 tokens, un entorno práctico requiere del orden de 2-3 GB.
- En cuantización a 8 bits, el peso se reduce a unos 0,8 GB; a 4 bits, unos 0,4 GB, aunque no se publican pesos cuantizados oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior funciona sin problemas. Para entrenamiento o experimentación con lotes grandes, A100 o H100 no son necesarias dado el tamaño del modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna con 4 GB o más.
- Opciones de despliegue: el modelo usa código de modelado personalizado y requiere `trust_remote_code=True` en transformers. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; dado que no hay pesos GGUF publicados y la implementación de Hugging Face no usa caché KV, la integración con esos motores no está garantizada.
- Latencia y throughput estimados: no disponibles. La implementación de referencia no utiliza caché KV e ignora `attention_mask`, lo que penaliza el throughput en generación larga y obliga a pasar secuencias sin padding.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| CoRM-182M-top1 | 777M-782M | 182M | 1024 | Apache 2.0 | MoE top-1 con enrutamiento contrastivo, base, sin instruction tuning |
| GPT-2 large | 774M | 774M | 1024 | MIT | Transformer denso, base; comparable en escala de parámetros totales |
| Pythia-410M | 410M | 410M | 2048 | Apache 2.0 | Denso, base, entrenado sobre The Pile; referencia habitual en investigación |
| OLMo-1B | 1.200M | 1.200M | 2048 | Apache 2.0 | Denso, base, con datos y código abiertos |

La comparación directa en rendimiento no es posible porque CoRM-182M-top1 no publica cifras de benchmarks en el repositorio. La comparación relevante es arquitectónica: frente a densos de tamaño similar en parámetros totales, CoRM activa solo 182M por token, lo que reduce el coste computacional de inferencia a cambio de un contexto más corto (1024 frente a 2048 de Pythia u OLMo).

## Limitaciones y advertencias

- Es un modelo base preentrenado sobre The Pile: no está ajustado por instrucciones, por lo que no responde bien a formatos de pregunta-respuesta ni a instrucciones directas.
- La implementación de Hugging Face no utiliza caché KV e ignora `attention_mask`; es obligatorio pasar secuencias sin padding, lo que complica el uso en producción con lotes.
- Contexto máximo de 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Idiomas soportados no documentados; el entrenamiento sobre The Pile implica un sesgo fuerte hacia el inglés.
- Riesgo de alucinación y de reproducir sesgos presentes en The Pile, sin filtrado posterior documentado ni RLHF.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código de modelado del autor; conviene auditar ese código antes de desplegarlo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está pensado ni validado para producción; no hay garantías de calidad en tareas reales.
- El nombre del checkpoint ("182M") hace referencia a los parámetros activos, no a los totales (777M-782M); tenerlo en cuenta al estimar requisitos de almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilsp/CoRM-182M-top1
- Colección CoRM: https://huggingface.co/ilsp/CoRM
- Artículo: https://arxiv.org/abs/2609.01100
- Código de entrenamiento: https://github.com/athena-ilsp/CoRM
- Dataset de entrenamiento: https://huggingface.co/datasets/monology/pile-uncopyrighted
