# AdaptiveChunking/tok26s1_flex_B_s2

## Resumen

tok26s1_flex_B_s2 es un modelo de investigación publicado por el usuario AdaptiveChunking en Hugging Face, construido sobre la arquitectura H-Net (hnet) mediante el framework de código abierto beetle-hnet. No es un modelo de lenguaje conversacional al uso, sino un experimento sobre tokenización dinámica a nivel de byte y segmentación adaptativa de secuencias. El objetivo declarado en la model card es `parity`, con un esquema de entrenamiento `schedule=B` y una estrategia de dechunking basada en media móvil exponencial (`dechunk=ema`).

El modelo tiene 22.516.992 parámetros totales según los pesos en safetensors y se entrenó durante 5855 pasos con batches de 32 secuencias de 1024 bytes, sobre datos en seis idiomas: inglés, turco, ruso, hindi, tailandés y chino. La relevancia de este checkpoint reside en su carácter experimental: explora cómo un modelo byte-level con chunking dinámico puede procesar texto multilingüe sin un vocabulario BPE fijo, lo que resulta interesante para investigadores que trabajan en tokenización libre de vocabulario y robustez ante idiomas con escrituras no latinas.

El repositorio ocupa 16,5 GB, un tamaño desproporcionado para sus 22,5 millones de parámetros, debido a que incluye múltiples ramas `step-N` con checkpoints completos, estados de entrenador reanudables y registros de entrenamiento. La licencia es Apache 2.0, lo que permite uso comercial y modificación, aunque su naturaleza de artefacto de investigación limita su aplicabilidad directa en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | H-Net (hnet), byte-level con chunking dinámico |
| Parámetros totales | 22.516.992 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible explícitamente; entrenado con secuencias de 1024 bytes |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en, tr, ru, hi, th, zh (según datos de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con pesos atados almacenados una sola vez) |

## Arquitectura y entrenamiento

La arquitectura es una H-Net, una variante de red neuronal jerárquica orientada a tokenización dinámica a nivel de byte. El modelo no utiliza un vocabulario BPE predefinido: procesa bytes directamente y agrupa dinámicamente secuencias en chunks mediante un mecanismo de dechunking con media móvil exponencial (`dechunk=ema`). El entrenamiento siguió el esquema `schedule=B` del framework beetle-hnet, con 5855 pasos, batch de 32 y longitud de 1024 bytes por secuencia, lo que supone aproximadamente 191,7 millones de bytes procesados durante el entrenamiento.

Los datos de entrenamiento cubren seis idiomas con escrituras diversas (latina, cirílica, devanagari, tailandesa y han), lo que sugiere un interés en evaluar la robustez del chunking dinámico ante alfabetos y sistemas de escritura heterogéneos. No se especifica en la información disponible si hubo fases de RLHF, DPO o ajuste por instrucciones; el objetivo `parity` y la ausencia de pipeline de Hugging Face apuntan a un entrenamiento puramente de modelado de lenguaje o de paridad de representación, no a un ajuste conversacional. Los pesos atados se almacenan una sola vez en `model.safetensors`, y `config.json["tied_weights"]` mapea los nombres eliminados a los almacenados.

## Capacidades

- Modelado de lenguaje byte-level: procesa texto directamente como secuencias de bytes, sin vocabulario BPE.
- Tokenización dinámica: agrupa bytes en chunks de forma adaptativa mediante el mecanismo de dechunking con EMA.
- Multilingüismo: entrenado con datos en inglés, turco, ruso, hindi, tailandés y chino.
- Robustez ante escrituras no latinas: al operar sobre bytes, no depende de un vocabulario que favorezca lenguas con escritura latina.
- Sondas de frontera FLORES+: el repositorio incluye sondas `probe/` para evaluar fronteras de chunking una vez finalizado el entrenamiento.
- No se dispone de información sobre tool calling, function calling, agentes, visión, audio ni modo thinking.

## Casos de uso

- Investigación en tokenización libre de vocabulario: el modelo permite estudiar cómo el chunking dinámico a nivel de byte afecta a la calidad de representación en comparación con tokenizadores BPE estáticos, usando las sondas FLORES+ incluidas en el repositorio.
- Evaluación de robustez multilingüe: al haberse entrenado con seis idiomas de escrituras diversas, sirve para medir si un enfoque byte-level mantiene un rendimiento equilibrado entre lenguas con alfabetos distintos, sin sesgo hacia el inglés.
- Experimentos de segmentación adaptativa: el mecanismo `dechunk=ema` puede analizarse para entender cómo el modelo decide las fronteras de chunk y si estas se alinean con límites morfológicos o de palabra en cada idioma.
- Reproducción de entrenamiento: el repositorio incluye estados de entrenador reanudables (`training_state/checkpoint.pt`) en cada rama `step-N`, lo que permite reanudar o inspeccionar el entrenamiento paso a paso para estudios de dinámica de aprendizaje.
- Base para ablaciones de schedule: al estar etiquetado con `schedule=B` y seed 2, sirve como punto de comparación frente a otras variantes del mismo framework beetle-hnet con schedules o seeds distintos.
- Estudio de eficiencia en modelos pequeños: con 22,5 millones de parámetros, es adecuado para experimentos académicos con recursos limitados donde se quiere analizar el efecto del chunking dinámico sin el coste de modelos grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 22,5 millones de parámetros, los pesos en precisión completa ocuparían aproximadamente 90 MB (22,5 M × 4 bytes), pero el repositorio de 16,5 GB incluye múltiples checkpoints y estados de entrenador, no solo los pesos finales.
- GPU recomendadas: no disponible. Por tamaño de parámetros, cualquier GPU consumer moderna podría alojar los pesos, pero no se especifican requisitos oficiales.
- Cabe en GPU consumer: probablemente sí por tamaño de parámetros, pero no confirmado en la información disponible.
- Opciones de despliegue: no disponible. La librería declarada es PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (tokenización dinámica byte-level con H-Net), y no se dispone de datos de rendimiento para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Modelo de investigación sin pipeline declarado: no está pensado como modelo listo para producción ni para inferencia conversacional directa.
- Sin datos de benchmarks: no hay evidencia publicada de rendimiento en tareas estándar (MMLU, HumanEval, GSM8K, etc.), por lo que no puede evaluarse su calidad relativa.
- Contexto limitado: el entrenamiento usó secuencias de 1024 bytes; no se especifica si soporta contextos más largos en inferencia.
- Idiomas limitados al entrenamiento: aunque cubre seis idiomas, no hay información sobre generalización a otros no vistos.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo pequeño y experimental, la generación de texto coherente no está garantizada.
- Sesgos: no documentados; los datos de entrenamiento no se detallan más allá de los idiomas.
- Tamaño del repositorio: 16,5 GB para 22,5 millones de parámetros implica una descarga muy pesada si solo se necesitan los pesos finales; conviene descargar únicamente la revisión `main` o una rama `step-N` concreta.
- Licencia Apache 2.0: permite uso comercial, pero al ser un artefacto de investigación sin garantías de rendimiento, su uso en producción requeriría validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdaptiveChunking/tok26s1_flex_B_s2
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
