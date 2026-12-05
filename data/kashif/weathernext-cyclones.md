# kashif/weathernext-cyclones

## Resumen

WeatherNext Cyclones es la variante especializada en ciclones tropicales del modelo WeatherNext 2, desarrollado por Google DeepMind. Se trata de un modelo de prediccion meteorologica que ejecuta una pasada forward para avanzar el estado de la atmosfera 6 horas sobre una rejilla de 0,25 grados de latitud/longitud, prediciendo 13 niveles de presion de temperatura, geopotencial, viento y humedad, ademas de campos de superficie, precipitacion y 17 diagnosticos de ciclones tropicales (existencia, velocidad del viento, radios de vientos de 34/50/64 nudos por cuadrante, radio de viento maximo y presion central).

El modelo es una Functional Generative Network (FGN): en lugar de inyectar un campo de ruido en la entrada o ejecutar un muestreador de difusion, extrae un unico vector de ruido de 32 dimensiones por miembro del ensemble y lo utiliza para modular la escala y el desplazamiento de cada capa de normalizacion. Una extraccion produce un pronostico autoconsistente, y un ensemble es simplemente varias extracciones, que aqui es la dimension de batch. La arquitectura es identica a WeatherNext2; los dos difieren unicamente en sus ejecuciones de entrenamiento y en que WeatherNext 2 predice adicionalmente vientos a 100 m.

Este modelo es relevante porque es el que se ejecuto en vivo durante la temporada de huracanes del Atlantico de 2025 (denominado publicamente FNV3; la version postprocesada del NHC fue GDMI). Con 215 millones de parametros, ofrece una alternativa basada en aprendizaje profundo a los modelos numericos tradicionales de prediccion de ciclones, con la ventaja de generar ensembles de forma nativa y eficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Functional Generative Network (FGN), grafo neuronal (graph-neural-network) sobre rejilla lat/lon de 0,25 grados |
| Parametros totales | 215.419.937 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de prediccion meteorologica; ventana de 2 frames de analisis HRES separados 6 horas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

WeatherNext Cyclones es una Functional Generative Network (FGN) que opera sobre una rejilla global de 0,25 grados de latitud/longitud. A diferencia de los modelos generativos que inyectan ruido en la entrada o emplean muestreo por difusion, el modelo extrae un vector de ruido de 32 dimensiones por miembro del ensemble y lo usa para modular la escala y el desplazamiento de todas las capas de normalizacion. Esto permite que una unica extraccion genere un pronostico autoconsistente y que un ensemble se construya simplemente variando la dimension de batch. Cada pasada forward avanza el estado atmosferico 6 horas y predice 13 niveles de presion de temperatura, geopotencial, viento y humedad, campos de superficie, precipitacion y 17 diagnosticos de ciclones tropicales.

El modelo se entrena con datos hasta un corte temporal especifico, y cada revision corresponde a un corte distinto: `main` entrenado hasta 2024 (operacional, temporada 2025), `<2024` entrenado hasta 2023 (reproduce los resultados de 2024 del paper) y `<2023` entrenado hasta 2022 (reproduce los resultados de 2023 del paper). La arquitectura es identica a la de WeatherNext2, con la diferencia de que WeatherNext 2 predice adicionalmente vientos a 100 m. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento ni sobre la composicion exacta del dataset en la informacion proporcionada. El modelo se distribuye a traves de la libreria transformers (version 5.26.0 o superior) e incluye un `WeatherNext2FeatureExtractor` que gestiona la normalizacion, los forzamientos de reloj y la conversion a unidades fisicas.

## Capacidades

- Prediccion meteorologica global a 6 horas por paso sobre rejilla de 0,25 grados.
- Prediccion de 13 niveles de presion de temperatura, geopotencial, viento y humedad.
- Prediccion de campos de superficie y precipitacion.
- Prediccion de 17 diagnosticos de ciclones tropicales: existencia, velocidad del viento, radios de vientos de 34/50/64 nudos por cuadrante, radio de viento maximo y presion central.
- Generacion nativa de ensembles mediante extraccion de ruido independiente por miembro.
- Rollout autorregresivo multi-paso mediante `generate()` (por ejemplo, 20 pasos equivalen a 5 dias).
- Soporte de multiples condiciones iniciales y ensembles multimodelo (cuatro checkpoints entrenados de forma independiente).
- No soporta tool calling, function calling ni capacidades de agente (no es un modelo de lenguaje).
- No dispone de capacidades multilingues ni de vision/audio en el sentido convencional.

## Casos de uso

- Prediccion operativa de trayectoria e intensidad de ciclones tropicales: el modelo genera diagnosticos de existencia, velocidad de viento y presion central cada 6 horas, lo que permite alimentar sistemas de alerta temprana con ensembles de pronostico a varios dias.
- Evaluacion de riesgo de vientos extremos: los radios de vientos de 34/50/64 nudos por cuadrante permiten delimitar areas afectadas por vientos de distintas intensidades, util para planes de evacuacion y logistica de emergencias.
- Generacion de ensembles probabilisticos: al variar la semilla del generador se obtienen multiples miembros autoconsistentes, lo que permite estimar la incertidumbre del pronostico sin coste adicional de muestreo.
- Validacion retrospectiva de modelos: las revisiones `<2024` y `<2023` permiten evaluar el modelo en anos que no ha visto durante el entrenamiento, util para estudios de verificacion y comparacion con modelos numericos tradicionales.
- Investigacion en prediccion meteorologica con aprendizaje profundo: la arquitectura FGN con modulacion de normalizacion por ruido es un objeto de estudio para quienes investigan modelos generativos aplicados a ciencias de la atmosfera.
- Simulacion de escenarios de huracanes para planificacion de infraestructuras: el rollout autorregresivo de hasta 5 dias o mas permite generar trayectorias sinteticas de ciclones para analisis de resiliencia.
- Integracion en pipelines de investigacion climatica: el modelo se integra en transformers con un feature extractor que gestiona normalizacion y conversion a unidades fisicas, lo que facilita su incorporacion en flujos de trabajo existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 215 millones de parametros, los pesos en precision completa (fp32) ocupan aproximadamente 0,86 GB; en fp16/bf16, unos 0,43 GB. El consumo real depende del tamano del ensemble, del numero de pasos del rollout y de la resolucion de la rejilla (721x1440 por campo), que domina el uso de memoria.
- GPU recomendadas: cualquier GPU con al menos 8-16 GB de VRAM puede ejecutar el modelo; para ensembles grandes o rollouts largos se recomiendan A100 o H100 por su mayor ancho de banda y memoria.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3090, RTX 4090 o superiores, siempre que se ajuste el tamano del batch y el numero de miembros.
- Opciones de despliegue: transformers (version 5.26.0 o superior) con PyTorch y accelerate; el modelo usa `device_map="auto"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Resolucion | Prediccion de ciclones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeatherNext Cyclones | 215,4 M | Rejilla 0,25 grados, paso de 6 h | Si (17 diagnosticos) | CC-BY-4.0 | Hugging Face (kashif/weathernext-cyclones) |
| WeatherNext2 | no disponible | Rejilla 0,25 grados, paso de 6 h | No especificado | no disponible | Hugging Face (weathernext-community/weathernext2) |
| Modelos numericos tradicionales (p. ej. HRES) | no aplica | Rejilla global | Si, mediante postproceso | no disponible | Operacional |

La comparativa se limita a los modelos mencionados en la informacion proporcionada; no se dispone de datos de benchmarks para comparar rendimiento numerico.

## Limitaciones y advertencias

- El modelo genera diagnosticos de ciclones en rejilla, no trayectorias (tracks); la extraccion de trayectorias sigue siendo un paso separado en el repositorio original.
- Requiere Transformers 5.26.0 o superior, lo que puede limitar su uso en entornos con versiones anteriores.
- La preparacion de datos es compleja: se necesitan dos frames de analisis HRES cronologicos separados 6 horas, con latitud ascendente, los niveles de presion del checkpoint y todos los campos de entrada configurados, incluidos los estaticos.
- El ruido lo muestrea el procesador, no el forward del modelo; pasar un segundo argumento `noise` o repetir la mascara sobre los miembros del ensemble provoca errores.
- Las revisiones estan entrenadas hasta cortes temporales concretos (2022, 2023, 2024), por lo que el rendimiento en anos posteriores no esta garantizado.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion en el sentido de modelos de lenguaje, ni restricciones adicionales de licencia mas alla de CC-BY-4.0.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero no se detallan condiciones adicionales en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/kashif/weathernext-cyclones
- Modelo base WeatherNext2: https://huggingface.co/weathernext-community/weathernext2
- Paper (arXiv:2506.10772): https://arxiv.org/abs/2506.10772
- Demo oficial: https://github.com/google-deepmind/weathernext/blob/main/docs/weathernext2/wn2_demo.ipynb
- Documentacion del modelo en transformers: https://huggingface.co/docs/transformers/main/en/model_doc/weathernext2
