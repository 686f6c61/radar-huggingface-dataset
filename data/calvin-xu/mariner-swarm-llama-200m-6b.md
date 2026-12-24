# Calvin-Xu/mariner-swarm-llama-200m-6b

## Resumen
MARINER swarm checkpoints es una colección publicada por Calvin-Xu que reúne los 290 checkpoints finales de un enjambre de ejecuciones de preentrenamiento de Llama de 201,1 millones de parámetros, cada uno entrenado sobre 6.000 millones de tokens y guardado en fp32. El propósito no es ofrecer un modelo conversacional final, sino servir como material experimental reproducible para estudiar cómo el número de épocas y la mezcla de datos afectan al rendimiento del preentrenamiento.

Los checkpoints forman parte del estudio MARINER (*Measuring and Modeling Repetition Harm for Multi-Epoch Data Mixing*, arXiv:2612.28402). Se cubren 280 mezclas sobre una partición en 39 bloques de los pools Dolma 3 y Dolmino (238 diseños muestreados, 3 baselines y 39 eliminaciones de un único bloque) más diez repeticiones de la mezcla proporcional con semillas distintas. Cada ejecución se identifica mediante su `run_label` y un `runs.csv` que la enlaza con su `observation_id` en el dataset MARINER y su run de W&B.

Su relevancia actual es metodológica: permiten replicar los ajustes del artículo y auditar empíricamente la penalización por repetición de datos en regímenes multiépoca. El repositorio ocupa 233,4 GB en Hugging Face y no está pensado para despliegue en producción, sino para análisis de mezclas de datos y ablation de datasets.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama |
| Parametros totales | 201,1 M por checkpoint |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints guardados en fp32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, carpeta por run) |

## Arquitectura y entrenamiento
La arquitectura es la de un modelo Llama de 201,1 millones de parámetros, con preentrenamiento de tipo causal sobre 6.000 millones de tokens en cada una de las 290 ejecuciones. Las ejecuciones no varían la arquitectura: la variable experimental es la mezcla de datos, definida como pesos sobre una partición de 39 bloques de los pools Dolma 3 y Dolmino, junto con el número de épocas.

El conjunto experimental incluye 280 mezclas sobre las que se ajustan los modelos del artículo: 238 diseños muestreados, 3 baselines y 39 eliminaciones de un único bloque, además de diez repeticiones con semillas distintas de la mezcla proporcional. Toda la información de mezclas, épocas y resultados de evaluación reside en el dataset MARINER. No se documentan fases de RLHF, DPO ni instrucción fina, ni tampoco innovaciones de inferencia como decodificación especulativa.

## Capacidades
- Generación de texto autorregresiva básica como modelo causal preentrenado.
- Evaluación controlada de diseño de mezclas de datos y número de épocas para investigación.
- Ablación de datasets mediante las 39 variantes de eliminación de un único bloque.
- Análisis de sensibilidad a semillas mediante las diez repeticiones de la mezcla proporcional.
- Reproducción de los ajustes del artículo MARINER a partir de los checkpoints y el dataset.
- Soporte de carga directa en `transformers` indicando la subcarpeta del run.
- No se documentan capacidades de tool calling, uso de agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso
- Investigación en mezcla de datos: permite entrenar o analizar modelos que predicen el rendimiento en función de los pesos de mezcla y las épocas, usando los 290 checkpoints como puntos experimentales.
- Reproducibilidad de artículos: los checkpoints en fp32 y el fichero `runs.csv` con `observation_id`, tipo de diseño y flag de uso en los ajustes permiten replicar los resultados de MARINER con trazabilidad completa hacia W&B.
- Estudio del daño por repetición: las diez repeticiones de la mezcla proporcional con semillas distintas sirven para cuantificar la varianza y el efecto de entrenar durante más de una época sobre los mismos tokens.
- Ablaciones de dominios de datos: las 39 eliminaciones de un único bloque permiten estimar la contribución marginal de cada bloque de Dolma 3 y Dolmino sobre una arquitectura de 200 M parámetros, más económica que escalar a modelos grandes.
- Investigación académica sobre leyes de escalado de datos: un modelo de 201,1 M parámetros entrenado con 6 B de tokens es un punto asequible para contrastar leyes de escalado en el régimen multiépoca.
- Filtrado previo de mezclas candidatas: entrenar configuraciones de datos en 200 M para descartar combinaciones antes de invertir presupuesto en modelos de mayor tamaño.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: un checkpoint en fp32 de 201,1 M de parámetros ocupa aproximadamente 0,8 GB en pesos, más estado del optimizador si se entrena (varios GB con Adam). La inferencia cabe en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquiera con al menos 4 GB de VRAM para inferencia; A100, H100 o RTX 4090 resultan sobredimensionadas para un solo checkpoint, pero necesarias si se procesan varios runs en paralelo.
- Cabe en GPU consumer: sí, en tarjetas tipo GTX 1650 4 GB, RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: `transformers` es la vía documentada, con carga por subcarpeta (`subfolder="run_00002"`). No se documentan GGUF, vLLM, Ollama ni TGI para esta colección.
- Almacenamiento: el repositorio completo ocupa 233,4 GB, por lo que conviene descargar solo el run o los runs de interés en lugar del repo entero.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MARINER swarm Llama 200M/6B | 201,1 M | no disponible | 290 checkpoints de ablación de mezclas de datos | Apache 2.0 | Hugging Face |
| Pythia 160M | 160 M | 2048 tokens (dato de cultura general, no de la fuente) | Modelos de investigación con checkpoints intermedios | Apache 2.0 | Hugging Face |
| SmolLM2 135M | 135 M | 2048 tokens (dato de cultura general, no de la fuente) | Modelo pequeño de uso general con post-entrenamiento | Apache 2.0 | Hugging Face |
| Llama 3.2 1B | 1,2 B | 128k tokens (dato de cultura general, no de la fuente) | Modelo general con instrucción | Licencia Llama | Hugging Face |

Los datos de los modelos de comparación provienen de conocimiento general y no de la información proporcionada sobre este modelo; la comparativa es orientativa en tamaño y propósito, no en rendimiento medido.

## Limitaciones y advertencias
- No es un modelo destinado a usuario final: son checkpoints de preentrenamiento experimental sin ajuste por instrucciones ni alineación.
- No se han publicado resultados de benchmarks en la información disponible; no se pueden inferir capacidades concretas de razonamiento o generación.
- Longitud de contexto, idiomas y comportamiento multilingüe no están documentados.
- Riesgo de alucinación no evaluado en esta información; en modelos de esta escala la fidelidad factual es baja en general.
- El repositorio ocupa 233,4 GB, lo que exige descargar por subcarpeta o usar herramientas de descarga selectiva.
- La licencia Apache 2.0 permite uso comercial en principio, pero la naturaleza de investigación de los checkpoints los hace inadecuados para producción sin evaluación adicional.
- El número de descargas registrado es 0 y la información de la model card es escasa, por lo que conviene contrastar con el artículo y el dataset MARINER antes de usarlos.

## Enlaces
- Hugging Face: https://huggingface.co/Calvin-Xu/mariner-swarm-llama-200m-6b
- Artículo MARINER (arXiv:2612.28402): https://arxiv.org/abs/2612.28402
- Dataset MARINER: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
