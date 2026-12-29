# cnpcshangbo/qwen25-vl-3b-grpo-vehicle-counting

## Resumen

`cnpcshangbo/qwen25-vl-3b-grpo-vehicle-counting` es un adaptador LoRA entrenado mediante GRPO sobre el modelo base Qwen2.5-VL-3B-Instruct para una tarea muy concreta: contar vehículos en escenas sintéticas de tráfico vistas desde arriba, con un rango de entre 4 y 16 vehículos por imagen. El autor lo describe explícitamente como un artefacto de investigación de una ejecución exploratoria, no como un producto de conteo.

Su relevancia radica en que demuestra un caso realista de ajuste por refuerzo (RL) con recompensas parciales en un modelo de visión-lenguaje de tamaño reducido (3.000 millones de parámetros), y documenta con honestidad tanto las ganancias como los fallos del proceso. Sobre escenas sintéticas retenidas, la precisión exacta sube del 11,0 % del modelo base al 63,5 % del adaptador (MAE de 1,49 a 0,39), pero no hay transferencia a imágenes aéreas reales de VisDrone2019-DET, donde la precisión exacta se mantiene en el 11,5 %. El adaptador ocupa unos 0,1 GB y contiene 29,9 millones de parámetros entrenables sobre el modelo base congelado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2.5-VL-3B-Instruct, transformer multimodal con torre de visión congelada |
| Parametros totales | No disponible (adaptador LoRA con 29,9 millones de parámetros entrenables; el modelo base tiene 3.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el modelo base se entrenó en bf16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Qwen Research License (other), uso exclusivo para investigación no comercial |
| Formato de pesos | safetensors (adaptador PEFT); se requiere Qwen/Qwen2.5-VL-3B-Instruct como base |
| Configuracion LoRA | r=16, alpha=32, dropout=0, sobre proyecciones q/k/v/o/gate/up/down del modelo de lenguaje |
| Biblioteca | trl 1.20.0 (GRPOTrainer), peft |
| Tamano del repositorio | 0,1 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-3B-Instruct en bf16, con la torre de visión y los embeddings congelados. Solo se entrenan las proyecciones q/k/v/o/gate/up/down del modelo de lenguaje mediante LoRA (r=16, alpha=32, dropout=0), lo que da 29,9 millones de parámetros entrenables. El entrenamiento usa GRPO (Group Relative Policy Optimization) a través de TRL 1.20.0: 150 pasos de optimizador, 75 rondas de rollout, 8 prompts por ronda con tamaño de grupo 8 y 4.800 rollouts en total. Hiperparámetros: temperatura 1.0, epsilon de clipping 0.2, beta de KL 0.01, learning rate 2e-5 con warmup (el resto de detalles de scheduler no están en la información disponible).

Los datos son escenas sintéticas de carreteras multicarril vistas desde arriba a 512x512, generadas a partir de semillas con recuentos exactos por construcción y distribución uniforme de 4 a 16 vehículos (600 prompts de entrenamiento únicos). Las particiones de validación y prueba usan semillas disjuntas. El autor documenta fallos relevantes: la entropía colapsó de 0.33 a 0.037 a lo largo de la ejecución, el 58 % de los grupos de rollout acabaron con varianza de recompensa nula y la precisión en una partición de calibración (n=60) alcanzó su máximo en el paso 100 (70,0 %) y bajó al 60,0 % en el paso 150. Además, el sesgo cambió de infraestimación a sobreestimación: tras el entrenamiento hay 59 sobreestimaciones (+1 o +2) frente a 14 infraestimaciones, probablemente porque la recompensa otorgaba crédito parcial por errores de uno o dos vehículos.

## Capacidades

- Conteo de vehículos en escenas sintéticas cenitales de 4 a 16 vehículos, con una precisión exacta del 63,5 % sobre el conjunto retenido.
- Generación de respuestas estructuradas con la etiqueta `<answer>N</answer>` cuando el prompt la solicita (el autor indica que en la práctica ambos modelos responden directamente con la etiqueta y sin razonamiento visible).
- Tareas de vision-language heredadas del modelo base Qwen2.5-VL-3B-Instruct (descripción de imagen, preguntas y respuestas visuales, OCR en inglés), aunque el adaptador está especializado y no se han evaluado estas capacidades en la información disponible.
- Momento de inferencia con decodificación greedy: no se especifica configuración de muestreo ni soporte de tool calling.
- No dispone de soporte documentado de function calling ni de razonamiento multi-paso más allá de lo que herede del modelo base.

## Casos de uso

- Investigación sobre RL multimodal en modelos pequeños: sirve como referencia reproducible de cómo GRPO con recompensas parciales puede mejorar una tarea estrecha y cómo provoca colapso de entropía y sesgo; útil para diseñar experimentos de ajuste de recompensas.
- Evaluación de generación de datos sintéticos: permite estudiar si el ajuste sobre escenas cenitales generadas por semillas mejora el conteo en ese dominio concreto, como punto de partida para cerrar la brecha hacia imágenes reales.
- Estudio de transferencia de dominio en visión artificial: el contraste entre el 63,5 % en sintético y el 11,5 % en VisDrone2019-DET es un caso de análisis de por qué el RL no generaliza al dominio real.
- Prototipado de pipelines de conteo en escenarios de simulación: en entornos que generen escenas virtuales de tráfico (por ejemplo, simuladores de logística o de aforo en carreteras) el adaptador puede contar vehículos entre 4 y 16 por fotograma con MAE de 0,39.
- Análisis de recompensas y shaping en RL: el autor documenta que una recompensa con crédito parcial por errores ±1 condujo a sobreestimación; este adaptador permite comparar con una variante de recompensa exacta (que alcanzó el 68,5 % exacto en el conjunto retenido).
- Investigación sobre degradación de rendimiento en el rango fuera de entrenamiento: útil para estudiar por qué los modelos especializados pierden prestaciones cuando el conteo real se sale del intervalo aprendido (2,0 % de precisión exacta con 17-24 vehículos frente al 63,5 % en rango).

## Benchmarks y rendimiento

Resultados del autor con decodificación greedy, mismo prompt para base y adaptador. Las filas sintéticas se ejecutaron con 512x512 píxeles máximos y la fila de VisDrone con 1024x1024.

| Split | n | Base exacta | Adapter exacta | Base MAE | Adapter MAE |
|---|---|---|---|---|---|
| Sintético retenido, 4-16 vehículos | 200 | 11,0 % | 63,5 % | 1,49 | 0,39 |
| Sintético, 17-24 vehículos (fuera del rango de entrenamiento) | 100 | 6,0 % | 2,0 % | 2,21 | 2,24 |
| Sintético, 1-3 vehículos (fuera del rango de entrenamiento) | 100 | 93,0 % | 99,0 % | 0,07 | 0,01 |
| VisDrone2019-DET val, imágenes reales | 200 | 11,5 % | 11,5 % | 9,39 | 8,51 |

La ganancia en sintético equivale a +52,5 puntos porcentuales de precisión exacta (63,5 % son 127/200; intervalo de Wilson al 95 %: 56,6-69,9 %, frente a 7,4-16,1 % para el 11,0 % del modelo base). En VisDrone el adaptador mejora en la banda de 11-16 vehículos (17,0 % frente a 0,0 % exacto, n=47) y empeora en las bandas de 1-5 (30,3 % frente a 39,4 %), 17-24 y 25+ (0,0 % frente a 5,0 % en ambas). La distribución precisa por conteo real es no monótona tras el entrenamiento (por ejemplo, 12/12 exactos con 16 vehículos frente a 4/16 con 13 vehículos). Todos los resultados provienen de una única ejecución con una única semilla.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base Qwen2.5-VL-3B-Instruct: no se ha publicado una medición concreta en la información disponible; un modelo de 3.000 millones de parámetros en bf16 requiere del orden de 6-8 GB de VRAM, y el adaptador añade aproximadamente 0,1 GB de pesos (29,9 millones de parámetros).
- En cuantización de 4 bits el modelo base cabría en GPUs de consumo de gama media-alta, pero no se documentan pesos cuantizados en este repositorio.
- GPU recomendadas: no disponibles en la información proporcionada. El entrenamiento se realizó con el modelo base en bf16 y la torre de visión congelada, pero no se especifica el hardware empleado.
- Cabe en GPU de consumo: no se confirma en la información disponible; depende del modelo base y de la cuantización elegida.
- Opciones de despliegue: el adaptador es PEFT y requiere cargar el modelo base con la biblioteca `peft`/`transformers`. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión exacta (sintético 4-16) | MAE (sintético) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| qwen25-vl-3b-grpo-vehicle-counting (adaptador) | 29,9 M entrenables sobre base de 3.000 M | No disponible | 63,5 % | 0,39 | Qwen Research (no comercial) | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-VL-3B-Instruct (base) | 3.000 M | No disponible | 11,0 % | 1,49 | Qwen Research (no comercial) | Hugging Face |
| Alternativas de conteo de vehículos de visión-lenguaje | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada otros adaptadores o modelos comparables de conteo de vehículos con los que establecer una comparación adicional.

## Limitaciones y advertencias

- Uso exclusivamente para investigación no comercial: el adaptador deriva de Qwen2.5-VL-3B-Instruct bajo Qwen Research License, por lo que hereda esa restricción; no se permite su uso comercial.
- No transferencia a imágenes reales: en VisDrone2019-DET la precisión exacta no cambia (11,5 % ambos) y la MAE solo baja de 9,39 a 8,51; el autor advierte explícitamente de no usarlo para contar vehículos en imágenes aéreas o de dron reales.
- Sin mejora fuera del rango de entrenamiento: con 17-24 vehículos la precisión exacta cae al 2,0 % frente al 6,0 % del modelo base; con 1-3 vehículos mejora (99,0 % frente a 93,0 %) pero el modelo base ya era muy preciso en ese rango.
- Colapso de entropía y varianza de recompensa nula en el 58 % de los grupos de rollout, lo que supone que la mayoría de los grupos no generaron gradiente de recompensa al final del entrenamiento.
- Sesgo de sobreestimación tras el entrenamiento: 59 sobreestimaciones frente a 14 infraestimaciones en 200 escenas retenidas, atribuido al crédito parcial de la recompensa.
- Comportamiento no monótono por conteo real tras el ajuste, lo que sugiere un ajuste parcial a la distribución de conteos además de la mejora en el conteo.
- Resultados de una sola ejecución con una sola semilla: los porcentajes exactos no deben interpretarse como propiedades estables.
- El código de entrenamiento, el generador de escenas y el documento de preregistro no están publicados, por lo que los resultados no son reproducibles solo con este repositorio.
- Los pesos son un adaptador que requiere el modelo base; no se ha aportado una conversión a GGUF ni una versión cuantizada.
- Riesgo de alucinación en conteo y en respuestas abiertas no evaluado en la información disponible; la etiqueta `<answer>N</answer>` puede devolverse sin razonamiento visible aunque el prompt lo pida.

## Enlaces

- Hugging Face: https://huggingface.co/cnpcshangbo/qwen25-vl-3b-grpo-vehicle-counting
- Modelo base Qwen2.5-VL-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct/blob/main/LICENSE
- Dataset VisDrone: https://github.com/VisDrone/VisDrone-Dataset/
- Imagen de ejemplo del autor: example-scene.png (referenciada en la model card del repositorio)
