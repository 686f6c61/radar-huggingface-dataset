# AdaptiveChunking/tok26s1_moe_learned_ratio_s2

## Resumen

tok26s1_moe_learned_ratio_s2 es un modelo de investigación publicado por el usuario AdaptiveChunking dentro del ecosistema beetle-hnet, un marco experimental orientado al estudio de la tokenización dinámica a nivel de byte y de arquitecturas H-Net con enrutamiento tipo mezcla de expertos (MoE). No es un modelo de lenguaje conversacional al uso, sino un artefacto de entrenamiento cuyo objetivo es aprender una política de chunking (agrupación de bytes en unidades mayores) mediante un router MoE y un objetivo de ratio, con decodificación basada en media móvil exponencial (dechunk=ema).

El modelo se entrenó durante 6000 pasos sobre secuencias de 32 x 1024 bytes en seis idiomas (en, tr, ru, hi, th, zh), con la semilla 2. Su interés es fundamentalmente metodológico: permite reproducir experimentos sobre segmentación adaptativa de bytes y comparar variantes de enrutamiento y objetivos de entrenamiento dentro de la familia beetle-hnet.

Con 23.045.125 parámetros y un repositorio de 0,9 GB, es un modelo pequeño pensado para laboratorio y ablaciones, no para despliegue en producción. La licencia Apache 2.0 facilita su reutilización y modificación en investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net con router MoE (architecture=hnet_moe_router), tokenización byte-level con chunking dinámico |
| Parametros totales | 23.045.125 |
| Parametros activos | no disponible |
| Longitud de contexto | 32 x 1024 bytes por secuencia de entrenamiento (no se especifica contexto de inferencia) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | en, tr, ru, hi, th, zh (idiomas de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors), con tensores tied almacenados una sola vez; estado del entrenador en checkpoint.pt |

## Arquitectura y entrenamiento

La arquitectura es una H-Net (arquitectura jerárquica de chunking) con un router MoE que aprende qué bytes agrupar en cada paso. El objetivo de entrenamiento es de tipo ratio, con un schedule de decodificación basado en media móvil exponencial (dechunk=ema). El modelo se entrenó con la semilla 2 durante 6000 pasos, con batches de 32 secuencias de 1024 bytes, sobre un corpus multilingüe de seis idiomas (inglés, turco, ruso, hindi, tailandés y chino), lo que aporta diversidad de sistemas de escritura y longitudes medias de token.

El repositorio sigue el layout estilo Beetle: ramas `step-N` con checkpoints en un schedule logarítmico por fases (0, 1, 2, 4, 6, 8, 16, ..., 2^k desde el inicio de cada fase objetivo, más el paso final), cada una con `model.safetensors`, `config.json`, `training_config.yaml` y el estado reanudable completo en `training_state/checkpoint.pt`. La rama `main` contiene los pesos y la configuración del último paso, además de `log.jsonl`, `final.json` y las sondas de frontera FLORES+ en `probe/` una vez finalizado el entrenamiento. Los tensores tied se almacenan una sola vez y se mapean mediante `config.json["tied_weights"]`. No se documentan detalles sobre volumen total de tokens, composición exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Modelado de lenguaje a nivel de byte con segmentación dinámica aprendida.
- Enrutamiento MoE para decidir la política de chunking en cada posición.
- Entrenamiento y evaluación multilingüe en seis idiomas con escrituras diversas (latina, cirílica, devanagari, tailandesa, han).
- Reanudación exacta del entrenamiento gracias a los checkpoints completos por paso.
- Evaluación de fronteras de chunking mediante sondas FLORES+ (`probe/`).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- No se documenta una API de generación de texto lista para uso; el artefacto está orientado a investigación y reproducción de experimentos.

## Casos de uso

- Investigación sobre tokenización adaptativa: permite reproducir y comparar la política de chunking aprendida frente a tokenizadores BPE o WordPiece en los seis idiomas entrenados.
- Ablaciones de enrutamiento MoE: las ramas `step-N` permiten analizar cómo evoluciona el router a lo largo del schedule logarítmico de checkpoints.
- Estudio de eficiencia en lenguajes con escrituras no latinas: el modelo sirve para medir cómo el chunking dinámico afecta a la longitud efectiva de token en hindi, tailandés o chino.
- Reproducibilidad de experimentos: el estado completo del entrenador en `training_state/checkpoint.pt` permite reanudar exactamente una ejecución y verificar resultados con la semilla 2.
- Evaluación de fronteras de segmentación: las sondas FLORES+ en `probe/` permiten analizar la calidad de los límites de chunking sobre texto multilingüe paralelo.
- Base para experimentos derivados: al ser un modelo pequeño (23 M de parámetros) y con licencia Apache 2.0, es viable como punto de partida para variantes con otros objetivos (por ejemplo, schedules distintos o presupuestos de chunking diferentes).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 23 M de parámetros (el repositorio completo ocupa 0,9 GB, incluyendo checkpoints y estados del entrenador).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100 para inferencia.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para pruebas puntuales.
- Opciones de despliegue: al ser un artefacto PyTorch con safetensors y sin pipeline declarado, el despliegue requiere cargar los pesos con la librería beetle-hnet o el código del repositorio; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma familia (H-Net con chunking dinámico y router MoE) ni resultados que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo de investigación: no está diseñado ni documentado como modelo de producción para generación de texto o asistentes.
- Ausencia de benchmarks: no hay métricas publicadas que permitan estimar su calidad frente a alternativas.
- Idiomas limitados a los seis del entrenamiento; no se garantiza comportamiento en otros idiomas.
- Riesgo de alucinación no evaluado; no se han publicado análisis de sesgos.
- Sin soporte documentado de tool calling, agentes ni APIs de inferencia estándar.
- Los checkpoints incluyen estados completos del entrenador, lo que incrementa el tamaño del repositorio frente a los pesos solos.
- Aunque la licencia Apache 2.0 permite uso comercial, la falta de evaluación y de documentación de comportamiento desaconseja su uso en producción sin validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdaptiveChunking/tok26s1_moe_learned_ratio_s2
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
