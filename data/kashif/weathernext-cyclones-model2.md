# kashif/weathernext-cyclones-model2

## Resumen

WeatherNext Cyclones (model2) es la variante especializada en ciclones tropicales de WeatherNext 2, el sistema de predicción meteorológica desarrollado por Google DeepMind. El modelo ejecutó predicciones en vivo durante la temporada de huracanes del Atlántico de 2025 (denominado públicamente FNV3, y GDMI en la versión postprocesada del NHC). Un pase hacia delante avanza el estado de la atmósfera 6 horas sobre una rejilla de 0,25° de latitud/longitud.

Técnicamente es una Functional Generative Network (FGN): en lugar de inyectar un campo de ruido en la entrada o ejecutar un muestreador de difusión, el modelo extrae un único vector de ruido de 32 dimensiones por miembro del ensemble y lo usa para modular la escala y el desplazamiento de cada capa de normalización. Una extracción produce una predicción autoconsistente, y un ensemble es simplemente varias extracciones alineadas con la dimensión de batch. La arquitectura es idéntica a WeatherNext2; solo difieren en el entrenamiento y en que WeatherNext 2 predice además vientos a 100 m.

El modelo cuenta con 215.419.937 parámetros y predice 13 niveles de presión de temperatura, geopotencial, viento y humedad, campos de superficie, precipitación y 17 diagnósticos de ciclón tropical. Es relevante porque traslada la predicción de ciclones a un modelo generativo operativo con ensembles nativos, sin necesidad de muestreadores iterativos costosos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Functional Generative Network (FGN), grafo neuronal (graph-neural-network) sobre rejilla 0,25° |
| Parámetros totales | 215.419.937 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana temporal de 2 marcos HRES separados 6 h; rollout autorregresivo configurable) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo numérico, no lingüístico) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una Functional Generative Network que opera sobre una rejilla latitud/longitud de 0,25° (721 × 1440 puntos). La generación estocástica se logra modulando la escala y el offset de todas las capas de normalización con un vector de ruido de 32 dimensiones por miembro, en lugar de usar difusión o inyección de ruido en la entrada. Esto permite que un ensemble se genere repitiendo la condición inicial a lo largo del eje de batch, con pesos compartidos y ruido independiente por miembro.

El repositorio sirve la ejecución de entrenamiento 2 (`model2`). Existen tres revisiones entrenadas con distintos cortes temporales: `main` (entrenada hasta 2024, operativa en la temporada 2025), `<2024` (hasta 2023, reproduce los resultados de 2024 del paper) y `<2023` (hasta 2022, reproduce los resultados de 2023). El modelo predice campos normalizados y requiere `WeatherNext2FeatureExtractor` para normalización, forzamientos de reloj y conversión a unidades físicas. Necesita Transformers 5.26.0 o superior. La arquitectura es idéntica a WeatherNext2, salvo que esta última predice además vientos a 100 m. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Predicción meteorológica determinista y por ensembles a 6 horas por paso sobre rejilla global de 0,25°.
- Predicción de 13 niveles de presión de temperatura, geopotencial, viento y humedad.
- Predicción de campos de superficie y precipitación.
- Predicción de 17 diagnósticos de ciclón tropical: existencia, velocidad del viento, radios de vientos de 34/50/64 nudos por cuadrante, radio de viento máximo y presión central.
- Generación de ensembles nativos mediante ruido independiente por miembro (dimensión de batch).
- Rollout autorregresivo multi-paso con `generate()`, muestreando ruido nuevo en cada paso de 6 horas.
- Ensembles multimodelo combinando los cuatro checkpoints entrenados de forma independiente.
- No soporta tool calling, agentes ni capacidades multilingües: es un modelo numérico de predicción, no un modelo de lenguaje.

## Casos de uso

- Predicción operativa de trayectoria e intensidad de ciclones tropicales: el modelo genera diagnósticos de existencia, viento máximo, radios de vientos y presión central por cuadrante, adecuados para alimentar sistemas de alerta temprana.
- Generación de ensembles probabilísticos de ciclones: con `num_members=8` o más, se obtiene una distribución de escenarios de intensidad y estructura del ciclón sin coste de muestreador iterativo, útil para estimar incertidumbre en la trayectoria.
- Evaluación retrospectiva de modelos: las revisiones `<2024` y `<2023` permiten evaluar sobre años no vistos y reproducir los resultados del paper de referencia.
- Predicción a medio plazo (5 días) mediante rollout autorregresivo de 20 pasos, útil para planificación de respuesta ante desastres.
- Investigación en meteorología generativa: la FGN con modulación de normalización por ruido es un caso de estudio para métodos generativos eficientes en dominios físicos.
- Alimentación de pipelines de asimilación y postprocesado: los campos normalizados y su conversión a unidades físicas vía `WeatherNext2FeatureExtractor` permiten integrar las salidas en sistemas existentes de análisis meteorológico.
- Comparación multimodelo: combinando los cuatro checkpoints independientes se construye un ensemble multimodelo para robustez frente a errores sistemáticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 215,4 M de parámetros, los pesos en fp32 ocupan aproximadamente 0,86 GB, y el repositorio completo pesa 4,0 GB (incluye múltiples revisiones).
- GPU recomendadas: no especificadas en la información disponible; el ejemplo de la model card usa `device_map="auto"`, por lo que cabe en GPUs de consumo con memoria suficiente para la rejilla 721 × 1440 y los ensembles.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de parámetros; no se confirma un modelo concreto.
- Opciones de despliegue: librería `transformers` (>= 5.26.0) con `torch` y `accelerate`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| WeatherNext Cyclones (model2) | 215,4 M | 2 marcos HRES a 6 h; rollout configurable | cc-by-4.0 | Hugging Face (kashif/weathernext-cyclones-model2) |
| WeatherNext2 | no disponible | misma arquitectura | no disponible | Hugging Face (weathernext-community/weathernext2) |
| Otros modelos de predicción de ciclones | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoría no está disponible en la información proporcionada; el único comparable documentado es WeatherNext2, del que difiere en entrenamiento y en la predicción adicional de vientos a 100 m.

## Limitaciones y advertencias

- Las salidas de ciclón son diagnósticos en rejilla, no trayectorias; la extracción de trayectorias sigue siendo un paso separado en el repositorio original.
- El modelo predice campos normalizados; usar sin `WeatherNext2FeatureExtractor` produce resultados incorrectos.
- Requiere Transformers 5.26.0 o superior; versiones anteriores no son compatibles.
- El ruido lo muestrea el procesador, no el forward del modelo; pasar un segundo argumento `noise` o repetir la máscara por miembro provoca errores.
- `seconds_since_epoch` debe ser el tiempo válido de la primera predicción, no el último marco de condicionamiento.
- Las revisiones están entrenadas con cortes temporales distintos; usar la revisión equivocada invalida la evaluación sobre años no vistos.
- No se documentan sesgos, tasas de alucinación ni limitaciones idiomáticas por tratarse de un modelo numérico; no aplica el concepto de alucinación en el sentido lingüístico.
- Licencia cc-by-4.0: permite uso comercial con atribución; verificar los términos exactos antes de producción.
- No se especifican requisitos de hardware ni latencias, lo que dificulta la planificación de capacidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/kashif/weathernext-cyclones-model2
- WeatherNext2 (arquitectura de referencia): https://huggingface.co/weathernext-community/weathernext2
- Documentación del modelo en Transformers: https://huggingface.co/docs/transformers/main/en/model_doc/weathernext2
- Demo oficial: https://github.com/google-deepmind/weathernext/blob/main/docs/weathernext2/wn2_demo.ipynb
- Paper de referencia: arxiv:2506.10772
