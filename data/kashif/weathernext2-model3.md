# kashif/weathernext2-model3

## Resumen

WeatherNext 2 (model3) es un modelo global de predicción meteorológica a medio plazo desarrollado por Google DeepMind y Google Research. Cada pasada hacia delante avanza el estado de la atmósfera 6 horas sobre una rejilla de 0,25° de latitud/longitud, prediciendo 13 niveles de presión de temperatura, geopotencial, viento y humedad, junto con campos de superficie, precipitación, vientos a 100 m y un conjunto de diagnósticos de ciclones tropicales.

El modelo se enmarca en la familia WeatherNext 2 y se distribuye como un *Functional Generative Network* (FGN): en lugar de inyectar ruido en la entrada o ejecutar un muestreador de difusión, extrae un único vector de ruido de 32 dimensiones por miembro del ensemble y lo usa para modular la escala y el desplazamiento de cada capa de normalización. Una extracción produce una predicción autoconsistente y un ensemble es simplemente varias extracciones, que aquí se corresponden con la dimensión de batch.

Este repositorio concreto sirve el entrenamiento número 3 (`model3`) de los cuatro checkpoints entrenados de forma independiente (model1 a model4), con datos hasta 2024 y ajuste fino para inicialización desde análisis operativos ECMWF HRES. Con 215,4 millones de parámetros y un grafo de 40.962 nodos de malla, es relevante porque ofrece predicción probabilística global de código abierto con licencia CC-BY-4.0, algo poco habitual en modelos meteorológicos de este calibre.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Functional Generative Network (FGN) sobre grafo neuronal (graph-neural-network), rejilla global 0,25° |
| Parámetros totales | 215.424.547 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje); ventana de 2 marcos temporales de análisis HRES separados 6 horas |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo no lingüístico) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

WeatherNext 2 es una red generativa funcional que opera sobre una malla esférica de 40.962 nodos que representa la atmósfera global a resolución de 0,25° (rejilla de 721×1440). A diferencia de los modelos de difusión, no inyecta un campo de ruido en la entrada ni ejecuta un muestreador iterativo: extrae un vector de ruido de 32 dimensiones por miembro y lo utiliza para modular la escala y el desplazamiento de todas las capas de normalización de la red. Esto permite generar ensembles de forma eficiente, donde cada miembro es una fila del batch.

El checkpoint `model3` se entrenó con datos hasta 2024 y se ajustó finamente para la inicialización desde análisis operativos ECMWF HRES. Requiere dos marcos cronológicos de análisis HRES separados 6 horas, con latitud ascendente, los niveles de presión del checkpoint y todos los campos de entrada configurados, incluidos los campos estáticos. El modelo predice campos normalizados; el `WeatherNext2FeatureExtractor` gestiona la normalización, los forzamientos de reloj y la conversión de vuelta a unidades físicas. Este checkpoint requiere además entradas de viento a 100 m, ausentes en los conjuntos de datos de muestra publicados. El despliegue requiere Transformers 5.26.0 o superior.

## Capacidades

- Predicción meteorológica global a medio plazo con paso temporal de 6 horas sobre rejilla de 0,25°.
- Predicción de 13 niveles de presión de temperatura, geopotencial, viento y humedad.
- Predicción de campos de superficie, precipitación y vientos a 100 m.
- Diagnósticos de ciclones tropicales.
- Generación de ensembles mediante ruido: `generate(num_members=8)` repite cada condición inicial y ejecuta los miembros por el eje de batch.
- Despliegue autorregresivo multi-paso: `generate(num_steps=20)` cubre 5 días con muestreo de ruido fresco en cada paso de 6 horas.
- Ensemble multi-modelo: combinación de extracciones independientes de los cuatro checkpoints (model1, model2, model3, model4).
- No soporta tool calling, agentes ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Predicción operativa a medio plazo: el modelo genera pronósticos globales a 5 días con `num_steps=20`, adecuado para centros meteorológicos que necesitan cobertura global sin depender de modelos numéricos tradicionales.
- Predicción probabilística de fenómenos extremos: el ensemble de ruido (`num_members=8` o superior) permite estimar la incertidumbre en precipitación y vientos a 100 m, útil para alertas tempranas.
- Análisis de ciclones tropicales: los diagnósticos específicos de ciclones permiten seguir trayectorias e intensidad en un entorno probabilístico.
- Investigación climática y de atribución: la licencia CC-BY-4.0 y los pesos abiertos permiten reproducir experimentos y comparar con modelos físicos.
- Generación de ensembles multi-modelo: combinando model1 a model4 se obtiene un ensemble más robusto que un único entrenamiento, útil para asimilación y verificación.
- Docencia y formación: el ejemplo de la model card con `WeatherNext2FeatureExtractor` y `WeatherNext2ForWeatherForecasting` permite montar prácticas reproducibles sobre predicción global.
- Evaluación comparativa de modelos meteorológicos: al ser un checkpoint independiente, sirve para estudios de sensibilidad entre los cuatro entrenamientos de la familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 215,4 M de parámetros; en precisión completa (fp32) ocupa aproximadamente 0,86 GB, y en fp16/bf16 alrededor de 0,43 GB, más memoria para estados intermedios de la malla de 40.962 nodos. El tamaño del repo es de 2,2 GB.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM debería poder ejecutar una pasada; para ensembles grandes y despliegues autorregresivos de 20 pasos conviene una A100, H100 o RTX 4090 para throughput.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, siempre que se gestione el batch de miembros.
- Opciones de despliegue: transformers (>= 5.26.0) con `device_map="auto"`, torch y accelerate; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeatherNext2 model3 | 215,4 M | 0,25° (721×1440) | 2 marcos HRES separados 6 h | CC-BY-4.0 | Hugging Face |
| WeatherNext2 (model1, por defecto) | 183,8 M | 0,25° (721×1440) | 2 marcos HRES separados 6 h | CC-BY-4.0 | Hugging Face |
| WeatherNextCyclones | 183,8 M | 0,25° (721×1440) | 2 marcos HRES separados 6 h | CC-BY-4.0 | Hugging Face |
| WeatherNext2 model2 / model4 | No disponible | 0,25° | No disponible | CC-BY-4.0 | Hugging Face |

## Limitaciones y advertencias

- El checkpoint requiere entradas de viento a 100 m que no están presentes en los conjuntos de datos de muestra publicados, lo que complica la reproducción directa del ejemplo.
- Requiere Transformers 5.26.0 o superior; versiones anteriores no cargarán el modelo.
- El ruido lo muestrea el procesador, no el forward del modelo; pasar un segundo argumento `noise` o repetir la máscara sobre los miembros del ensemble provoca errores.
- En `generate()`, `seconds_since_epoch` debe ser el tiempo válido del primer pronóstico, no el del último marco de condicionamiento.
- El modelo predice campos normalizados; es imprescindible usar `WeatherNext2FeatureExtractor` para volver a unidades físicas.
- Al ser un modelo meteorológico, no dispone de capacidades de lenguaje, tool calling ni agentes; no debe evaluarse con benchmarks de NLP.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe incertidumbre en las predicciones que debe cuantificarse con ensembles.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia CC-BY-4.0: permite uso comercial con atribución; conviene revisar los términos completos antes de producción.
- La información de benchmarks y latencia no está publicada, lo que limita la comparación objetiva con modelos numéricos tradicionales.

## Enlaces

- Hugging Face: https://huggingface.co/kashif/weathernext2-model3
- Repositorio base WeatherNext2: https://huggingface.co/weathernext-community/weathernext2
- WeatherNextCyclones: https://huggingface.co/weathernext-community/weathernext-cyclones
- WeatherNext2 model2: https://huggingface.co/weathernext-community/weathernext2-model2
- WeatherNext2 model4: https://huggingface.co/weathernext-community/weathernext2-model4
- Demo oficial: https://github.com/google-deepmind/weathernext/blob/main/docs/weathernext2/wn2_demo.ipynb
- Documentación del modelo en Transformers: https://huggingface.co/docs/transformers/main/en/model_doc/weathernext2
- Paper (arXiv:2506.10772): https://arxiv.org/abs/2506.10772
