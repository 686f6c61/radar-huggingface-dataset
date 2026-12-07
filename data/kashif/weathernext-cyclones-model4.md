# kashif/weathernext-cyclones-model4

## Resumen

WeatherNext Cyclones (model4) es la variante especializada en ciclones tropicales de WeatherNext 2, el sistema de predicción meteorológica desarrollado por Google DeepMind. Este checkpoint concreto es el que se ejecutó de forma operativa durante la temporada de huracanes del Atlántico de 2025 (denominado públicamente FNV3, y GDMI en la versión postprocesada del NHC). El modelo avanza el estado de la atmósfera en pasos de 6 horas sobre una rejilla de 0,25° de latitud/longitud, prediciendo 13 niveles de presión de temperatura, geopotencial, viento y humedad, además de campos de superficie, precipitación y 17 diagnósticos de ciclón tropical.

Técnicamente es una Functional Generative Network (FGN): en lugar de inyectar ruido en la entrada o ejecutar un muestreador de difusión, el modelo extrae un único vector de ruido de 32 dimensiones por miembro del ensemble y lo usa para modular la escala y el desplazamiento de todas las capas de normalización. Una extracción produce una predicción autoconsistente, y un ensemble es simplemente varias extracciones, lo que en la práctica se reduce a la dimensión de batch. La arquitectura es idéntica a WeatherNext 2; ambos difieren solo en sus ejecuciones de entrenamiento y en que WeatherNext 2 predice además vientos a 100 m.

El modelo tiene 215,4 millones de parámetros y un tamaño de repositorio de 4,0 GB. Es relevante para investigadores y equipos de meteorología que necesitan evaluar predicciones de ciclones tropicales con ensembles probabilísticos, con la posibilidad de elegir revisiones entrenadas hasta distintos años (2022, 2023, 2024) para validar sobre años no vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Functional Generative Network (FGN) sobre arquitectura identica a WeatherNext2; grafo neuronal (graph-neural-network) segun tags |
| Parametros totales | 215.419.937 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de dos fotogramas HRES separados 6 horas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de prediccion numerica, no linguistico) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |
| Rejilla espacial | 0,25° latitud/longitud (721 x 1440) |
| Paso temporal | 6 horas por pase hacia delante |
| Niveles de presion | 13 |
| Miembros de ensemble | configurable (por defecto 8 en ejemplos) |
| Dimension del vector de ruido | 32 |
| Version de Transformers requerida | >= 5.26.0 |

## Arquitectura y entrenamiento

El modelo es una Functional Generative Network (FGN). A diferencia de los modelos generativos que inyectan un campo de ruido en la entrada o ejecutan un muestreador de difusión iterativo, la FGN extrae un vector de ruido de 32 dimensiones por miembro y lo utiliza para modular la escala y el desplazamiento de cada capa de normalización de la red. Esto permite que una sola extracción genere una predicción autoconsistente y que un ensemble se obtenga simplemente incrementando la dimensión de batch, sin necesidad de un proceso de muestreo separado. La arquitectura subyacente es idéntica a la de WeatherNext 2, con la diferencia de que WeatherNext Cyclones no predice vientos a 100 m.

El modelo se entrena con datos hasta un año de corte determinado, y el repositorio ofrece tres revisiones: `main` (entrenada hasta 2024, operativa en la temporada 2025), `<2024` (entrenada hasta 2023, reproduce los resultados de 2024 del paper) y `<2023` (entrenada hasta 2022, reproduce los resultados de 2023 del paper). Esto permite evaluar sobre años que el modelo no ha visto. La model card no detalla el número de tokens ni la composición exacta del dataset de entrenamiento, ni si se emplearon técnicas de RLHF o DPO (no aplicables en este dominio). El paper asociado es arXiv:2506.10772.

## Capacidades

- Predicción meteorológica determinista y probabilística: un pase hacia delante avanza el estado de la atmósfera 6 horas.
- Predicción de 13 niveles de presión de temperatura, geopotencial, viento y humedad.
- Predicción de campos de superficie y precipitación.
- Predicción de 17 diagnósticos de ciclón tropical: existencia, velocidad del viento, radios de vientos de 34/50/64 nudos por cuadrante, radio de viento máximo y presión central.
- Generación de ensembles mediante ruido: cada miembro recibe un vector de ruido independiente, compartiendo pesos.
- Rollout autorregresivo: `generate()` prepara las entradas, avanza cada miembro con su propio estado predicho y muestrea ruido nuevo en cada paso de 6 horas (por ejemplo, 20 pasos = 5 días).
- Soporte de múltiples condiciones iniciales y ensembles multimodelo (los cuatro checkpoints entrenados de forma independiente).
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso en el sentido de LLM.
- Capacidades multilingües: no aplica.

## Casos de uso

- Predicción operativa de trayectoria e intensidad de ciclones tropicales: el modelo genera diagnósticos de existencia, velocidad del viento, radios de vientos por cuadrante y presión central en cada paso de 6 horas, lo que permite alimentar sistemas de alerta temprana con ensembles probabilísticos.
- Evaluación retrospectiva de temporadas de huracanes: usando las revisiones `<2024` y `<2023`, un investigador puede validar el modelo sobre años no vistos (2023 y 2022 respectivamente) y comparar con los resultados publicados en el paper.
- Generación de ensembles probabilísticos para análisis de incertidumbre: con `num_members=8` o superior, se obtienen múltiples predicciones autoconsistentes que permiten estimar la dispersión de la trayectoria y la intensidad del ciclón.
- Rollout de pronóstico a medio plazo: `generate(num_steps=20)` produce 5 días de predicción autorregresiva, útil para estudiar la evolución de un sistema tropical más allá de las 24-48 horas.
- Investigación en modelos generativos funcionales aplicados a ciencias de la Tierra: la FGN con modulación de capas de normalización por ruido es un caso de estudio para quien investigue alternativas a la difusión en predicción meteorológica.
- Integración en pipelines de investigación con Transformers: al ser compatible con la librería `transformers` (>= 5.26.0) y usar safetensors, se puede cargar con `from_pretrained`, usar `device_map="auto"` y ejecutar en GPU de forma estándar.
- Comparación multimodelo: los cuatro checkpoints independientes permiten construir ensembles multimodelo para estudiar la diversidad entre ejecuciones de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 215,4 millones de parámetros. En fp32 (4 bytes por parámetro) serían aproximadamente 0,86 GB solo de pesos; en fp16/bf16, unos 0,43 GB. A esto hay que sumar el estado de la rejilla (721 x 1440 x 13 niveles x varios campos) y el batch del ensemble, que puede incrementar la memoria de forma significativa. No se dispone de cifras oficiales de VRAM.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño de parámetros, cualquier GPU consumer moderna (RTX 3060 en adelante) debería poder alojar los pesos; la limitación real vendrá del tamaño de las activaciones y del batch del ensemble.
- Cabe en GPU consumer: probablemente sí por tamaño de pesos, pero no confirmado para ensembles grandes o rollouts largos.
- Opciones de despliegue: la model card solo documenta el uso mediante `transformers` (>= 5.26.0) con `torch` y `accelerate`, y `device_map="auto"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / rejilla | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeatherNext Cyclones model4 | 215,4 M | 0,25°, paso de 6 h | Ciclones tropicales (17 diagnosticos) | cc-by-4.0 | Hugging Face (kashif/weathernext-cyclones-model4) |
| WeatherNext 2 | no disponible | 0,25°, paso de 6 h | Prediccion general + vientos a 100 m | no disponible | Hugging Face (weathernext-community/weathernext2) |
| WeatherNext Cyclones (otras revisiones) | 215,4 M | 0,25°, paso de 6 h | Ciclones tropicales, entrenadas hasta 2022/2023 | cc-by-4.0 | Mismo repo, revisiones `<2023` y `<2024` |

La comparativa con modelos de otras familias (por ejemplo, GraphCast o Pangu-Weather) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Los diagnósticos de ciclón son campos en rejilla, no trayectorias: la extracción de trayectorias sigue siendo un paso separado en el repositorio original.
- El modelo requiere Transformers 5.26.0 o superior; versiones anteriores no son compatibles.
- La entrada debe prepararse con dos fotogramas HRES cronológicos separados 6 horas, con latitud ascendente, los niveles de presión del checkpoint y todos los campos de entrada configurados, incluidos los estáticos. Un error en la preparación invalida la predicción.
- El ruido lo muestrea el procesador, no el pase hacia delante del modelo; no se debe pasar un segundo argumento `noise` ni repetir la máscara de atención sobre los miembros del ensemble.
- `seconds_since_epoch` debe ser el tiempo válido del primer pronóstico, no el del último fotograma de condicionamiento.
- Las revisiones están entrenadas hasta años de corte distintos; usar la revisión `main` para evaluar sobre 2024 o 2025 constituiría fuga de datos.
- No se dispone de información sobre sesgos, riesgo de alucinación en el sentido de LLM, ni limitaciones idiomáticas (no aplica).
- Licencia cc-by-4.0: permite uso comercial con atribución, pero conviene verificar los términos completos antes de un despliegue en producción.
- No hay datos publicados de benchmarks en la información disponible, por lo que no se puede confirmar su rendimiento relativo frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/kashif/weathernext-cyclones-model4
- WeatherNext 2 (modelo base): https://huggingface.co/weathernext-community/weathernext2
- Paper: https://arxiv.org/abs/2506.10772
- Documentación del modelo en Transformers: https://huggingface.co/docs/transformers/main/en/model_doc/weathernext2
- Demo oficial: https://github.com/google-deepmind/weathernext/blob/main/docs/weathernext2/wn2_demo.ipynb
- Repositorio GitHub: https://github.com/google-deepmind/weathernext
