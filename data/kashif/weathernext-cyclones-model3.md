# kashif/weathernext-cyclones-model3

## Resumen

WeatherNext Cyclones (model3) es una red neuronal generativa funcional (Functional Generative Network, FGN) desarrollada por Google DeepMind para el pronostico de ciclones tropicales. Se trata de la variante especializada de WeatherNext 2 que opero en produccion durante la temporada de huracanes del Atlantico de 2025 (denominada publicamente FNV3, y GDMI en la version postprocesada del NHC). El modelo resuelve el problema de la prediccion meteorologica determinista y de conjunto a escala global, con enfasis en la deteccion y caracterizacion de ciclones tropicales.

Cada paso hacia delante avanza el estado de la atmosfera 6 horas sobre una rejilla de 0,25 grados de latitud/longitud, prediciendo 13 niveles de presion de temperatura, geopotencial, viento y humedad, ademas de campos de superficie, precipitacion y 17 diagnosticos de ciclon tropical (existencia, velocidad del viento, radios de vientos de 34/50/64 nudos por cuadrante, radio de viento maximo y presion central). El modelo cuenta con 215.419.937 parametros y un tamano de repositorio de 4,0 GB.

La relevancia actual radica en que se publica como pesos abiertos bajo licencia CC-BY-4.0 y es compatible con la libreria Transformers (version 5.26.0 o superior), lo que permite a investigadores y servicios meteorologicos reproducir y evaluar pronosticos sobre anos no vistos mediante las distintas revisiones cronologicas del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Functional Generative Network (FGN) basada en graph neural network; identica a WeatherNext2 |
| Parametros totales | 215.419.937 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de dos fotogramas HRES separados 6 horas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico, no linguistico) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |
| Rejilla espacial | 0,25 grados lat/lon (721 x 1440) |
| Paso temporal | 6 horas por paso hacia delante |
| Niveles de presion | 13 |
| Diagnosticos de ciclon | 17 |
| Dimension del vector de ruido | 32 |
| Libreria | transformers (>= 5.26.0) |

## Arquitectura y entrenamiento

El modelo es una Functional Generative Network (FGN). En lugar de inyectar un campo de ruido en la entrada o ejecutar un muestreador de difusion, el modelo extrae un unico vector de ruido de 32 dimensiones por cada miembro del ensemble y lo utiliza para modular la escala y el desplazamiento de **todas** las capas de normalizacion. Una extraccion produce un pronostico autoconsistente, y un ensemble es simplemente varias extracciones, que aqui se corresponden con la dimension de batch. La arquitectura es identica a la de WeatherNext2; ambas difieren unicamente en sus ejecuciones de entrenamiento y en que WeatherNext 2 predice ademas vientos a 100 m.

El modelo se entrena sobre datos hasta un corte temporal determinado, y cada revision del repositorio corresponde a un corte distinto: `main` entrena hasta 2024 (operativo, temporada 2025), `<2024` hasta 2023 (reproduce los resultados de 2024 del paper) y `<2023` hasta 2022 (reproduce los resultados de 2023). El repositorio sirve la ejecucion de entrenamiento 3 (`model3`). No se detalla en la informacion disponible el numero de tokens ni la composicion exacta del dataset, ni si se empleo RLHF o DPO (no aplicable a un modelo numerico de este tipo). El paper asociado es arXiv:2506.10772.

## Capacidades

- Pronostico meteorologico global determinista y de conjunto sobre rejilla de 0,25 grados.
- Prediccion de 13 niveles de presion de temperatura, geopotencial, viento y humedad.
- Prediccion de campos de superficie y precipitacion.
- 17 diagnosticos de ciclon tropical: existencia, velocidad del viento, radios de vientos de 34/50/64 nudos por cuadrante, radio de viento maximo y presion central.
- Generacion de ensembles mediante ruido: `generate(num_members=8)` repite cada condicion inicial y ejecuta los miembros por el eje de batch.
- Rollout autorregresivo multi-paso: `generate(num_steps=20)` produce 5 dias de pronostico, muestreando ruido nuevo en cada paso de 6 horas.
- Ensemble multimodelo: los cuatro checkpoints entrenados de forma independiente pueden combinarse.
- No soporta tool calling, function calling, agentes ni capacidades linguisticas o multimodales; es un modelo numerico de dominio especifico.

## Casos de uso

- Pronostico operativo de ciclones tropicales: el modelo reproduce la configuracion que opero en la temporada atlantica de 2025 (FNV3/GDMI) y puede ejecutarse en modo autorregresivo para generar trayectorias de 5 dias con `num_steps=20`, adecuado para servicios meteorologicos que necesitan diagnosticos de intensidad y estructura del ciclon.
- Evaluacion retrospectiva sobre anos no vistos: gracias a las revisiones `<2024` y `<2023`, un investigador puede evaluar el modelo sobre temporadas que no ha visto durante el entrenamiento, lo que permite medir capacidad de generalizacion sin fuga de datos.
- Generacion de ensembles de pronostico: con `num_members=8` o superior se obtiene una distribucion de pronosticos autoconsistentes a partir de condiciones iniciales identicas, util para cuantificar incertidumbre en la intensidad y radio de vientos.
- Investigacion en modelos generativos meteorologicos: la formulacion FGN con modulacion de capas de normalizacion por un vector de ruido de 32 dimensiones es un objeto de estudio para quienes investigan generacion condicionada sin difusion.
- Analisis de estructura de vientos por cuadrante: los radios de vientos de 34/50/64 nudos por cuadrante permiten alimentar modelos de impacto costero y de riesgo operativo en plataformas marinas.
- Docencia y reproducibilidad: al estar disponible en Transformers con un `FeatureExtractor` que gestiona normalizacion y conversiones a unidades fisicas, sirve para cursos y replicaciones del paper con datos HRES de dos fotogramas separados 6 horas.
- Desarrollo de pipelines de postprocesado: los diagnosticos de ciclon son campos en rejilla, no trayectorias; el modelo encaja como primer eslabon de un pipeline en el que la extraccion de trayectorias es un paso separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 215,4 M de parametros, los pesos en precision completa (fp32) ocupan aproximadamente 0,86 GB; en bf16/fp16, unos 0,43 GB. El consumo real de memoria lo dominan los tensores de activacion de la rejilla 721 x 1440 x 13 niveles y el tamano del ensemble, no los pesos.
- GPU recomendadas: cualquier GPU con al menos 8-16 GB de VRAM para un miembro individual; para ensembles grandes o rollouts de 20 pasos conviene una A100 o H100 por el volumen de activaciones y el paralelismo de batch.
- Cabe en GPU de consumo: si, en tarjetas como RTX 4090, RTX 3090 o superiores para inferencia de un miembro; el limite practico es la memoria de activaciones al aumentar `num_members` y `num_steps`.
- Opciones de despliegue: `transformers` (>= 5.26.0) con `accelerate` y `device_map="auto"`; el modelo es compatible con endpoints (`endpoints_compatible`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / rejilla | Enfoque generativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeatherNext Cyclones model3 | 215,4 M | 0,25 grados, paso de 6 h | FGN con ruido de 32 dim | cc-by-4.0 | Hugging Face, Transformers |
| WeatherNext 2 | no disponible | 0,25 grados, paso de 6 h | FGN con ruido de 32 dim | no disponible | Hugging Face (weathernext-community) |
| WeatherNext Cyclones (otras ejecuciones de entrenamiento) | 215,4 M | 0,25 grados, paso de 6 h | FGN con ruido de 32 dim | cc-by-4.0 | Mismo repositorio, revisiones `<2024` y `<2023` |

WeatherNext 2 comparte arquitectura con este modelo y anade la prediccion de vientos a 100 m; las demas ejecuciones de entrenamiento del mismo repositorio difieren solo en el corte temporal de los datos. No se dispone de informacion sobre modelos comparables de otros desarrolladores.

## Limitaciones y advertencias

- Los diagnosticos de ciclon son campos en rejilla, no trayectorias; la extraccion de trayectorias requiere un paso separado en el repositorio original.
- El modelo predice campos normalizados; es imprescindible usar `WeatherNext2FeatureExtractor` para la normalizacion, los forzamientos de reloj y la conversion a unidades fisicas.
- La inicializacion exige dos fotogramas cronologicos de analisis HRES separados 6 horas, con latitud ascendente, los niveles de presion del checkpoint y todos los campos de entrada configurados, incluidos los estaticos.
- El ruido lo muestrea el procesador, no el paso hacia delante del modelo; pasar un segundo argumento `noise` o repetir la mascara sobre los miembros del ensemble provoca errores.
- Cada revision esta entrenada hasta un corte distinto; usar la revision incorrecta invalida la evaluacion sobre anos no vistos.
- No se dispone de informacion sobre sesgos, tasas de alucinacion (concepto no aplicable a un modelo numerico), limitaciones idiomaticas ni latencia.
- La licencia CC-BY-4.0 permite uso comercial con atribucion; conviene verificar los terminos de los datos HRES de entrada, que no se detallan en la informacion disponible.
- El modelo requiere Transformers 5.26.0 o superior; versiones anteriores no son compatibles.

## Enlaces

- Hugging Face: https://huggingface.co/kashif/weathernext-cyclones-model3
- WeatherNext2 (arquitectura de referencia): https://huggingface.co/weathernext-community/weathernext2
- Documentacion del modelo en Transformers: https://huggingface.co/docs/transformers/main/en/model_doc/weathernext2
- Demo oficial: https://github.com/google-deepmind/weathernext/blob/main/docs/weathernext2/wn2_demo.ipynb
- Paper: https://arxiv.org/abs/2506.10772
