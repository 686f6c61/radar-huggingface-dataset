# BarBar288/WeatherModel

## Resumen

WeatherModel es un ajuste fino de google/flan-t5-base publicado por el usuario BarBar288 en Hugging Face. Segun la model card, el modelo se emplea junto a un componente LightGBM para predecir deltas (variaciones) de valores meteorologicos a partir de datos historicos, con el objetivo de pronosticar cambios de tiempo para una unica localizacion y un unico dia. El modelo base es un transformer encoder-decoder T5 con 247.577.856 parametros (aproximadamente 248 millones), entrenado originalmente por Google con el objetivo de text-to-text generation.

La relevancia de esta ficha es limitada y conviene ser explicitos: se trata de un experimento personal de nicho, no de un modelo de proposito general. El autor restringe explicitamente el uso a pronostico meteorologico de una sola ubicacion (Fort Wayne, Indiana) usando datos de viento de Chicago e Indianapolis obtenidos via la API del NWS (National Weather Service de EE. UU.). No hay informacion sobre el rendimiento en tareas genericas ni sobre evaluaciones estandar.

El repositorio ocupa 265,4 GB, un tamano desproporcionado para un modelo de 248 millones de parametros, lo que sugiere la presencia de artefactos adicionales (posiblemente checkpoints, datos o el componente LightGBM empaquetado con joblib). El pipeline declarado en Hugging Face es text-classification, mientras que los tags indican text2text-generation, lo que refleja cierta inconsistencia en la metadata.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5), ajuste fino de google/flan-t5-base |
| Parametros totales | 247.577.856 (~248 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo incluye safetensors y joblib; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles, segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, joblib (componente LightGBM), transformers |
| Tamano del repositorio | 265,4 GB |
| Modelo base | google/flan-t5-base |
| Dataset de entrenamiento | BarBar288/WeatherRecords |
| Descargas | 1472 |
| Likes | 1 |

## Arquitectura y entrenamiento

El modelo parte de google/flan-t5-base, un transformer encoder-decoder con atencion completa y arquitectura T5 estandar, ajustado previamente por Google con instrucciones (FLAN). Sobre esa base, el autor ha realizado un ajuste fino supervisado con el Trainer de Hugging Face. Segun la model card, el sistema completo combina el modelo T5 con un componente LightGBM que predice deltas de valores; es decir, la prediccion final no recae unicamente en la red neuronal, sino en un ensemble con un modelo de gradient boosting.

Los hiperparametros documentados son: learning rate 1e-4, batch de entrenamiento y evaluacion de 4, semilla 42, optimizador AdamW (variante fused) con betas (0.9, 0.999) y epsilon 1e-8, scheduler lineal, 18 epocas configuradas y parada temprana tras 5 epocas sin mejora en la perdida de validacion. El entrenamiento se realiza diariamente con datos de una ubicacion de Fort Wayne, Indiana. La model card no especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset WeatherRecords. No se documenta RLHF, DPO ni ninguna innovacion arquitectonica adicional (no hay decodificacion especulativa, atencion lineal ni mecanismos hibridos).

## Capacidades

- Generacion de texto condicionada a instrucciones (herencia del ajuste FLAN del modelo base).
- Prediccion de deltas meteorologicos para una localizacion y un dia, en combinacion con LightGBM.
- Procesamiento de datos historicos meteorologicos de una estacion concreta (Fort Wayne, Indiana).
- Integracion con la API del NWS para obtener datos de viento de Chicago e Indianapolis.
- Capacidad multilingue: no disponible; la model card declara unicamente ingles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Pronostico meteorologico local de un dia: el modelo predice variaciones de temperatura u otras variables para Fort Wayne a partir de datos historicos y viento de estaciones cercanas; es adecuado por su especializacion estrecha y su reentrenamiento diario.
- Prototipo de pipeline de forecasting con ensemble T5 + LightGBM: sirve como ejemplo de como combinar un modelo de lenguaje ajustado con gradient boosting para regresion tabular.
- Investigacion sobre ajuste fino de T5 en dominios cientificos pequenos: util para estudiar el comportamiento de flan-t5-base con datasets de cientos de ejemplos y parada temprana.
- Educacion y demos de Hugging Face Trainer: el repositorio documenta hiperparametros y curvas de perdida, lo que lo hace util como caso de estudio docente.
- Integracion en un servicio interno de monitorizacion meteorologica: podria alimentar un dashboard con predicciones diarias para una ubicacion concreta.
- Base para experimentos de destilacion o comparacion con otros modelos meteorologicos: al ser pequeno (248 M parametros) y de licencia Apache 2.0, es facil de reproducir y modificar.

## Benchmarks y rendimiento

La model card incluye un model-index con el nombre "WeatherModel" pero sin resultados (`results: []`). El unico dato de rendimiento publicado es la perdida de validacion durante el entrenamiento.

| Metrica | Valor |
|---|---|
| Validation loss (epoca 5, mejor) | 0.8621 |
| Validation loss (epoca 11, final) | 0.9092 |
| Training loss | no registrado ("No log") |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los pesos (248 M parametros x 4 bytes); en fp16/bf16, unos 0,5 GB. El componente LightGBM anade un consumo adicional no cuantificado.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior permite inferencia holgada. Tambien funciona en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU para cargas bajas.
- Opciones de despliegue: transformers (nativo), text-generation-inference (declarado como compatible en los tags), y potencialmente llama.cpp/Ollama si se generan pesos GGUF (no documentado). El componente LightGBM requiere joblib y scikit-learn.
- Latencia y throughput: no disponibles. Por el tamano del modelo, se espera baja latencia en GPU consumer, pero no hay mediciones publicadas.
- Nota: el repositorio ocupa 265,4 GB, lo que puede deberse a checkpoints intermedios o artefactos; conviene inspeccionar los ficheros antes de descargar el repo completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| BarBar288/WeatherModel | ~248 M | no disponible | Apache 2.0 | Forecasting meteorologico local (T5 + LightGBM) |
| google/flan-t5-base | ~248 M | 512 tokens (estandar T5) | Apache 2.0 | Instrucciones generales text-to-text |
| google/flan-t5-large | ~780 M | 512 tokens | Apache 2.0 | Instrucciones generales text-to-text |
| Modelos meteorologicos dedicados (p. ej. GraphCast, FourCastNet) | variable (millones a miles de millones) | no aplica | variable | Prediccion global con grafos o redes convolucionales |

La comparacion directa es dificil porque WeatherModel es un ajuste fino de nicho sin evaluaciones publicadas. Frente a flan-t5-base, hereda la arquitectura pero pierde capacidades generales por el ajuste especifico. Frente a modelos meteorologicos como GraphCast o FourCastNet, la escala y el alcance son incomparables: WeatherModel cubre una unica ubicacion y un dia, mientras que aquellos cubren el globo con resolucion espacial.

## Limitaciones y advertencias

- Alcance muy restringido: solo pronostica una ubicacion (Fort Wayne, Indiana) y un dia; no es valido para otras regiones ni horizontes temporales.
- Dependencia de la API del NWS y de datos de viento de Chicago e Indianapolis; si la API cambia o falla, el sistema se degrada.
- La model card advierte explicitamente que el modelo NO esta pensado para pronosticar areas grandes.
- Riesgo de alucinacion: al ser un modelo de lenguaje ajustado, puede generar salidas plausibles pero incorrectas fuera de su distribucion de entrenamiento.
- Metadata inconsistente: pipeline declarado como text-classification frente a tags de text2text-generation; el repositorio de 265,4 GB para 248 M parametros sugiere artefactos no documentados.
- Idioma: solo ingles declarado; no hay soporte multilingue documentado.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre la precision de las predicciones meteorologicas recae en el usuario; no debe usarse como unica fuente para decisiones criticas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad predictiva mas alla de la perdida de validacion (0,8621 en el mejor punto).
- Entrenamiento con parada temprana a las 18 epocas configuradas y solo 11 registradas; el sobreajuste es posible dado el tamano reducido del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BarBar288/WeatherModel
- Modelo base: https://huggingface.co/google/flan-t5-base
- Dataset de entrenamiento: https://huggingface.co/datasets/BarBar288/WeatherRecords
- API del NWS (mencionada en la model card): https://www.weather.gov/documentation/services-web-api
- Paper de T5 (base arquitectonica): https://arxiv.org/abs/1910.10683
- Paper de FLAN (ajuste por instrucciones): https://arxiv.org/abs/2109.01652
