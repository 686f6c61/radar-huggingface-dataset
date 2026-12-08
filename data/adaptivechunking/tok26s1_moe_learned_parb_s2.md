# AdaptiveChunking/tok26s1_moe_learned_parB_s2

## Resumen

tok26s1_moe_learned_parB_s2 es un modelo de investigación desarrollado por AdaptiveChunking, centrado en el estudio de la tokenización dinámica a nivel de byte y de mecanismos de enrutamiento tipo Mixture of Experts sobre una arquitectura H-Net. No es un modelo conversacional ni un asistente generalista: es un artefacto experimental derivado del proyecto beetle-hnet, entrenado con el objetivo declarado de "parity" sobre una programación por fases denominada "schedule B". El modelo resuelve, por tanto, un problema de investigación (cómo segmentar dinámicamente secuencias de bytes y enrutarlas con un router MoE) más que un problema de producto.

El checkpoint publicado tiene 23.045.125 parámetros totales según los pesos en safetensors, lo que lo sitúa en la categoría de modelos pequeños, adecuados para experimentación en una sola GPU consumer. El entrenamiento se realizó durante 5855 pasos con un tamaño de lote de 32 secuencias de 1024 bytes, sobre seis idiomas (inglés, turco, ruso, hindi, tailandés y chino), lo que sugiere un interés explícito en evaluar el comportamiento del tokenizador byte-level en lenguajes con alfabetos y sistemas de escritura diversos.

La relevancia actual del modelo es limitada fuera del ámbito de la investigación en tokenización: no hay pipeline declarado, no tiene descargas ni interacciones, y su model card describe principalmente la organización del repositorio (ramas por paso, estados de entrenamiento reanudables, sondas de frontera FLORES+) más que capacidades de inferencia. Debe tratarse como un objeto de estudio reproducible, no como un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | H-Net con router MoE (`architecture=hnet_moe_router`), tokenización dinámica byte-level |
| Parámetros totales | 23.045.125 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (entrenado con secuencias de 1024 bytes) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en, tr, ru, hi, th, zh (idiomas de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con pesos atados almacenados una sola vez), más `training_state/checkpoint.pt` en formato PyTorch |
| Librería | pytorch |
| Tamaño del repositorio | 16,8 GB |
| Objetivo de entrenamiento | parity |
| Programación | schedule B, dechunk=ema, seed 2 |
| Pasos de entrenamiento | 5855 pasos × 32 × 1024 bytes |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura H-Net en su variante con router MoE, implementada en el repositorio beetle-hnet. La característica definitoria es el chunking dinámico a nivel de byte: en lugar de una tokenización estática tipo BPE, el modelo aprende a segmentar la secuencia de bytes en unidades variables, y un router de mezcla de expertos decide cómo procesar cada segmento. El config.json incluye una entrada `tied_weights` que mapea los nombres de tensores descartados a los almacenados, de modo que los pesos atados (probablemente embeddings y cabeza de salida) se guardan una sola vez en safetensors.

El entrenamiento se organizó con una programación por fases ("schedule B") y un mecanismo de dechunking con media móvil exponencial (dechunk=ema). Se ejecutaron 5855 pasos con lotes de 32 secuencias de 1024 bytes, sobre un corpus multilingüe de seis idiomas (inglés, turco, ruso, hindi, tailandés y chino). El objetivo declarado es "parity", término propio del proyecto que no se detalla en la información disponible. El repositorio conserva checkpoints intermedios en ramas `step-N` siguiendo una programación logarítmica en base 2 (0, 1, 2, 4, 6, 8, 16, ..., 2^k desde el inicio de cada fase objetivo, más el paso final), cada uno con el estado completo del entrenador para permitir la reanudación. No se especifica en la información disponible si hubo RLHF, DPO o ajuste por preferencias.

## Capacidades

- Modelado de lenguaje a nivel de byte con segmentación dinámica aprendida (chunking adaptativo).
- Enrutamiento condicional mediante router MoE sobre la arquitectura H-Net.
- Cobertura multilingüe limitada a los seis idiomas de entrenamiento: inglés, turco, ruso, hindi, tailandés y chino.
- Reproducibilidad del entrenamiento: cada rama `step-N` contiene `model.safetensors`, `config.json`, `training_config.yaml` y `training_state/checkpoint.pt` reanudable.
- Evaluación de fronteras de segmentación mediante sondas FLORES+ incluidas en `probe/` una vez finalizado el entrenamiento.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en tokenización adaptativa: usar los checkpoints intermedios para estudiar cómo evoluciona la segmentación byte-level a lo largo del entrenamiento, comparando las ramas `step-N` con la rama `main`.
- Evaluación de routers MoE en modelos pequeños: el router `hnet_moe_router` con 23 millones de parámetros permite analizar patrones de enrutamiento sin el coste computacional de un MoE de gran escala.
- Estudio comparativo multilingüe: los seis idiomas de entrenamiento abarcan alfabetos latino, cirílico, devanagari, tailandés y hanzi, lo que permite medir el comportamiento del chunking dinámico en sistemas de escritura con densidades de información muy distintas.
- Reproducción de experimentos: el estado del entrenador incluido en cada rama permite reanudar el entrenamiento exactamente desde un paso dado, útil para verificar resultados o extender la programación de fases.
- Análisis de sondas de frontera: las sondas FLORES+ en `probe/` sirven para evaluar la calidad de las fronteras de segmentación sobre un conjunto multilingüe estandarizado.
- Docencia y prototipado de arquitecturas H-Net: con 23 millones de parámetros y licencia Apache 2.0, el modelo es viable como ejemplo didáctico de implementación de chunking dinámico en PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 23.045.125 parámetros en precisión fp32, los pesos ocupan aproximadamente 92 MB; en fp16, unos 46 MB. El repositorio completo de 16,8 GB se debe principalmente a los múltiples checkpoints y estados del entrenador, no a los pesos de un único modelo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para cargar un checkpoint individual en fp32; una RTX 3060 o superior ofrece margen sobrado.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (GTX 1060 6 GB en adelante), dado el reducido tamaño del modelo.
- Opciones de despliegue: al ser un modelo de investigación en PyTorch con arquitectura personalizada, no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI. La carga requiere el código de beetle-hnet y `torch.load` sobre `model.safetensors` o `training_state/checkpoint.pt`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tok26s1_moe_learned_parB_s2 | 23,0 M | no disponible (entrenado a 1024 bytes) | H-Net con router MoE y chunking byte-level dinámico | Apache 2.0 | Hugging Face, sin descargas |
| Modelos byte-level tipo ByT5 | 300 M – 13 B | hasta 1024 bytes típicamente | Transformer encoder-decoder byte-level sin tokenizador | Apache 2.0 | Público, ampliamente usado |
| Modelos H-Net de referencia (beetle-hnet) | variable | no disponible | H-Net con chunking dinámico | según configuración | Repositorio GitHub |

La comparación con arquitecturas establecidas es limitada porque tok26s1_moe_learned_parB_s2 es un checkpoint experimental de un proyecto de investigación en curso, sin benchmarks publicados ni pipeline declarado. Los modelos byte-level consolidados como ByT5 ofrecen mayor madurez y soporte de herramientas, mientras que este modelo aporta la combinación específica de router MoE y segmentación aprendida que constituye su objeto de estudio.

## Limitaciones y advertencias

- Modelo de investigación sin pipeline declarado: no está diseñado para inferencia conversacional ni para tareas de producción.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en ninguna tarea estándar (MMLU, HumanEval, GSM8K u otras).
- Idiomas limitados a seis (en, tr, ru, hi, th, zh); el comportamiento fuera de ese conjunto no está caracterizado.
- Contexto de entrenamiento de 1024 bytes: no se documenta capacidad de extrapolación a secuencias más largas.
- Riesgo de alucinación no evaluado: al no haber datos de evaluación, no se puede caracterizar la fiabilidad de las generaciones.
- Sesgos desconocidos: la composición exacta del corpus de entrenamiento no se detalla, por lo que no es posible evaluar sesgos lingüísticos o culturales.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación y de soporte de despliegue desaconseja su uso en producción.
- El repositorio de 16,8 GB incluye múltiples checkpoints y estados del entrenador; descargar el modelo completo requiere planificar el espacio en disco.
- Dependencia del código de beetle-hnet para cargar la arquitectura; no hay conversión a formatos estándar como GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdaptiveChunking/tok26s1_moe_learned_parB_s2
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
