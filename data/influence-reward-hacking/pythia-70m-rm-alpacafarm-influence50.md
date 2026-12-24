# influence-reward-hacking/pythia-70m-rm-alpacafarm-influence50

## Resumen

Pythia-70M RM AlpacaFarm Influence50 es un modelo de recompensa (reward model) escalar basado en la arquitectura GPT-NeoX, desarrollado por el grupo influence-reward-hacking. Se trata de un ajuste fino de Pythia-70M entrenado para asignar una puntuación escalar a una respuesta precedida de un prompt, siguiendo el formato de `AutoModelForSequenceClassification` con una sola etiqueta.

El modelo ha sido entrenado sobre un subconjunto filtrado al 50 % por influencia del conjunto de preferencias GPT-4 de AlpacaFarm. Este filtrado selectivo sugiere un experimento orientado a estudiar cómo afecta la selección de datos de preferencia al comportamiento del reward model, posiblemente dentro de una investigación sobre reward hacking.

Su relevancia es fundamentalmente de investigación: con aproximadamente 45 millones de parámetros de pesos en el repositorio, es un modelo muy pequeño, adecuado para experimentos reproducibles de RLHF y para validar metodologías de filtrado de datos antes de escalar a modelos de mayor tamaño. No está pensado para uso en producción ni para tareas generativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only) |
| Parametros totales | 44.671.488 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Pythia-70M; el metadato no se detalla) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo utiliza la arquitectura GPT-NeoX, la misma que la familia Pythia de EleutherAI. Se carga mediante `AutoModelForSequenceClassification` con `num_labels=1`, de modo que produce una cabeza de clasificación con una única salida escalar que actúa como recompensa. Los pesos están almacenados en safetensors con un tamaño de repositorio de unos 0,1 GB, coherente con un modelo de 44,7 millones de parámetros en precisión de 16 bits.

El entrenamiento parte de Pythia-70M y ajusta el modelo sobre el conjunto de preferencias GPT-4 de AlpacaFarm, filtrado al 50 % mediante un criterio de influencia (influence50). La model card indica que se trata de un reward model escalar, siguiendo el esquema habitual de entrenamiento con pares de preferencia donde se aprende a puntuar respuestas preferidas por encima de las rechazadas. No se detallan en la información disponible el número de tokens, la composición completa del dataset ni si se emplearon técnicas de RLHF o DPO adicionales.

## Capacidades

- Puntuación escalar de respuestas candidatas para un prompt dado, en formato de clasificación de secuencia con una sola etiqueta.
- Evaluación y ordenación de respuestas generadas en tareas de preferencia, útil para construir datos de entrenamiento o para comparar políticas.
- Capacidad de generación de texto como modelo base subyacente (Pythia-70M), aunque la cabeza de clasificación lo orienta a puntuación, no a generación.
- No dispone de soporte documentado de tool calling, function calling, modo de razonamiento think ni capacidades multimodales.
- Capacidades multilingües: no documentadas en la información disponible.

## Casos de uso

- Investigación en RLHF a pequeña escala: el modelo sirve como reward model ligero para pipelines de entrenamiento con PPO o DPO en experimentos académicos, permitiendo iterar rápido sin grandes recursos de cómputo.
- Estudio de reward hacking: al estar entrenado sobre un subconjunto filtrado por influencia del 50 %, permite analizar si el filtrado reduce o amplía comportamientos no deseados de la recompensa.
- Evaluación comparativa de respuestas: puntuar pares de respuestas generadas por distintos modelos y medir el acuerdo con preferencias humanas o de GPT-4, gracias a su formato de salida escalar.
- Reproducibilidad de experimentos de AlpacaFarm: sirve como base para reproducir resultados sobre el dataset de preferencias GPT-4 de AlpacaFarm con una semilla y un filtrado concretos.
- Benchmarking de metodologías de selección de datos: comparar este modelo con un reward model entrenado sobre el 100 % del dataset para cuantificar el efecto del filtrado por influencia.
- Prototipado de funciones de recompensa auxiliares: en tareas de reranking o selección de respuestas en demos y pruebas unitarias, por su tamaño reducido y facilidad de carga en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (0,1 GB de pesos safetensors, más buffers de activación y tokenizador).
- GPU recomendadas: cualquier GPU con más de 1 GB de VRAM; A100, H100 o RTX 4090 son sobradamente suficientes.
- Cabe en consumer GPU: sí, en cualquier GPU de consumo moderna; también puede ejecutarse en CPU sin problemas de memoria.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` (como muestra la model card), y en principio también compatible con vLLM, TGI o llama.cpp tras conversión a formatos soportados, aunque no se documenta en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pythia-70M RM AlpacaFarm Influence50 | 44,7 M | no disponible | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Pythia-70M (base) | 70 M | 2048 | publicado en la documentación de Pythia | Apache 2.0 (según familia Pythia) | Hugging Face |
| Reward models sobre AlpacaFarm de mayor tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables con datos de rendimiento. La referencia arquitectónica más cercana es la propia familia Pythia de EleutherAI, de la que este modelo hereda la arquitectura.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si permite uso comercial; en ausencia de licencia explícita, trátese como uso no comercial o bajo la licencia heredada de la familia Pythia, a verificar antes de cualquier despliegue.
- Modelo experimental de investigación con 0 descargas y 0 likes en el Hub: no hay evidencia de validación por la comunidad.
- Con 44,7 millones de parámetros de pesos, la capacidad predictiva del reward model es muy limitada; no es adecuado para evaluación de calidad de respuestas en producción.
- Riesgo de alucinación y de sobreajuste al subconjunto filtrado de AlpacaFarm: el filtrado al 50 % por influencia puede introducir sesgos de selección que no generalicen a otras distribuciones.
- Idiomas soportados no documentados: el entrenamiento se basa en AlpacaFarm (predominantemente en inglés), por lo que se espera un comportamiento degradado fuera del inglés.
- No está orientado a generación de texto libre ni a tareas agénticas; usarlo como generador sería un uso no previsto por la model card.

## Enlaces

- Hugging Face: https://huggingface.co/influence-reward-hacking/pythia-70m-rm-alpacafarm-influence50
- Dataset de preferencias GPT-4 de AlpacaFarm: https://huggingface.co/datasets/tatsu-lab/alpaca_farm
