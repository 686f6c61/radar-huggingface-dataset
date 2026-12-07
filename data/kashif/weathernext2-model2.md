# kashif/weathernext2-model2

## Resumen

WeatherNext 2 (variante `model2`) es un modelo global de prediccion meteorologica a medio plazo desarrollado por Google DeepMind y Google Research. A diferencia de los modelos de lenguaje, es un modelo cientifico especializado: dada una secuencia de dos analisis del estado de la atmosfera separados por seis horas, produce una prediccion completa de las condiciones atmosfericas futuras sobre una rejilla global de 0,25° de latitud/longitud (721×1440 puntos). Cada paso hacia delante avanza el estado de la atmosfera seis horas.

El modelo predice 13 niveles de presion para temperatura, geopotencial, viento y humedad, junto con campos de superficie, precipitacion, vientos a 100 m y un conjunto de diagnosticos de ciclones tropicales. Este checkpoint concreto (`model2`) corresponde a la segunda ejecucion de entrenamiento de la familia WeatherNext 2, entrenado con datos hasta 2024 y ajustado para inicializacion desde analisis operativos ECMWF HRES.

La innovacion principal es su naturaleza de *Functional Generative Network* (FGN): en lugar de inyectar ruido en la entrada o ejecutar un muestreador de difusion, el modelo extrae un unico vector de ruido de 32 dimensiones por miembro del ensemble y lo usa para modular la escala y el desplazamiento de cada capa de normalizacion. Una extraccion produce una prediccion autoconsistente, y un ensemble es simplemente varias extracciones a lo largo de la dimension de batch. El modelo tiene 215,4 millones de parametros y se distribuye bajo licencia CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Functional Generative Network (FGN) sobre graph neural network; rejilla global 0,25° (721×1440) con 40.962 nodos de malla |
| Parametros totales | 215.424.547 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje); entrada de 2 fotogramas de analisis separados 6 h; rollout autorregresivo configurable (p. ej. 20 pasos = 5 dias) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo card no documenta cuantizaciones) |
| Idiomas soportados | no disponible (modelo cientifico, no linguistico) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

WeatherNext 2 es una *Functional Generative Network*: una red neuronal de grafos que opera sobre una malla esferica de 40.962 nodos a resolucion 0,25°. En lugar de un esquema de difusion o de inyeccion de ruido en la entrada, el modelo muestrea un vector de ruido de 32 dimensiones por miembro del ensemble y lo utiliza para modular la escala y el desplazamiento de todas las capas de normalizacion de la red. Esto permite generar ensembles de forma barata: cada miembro es una extraccion de ruido independiente, y el ensemble completo se ejecuta a lo largo de la dimension de batch.

El checkpoint `model2` fue entrenado con datos hasta 2024 y ajustado para inicializacion desde analisis operativos ECMWF HRES. Requiere como entrada dos fotogramas cronologicos de analisis HRES separados seis horas, con latitud ascendente, los niveles de presion del checkpoint y todos los campos de entrada configurados, incluidos los campos estaticos. El modelo predice campos normalizados; el `WeatherNext2FeatureExtractor` se encarga de la normalizacion, los forzamientos de reloj y la conversion a unidades fisicas. El ruido lo muestrea el procesador, no el forward del modelo. El rollout autorregresivo (`generate()`) avanza cada miembro con su propio estado predicho y muestrea ruido nuevo en cada paso de seis horas.

## Capacidades

- Prediccion meteorologica global a medio plazo con un paso de seis horas por forward pass.
- Prediccion de 13 niveles de presion para temperatura, geopotencial, viento y humedad.
- Prediccion de campos de superficie, incluida temperatura a 2 m.
- Prediccion de precipitacion.
- Prediccion de vientos a 100 m (requiere entradas de viento a 100 m, ausentes en los datasets de ejemplo publicados).
- Diagnosticos de ciclones tropicales.
- Generacion de ensembles mediante ruido: `generate(num_members=N)` produce N miembros autoconsistentes compartiendo pesos.
- Rollout autorregresivo multi-paso (p. ej. `num_steps=20` para cinco dias).
- Ensembles multi-modelo combinando las cuatro ejecuciones independientes (model1, model2, model3, model4).
- No soporta tool calling, agentes, razonamiento multi-paso linguistico ni capacidades multilingues: es un modelo cientifico de prediccion, no un modelo de lenguaje.

## Casos de uso

- Prediccion operativa a medio plazo: el modelo genera predicciones globales a 0,25° con pasos de seis horas, adecuado para producir pronosticos de hasta varios dias mediante rollout autorregresivo configurable.
- Generacion de ensembles probabilisticos: con `num_members=8` (o mas) se obtienen multiples trayectorias autoconsistentes compartiendo pesos, lo que permite estimar incertidumbre a un coste muy inferior al de un ensemble tradicional.
- Prediccion de precipitacion y vientos a 100 m: util para sectores como energia eolica (prediccion de recurso a altura de buje) y gestion de riesgos hidrologicos.
- Monitorizacion de ciclones tropicales: los diagnosticos de ciclones incluidos permiten seguir trayectorias y estructuras de tormentas tropicales en la prediccion.
- Investigacion climatica y meteorologica: el modelo sirve como banco de pruebas para estudiar redes generativas funcionales aplicadas a la atmosfera y comparar con modelos numericos tradicionales.
- Ensembles multi-modelo: combinar las cuatro ejecuciones (model1 a model4) permite agrupar tanto la incertidumbre de ruido como la de inicializacion/entrenamiento, mejorando la calibracion probabilistica.
- Docencia y prototipado: al requerir solo Transformers 5.26.0 o superior y torch, es accesible para experimentacion en entornos de investigacion con GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 215,4 M de parametros, los pesos en precision completa (fp32) ocupan aproximadamente 0,86 GB; en bf16/fp16, unos 0,43 GB. El consumo real depende del tamano del batch, del numero de miembros del ensemble y de la resolucion de la rejilla (721×1440).
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM deberia poder cargar los pesos; para ensembles grandes o rollouts de muchos pasos conviene una GPU con 16 GB o mas (RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, siempre que se ajusten batch y numero de miembros.
- Opciones de despliegue: `transformers>=5.26.0` con `torch` y `accelerate`; `device_map="auto"`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeatherNext2 (model2) | 215,4 M | 0,25° (721×1440), 40.962 nodos | 2 fotogramas HRES a 6 h; rollout configurable | CC-BY-4.0 | Hugging Face (kashif/weathernext2-model2) |
| WeatherNext2 (model1, default) | 183,8 M | 0,25° (721×1440), 40.962 nodos | 2 fotogramas HRES a 6 h | CC-BY-4.0 | Hugging Face (weathernext-community/weathernext2) |
| WeatherNextCyclones | 183,8 M | 0,25° (721×1440), 40.962 nodos | 2 fotogramas HRES a 6 h; sin vientos a 100 m | CC-BY-4.0 | Hugging Face (weathernext-community/weathernext-cyclones) |

Las variantes model3 y model4 de WeatherNext2 tambien estan disponibles como ejecuciones independientes para ensembles multi-modelo. No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo cientifico especializado: no es un modelo de lenguaje; no admite prompts en lenguaje natural, tool calling ni agentes.
- Requiere datos de entrada muy especificos: dos fotogramas de analisis HRES separados seis horas, con latitud ascendente, los niveles de presion del checkpoint y todos los campos configurados, incluidos los estaticos.
- Este checkpoint requiere entradas de viento a 100 m que no estan presentes en los datasets de ejemplo publicados, lo que complica la reproduccion directa del ejemplo del model card.
- El ruido lo muestrea el procesador, no el forward del modelo; pasar un segundo argumento `noise` o repetir la mascara sobre los miembros del ensemble provoca errores.
- Dependencia de version: requiere Transformers 5.26.0 o superior.
- Riesgo de alucinacion en sentido meteorologico: como todo modelo generativo, puede producir predicciones fisicamente inconsistentes en situaciones extremas o fuera de la distribucion de entrenamiento (datos hasta 2024).
- Licencia CC-BY-4.0: permite uso comercial con atribucion; conviene revisar los terminos exactos para despliegues en produccion.
- No se documentan sesgos especificos ni limitaciones de idioma (no aplican); la calidad depende de la region y de la disponibilidad de analisis HRES de referencia.
- El repositorio tiene solo 57 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/kashif/weathernext2-model2
- Modelo base (model1, default): https://huggingface.co/weathernext-community/weathernext2
- WeatherNextCyclones: https://huggingface.co/weathernext-community/weathernext-cyclones
- Modelo model3: https://huggingface.co/weathernext-community/weathernext2-model3
- Modelo model4: https://huggingface.co/weathernext-community/weathernext2-model4
- Demo oficial: https://github.com/google-deepmind/weathernext/blob/main/docs/weathernext2/wn2_demo.ipynb
- Documentacion del modelo en Transformers: https://huggingface.co/docs/transformers/main/en/model_doc/weathernext2
- Paper (arXiv:2506.10772): https://arxiv.org/abs/2506.10772
