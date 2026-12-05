# kashif/weathernext2-mini

## Resumen

WeatherNext 2 Mini es la variante ligera de WeatherNext Cyclones, el sistema de predicción meteorológica desarrollado por Google DeepMind. Frente a los modelos completos a 0,25° de resolución, esta versión trabaja a 1° de resolución y reduce anchura y profundidad de la red, lo que permite ejecutarla en máquinas que no pueden alojar el modelo completo. Predice las mismas magnitudes que WeatherNext Cyclones: temperatura, geopotencial, viento y humedad en 13 niveles de presión, campos de superficie, precipitación y 17 diagnósticos de ciclones tropicales, aunque no los vientos a 100 m que añade WeatherNext 2.

Técnicamente no es un transformer generativo de texto ni un modelo de difusión al uso: es una Functional Generative Network (FGN) con arquitectura de red neuronal de grafos. En lugar de inyectar un campo de ruido en la entrada o ejecutar un muestreador de difusión, el modelo extrae un único vector de ruido de 32 dimensiones por miembro del ensemble y lo usa para modular la escala y el desplazamiento de todas las capas de normalización. Una extracción produce una predicción autoconsistente y un ensemble equivale a varias extracciones, que aquí se corresponden con la dimensión de batch.

El modelo tiene 58.694.571 parámetros y un repositorio de 3,6 GB. Está pensado para pruebas locales y evaluación, no para igualar la habilidad del modelo completo a 0,25°. Su relevancia actual radica en que acerca la predicción meteorológica neuronal de DeepMind a hardware modesto y a flujos de trabajo con la librería Transformers, manteniendo la licencia permisiva CC-BY-4.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Functional Generative Network (FGN) con red neuronal de grafos |
| Parámetros totales | 58.694.571 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada de dos fotogramas HRES separados 6 horas) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo numérico, sin procesamiento de lenguaje) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |
| Resolución espacial | 1° (rejilla de 181 × 360) |
| Paso temporal | 6 horas |
| Niveles de presión | 13 |
| Variables de salida | temperatura, geopotencial, viento y humedad en 13 niveles; campos de superficie; precipitación; 17 diagnósticos de ciclones tropicales |
| Dimensión del vector de ruido | 32 |
| Librería | transformers (>= 5.26.0) |

## Arquitectura y entrenamiento

WeatherNext 2 Mini es una Functional Generative Network: la generación estocástica no se realiza mediante difusión ni inyección de ruido en la entrada, sino modulando la escala y el desplazamiento de cada capa de normalización con un vector de ruido de 32 dimensiones muestreado por miembro. La arquitectura replica la de los modelos a 0,25° con menor anchura y profundidad, y opera sobre una rejilla de 1° de resolución (181 × 360) con paso temporal de 6 horas. La entrada son dos fotogramas cronológicos de análisis HRES separados seis horas, con latitud ascendente, los niveles de presión del checkpoint y todos los campos de entrada configurados, incluidos los estáticos.

El modelo se distribuye en revisiones con distintos cortes temporales de entrenamiento, lo que permite evaluar sobre años no vistos: la revisión `main` entrena hasta 2023 (equivalente a `WeatherNextCyclones_Mini_<2024`) y la revisión `<2023` entrena hasta 2022 (equivalente a `WeatherNextCyclones_Mini_<2023`). A diferencia de las versiones a 0,25°, los checkpoints Mini incluyen una única red entrenada por corte en lugar de un ensemble de cuatro miembros, de modo que el ensemble se obtiene únicamente por ruido. No se especifican en la información disponible el número de tokens ni la composición exacta del dataset de entrenamiento, ni si se emplearon técnicas de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Predicción meteorológica determinista y por ensemble de temperatura, geopotencial, viento y humedad en 13 niveles de presión.
- Predicción de campos de superficie y precipitación.
- Predicción de 17 diagnósticos de ciclones tropicales (salidas en rejilla, no trayectorias).
- Generación de ensembles mediante ruido: cada miembro recibe un vector de 32 dimensiones independiente y produce una predicción autoconsistente.
- Despliegue autorregresivo mediante `generate()`, con avance de cada miembro usando su propio estado predicho y muestreo de ruido nuevo en cada paso de 6 horas.
- Evaluación sobre años no vistos gracias a las revisiones con distintos cortes de entrenamiento.
- No incluye los vientos a 100 m que añade WeatherNext 2.
- No soporta tool calling, agentes ni capacidades multilingües: es un modelo numérico sin procesamiento de lenguaje.

## Casos de uso

- Pruebas locales de predicción meteorológica: permite validar pipelines de datos HRES, normalización y posprocesado en un portátil o estación de trabajo sin necesidad de alojar el modelo a 0,25°, que requiere mucha más memoria.
- Evaluación de habilidad predictiva sobre años no vistos: usando la revisión `<2023` se puede evaluar sobre 2023 sin contaminación del entrenamiento y comparar con la revisión `main`.
- Generación de ensembles de bajo coste: `generate(num_members=8)` repite cada condición inicial y ejecuta los miembros por el eje de batch, lo que permite obtener incertidumbre de predicción con una sola red entrenada.
- Investigación en predicción de ciclones tropicales: los 17 diagnósticos de ciclones permiten estudiar la señal del modelo sobre la rejilla, aunque la extracción de trayectorias sigue siendo un paso separado en el repositorio original.
- Desarrollo y depuración de integraciones con Transformers: al usar `WeatherNext2ForWeatherForecasting` y `WeatherNext2FeatureExtractor`, sirve para construir y probar código de inferencia antes de migrar a los modelos completos.
- Docencia y experimentación académica: su tamaño (58,7 M de parámetros, 3,6 GB de repositorio) y licencia CC-BY-4.0 facilitan su uso en cursos y proyectos de investigación sin restricciones comerciales.
- Prototipado de servicios de predicción a resolución gruesa: para aplicaciones donde 1° de resolución es suficiente (análisis regionales, visualizaciones, estudios de sensibilidad), evita el coste de los modelos a 0,25°.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se espera que el modelo iguale la habilidad del modelo completo a 0,25°.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 58,7 M de parámetros en precisión nativa, los pesos ocupan del orden de 0,23 GB en fp32 o 0,12 GB en fp16, aunque el consumo real depende de las activaciones de la rejilla 181 × 360 y del número de miembros del ensemble.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, cualquier GPU consumer moderna debería poder alojar los pesos, si bien el rendimiento depende de la memoria para activaciones y del tamaño del ensemble.
- Cabe en GPU consumer: sí, por el reducido número de parámetros; el factor limitante es la memoria de activaciones, no los pesos.
- Opciones de despliegue: transformers >= 5.26.0 con torch y accelerate; `device_map="auto"` para reparto automático entre dispositivos. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Resolución | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeatherNext 2 Mini | 1° | 58.694.571 | Dos fotogramas HRES a 6 h | CC-BY-4.0 | Hugging Face (kashif/weathernext2-mini) |
| WeatherNext Cyclones (0,25°) | 0,25° | no disponible | Dos fotogramas HRES a 6 h | no disponible en la información | Hugging Face (weathernext-community/weathernext-cyclones) |
| WeatherNext 2 (0,25°) | 0,25° | no disponible | Dos fotogramas HRES a 6 h | no disponible en la información | Hugging Face (weathernext-community/weathernext2) |

Los modelos completos a 0,25° ofrecen mayor resolución espacial y, según la model card, mayor habilidad predictiva, además de incluir los vientos a 100 m en el caso de WeatherNext 2. A cambio, requieren más memoria y no caben en máquinas modestas. No se dispone de datos de benchmarks que permitan comparar numéricamente la habilidad de las tres variantes.

## Limitaciones y advertencias

- Menor habilidad predictiva que los modelos completos a 0,25°; la propia model card advierte de que no se espera que iguale su rendimiento.
- Resolución espacial gruesa (1°), insuficiente para aplicaciones que requieran detalle local o regional fino.
- No predice los vientos a 100 m que incorpora WeatherNext 2.
- Las salidas de ciclones son diagnósticos en rejilla, no trayectorias; la extracción de trayectorias es un paso separado en el repositorio original.
- Una única red entrenada por corte temporal, sin el ensemble de cuatro miembros de las versiones a 0,25°; el ensemble se limita al ruido.
- Requiere Transformers 5.26.0 o superior y una preparación de datos estricta (dos fotogramas HRES, latitud ascendente, niveles de presión y campos estáticos del checkpoint).
- El ruido lo muestrea el procesador, no el forward del modelo; pasar un segundo argumento `noise` o repetir la máscara por miembro provoca errores.
- Riesgo de alucinación y sesgos: no aplica en el sentido habitual de modelos de lenguaje, pero sí existe el riesgo de predicciones poco realistas fuera de las condiciones de entrenamiento.
- Licencia CC-BY-4.0: permite uso comercial con atribución; conviene revisar los términos completos antes de desplegar en producción.
- No se documentan idiomas soportados ni cuantizaciones disponibles, lo que limita las opciones de optimización para despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kashif/weathernext2-mini
- WeatherNext 2 a resolución completa: https://huggingface.co/weathernext-community/weathernext2
- WeatherNext Cyclones a resolución completa: https://huggingface.co/weathernext-community/weathernext-cyclones
- Documentación del modelo en Transformers: https://huggingface.co/docs/transformers/main/en/model_doc/weathernext2
- Demo oficial (notebook): https://github.com/google-deepmind/weathernext/blob/main/docs/weathernext2/wn2_demo.ipynb
- Repositorio de DeepMind: https://github.com/google-deepmind/weathernext
- Paper de referencia: arXiv:2506.10772
