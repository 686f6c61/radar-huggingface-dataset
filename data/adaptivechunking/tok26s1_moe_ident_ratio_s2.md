# AdaptiveChunking/tok26s1_moe_ident_ratio_s2

## Resumen

tok26s1_moe_ident_ratio_s2 es un modelo de investigación desarrollado por AdaptiveChunking dentro del ecosistema beetle-hnet, orientado al estudio de la tokenización dinámica a nivel de byte y de mecanismos de enrutamiento tipo mixture-of-experts (MoE) aplicados a la segmentación adaptativa de secuencias. No es un modelo de lenguaje conversacional al uso: se trata de un artefacto experimental de pequeño tamaño (22.516.992 parámetros) entrenado con el objetivo `ratio` y una arquitectura denominada `hnet_moe_router`, que combina una red H-Net con un router MoE para decidir cómo agrupar bytes en chunks de longitud variable.

El entrenamiento se realizó durante 6000 pasos con batches de 32 secuencias de 1024 bytes, sobre seis idiomas (inglés, turco, ruso, hindi, tailandés y chino), lo que sugiere un interés explícito en evaluar el comportamiento del chunking dinámico en sistemas de escritura y familias lingüísticas muy diversas. El checkpoint publicado corresponde a la semilla 2 y forma parte de una serie de ablaciones (ident_ratio) destinada a comparar variantes del mecanismo de identidad y ratio de compresión.

Su relevancia es fundamentalmente metodológica: sirve como referencia reproducible para investigadores que trabajan en tokenización byte-level sin vocabulario fijo, en arquitecturas H-Net y en el uso de routers MoE para decisiones discretas de segmentación. No está pensado para despliegue en producción ni para tareas generativas generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net con router MoE (`architecture=hnet_moe_router`), chunking dinámico byte-level |
| Parametros totales | 22.516.992 |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 bytes por secuencia de entrenamiento (no se documenta contexto de inferencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, tr, ru, hi, th, zh (idiomas de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con pesos atados almacenados una sola vez), `training_state/checkpoint.pt` en PyTorch |

## Arquitectura y entrenamiento

El modelo implementa una H-Net (arquitectura jerárquica de chunking) con un router MoE que decide la política de agrupamiento de bytes. El objetivo declarado es `ratio`, con `schedule=None` y `dechunk=ema`, lo que indica que la fase de reconstrucción (dechunking) emplea una media móvil exponencial para estabilizar la señal de entrenamiento. El repositorio organiza los checkpoints en ramas `step-N` siguiendo una programación logarítmica consciente de fases (0, 1, 2, 4, 6, 8, 16, …, 2^k desde cada inicio de fase objetivo, más el paso final), lo que permite reproducir la evolución del chunking a lo largo del entrenamiento.

El entrenamiento consistió en 6000 pasos × 32 secuencias × 1024 bytes, con semilla 2. No se documenta el número total de tokens, la composición exacta del dataset más allá de la lista de idiomas, ni si hubo fases de RLHF o DPO (poco probables dado el carácter no generativo del objetivo). La innovación principal es el acoplamiento entre un router MoE y un mecanismo de chunking dinámico a nivel de byte, que evita vocabularios fijos y permite adaptar la granularidad de segmentación por idioma y por contexto. Los pesos atados se almacenan una sola vez y se reconstruyen mediante el mapa `config.json["tied_weights"]`.

## Capacidades

- Segmentación dinámica byte-level: agrupa secuencias de bytes en chunks de longitud variable según la política aprendida por el router.
- Enrutamiento MoE para decisiones discretas de chunking (selección de experto por posición o por chunk).
- Procesamiento multilingüe sobre seis idiomas con sistemas de escritura distintos (latino, cirílico, devanagari, tailandés, han).
- Reconstrucción (dechunking) con suavizado EMA, útil para evaluar la fidelidad de la segmentación.
- Sondas de frontera FLORES+ incluidas en `probe/` para medir la calidad de los límites de chunk.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking.
- No es un modelo generativo de texto conversacional; no se debe esperar calidad de chat ni de razonamiento general.

## Casos de uso

- Investigación en tokenización sin vocabulario: usar el modelo para estudiar cómo un router MoE aprende fronteras de chunk en distintos idiomas, comparando las ramas `step-N` para trazar la evolución de la política de segmentación.
- Evaluación comparativa de ablaciones: la variante `ident_ratio` con semilla 2 sirve como punto de control frente a otras semillas y objetivos de la misma serie, permitiendo aislar el efecto del objetivo `ratio`.
- Preprocesamiento experimental para pipelines byte-level: emplear los chunks producidos como unidades de entrada en modelos posteriores que se beneficien de secuencias más cortas y semánticamente coherentes.
- Análisis multilingüe de fronteras: las sondas FLORES+ en `probe/` permiten medir la calidad de los límites de chunk en en, tr, ru, hi, th y zh, útil para estudiar sesgos de segmentación por escritura.
- Reproducción de experimentos: el estado completo del entrenador (`training_state/checkpoint.pt`) permite reanudar o auditar el entrenamiento paso a paso, algo poco habitual en checkpoints publicados.
- Docencia y formación: como ejemplo compacto (22,5 M de parámetros) de arquitectura H-Net con router MoE y chunking dinámico para cursos de NLP avanzado.
- Estudio de eficiencia: analizar el coste computacional del router frente a tokenizadores BPE estáticos en corpus multilingües pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente menciona las sondas de frontera FLORES+ en `probe/`, sin cifras asociadas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 22,5 M de parámetros (≈90 MB de pesos); el repositorio completo ocupa 6,8 GB por incluir estados de entrenador y múltiples ramas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también es viable en CPU.
- Cabe holgadamente en GPU consumer e incluso en entornos integrados.
- Opciones de despliegue: PyTorch nativo (carga vía `huggingface_hub` + `torch.load`), dado que no hay pipeline declarado ni integración con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; al ser un modelo de investigación sin pipeline estandarizado, no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tok26s1_moe_ident_ratio_s2 | 22,5 M | 1024 bytes (entrenamiento) | H-Net + router MoE, chunking byte-level | Apache 2.0 | Hugging Face (repo de investigación) |
| Tokenizadores BPE estáticos (p. ej. SentencePiece, tiktoken) | no aplica | no aplica | Segmentación por vocabulario fijo | variable | ampliamente disponibles |
| Modelos byte-level tipo ByT5 | ~300 M–13 B | variable | Transformer byte-level sin vocabulario | Apache 2.0 | Hugging Face |
| Otras variantes beetle-hnet (misma serie) | ~22,5 M | 1024 bytes | H-Net con distintos objetivos/semillas | Apache 2.0 | Hugging Face (AdaptiveChunking) |

La comparación directa con modelos de lenguaje no es significativa: el artefacto es una ablación de tokenización, no un modelo generativo. Frente a ByT5 comparte la filosofía byte-level, pero con un orden de magnitud menos de parámetros y un objetivo distinto (segmentación, no predicción de texto).

## Limitaciones y advertencias

- Modelo de investigación sin pipeline declarado: no está pensado para inferencia de usuario final ni para tareas generativas.
- Contexto de entrenamiento limitado a 1024 bytes; no se documenta comportamiento en secuencias más largas.
- Idiomas limitados a en, tr, ru, hi, th y zh; el rendimiento fuera de ese conjunto es desconocido.
- Riesgo de sesgos derivados de la composición no documentada del corpus de entrenamiento.
- No se han publicado métricas de calidad, alucinación ni robustez; cualquier uso en producción carece de validación empírica.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de benchmarks y de documentación de inferencia desaconseja su despliegue en entornos reales.
- El repositorio incluye estados de entrenador (`checkpoint.pt`) con posible información del dataset; conviene auditar antes de redistribuir.
- No dispone de soporte de tool calling, agentes ni multimodalidad.

## Enlaces

- Hugging Face: https://huggingface.co/AdaptiveChunking/tok26s1_moe_ident_ratio_s2
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
- Perfil del autor en Hugging Face: https://huggingface.co/AdaptiveChunking
