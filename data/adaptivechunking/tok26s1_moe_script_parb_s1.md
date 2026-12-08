# AdaptiveChunking/tok26s1_moe_script_parB_s1

## Resumen

tok26s1_moe_script_parB_s1 es un checkpoint de investigación publicado por el usuario AdaptiveChunking en Hugging Face. No se trata de un modelo conversacional al uso, sino del resultado de un experimento de tokenización dinámica a nivel de byte sobre la arquitectura H-Net con enrutado tipo mezcla de expertos (MoE). El modelo se ha entrenado con el framework beetle-hnet usando el objetivo de paridad, un schedule de tipo B y decodificación de chunking con media móvil exponencial (ema), durante 5855 pasos sobre secuencias de 1024 bytes y con datos en seis idiomas (inglés, turco, ruso, hindi, tailandés y chino).

El interés del checkpoint es fundamentalmente metodológico: explora cómo un modelo puede aprender a segmentar dinámicamente el flujo de bytes en chunks de longitud variable en lugar de depender de un tokenizador estático. Esto lo sitúa en la línea de investigación de tokenización libre de vocabulario (byte-level) y de arquitecturas H-Net, relevantes para lenguajes con escrituras no latinas y para escenarios donde un tokenizador fijo introduce sesgos.

Con 23.043.328 parámetros totales, es un modelo pequeño pensado para validar hipótesis de arquitectura y tokenización, no para producción. El repositorio ocupa 16,8 GB porque incluye múltiples ramas de checkpoint (`step-N`) con el estado completo del entrenador, además de los pesos finales y las sondas de frontera FLORES+.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net con enrutador MoE (architecture=hnet_moe_router) |
| Parametros totales | 23.043.328 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenado con secuencias de 1024 bytes) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | en, tr, ru, hi, th, zh (según datos de entrenamiento) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con tensores tied almacenados una sola vez y mapeados en config.json) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura H-Net con un enrutador de mezcla de expertos (`hnet_moe_router`), orientada a procesar flujos de bytes y agruparlos dinámicamente en chunks. El objetivo de entrenamiento es de paridad (`objective=parity`) con un schedule de tipo B y decodificación de chunking basada en media móvil exponencial (`dechunk=ema`). El entrenamiento se realizó con el framework beetle-hnet, con semilla 1, durante 5855 pasos con batches de 32 secuencias de 1024 bytes cada una, sobre un corpus multilingüe que cubre inglés, turco, ruso, hindi, tailandés y chino.

El repositorio conserva el estado resumible completo del entrenador en cada rama `step-N`, además de los pesos y configuración por paso. Los pesos se almacenan con tensores tied deduplicados: `config.json["tied_weights"]` indica qué nombres se han colapsado. Se incluyen sondas de frontera FLORES+ en el directorio `probe/` una vez finalizado el run, lo que sugiere que el autor evalúa la calidad de la segmentación en límites lingüísticos. No se documentan en la información disponible detalles sobre volumen total de tokens, composición exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Procesamiento de texto a nivel de byte con segmentación dinámica en chunks, sin tokenizador estático.
- Modelado de lenguaje multilingüe limitado a los seis idiomas del entrenamiento (en, tr, ru, hi, th, zh).
- Enrutado MoE que permite activar subconjuntos de expertos por chunk o por token, según la implementación de H-Net.
- Evaluación de fronteras de chunk mediante sondas FLORES+ incluidas en el repositorio.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta modo thinking, visión, audio ni otras capacidades multimodales.
- No se documenta capacidad de agentes ni de instrucciones conversacionales.

## Casos de uso

- Investigación en tokenización byte-level: sirve como checkpoint de referencia para reproducir y comparar experimentos de chunking dinámico frente a tokenizadores BPE o SentencePiece en los seis idiomas entrenados.
- Análisis de fronteras lingüísticas: las sondas FLORES+ permiten medir si el modelo aprende a cortar chunks en límites morfológicos o de palabra, útil para estudiar sesgos de segmentación en lenguas aglutinantes como el turco o el tailandés.
- Estudio de arquitecturas H-Net con MoE: el checkpoint permite inspeccionar cómo se distribuye la carga entre expertos y cómo evoluciona a lo largo de los pasos conservados en las ramas `step-N`.
- Reproducibilidad de experimentos: al incluir `training_state/checkpoint.pt` por paso, se puede reanudar o bifurcar el entrenamiento desde cualquier checkpoint intermedio, útil en laboratorios que comparan schedules y objetivos.
- Evaluación de multilingüismo de bajo recurso: el modelo cubre escrituras no latinas (cirílico, devanagari, tailandés, han) y puede usarse para probar la robustez de la segmentación en esos sistemas de escritura.
- Base para fine-tuning experimental: con 23 millones de parámetros y licencia Apache 2.0, es viable adaptarlo en una sola GPU consumer para tareas de investigación acotadas, siempre que se respete el formato de pesos tied.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 23 millones de parámetros en fp32, los pesos ocupan aproximadamente 92 MB; en fp16, unos 46 MB. El repositorio de 16,8 GB se debe al estado del entrenador y a los múltiples checkpoints, no a los pesos de inferencia.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para cargar los pesos; para reentrenar o reanudar desde `training_state/checkpoint.pt` conviene una GPU con 16 GB o más (RTX 4090, A100, H100) por el estado del optimizador y los batches de 32x1024 bytes.
- Cabe en GPU consumer: sí, en cualquier tarjeta moderna (GTX 1660, RTX 3060, RTX 4090) para inferencia; el cuello de botella es el código de H-Net y el enrutador, no el tamaño de los pesos.
- Opciones de despliegue: al ser un checkpoint de PyTorch con arquitectura personalizada, no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin una implementación propia del modelo. El uso previsto es cargar `model.safetensors` y `config.json` con el código de beetle-hnet.
- Latencia y throughput estimados: no disponible; dependen de la implementación del enrutador MoE y del mecanismo de chunking dinámico, que no se documentan en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokenizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tok26s1_moe_script_parB_s1 | 23,0 M | no disponible (entrenado a 1024 bytes) | byte-level con chunking dinámico | apache-2.0 | Hugging Face (repo de investigación) |
| Modelos byte-level tipo ByT5 | 300 M - 13 B | hasta 1024 bytes típicamente | byte-level fija | Apache 2.0 (variantes) | Hugging Face |
| Modelos H-Net de referencia | variable | variable | chunking dinámico | según implementación | repos de investigación |
| Tokenizadores BPE multilingües (p. ej. SentencePiece) | no aplica (no es un modelo) | no aplica | subword estático | Apache 2.0 | amplia |

La comparación directa con modelos de producción no es significativa: este checkpoint es un experimento de arquitectura y tokenización, no un modelo instruido. Frente a ByT5, comparte el enfoque byte-level pero añade segmentación dinámica y enrutado MoE; frente a tokenizadores BPE, la diferencia es que aprende los límites de chunk en lugar de fijarlos a priori.

## Limitaciones y advertencias

- No es un modelo conversacional ni instruido: no se ha entrenado con RLHF, DPO ni datos de instrucciones, por lo que no debe usarse como asistente.
- Sesgos conocidos: no documentados, pero el corpus se limita a seis idiomas y a un volumen de entrenamiento modesto (5855 pasos), lo que puede infrarepresentar variedades dialectales y registros.
- Riesgo de alucinación: alto en cualquier uso generativo fuera del dominio de entrenamiento; el objetivo de paridad no garantiza fidelidad factual.
- Limitaciones de contexto e idioma: la ventana de entrenamiento es de 1024 bytes y no se documenta extensión a contextos mayores; los idiomas fuera de en, tr, ru, hi, th y zh no están cubiertos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigación sin garantías, el autor no ofrece soporte ni mantenimiento.
- Caveat de producción: requiere el código de beetle-hnet para cargar la arquitectura; los tensores tied deben resolverse con `config.json["tied_weights"]` antes de usar los pesos.
- El repositorio incluye estados completos del entrenador (`training_state/checkpoint.pt`) que pueden contener información del dataset; conviene revisarlos antes de redistribuirlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdaptiveChunking/tok26s1_moe_script_parB_s1
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
- No se han encontrado en la información proporcionada papers, blogs, demos ni otros repositorios adicionales.
