# AdaptiveChunking/tok26s1_moe_ident_ratio_s0

## Resumen

tok26s1_moe_ident_ratio_s0 es un checkpoint de investigación publicado por el usuario AdaptiveChunking dentro de la familia de experimentos "tok26s1". Se trata de una ejecución de un modelo H-Net (arquitectura jerárquica de segmentación dinámica sobre bytes) con enrutador MoE, entrenada con el objetivo `ratio` y decodificación por media móvil exponencial (EMA). No es un modelo de lenguaje conversacional al uso, sino un artefacto de experimentación sobre tokenización dinámica a nivel de byte.

El modelo tiene 22.516.992 parámetros y se distribuye en formato safetensors junto con el estado completo del entrenador (checkpoint.pt) en ramas por step. El repositorio ocupa 6,8 GB, lo que refleja la acumulación de checkpoints intermedios según un calendario logarítmico por fases (0, 1, 2, 4, 6, 8, 16, ... pasos).

Su relevancia es acotada: sirve para reproducir y auditar el comportamiento de una arquitectura de segmentación adaptativa con enrutamiento MoE, no para despliegue en producción. No se han publicado resultados de benchmarks ni una model card orientada a uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net con enrutador MoE (architecture=hnet_moe_router) |
| Parametros totales | 22.516.992 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenamiento con ventanas de 1024 bytes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, tr, ru, hi, th, zh (idiomas del corpus de entrenamiento) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors) + checkpoint.pt (estado del entrenador) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura H-Net implementada en el repositorio beetle-hnet, con variante `hnet_moe_router`: un codificador jerárquico que opera directamente sobre bytes y segmenta dinámicamente la secuencia en chunks, en lugar de usar un tokenizador BPE fijo. El enrutador MoE distribuye el cómputo entre expertos sobre esas representaciones segmentadas. La decodificación de chunks emplea una estrategia EMA (`dechunk=ema`).

El entrenamiento se realizó durante 6000 pasos con batches de 32 secuencias de 1024 bytes, semilla 0, objetivo `ratio` y sin schedule (`schedule=None`). El corpus multilingüe cubre inglés, turco, ruso, hindi, tailandés y chino, lo que sugiere un interés en evaluar la segmentación byte-level en escrituras con distinta densidad de información por carácter. El repositorio conserva checkpoints intermedios en un calendario logarítmico por fases, además de logs (`log.jsonl`), un `final.json` y sondas de frontera FLORES+ (`probe/`) una vez finalizada la ejecución. Los tensores atados se almacenan una sola vez y se mapean mediante `config.json["tied_weights"]`.

## Capacidades

- Modelado de lenguaje a nivel de byte con segmentación dinámica de chunks.
- Enrutamiento MoE sobre representaciones segmentadas (asignación de expertos por chunk).
- Evaluación de fronteras de segmentación mediante sondas FLORES+.
- Multilingüismo limitado a los seis idiomas del corpus de entrenamiento (en, tr, ru, hi, th, zh).
- Reproducibilidad completa: estado resumible del entrenador por checkpoint.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en tokenización libre de tokenizador: permite estudiar cómo un modelo byte-level con segmentación adaptativa reparte la información entre chunks en distintos idiomas, usando las sondas FLORES+ incluidas.
- Reproducción de experimentos de ablación: las ramas por step (0, 1, 2, 4, 6, 8, 16, ...) permiten analizar la evolución del entrenamiento fase a fase sin reentrenar.
- Estudio de enrutamiento MoE sobre unidades de longitud variable: útil para comparar la distribución de carga entre expertos cuando la unidad de cómputo es un chunk y no un token.
- Evaluación de estrategias de dechunking: el checkpoint con `dechunk=ema` sirve como referencia frente a otras variantes de decodificación de fronteras.
- Análisis de multilingüismo byte-level: comparar el comportamiento en escrituras como tailandés o chino frente a inglés o ruso, donde la relación bytes-carácter difiere notablemente.
- Base para experimentos de destilación o inicialización: sus 22,5 M de parámetros permiten usarlo como punto de partida en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 22,5 M de parámetros, los pesos en fp32 ocupan aproximadamente 90 MB; en fp16, unos 45 MB. El repositorio de 6,8 GB corresponde a checkpoints acumulados, no a un único conjunto de pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente para cargar un checkpoint individual; no se requiere A100 ni H100.
- Cabe holgadamente en GPU de consumo (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: al ser un modelo PyTorch con arquitectura personalizada de beetle-hnet, requiere el código del repositorio original; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tok26s1_moe_ident_ratio_s0 | 22,5 M | no disponible | H-Net byte-level con MoE | apache-2.0 | Hugging Face |
| Modelos BPE byte-level convencionales (p. ej. variantes pequeñas de GPT-2) | ~124 M | 1024 tokens | Transformer con tokenizador fijo | variable | amplia |
| Canine (Google) | ~12 M / 130 M | 2048 caracteres | Transformer carácter-level | apache-2.0 | Hugging Face |
| ByT5-small (Google) | ~300 M | 512 bytes | Transformer byte-level | apache-2.0 | Hugging Face |

La comparación es orientativa: no hay benchmarks publicados para este checkpoint que permitan contrastar calidad frente a ByT5 o Canine. La diferencia principal es arquitectónica (segmentación dinámica con MoE frente a atención densa sobre tokens o caracteres fijos).

## Limitaciones y advertencias

- No es un modelo listo para producción: carece de model card orientada a uso, pipeline declarado y evaluación publicada.
- Riesgo elevado de alucinación y salidas incoherentes si se usa fuera del contexto de investigación para el que fue entrenado.
- Cobertura lingüística restringida a seis idiomas; el rendimiento fuera de ellos no está caracterizado.
- Requiere el código de beetle-hnet para cargar la arquitectura; los pesos no son compatibles con librerías estándar de inferencia.
- El repositorio incluye estados completos del entrenador (checkpoint.pt), lo que infla el tamaño y no es necesario para inferencia.
- Sin datos de sesgos, filtrado de datos ni evaluaciones de seguridad.
- La licencia apache-2.0 permite uso comercial, pero la ausencia de validación técnica desaconseja cualquier despliegue sin evaluación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdaptiveChunking/tok26s1_moe_ident_ratio_s0
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
