# AdaptiveChunking/tok26s1_moe_script_parB_s0

## Resumen

tok26s1_moe_script_parB_s0 es un modelo de investigación publicado por el usuario AdaptiveChunking en Hugging Face. No es un modelo de lenguaje generativo convencional, sino un experimento de tokenización dinámica a nivel de byte sobre una arquitectura H-Net con router MoE, entrenado con el framework beetle-hnet. El objetivo declarado es "parity", es decir, un objetivo de investigación interno sobre segmentación adaptativa de secuencias, no un objetivo de modelado de lenguaje al uso.

El modelo tiene 23.043.328 parámetros y fue entrenado durante 5855 pasos con lotes de 32 secuencias de 1024 bytes, sobre seis idiomas (inglés, turco, ruso, hindi, tailandés y chino). El repositorio ocupa 16,8 GB, un tamaño desproporcionado respecto al número de parámetros, lo que se explica por el layout Beetle: múltiples ramas `step-N` con checkpoints completos y estados de entrenador reanudables.

Su relevancia es limitada fuera del ámbito de la investigación en tokenización: no hay pipeline declarado, no hay model card con benchmarks, no hay idiomas declarados formalmente en los metadatos y las descargas son cero en el momento de redactar esta ficha. Debe tratarse como un artefacto de experimento reproducible, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net con router MoE (`architecture=hnet_moe_router`), tokenización dinámica a nivel de byte |
| Parametros totales | 23.043.328 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenado con secuencias de 1024 bytes) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y checkpoint PyTorch) |
| Idiomas soportados | entrenado con en, tr, ru, hi, th, zh; no hay lista oficial de idiomas soportados |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y checkpoint PyTorch (`training_state/checkpoint.pt`) |

## Arquitectura y entrenamiento

La arquitectura es una H-Net (arquitectura jerárquica de segmentación) con un router MoE, configurada en el framework beetle-hnet con `architecture=hnet_moe_router`. El modelo opera a nivel de byte y aplica chunking dinámico: en lugar de tokenizar con un vocabulario fijo, agrupa bytes en segmentos de forma adaptativa. El esquema de dechunking es `ema` (media móvil exponencial) y el objetivo de entrenamiento es `parity`, con un schedule de fases denominado `B`.

El entrenamiento consistió en 5855 pasos con lotes de 32 secuencias de 1024 bytes, semilla 0, sobre los idiomas en, tr, ru, hi, th y zh. No se documenta el número total de tokens, la composición exacta del dataset ni si hubo RLHF o DPO; el objetivo `parity` sugiere una tarea de reconstrucción o equivalencia más que un ajuste por preferencias. El repositorio sigue el layout Beetle: ramas `step-N` en una programación logarítmica por fases (0, 1, 2, 4, 6, 8, 16, ..., 2^k desde el inicio de cada fase objetivo, más el paso final), cada una con pesos, `config.json`, `training_config.yaml` y estado reanudable del entrenador. La rama `main` contiene los pesos y la configuración del último paso, además de `log.jsonl`, `final.json` y las pruebas de frontera FLORES+ en `probe/`. Los tensores atados se almacenan una sola vez y `config.json["tied_weights"]` mapea los nombres eliminados a los almacenados.

## Capacidades

- Segmentación dinámica de secuencias a nivel de byte: la función principal del modelo es agrupar bytes en chunks adaptativos, no generar texto libre.
- Router MoE: dispone de un mecanismo de enrutamiento por mezcla de expertos, aunque no se detalla el número de expertos ni su activación.
- Multilingüismo de entrenamiento: cubre en, tr, ru, hi, th y zh, lo que sugiere capacidad de segmentación en alfabetos latino, cirílico, devanagari, tailandés y han.
- Pruebas de frontera: incluye sondas FLORES+ en `probe/` para evaluar la calidad de los límites de chunk.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- No se documenta generación de texto, código ni matemáticas como capacidades del modelo.

## Casos de uso

- Investigación en tokenización: servir como punto de partida reproducible para estudiar chunking dinámico frente a tokenizadores BPE o SentencePiece, cargando una rama `step-N` concreta y comparando las fronteras generadas.
- Evaluación de segmentación multilingüe: usar las sondas FLORES+ incluidas en `probe/` para medir la calidad de los límites de chunk en los seis idiomas de entrenamiento.
- Reproducción de experimentos: el estado reanudable `training_state/checkpoint.pt` permite retomar el entrenamiento desde cualquier rama `step-N`, útil para replicar resultados con la semilla 0.
- Estudio de routers MoE en modelos pequeños: con 23 millones de parámetros, el modelo es manejable para analizar el comportamiento del enrutamiento sin grandes recursos de cómputo.
- Preprocesamiento experimental: integrar el chunker en pipelines de investigación que necesiten segmentación adaptativa de flujos de bytes antes de un modelo mayor.
- Docencia y divulgación: ejemplo compacto de arquitectura H-Net con layout de checkpoints por fases para explicar entrenamiento por etapas y almacenamiento de estados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 23 millones de parámetros en fp32, los pesos ocupan aproximadamente 92 MB; en fp16, unos 46 MB. El repositorio de 16,8 GB incluye checkpoints y estados de entrenador, no solo pesos de inferencia.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente para cargar una rama `step-N`; no se requiere A100 ni H100 para inferencia.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM libre, incluidas GTX 1650, RTX 3060, RTX 4090 y similares.
- Opciones de despliegue: al no haber pipeline declarado ni formato GGUF, el despliegue natural es PyTorch con `huggingface_hub` y `torch.load` sobre `model.safetensors` o el checkpoint. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la información proporcionada modelos comparables de chunking dinámico a nivel de byte con router MoE y este tamaño.

## Limitaciones y advertencias

- No es un modelo de lenguaje generativo: no debe esperarse generación de texto, código ni respuestas conversacionales.
- Sin pipeline declarado ni model card con métricas: no hay evidencia publicada de calidad, benchmarks ni evaluación externa.
- Cero descargas y cero likes en el momento de la ficha: no hay comunidad ni validación independiente.
- Idiomas no declarados formalmente en los metadatos; los seis idiomas de entrenamiento no implican soporte generalizado.
- Contexto de entrenamiento limitado a secuencias de 1024 bytes; no se documenta ventana de inferencia mayor.
- Riesgo de alucinación no aplicable en el sentido habitual, pero sí riesgo de segmentaciones incorrectas en dominios o alfabetos no vistos.
- Licencia Apache 2.0 permite uso comercial, pero al ser un artefacto de investigación sin garantías, su uso en producción requiere validación propia.
- El repositorio de 16,8 GB incluye estados de entrenador y múltiples ramas; conviene descargar solo la rama necesaria para evitar consumo de disco innecesario.
- No se documentan sesgos conocidos; al entrenar con seis idiomas concretos, puede haber sesgo hacia sus distribuciones de bytes.

## Enlaces

- Hugging Face: https://huggingface.co/AdaptiveChunking/tok26s1_moe_script_parB_s0
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
