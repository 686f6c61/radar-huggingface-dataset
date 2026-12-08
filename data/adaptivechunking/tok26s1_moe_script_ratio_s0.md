# AdaptiveChunking/tok26s1_moe_script_ratio_s0

## Resumen

tok26s1_moe_script_ratio_s0 es un modelo de investigación desarrollado por AdaptiveChunking dentro del proyecto beetle-hnet, orientado al estudio de la tokenización dinámica a nivel de byte. No es un modelo de lenguaje conversacional al uso, sino un experimento de arquitectura H-Net con enrutamiento tipo mezcla de expertos (MoE) cuyo objetivo es aprender a segmentar secuencias de bytes en chunks de longitud variable mediante una política de ratio y un mecanismo de dechunking con media móvil exponencial (EMA).

El modelo se entrenó durante 6000 pasos sobre lotes de 32 secuencias de 1024 bytes, en seis idiomas (inglés, turco, ruso, hindi, tailandés y chino), lo que sugiere un interés explícito en sistemas de escritura diversos y en el comportamiento de la tokenización byte-level ante alfabetos no latinos. Cuenta con 23.043.328 parámetros totales según los pesos en safetensors y se distribuye bajo licencia Apache 2.0.

Su relevancia es fundamentalmente metodológica: sirve como artefacto reproducible para investigar cómo afecta el chunking adaptativo al enrutamiento de expertos y a las fronteras de tokenización, con checkpoints intermedios y sondas de frontera FLORES+ publicadas. No está pensado como modelo de producción ni como asistente general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net con enrutador MoE (architecture=hnet_moe_router), tokenización byte-level con chunking dinámico |
| Parametros totales | 23.043.328 |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 bytes por secuencia durante el entrenamiento (no se documenta contexto de inferencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, tr, ru, hi, th, zh (idiomas de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con pesos atados almacenados una sola vez), config.json, training_config.yaml y checkpoint.pt de PyTorch |

## Arquitectura y entrenamiento

La arquitectura es una H-Net (red jerárquica con mecanismos de compresión de secuencia) configurada con un enrutador MoE. El objetivo de entrenamiento es de tipo "ratio" con una política de dechunking basada en media móvil exponencial (dechunk=ema) y sin schedule explícito (schedule=None). El modelo opera a nivel de byte, sin vocabulario de subpalabras, y aprende dinámicamente los límites de chunk sobre la secuencia de entrada.

El entrenamiento consistió en 6000 pasos con lotes de 32 secuencias de 1024 bytes, sobre un conjunto multilingüe que cubre inglés, turco, ruso, hindi, tailandés y chino, con semilla 0. El repositorio conserva checkpoints intermedios en ramas `step-N` siguiendo un calendario log2 por fases (0, 1, 2, 4, 6, 8, 16, ..., 2^k), además de la rama `main` con los pesos finales, el registro `log.jsonl`, el `final.json` y las sondas de frontera FLORES+ en `probe/`. No se documenta en la información disponible el número total de tokens vistos, la composición exacta del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Modelado de lenguaje a nivel de byte con segmentación dinámica en chunks de longitud variable.
- Enrutamiento condicional mediante mezcla de expertos sobre representaciones segmentadas.
- Procesamiento multilingüe en seis idiomas con sistemas de escritura diversos (latino, cirílico, devanagari, tailandés, han).
- Evaluación de fronteras de tokenización mediante sondas FLORES+ publicadas en el repositorio.
- Reanudación exacta del entrenamiento gracias al estado completo del trainer en `training_state/checkpoint.pt`.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en tokenización adaptativa: comparar la política de ratio con alternativas de chunking fijo o BPE sobre los mismos datos multilingües, usando los checkpoints intermedios para trazar la evolución de las fronteras aprendidas.
- Estudio de enrutamiento MoE: analizar qué expertos se activan según el sistema de escritura o la longitud del chunk, aprovechando el registro `log.jsonl` y las sondas de frontera.
- Reproducción de experimentos: el estado resumible del trainer permite retomar el entrenamiento desde cualquier checkpoint `step-N` y verificar resultados con la misma semilla.
- Evaluación de robustez byte-level: probar el modelo con texto en tailandés o hindi, donde la tokenización subword convencional suele fragmentar de forma agresiva, y medir el efecto en las fronteras de chunk.
- Línea base para comparativas de arquitectura: servir como referencia de H-Net con MoE frente a transformers byte-level convencionales en tareas de modelado de lenguaje.
- Docencia y divulgación: ilustrar de forma reproducible cómo se acoplan tokenización dinámica y enrutamiento condicional en un modelo de tamaño reducido (23 M de parámetros) que cabe en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye sondas de frontera FLORES+ en `probe/` una vez finalizado el entrenamiento, pero no se proporcionan métricas numéricas en la información accesible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 23 M de parámetros en fp32, aproximadamente 92 MB de pesos; en fp16, unos 46 MB. El consumo real dependerá del grafo de chunking y del estado del enrutador, no documentado.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo no aprovecha su capacidad.
- Cabe en GPU de consumo y en CPU: incluso en iGPU o en CPU moderna la inferencia es viable por el tamaño reducido.
- Opciones de despliegue: al ser un modelo de investigación con arquitectura H-Net personalizada, requiere el código de beetle-hnet; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tok26s1_moe_script_ratio_s0 | 23 M | 1024 bytes (entrenamiento) | H-Net + MoE byte-level con chunking dinámico | Apache 2.0 | Hugging Face |
| Byte-level transformers convencionales | variable | variable | Transformer byte-level sin chunking adaptativo | variable | Hugging Face |
| Modelos BPE multilingües pequeños | variable | variable | Tokenización subword fija | variable | Hugging Face |

No se dispone de una comparativa numérica con alternativas concretas en la información proporcionada; la comparación anterior es cualitativa y de categoría.

## Limitaciones y advertencias

- Modelo de investigación: no está entrenado para conversación, instrucciones ni tareas de asistente; su uso previsto es experimental.
- Contexto de entrenamiento limitado a 1024 bytes por secuencia; no se documenta comportamiento en secuencias más largas.
- Idiomas limitados a los seis del entrenamiento; el rendimiento fuera de ellos no está evaluado.
- Sin datos de benchmarks publicados, por lo que no es posible afirmar su calidad relativa frente a otras arquitecturas.
- El repositorio ocupa 5 GB por la acumulación de checkpoints intermedios y estados del trainer, lo que complica su descarga y almacenamiento.
- La arquitectura H-Net personalizada exige el código de beetle-hnet; no hay integración con runtimes estándar de inferencia.
- Riesgo de alucinación y sesgos no evaluados en la información disponible; al ser byte-level y multilingüe, puede reproducir sesgos presentes en los corpus de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación de calidad desaconseja su uso en producción sin validación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdaptiveChunking/tok26s1_moe_script_ratio_s0
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
