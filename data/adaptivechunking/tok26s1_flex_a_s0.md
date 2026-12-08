# AdaptiveChunking/tok26s1_flex_A_s0

## Resumen

tok26s1_flex_A_s0 es un modelo de investigación desarrollado por el colectivo AdaptiveChunking, orientado al estudio de la tokenización dinámica a nivel de byte. No es un modelo de lenguaje conversacional al uso, sino un experimento de arquitectura H-Net (hierarchical network) entrenado con el framework beetle-hnet, cuyo objetivo es aprender representaciones y fronteras de segmentación (chunking) sobre secuencias de bytes en lugar de depender de un tokenizador estático preentrenado.

El modelo tiene 22.516.992 parámetros y se entrenó durante 6000 pasos con batches de 32 secuencias de 1024 bytes, sobre un corpus multilingüe que cubre inglés, turco, ruso, hindi, tailandés y chino. Su relevancia es fundamentalmente metodológica: sirve para evaluar si un esquema de chunking adaptativo y dinámico puede sustituir o complementar a los tokenizadores BPE tradicionales, especialmente en idiomas con escrituras no latinas donde el byte-level evita problemas de cobertura de vocabulario.

Se distribuye bajo licencia Apache 2.0 en formato safetensors con pesos atados (tied weights) y un layout por ramas de checkpoint que conserva el estado completo del entrenador para permitir la reanudación. No dispone de pipeline declarado ni de descargas o likes, lo que confirma su carácter de artefacto de investigación más que de modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net (hierarchical network), procesamiento byte-level con chunking dinámico |
| Parametros totales | 22.516.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 bytes por secuencia durante el entrenamiento (contexto de inferencia no documentado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, tr, ru, hi, th, zh (según configuración de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pytorch), con pesos atados y estado del entrenador en checkpoint.pt |

## Arquitectura y entrenamiento

La arquitectura es una H-Net, una red jerárquica que opera directamente sobre bytes y aprende a agruparlos en unidades de mayor nivel mediante un mecanismo de chunking dinámico. El objetivo de entrenamiento es de tipo `ratio`, con un esquema de decodificación `dechunk=ema` (media móvil exponencial) y `schedule=None`. La configuración concreta de capas, dimensiones ocultas y mecanismo de atención no se detalla en la información disponible.

El entrenamiento se realizó con el repositorio beetle-hnet, con semilla 0, durante 6000 pasos de 32 secuencias de 1024 bytes, sobre un corpus multilingüe de seis idiomas (inglés, turco, ruso, hindi, tailandés y chino). El modelo guarda checkpoints en una programación logarítmica en base 2 por fases (pasos 0, 1, 2, 4, 6, 8, 16, ..., 2^k más el paso final), cada uno con pesos, configuración, YAML de entrenamiento y estado reanudable del entrenador. Los pesos atados se almacenan una sola vez y `config.json["tied_weights"]` mapea los nombres eliminados a los almacenados. No se documenta uso de RLHF, DPO ni datos de preferencias.

## Capacidades

- Modelado de secuencias a nivel de byte con segmentación dinámica aprendida.
- Entrenamiento y evaluación multilingüe en en, tr, ru, hi, th, zh.
- Sondas de frontera FLORES+ incluidas en el directorio `probe/` una vez finalizado el entrenamiento.
- Reanudación exacta del entrenamiento mediante el estado guardado en `training_state/checkpoint.pt`.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación sobre tokenización adaptativa: comparar las fronteras de chunking aprendidas por el modelo con las de tokenizadores BPE o SentencePiece sobre los mismos corpus multilingües.
- Evaluación de cobertura byte-level en idiomas no latinos: analizar cómo segmenta el modelo texto en tailandés, hindi o chino sin vocabulario predefinido, midiendo la consistencia de las fronteras.
- Reproducción de experimentos: reanudar el entrenamiento desde cualquier checkpoint `step-N` con el estado completo del entrenador para estudiar la evolución de las fronteras de chunking a lo largo del entrenamiento.
- Estudio de eficiencia de representación: medir la relación entre longitud en bytes y número de chunks generados para estimar ganancias potenciales de compresión en pipelines de preprocesado.
- Base para modelos jerárquicos: usar los pesos como inicialización para arquitecturas H-Net de mayor escala orientadas a tareas de modelado de lenguaje.
- Análisis de sesgos de segmentación: examinar si el chunking dinámico introduce asimetrías entre escrituras (por ejemplo, entre scripts alfabéticos y logográficos) que afecten a tareas posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 22,5 millones de parámetros, los pesos en fp32 ocupan aproximadamente 90 MB; en fp16, unos 45 MB. El estado del entrenador en `checkpoint.pt` es considerablemente mayor y requiere más memoria si se carga completo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente para cargar los pesos; el cuello de botella es el procesamiento byte-level de secuencias largas, no el tamaño del modelo.
- Cabe holgadamente en GPU consumer y también en CPU para inferencia de secuencias cortas.
- Opciones de despliegue: no se documenta integración con vLLM, llama.cpp, Ollama o TGI; al ser un modelo de investigación con arquitectura H-Net personalizada, requiere el código de beetle-hnet para cargar y ejecutar los pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tok26s1_flex_A_s0 | 22,5 M | 1024 bytes (entrenamiento) | H-Net byte-level con chunking dinámico | Apache 2.0 | Hugging Face |
| Modelos BPE byte-level (p. ej. GPT-2 tokenizer) | no aplica (tokenizador) | no aplica | Segmentación estática por frecuencias | MIT / varias | Amplia |
| SentencePiece / Unigram | no aplica (tokenizador) | no aplica | Segmentación estática probabilística | Apache 2.0 | Amplia |

No se dispone de modelos comparables de la misma familia H-Net con datos públicos verificables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación sin pipeline declarado; no está pensado para uso en producción ni para generación de texto conversacional.
- El contexto de entrenamiento es de solo 1024 bytes, lo que limita su aplicabilidad a secuencias largas sin reentrenamiento o extrapolación.
- No se documentan evaluaciones de sesgo, toxicidad ni alucinación; al operar a nivel de byte y sin alineación, no hay garantías de comportamiento seguro.
- La cobertura lingüística se limita a los seis idiomas del entrenamiento; el rendimiento en otros idiomas no está caracterizado.
- Requiere el código de beetle-hnet para cargar la arquitectura; los pesos no son directamente compatibles con librerías estándar de transformers.
- El repositorio ocupa 5,9 GB debido a los múltiples checkpoints y estados del entrenador, lo que complica su despliegue en entornos con almacenamiento limitado.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de documentación de comportamiento desaconseja su uso en aplicaciones reales sin validación previa.

## Enlaces

- Hugging Face: https://huggingface.co/AdaptiveChunking/tok26s1_flex_A_s0
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
