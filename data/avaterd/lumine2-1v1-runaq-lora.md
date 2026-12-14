# Avaterd/lumine2-1v1-runAQ-lora

## Resumen

Lumine2 1v1 mid-lane, run AQ es un adaptador LoRA de rango 64 y alpha 64 desarrollado por el usuario Avaterd sobre el modelo base LumineResearch/Lumine2, un modelo de lenguaje orientado a agentes de juego. El adaptador se ha entrenado durante 4.000 pasos sobre secuencias de fotogramas de partidas 1v1 en la línea central con el campeón Ezreal en League of Legends, con etiquetas de la habilidad Q corregidas. Su propósito es especializar al modelo base en la toma de decisiones y la puntería dentro de un entorno de juego concreto, en el marco de la competición White Circle Halo.

El resultado declarado por el autor es una precisión de tokens de acción del 82,56% en evaluación con teacher forcing sobre un conjunto reservado, frente al 69,53% del modelo base, y una mediana de error de apuntado de la Q de 71 píxeles frente a 179 píxeles del modelo sin adaptar. Se trata, por tanto, de un artefacto muy específico de competición, no de un modelo de propósito general: hereda la arquitectura y el formato de acciones de Lumine2 y solo añade la especialización de comportamiento.

El repositorio ocupa 0,6 GB y contiene únicamente los pesos del adaptador en formato safetensors para la librería PEFT. La licencia es Apache-2.0, la misma que el modelo base. No se han publicado datos sobre idiomas soportados, pipeline de inferencia ni resultados de benchmarks estándar de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo de lenguaje de LumineResearch/Lumine2; rango 64, alpha 64 |
| Parametros totales | no disponible (el adaptador ocupa 0,6 GB; los parametros del modelo base no se detallan en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 con alpha 64 aplicado sobre el modelo de lenguaje de Lumine2. No se especifica sobre qué módulos lineales se insertan las matrices de bajo rango ni si el adaptador cubre todas las capas del transformer. El modelo base Lumine2 es un modelo de lenguaje para agentes de juego que define un formato de acciones, una plantilla de chat y un system prompt propios, que este adaptador reutiliza sin modificaciones.

El entrenamiento consistió en 4.000 pasos sobre fotogramas de partidas 1v1 en la línea central con Ezreal, con etiquetas de la habilidad Q corregidas respecto a las originales. No se documentan el tamaño del dataset, la composición exacta de las secuencias, la tasa de aprendizaje, el tamaño de lote ni si hubo fases de ajuste adicionales como RLHF o DPO. La única métrica de validación publicada es la precisión de tokens de acción en teacher forcing sobre un conjunto reservado (82,56%) y la mediana del error de apuntado de la Q (71 px).

## Capacidades

- Predicción de acciones de juego en partidas 1v1 de League of Legends en la línea central, en el formato de acciones definido por Lumine2.
- Apuntado de la habilidad Q con una mediana de error de 71 píxeles sobre el conjunto de evaluación reservado.
- Generación de secuencias de acción multi-paso condicionadas por fotogramas del juego, heredando la interfaz de agente del modelo base.
- Uso de la plantilla de chat y el system prompt de Lumine2, lo que permite integrarlo en el mismo pipeline que el modelo base.
- Capacidades de lenguaje general: no evaluadas ni documentadas para este adaptador; se heredan del modelo base en la medida en que el LoRA no las degrade, algo que no se ha medido.
- Soporte de tool calling, agentes genéricos, visión, audio o modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Agente de juego en entornos 1v1 de League of Legends: el adaptador se carga sobre Lumine2 y se usa para predecir la siguiente acción a partir del fotograma actual, con la ventaja de que el apuntado de la Q mejora de forma medible respecto al modelo base (71 px frente a 179 px de mediana).
- Evaluación comparativa de técnicas de ajuste fino en agentes de juego: sirve como referencia reproducible de un LoRA de rango 64 entrenado 4.000 pasos sobre un subconjunto acotado de partidas, útil para estudiar la relación entre pasos de entrenamiento y precisión de acción.
- Investigación en corrección de etiquetas: el autor documenta la corrección de las etiquetas de Q, lo que convierte al adaptador en un caso de estudio sobre cómo la calidad de las etiquetas afecta a la precisión de apuntado en agentes entrenados por imitación.
- Reproducción de la competición White Circle Halo: el adaptador está etiquetado explícitamente para esa competición, por lo que sirve para replicar o auditar los resultados presentados en ella.
- Base para ajustes posteriores: al ser un adaptador PEFT independiente, puede combinarse o sustituirse por otros LoRA sobre el mismo modelo base para experimentar con distintos campeones, carriles o regímenes de entrenamiento.
- Docencia y demostraciones de agentes visuales en videojuegos: permite mostrar en un entorno controlado cómo un modelo de lenguaje con adaptador de bajo rango toma decisiones a partir de representaciones de fotogramas, sin necesidad de reentrenar el modelo completo.

## Benchmarks y rendimiento

| Metrica | Este adaptador (run AQ) | Lumine2 base |
|---|---|---|
| Precisión de tokens de acción (teacher forcing, conjunto reservado) | 82,56% | 69,53% |
| Mediana del error de apuntado de Q | 71 px | 179 px |

No se han publicado resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,6 GB en safetensors; el requisito real de VRAM lo determina el modelo base Lumine2, cuyas dimensiones no se detallan en la información proporcionada.
- GPU recomendadas: no disponible para el modelo base; para el adaptador en sí, cualquier GPU con memoria suficiente para cargar Lumine2 junto con 0,6 GB adicionales.
- Compatibilidad con GPU de consumo: no disponible, a falta de datos sobre el tamaño del modelo base.
- Opciones de despliegue: carga mediante la librería PEFT sobre Lumine2; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia |
|---|---|---|---|---|---|
| Lumine2 1v1 mid-lane run AQ (este) | LoRA rango 64 sobre Lumine2 | no disponible | no disponible | 82,56% precisión de acción; 71 px de error de Q | apache-2.0 |
| LumineResearch/Lumine2 | Modelo base de agente de juego | no disponible | no disponible | 69,53% precisión de acción; 179 px de error de Q | apache-2.0 |
| Otros adaptadores de la competición White Circle Halo | LoRA sobre Lumine2 | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de otros autores en la misma categoría (agentes de juego para League of Legends) en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente para 1v1 en la línea central con Ezreal; su comportamiento fuera de ese escenario no está evaluado y probablemente degrade respecto al modelo base.
- Las métricas publicadas (82,56% de precisión de acción, 71 px de error de Q) se obtuvieron con teacher forcing sobre un conjunto reservado; no reflejan el rendimiento en partidas completas con errores acumulados.
- No se documentan sesgos conocidos, pero al derivar de un modelo de lenguaje entrenado con datos de juego, puede reproducir sesgos presentes en el modelo base y en el dataset de fotogramas.
- Riesgo de alucinación: no evaluado para este adaptador; en un agente de juego se traduce en acciones inválidas o fuera de distribución, no en texto inventado.
- No se especifican los idiomas soportados; la interfaz de chat y system prompt heredados de Lumine2 están en inglés según la model card.
- Uso comercial: la licencia Apache-2.0 lo permite, pero League of Legends es una marca de Riot Games y el modelo no está respaldado por Riot; el uso en productos comerciales relacionados con el juego requiere revisión legal independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día; no hay evidencia de validación por terceros.
- No se documentan el tamaño del dataset de entrenamiento ni la metodología de corrección de etiquetas, lo que limita la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Avaterd/lumine2-1v1-runAQ-lora
- Modelo base Lumine2: https://huggingface.co/LumineResearch/Lumine2
