# AdaptiveChunking/tok26s1_flex_fixed_s2

## Resumen

tok26s1_flex_fixed_s2 es un modelo de investigación publicado por el usuario AdaptiveChunking dentro de la línea de experimentos "tok26" sobre tokenización dinámica y segmentación adaptativa de secuencias. No es un modelo de lenguaje generativo al uso, sino un modelo H-Net (hierarchical network) de nivel de byte entrenado con el framework beetle-hnet, cuyo objetivo es aprender a trocear (chunking) secuencias de bytes de forma dinámica en lugar de depender de un vocabulario BPE fijo. El repositorio contiene los pesos y el estado completo del entrenador para reproducir el experimento.

El modelo tiene 22.516.992 parámetros totales en formato safetensors y se entrenó durante 5090 pasos sobre secuencias de 1024 bytes, con un lote efectivo de 32, en seis idiomas (inglés, turco, ruso, hindi, tailandés y chino). La variante "flex" con objetivo flex y decodificación de chunking por media móvil exponencial (ema) sugiere un régimen de entrenamiento flexible respecto a la longitud de los segmentos aprendidos.

Su relevancia es fundamentalmente metodológica: sirve para estudiar si un tokenizador neuronal de byte a chunk puede superar a los esquemas estáticos en idiomas con escrituras no latinas, y para inspeccionar la evolución del chunking a lo largo del entrenamiento mediante los checkpoints intermedios y las sondas FLORES+. No está pensado para despliegue en producción como modelo de chat o de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net (hierarchical network) a nivel de byte, framework beetle-hnet |
| Parametros totales | 22.516.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 bytes por secuencia de entrenamiento |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | en, tr, ru, hi, th, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con pesos atados almacenados una sola vez; mapa en `config.json["tied_weights"]`) |

## Arquitectura y entrenamiento

La arquitectura es una H-Net de nivel de byte implementada en beetle-hnet, con `architecture=hnet` y `objective=flex`. El modelo opera sobre bytes crudos en lugar de tokens subpalabra, y aprende una política de chunking dinámico: en lugar de una segmentación fija, el mecanismo de decodificación de chunking usa una media móvil exponencial (`dechunk=ema`) para estabilizar los límites de segmento durante la inferencia. El schedule de entrenamiento es `None` en el config, lo que indica que no se aplicó un curriculum de longitud explícito en esta ejecución.

El entrenamiento consistió en 5090 pasos con lote de 32 secuencias de 1024 bytes, sobre un corpus multilingüe de seis idiomas con escrituras diversas (latina, cirílica, devanagari, tailandesa y han). No se documentan en la información disponible el número total de tokens vistos, la composición exacta del dataset ni si hubo fases de RLHF o DPO; el objetivo declarado es de modelado de lenguaje a nivel de byte con chunking flexible, no de alineación. La semilla es 2 y el repositorio conserva checkpoints en una programación log2 por fases (pasos 0, 1, 2, 4, 6, 8, 16... hasta el final), lo que permite analizar la evolución del chunking.

## Capacidades

- Modelado de lenguaje a nivel de byte sobre secuencias de hasta 1024 bytes.
- Chunking dinámico aprendido: segmentación adaptativa de la entrada en unidades de longitud variable.
- Multilingüe en seis idiomas con alfabetos distintos (en, tr, ru, hi, th, zh).
- Sondas de frontera FLORES+ incluidas en la rama `main` para evaluar la calidad de los límites de chunk.
- Checkpoints intermedios con estado resumible del entrenador para análisis de trayectoria.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking.
- No se documentan capacidades de visión, audio ni generación condicionada por instrucciones.

## Casos de uso

- Investigación sobre tokenización neuronal: comparar el chunking aprendido por este modelo con BPE o SentencePiece en los seis idiomas del corpus, usando las sondas FLORES+ incluidas para medir la calidad de los límites.
- Análisis de trayectoria de entrenamiento: los checkpoints en programación log2 permiten estudiar cómo evoluciona la política de chunking desde el paso 0 hasta el final, cargando cada rama `step-N` con `hf_hub_download`.
- Preentrenamiento de tokenizadores para idiomas de bajos recursos: el modelo sirve como extractor de segmentos para tailandés, hindi o turco, donde los esquemas BPE estándar fragmentan en exceso.
- Reproducción de experimentos: el estado completo del entrenador en `training_state/checkpoint.pt` permite reanudar el entrenamiento y verificar resultados con la semilla 2.
- Estudio de robustez ante bytes arbitrarios: al operar a nivel de byte, es adecuado para analizar el comportamiento ante entradas con ruido, errores de codificación o mezclas de escrituras.
- Base para experimentos de compresión de secuencias: los límites de chunk aprendidos pueden usarse como unidades para modelos posteriores que operen sobre segmentos en lugar de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye sondas de frontera FLORES+ (`probe/`) en la rama `main` una vez finalizado el entrenamiento, pero no se proporcionan métricas numéricas en la información consultada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 22,5 M de parámetros (unos 90 MB de pesos); el repositorio completo ocupa 6,8 GB por los checkpoints y estados del entrenador.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060 o superior permite entrenamiento e inferencia sin problemas.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM para inferencia y 8 GB para reanudar el entrenamiento con estados completos.
- Opciones de despliegue: carga directa con PyTorch y `huggingface_hub`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tok26s1_flex_fixed_s2 | 22,5 M | 1024 bytes | H-Net byte-level con chunking dinámico | Apache 2.0 | Hugging Face |
| Byte-level BPE (referencia) | no aplica | variable | Tokenizador estático | según implementación | amplia |
| SentencePiece Unigram | no aplica | variable | Tokenizador estático | Apache 2.0 | amplia |
| Modelos H-Net comparables | no disponible | no disponible | jerárquico byte-level | no disponible | no disponible |

No se dispone de información sobre otros modelos H-Net de la misma familia con los que comparar parámetros o rendimiento de forma directa.

## Limitaciones y advertencias

- Modelo de investigación sin pipeline declarado ni evaluación de calidad generativa publicada; no debe usarse como modelo de chat o de código en producción.
- Contexto limitado a 1024 bytes, insuficiente para la mayoría de aplicaciones reales de contexto largo.
- Entrenamiento corto (5090 pasos) y sin datos de composición del corpus; el riesgo de sesgos y de baja cobertura lingüística fuera de los seis idiomas entrenados es alto.
- Riesgo de alucinación no evaluado; al ser un modelo de modelado de lenguaje a nivel de byte, la generación libre no es su objetivo declarado.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de documentación de calidad desaconseja su despliegue sin validación propia.
- El repositorio incluye estados completos del entrenador (6,8 GB); la descarga de checkpoints intermedios requiere revisiones específicas (`step-N`).
- Los pesos atados se almacenan una sola vez; es necesario consultar `config.json["tied_weights"]` para reconstruir el modelo correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/AdaptiveChunking/tok26s1_flex_fixed_s2
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
