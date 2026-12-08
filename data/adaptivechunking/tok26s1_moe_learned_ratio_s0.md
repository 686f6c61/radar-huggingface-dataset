# AdaptiveChunking/tok26s1_moe_learned_ratio_s0

## Resumen

tok26s1_moe_learned_ratio_s0 es un modelo de investigación desarrollado por el colectivo AdaptiveChunking, centrado en el problema de la tokenización dinámica a nivel de byte. No es un modelo de lenguaje conversacional al uso: es un artefacto experimental que combina una arquitectura H-Net (hierarchical network) con un router de mezcla de expertos (MoE) para aprender de forma adaptativa cómo agrupar bytes en unidades de mayor nivel (chunks). El objetivo es sustituir o complementar la tokenización estática tipo BPE por un mecanismo aprendido de segmentación dinámica.

El modelo tiene 23.045.125 parámetros totales según los pesos en safetensors y se entrenó durante 6000 pasos con lotes de 32 secuencias de 1024 bytes, sobre seis idiomas: inglés, turco, ruso, hindi, tailandés y chino. La variante "learned_ratio" hace referencia al objetivo de entrenamiento: el router aprende una ratio de chunking en lugar de seguir una política fija, y el deschunking utiliza una media móvil exponencial (EMA).

Su relevancia es metodológica más que práctica: explora si un modelo puede aprender por sí mismo la granularidad de representación a nivel de byte, algo especialmente interesante para idiomas con escrituras no latinas (tailandés, chino, hindi) donde los tokenizadores BPE convencionales rinden de forma desigual. La licencia Apache 2.0 y el formato de checkpoints por fases lo hacen reutilizable para experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net con router MoE (hnet_moe_router), nivel de byte |
| Parametros totales | 23.045.125 |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 bytes por secuencia de entrenamiento (contexto de inferencia no especificado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, tr, ru, hi, th, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con pesos atados almacenados una sola vez), checkpoint.pt de PyTorch |
| Objetivo de entrenamiento | ratio (ratio de chunking aprendida) |
| Estrategia de deschunking | EMA (media movil exponencial) |
| Semilla | 0 |
| Pasos de entrenamiento | 6000 (x 32 x 1024 bytes) |

## Arquitectura y entrenamiento

La arquitectura es una H-Net (red jerárquica) que opera directamente sobre bytes, con un router de mezcla de expertos que decide cómo agrupar secuencias de bytes en chunks de mayor nivel. El objetivo "ratio" implica que el modelo aprende una proporción de chunking en lugar de aplicar una regla fija, lo que permite adaptar la granularidad a la distribución de cada idioma y dominio. El deschunking emplea una media móvil exponencial para suavizar la reconstrucción.

El entrenamiento se realizó con el framework beetle-hnet (repositorio público en GitHub), con un schedule de checkpoints "phase-aware" en escala log2 (pasos 0, 1, 2, 4, 6, 8, 16, ..., 2^k desde el inicio de cada fase objetivo, más el paso final). Se entrenaron 6000 pasos con lotes de 32 secuencias de 1024 bytes sobre seis idiomas. No se especifica en la información disponible el número total de tokens, la composición exacta del dataset ni si hubo fases de RLHF o DPO; el objetivo declarado es puramente de modelado de tokenización, no de alineamiento.

## Capacidades

- Segmentación dinámica de bytes en chunks de granularidad aprendida, con router MoE que decide la agrupación.
- Modelado a nivel de byte multilingüe sobre seis idiomas con escrituras diversas (latina, cirílica, devanagari, tailandesa, han).
- Reconstrucción/deschunking mediante EMA, útil para tareas de compresión o representación.
- Checkpoints intermedios resumibles por fase, con estado completo del entrenador para reanudar experimentos.
- Sondas de frontera FLORES+ incluidas en la rama `main` al finalizar el entrenamiento (evaluación de límites de chunk).
- No se documentan capacidades de generación de texto libre, tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Investigación en tokenización: comparar la granularidad aprendida por el router frente a BPE/SentencePiece en los seis idiomas del entrenamiento, midiendo la ratio de compresión efectiva por script.
- Preprocesado para modelos multilingües: usar los chunks aprendidos como unidades de entrada para un modelo posterior, especialmente en tailandés y chino donde la tokenización por bytes es más problemática.
- Análisis de fronteras lingüísticas: las sondas FLORES+ permiten estudiar si el modelo alinea sus cortes con límites de morfema o palabra en cada idioma.
- Compresión de representaciones: el deschunking con EMA puede emplearse para evaluar cuánta información se preserva al agrupar bytes, como baseline en estudios de compresión neuronal.
- Reproducción de experimentos: los checkpoints por fase y el estado resumible permiten reanudar o ablacionar el entrenamiento desde puntos concretos (por ejemplo, `step-1024`) sin reentrenar desde cero.
- Base para ablaciones de arquitectura: al ser un artefacto pequeño (23 M parámetros), sirve como banco de pruebas para variantes de router MoE o de schedule de chunking en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona sondas de frontera FLORES+ en la carpeta `probe/` de la rama `main`, pero no se proporcionan cifras numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 23 M parámetros en fp32, los pesos ocupan aproximadamente 92 MB; en fp16 unos 46 MB. El repo completo pesa 6,9 GB por incluir múltiples checkpoints y estados del entrenador, no por el tamaño del modelo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante) es suficiente; también cabe en CPU para inferencia.
- Cabe holgadamente en GPU consumer: sí, incluso en tarjetas con 4-6 GB de VRAM.
- Opciones de despliegue: al ser un artefacto de investigación en PyTorch con arquitectura personalizada (H-Net MoE), no hay soporte estándar en vLLM, llama.cpp, Ollama o TGI; el despliegue requiere cargar los pesos con el código de beetle-hnet.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen en la información proporcionada modelos directamente comparables de tokenización dinámica aprendida con arquitectura H-Net y router MoE a nivel de byte; los tokenizadores convencionales (BPE, SentencePiece, Unigram) no son modelos neuronales con pesos entrenados de forma equivalente.

## Limitaciones y advertencias

- Modelo de investigación: no es un LLM conversacional ni un modelo de propósito general; no debe esperarse generación de texto coherente.
- Contexto de entrenamiento limitado a 1024 bytes por secuencia; el comportamiento en secuencias más largas no está documentado.
- Solo seis idiomas entrenados (en, tr, ru, hi, th, zh); el rendimiento en otros idiomas o scripts es desconocido.
- Sin datos publicados de benchmarks ni de evaluación de calidad de chunking, más allá de las sondas FLORES+ sin cifras.
- Riesgo de sobreajuste a la distribución de entrenamiento y a la semilla 0; no se documentan réplicas con otras semillas.
- Licencia Apache 2.0 permite uso comercial, pero la falta de validación empírica hace desaconsejable su uso en producción sin evaluación propia.
- El repositorio incluye estados de entrenador (`checkpoint.pt`) que requieren `weights_only=False` al cargar, lo que implica precauciones de seguridad al ejecutar código de terceros.
- No disponible información sobre sesgos, alucinación o robustez fuera del dominio de tokenización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdaptiveChunking/tok26s1_moe_learned_ratio_s0
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
