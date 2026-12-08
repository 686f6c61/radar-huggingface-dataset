# AdaptiveChunking/tok26s1_moe_learned_parB_s0

## Resumen

tok26s1_moe_learned_parB_s0 es un modelo de investigación publicado por el usuario AdaptiveChunking dentro de la familia "beetle-hnet". No es un modelo de lenguaje conversacional al uso, sino un experimento de tokenización dinámica a nivel de byte (byte-level) construido sobre una arquitectura H-Net con router MoE, entrenado con un objetivo de paridad (parity) y un esquema de decodificación por EMA. El modelo tiene 23.045.125 parámetros totales y fue entrenado durante 5855 pasos con lotes de 32 secuencias de 1024 bytes sobre seis idiomas (inglés, turco, ruso, hindi, tailandés y chino).

Su relevancia es fundamentalmente metodológica: explora cómo segmentar dinámicamente la entrada a nivel de byte en lugar de depender de un vocabulario BPE fijo, lo que resulta interesante para investigadores que trabajan en tokenización adaptativa, modelos multilingües sin vocabulario predefinido y arquitecturas híbridas con enrutamiento condicional. El repositorio es de gran tamaño (16,8 GB) porque incluye checkpoints intermedios completos con estado del entrenador reanudable, no solo los pesos finales.

Es un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado ni model card orientada a uso en producción. Debe tratarse como material reproducible de un experimento, no como un modelo listo para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net con router MoE (architecture=hnet_moe_router), tokenización dinámica a nivel de byte |
| Parametros totales | 23.045.125 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenado con secuencias de 1024 bytes) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión original) |
| Idiomas soportados | en, tr, ru, hi, th, zh (según datos de entrenamiento) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors) y checkpoint.pt de PyTorch |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura H-Net implementada en el repositorio beetle-hnet, con un router MoE sobre representaciones a nivel de byte. La tokenización es dinámica ("dynamic-chunking"): en lugar de un vocabulario BPE estático, el modelo aprende a agrupar bytes en chunks mediante un mecanismo de decodificación con media móvil exponencial (dechunk=ema). El entrenamiento se realizó con un objetivo de paridad (objective=parity) y un schedule de fases B, con semilla 0.

Los datos de entrenamiento cubren seis idiomas (inglés, turco, ruso, hindi, tailandés y chino) durante 5855 pasos con lotes de 32 secuencias de 1024 bytes, lo que equivale aproximadamente a 191,8 millones de bytes procesados. No se especifica en la información disponible la composición exacta del dataset, el número total de tokens ni si hubo fases de RLHF o DPO; dado el carácter de investigación del experimento, es probable que el entrenamiento sea puramente de modelado de lenguaje auto-supervisado, pero este dato no está confirmado.

Una particularidad técnica relevante es el almacenamiento de tensores atados: model.safetensors guarda cada tensor atado una sola vez y config.json incluye un mapa tied_weights que relaciona los nombres eliminados con los almacenados. El repositorio organiza los checkpoints en ramas step-N según un schedule logarítmico en base 2 (0, 1, 2, 4, 6, 8, 16, …), cada una con pesos, config, training_config.yaml y estado reanudable del entrenador.

## Capacidades

- Modelado de lenguaje a nivel de byte con segmentación dinámica aprendida.
- Enrutamiento condicional mediante router MoE sobre chunks de bytes.
- Capacidad multilingüe limitada a los seis idiomas de entrenamiento (en, tr, ru, hi, th, zh).
- Reproducción de experimentos: checkpoints intermedios reanudables con estado completo del entrenador.
- Sondas de frontera FLORES+ incluidas en la rama main una vez finalizado el entrenamiento.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en tokenización adaptativa: el modelo permite estudiar cómo un esquema de chunking aprendido a nivel de byte se compara con BPE o SentencePiece en términos de compresión y calidad de representación, cargando los checkpoints step-N para analizar la evolución del chunking durante el entrenamiento.
- Experimentos multilingües sin vocabulario fijo: al operar sobre bytes, puede procesar texto en en, tr, ru, hi, th y zh sin necesidad de un vocabulario específico por idioma, lo que resulta útil para estudiar transferencia entre escrituras diversas (latina, cirílica, devanagari, tailandesa, han).
- Reproducción de resultados de beetle-hnet: los checkpoints reanudables con training_state/checkpoint.pt permiten retomar el entrenamiento exactamente donde se dejó, útil para replicar el schedule B y verificar hallazgos del paper o repositorio original.
- Análisis de routers MoE sobre tokens de byte: el router permite inspeccionar cómo se distribuye la carga entre expertos en función de la longitud de chunk, un caso de estudio para quienes diseñan arquitecturas condicionales.
- Evaluación de sondas de frontera: las FLORES+ boundary probes de la rama main sirven para medir la calidad de las fronteras de chunking en traducción, un caso práctico para validar tokenizadores dinámicos.
- Docencia y formación: al ser un modelo pequeño (23 M de parámetros) con licencia Apache 2.0 y checkpoints intermedios, es adecuado para ilustrar en cursos cómo se entrena y evalúa un tokenizador neuronal con enrutamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 23 M de parámetros, los pesos en fp32 ocupan aproximadamente 92 MB; en fp16 unos 46 MB. El cuello de botella real es el estado del entrenador (checkpoint.pt), que puede ocupar varios GB según el checkpoint.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para inferencia; para reanudar entrenamiento se recomienda una GPU con 16-24 GB (RTX 4090, A5000, A100) por el estado del optimizador y los lotes de 32×1024 bytes.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060 en adelante) para inferencia; para entrenamiento, RTX 4090 o superior.
- Opciones de despliegue: al ser un modelo PyTorch con arquitectura personalizada (hnet_moe_router), no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma directa; requiere cargar los pesos con el código de beetle-hnet y ejecutar en PyTorch.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tok26s1_moe_learned_parB_s0 | 23 M | 1024 bytes (entrenamiento) | H-Net MoE byte-level con chunking dinámico | Apache 2.0 | Hugging Face |
| Byte-level BPE (GPT-2 tokenizer) | no aplica (tokenizador) | no aplica | BPE estático sobre bytes | MIT | Amplia |
| CANINE (Google) | 132 M | 2048 caracteres | Transformer byte-level sin vocabulario | Apache 2.0 | Hugging Face |
| ByT5 (Google) | 300 M (small) | 512 bytes | T5 byte-level sin vocabulario | Apache 2.0 | Hugging Face |

La comparación es aproximada: CANINE y ByT5 son modelos byte-level consolidados, mientras que tok26s1 es un experimento de investigación con chunking dinámico y router MoE, sin benchmarks publicados que permitan una comparación cuantitativa directa.

## Limitaciones y advertencias

- Modelo de investigación sin pipeline declarado ni model card orientada a uso práctico; no está pensado para producción.
- Sin benchmarks publicados: no hay evidencia de calidad frente a alternativas establecidas.
- Contexto de entrenamiento limitado a 1024 bytes por secuencia; no se documenta extensión de contexto.
- Idiomas limitados a seis (en, tr, ru, hi, th, zh); el rendimiento en otros idiomas es desconocido.
- Riesgo de alucinación y salidas incoherentes: al ser un modelo pequeño y entrenado con un objetivo de paridad, no se garantiza coherencia en generación libre.
- Requiere código específico de beetle-hnet para cargar los pesos; no es compatible con frameworks de inferencia estándar.
- El repositorio ocupa 16,8 GB por los checkpoints intermedios; la descarga completa es costosa si solo se necesitan los pesos finales.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías y benchmarks desaconseja su uso en entornos productivos sin validación previa.

## Enlaces

- Hugging Face: https://huggingface.co/AdaptiveChunking/tok26s1_moe_learned_parB_s0
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
