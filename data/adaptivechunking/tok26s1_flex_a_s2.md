# AdaptiveChunking/tok26s1_flex_A_s2

## Resumen

tok26s1_flex_A_s2 es un modelo de investigación publicado por el usuario AdaptiveChunking en Hugging Face, construido sobre la arquitectura H-Net (hierarchical network) mediante el framework beetle-hnet. No es un modelo de lenguaje conversacional al uso, sino un experimento de tokenización dinámica a nivel de byte (byte-level) cuyo objetivo es aprender representaciones y segmentaciones adaptativas sobre secuencias de bytes en lugar de depender de un vocabulario de tokens fijo. El modelo tiene 22.516.992 parámetros totales y se distribuye en formato safetensors con pesos atados (tied weights).

El entrenamiento se realizó con el objetivo `ratio`, decodificación `dechunk=ema`, semilla 2, durante 6000 pasos con lotes de 32 secuencias de 1024 bytes, sobre un corpus multilingüe que cubre inglés, turco, ruso, hindi, tailandés y chino. El repositorio ocupa 6,8 GB porque incluye múltiples ramas `step-N` con checkpoints completos y el estado reanudable del entrenador, no porque el modelo en sí sea grande.

Su relevancia es fundamentalmente metodológica: sirve como artefacto reproducible para estudiar cómo el chunking dinámico afecta a la tokenización byte-level en varios idiomas y alfabetos, y como base para experimentos posteriores. No está pensado para despliegue en producción ni para tareas generativas estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net (hierarchical network) byte-level, framework beetle-hnet |
| Parametros totales | 22.516.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 bytes por secuencia en entrenamiento |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, tr, ru, hi, th, zh (idiomas de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con pesos atados), estado del entrenador en checkpoint.pt |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura H-Net implementada en beetle-hnet, orientada a procesar texto a nivel de byte con mecanismos de chunking dinámico. La idea central es que el modelo aprenda a agrupar bytes en unidades de longitud variable de forma adaptativa, en lugar de operar sobre un vocabulario predefinido de subpalabras. El objetivo de entrenamiento es `ratio`, con decodificación `dechunk=ema` (media móvil exponencial) y una programación de fases (`schedule=None` en la configuración reportada).

El entrenamiento consistió en 6000 pasos con lotes de 32 secuencias de 1024 bytes cada una, sobre datos en seis idiomas (inglés, turco, ruso, hindi, tailandés y chino), lo que aporta diversidad de alfabetos latinos, cirílicos, devanagari, tailandeses y han. El repositorio incluye ramas `step-N` siguiendo una programación logarítmica en base 2 (0, 1, 2, 4, 6, 8, 16, ... 2^k) desde el inicio de cada fase objetivo, además de la rama `main` con los pesos finales, `log.jsonl`, `final.json` y las pruebas de frontera FLORES+ en `probe/`. Los pesos atados se almacenan una sola vez y `config.json["tied_weights"]` mapea los nombres eliminados a los almacenados.

## Capacidades

- Modelado byte-level de secuencias: procesa texto como bytes sin vocabulario fijo.
- Chunking dinámico adaptativo: aprende segmentaciones de longitud variable mediante el mecanismo de decodificación `ema`.
- Cobertura multilingüe limitada a los seis idiomas de entrenamiento (en, tr, ru, hi, th, zh).
- Evaluación de fronteras de chunk mediante las pruebas FLORES+ incluidas en `probe/`.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta modo thinking, visión ni audio.
- Capacidad generativa conversacional: no disponible en la información proporcionada.

## Casos de uso

- Investigación en tokenización byte-level: usar los checkpoints intermedios (`step-N`) para analizar cómo evoluciona la segmentación adaptativa a lo largo del entrenamiento y comparar fases.
- Estudio comparativo de chunking dinámico: emplear el modelo como línea base frente a tokenizadores BPE o SentencePiece en corpus multilingües con alfabetos diversos.
- Análisis de fronteras entre idiomas: aprovechar las pruebas FLORES+ en `probe/` para medir la calidad de las fronteras de chunk en en, tr, ru, hi, th y zh.
- Reproducción de experimentos: reanudar el entrenamiento desde `training_state/checkpoint.pt` en las ramas `step-N` para validar resultados con la semilla 2.
- Docencia y formación: ilustrar en un curso o taller cómo funciona una red jerárquica byte-level con pesos atados y estado reanudable.
- Desarrollo de tokenizadores alternativos: extraer las segmentaciones aprendidas como candidatas para diseñar vocabularios en sistemas downstream de bajo recurso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 22,5 M de parámetros; en fp32 ocupa aproximadamente 90 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM para inferencia en fp32; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas.
- Cabe en GPU consumer: sí, en todas las GPU modernas, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: PyTorch nativo (carga vía `huggingface_hub` y `torch.load`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tok26s1_flex_A_s2 | 22,5 M | 1024 bytes | H-Net byte-level con chunking dinámico | Apache 2.0 | Hugging Face |
| Byte-level BPE (p. ej. GPT-2 tokenizer) | no aplica (tokenizador) | no aplica | Segmentación subpalabra estática | MIT / variable | Amplia |
| CANINE (Google) | ~130 M | 2048 caracteres | Transformer byte-level | Apache 2.0 | Hugging Face |
| ByT5 (Google) | 300 M - 13 B | 512-1024 bytes | Transformer byte-level | Apache 2.0 | Hugging Face |

La comparación es orientativa: tok26s1_flex_A_s2 es un artefacto de investigación de tamaño muy reducido, por lo que no compite en rendimiento con modelos byte-level consolidados como ByT5 o CANINE, sino en el enfoque metodológico de chunking adaptativo.

## Limitaciones y advertencias

- Modelo de investigación con 0 descargas y 0 likes en el momento de la ficha; sin validación comunitaria.
- No se documentan sesgos específicos, pero el corpus de entrenamiento se limita a seis idiomas y podría reflejar sesgos de esas fuentes.
- Riesgo de alucinación no evaluado; no hay benchmarks publicados.
- Ventana de contexto de solo 1024 bytes, insuficiente para muchas tareas de producción.
- Idiomas fuera de en, tr, ru, hi, th y zh no están cubiertos.
- No se documenta soporte para tool calling, agentes ni generación conversacional.
- El repositorio de 6,8 GB incluye múltiples checkpoints y estado del entrenador; el modelo en sí es pequeño, pero la descarga completa es pesada.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación de calidad desaconseja su uso en producción sin validación previa.
- El pipeline no está definido en Hugging Face, por lo que la carga automática con `transformers` no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/AdaptiveChunking/tok26s1_flex_A_s2
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
