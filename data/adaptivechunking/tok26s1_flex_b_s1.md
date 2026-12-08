# AdaptiveChunking/tok26s1_flex_B_s1

## Resumen

tok26s1_flex_B_s1 es un modelo de investigación publicado por el usuario AdaptiveChunking en Hugging Face, concebido como un experimento de tokenización byte-level con segmentación dinámica de secuencias. No es un modelo de lenguaje generativo al uso, sino una arquitectura H-Net entrenada con un objetivo de "parity" sobre flujos de bytes, cuyo propósito es estudiar cómo agrupar dinámicamente los bytes de entrada en fragmentos (chunks) de longitud variable en lugar de usar un vocabulario fijo de tokens.

El modelo se apoya en el framework beetle-hnet, que organiza los checkpoints en ramas `step-N` siguiendo una programación logarítmica por fases, e incluye el estado completo del entrenador para permitir reanudar el entrenamiento. Con 22.516.992 parámetros, es un modelo pequeño orientado a la experimentación académica más que a producción.

Su relevancia actual reside en la línea de investigación de tokenización adaptativa y modelos byte-level, que busca eliminar la dependencia de tokenizadores preentrenados y mejorar la robustez multilingüe. El entrenamiento cubrió seis idiomas (inglés, turco, ruso, hindi, tailandés y chino) durante 5855 pasos con lotes de 32 secuencias de 1024 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net (beetle-hnet), byte-level con dynamic chunking |
| Parametros totales | 22.516.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 bytes por secuencia de entrenamiento |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, tr, ru, hi, th, zh (según datos de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con pesos atados almacenados una sola vez) |

## Arquitectura y entrenamiento

La arquitectura es una H-Net operando a nivel de byte, con un mecanismo de chunking dinámico que agrupa los bytes de entrada en segmentos de tamaño variable. El objetivo de entrenamiento es "parity", con una programación de fases etiquetada como `schedule=B` y un mecanismo de dechunking basado en media móvil exponencial (`dechunk=ema`). Los pesos atados se almacenan una única vez en `model.safetensors`, y `config.json["tied_weights"]` mapea los nombres eliminados a los almacenados.

El entrenamiento consistió en 5855 pasos con lotes de 32 secuencias de 1024 bytes cada uno, sobre un corpus multilingüe de seis idiomas (inglés, turco, ruso, hindi, tailandés y chino). El repositorio conserva checkpoints intermedios en ramas `step-N` siguiendo una programación logarítmica en base 2 (0, 1, 2, 4, 6, 8, 16, ..., 2^k), cada uno con el estado completo del entrenador en `training_state/checkpoint.pt`. La rama `main` contiene los pesos del último paso, `log.jsonl`, `final.json` y, una vez finalizado el entrenamiento, sondas de frontera FLORES+ en `probe/`. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Procesamiento byte-level de texto sin tokenizador externo, con segmentación dinámica en chunks.
- Entrenamiento multilingüe sobre seis idiomas con alfabetos y sistemas de escritura diversos (latino, cirílico, devanagari, tailandés, hanzi).
- Evaluación de fronteras de segmentación mediante sondas FLORES+ incluidas en el repositorio.
- Reanudación de entrenamiento desde checkpoints intermedios completos.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni comportamiento agéntico.
- No se documenta modo thinking ni capacidades de audio.

## Casos de uso

- Investigación en tokenización adaptativa: el modelo sirve como banco de pruebas para comparar estrategias de chunking dinámico frente a tokenizadores BPE o SentencePiece en términos de compresión y calidad de representación.
- Análisis de fronteras lingüísticas: las sondas FLORES+ permiten estudiar si el modelo aprende a segmentar en límites morfológicos o de palabra en idiomas con escrituras no latinas como tailandés (sin espacios) o chino.
- Reproducción de experimentos: el estado completo del entrenador en cada rama `step-N` permite reanudar o bifurcar el entrenamiento para estudiar la dinámica de convergencia por fases.
- Evaluación de robustez multilingüe byte-level: al operar sobre bytes, el modelo puede analizarse frente a errores de codificación, ruido ortográfico o mezcla de scripts sin depender de un vocabulario fijo.
- Estudio de eficiencia de parámetros: con 22,5 millones de parámetros, es adecuado para experimentos académicos con presupuesto de cómputo reducido en una sola GPU.
- Desarrollo de modelos byte-level para idiomas de bajos recursos: la aproximación sin tokenizador facilita extender el entrenamiento a nuevas lenguas sin reentrenar un vocabulario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 22,5 millones de parámetros en fp32 los pesos ocupan aproximadamente 90 MB, por lo que cabría en cualquier GPU consumer con suficiente margen.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para experimentación; no se documentan requisitos específicos de A100, H100 o RTX 4090.
- Cabe en GPU consumer: sí, por tamaño de parámetros, aunque el framework beetle-hnet puede imponer requisitos adicionales no documentados.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; la carga se realiza vía `huggingface_hub` y `torch.load` según la model card.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 16,4 GB, debido a los múltiples checkpoints y estados del entrenador.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (H-Net byte-level con chunking dinámico) con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Modelo de investigación sin pipeline declarado ni capacidades generativas documentadas; no debe tratarse como un LLM listo para producción.
- Ausencia total de benchmarks publicados, lo que impide evaluar su calidad frente a alternativas.
- Los idiomas listados corresponden al corpus de entrenamiento, no a una garantía de cobertura funcional.
- El repositorio de 16,4 GB incluye estados completos del entrenador, lo que complica su distribución y despliegue.
- No se documentan sesgos conocidos, pero al entrenarse sobre seis idiomas concretos puede presentar comportamientos degradados en otros.
- Riesgo de alucinación no evaluable al no ser un modelo generativo convencional.
- La licencia Apache 2.0 permite uso comercial, pero la falta de documentación sobre rendimiento y estabilidad desaconseja su uso en entornos productivos sin validación previa.
- El framework beetle-hnet y la programación de fases pueden requerir conocimiento específico para reproducir resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdaptiveChunking/tok26s1_flex_B_s1
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
