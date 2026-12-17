# huiwon/fred_robocasa_kitchen_actcon_mean_b64_100k

## Resumen

FRED (fred_robocasa_kitchen_actcon_mean_b64_100k) es un modelo de accion-mundo (world-action model) para robotica desarrollado por el usuario huiwon, que combina un video diffusion transformer (Wan2.2-TI2V-5B) con un action DiT. El modelo se ha entrenado sobre el conjunto de datos RoboCasa kitchen (variante `robocasa_mg_gr00t_300`) y predice acciones de robot condicionadas por observaciones visuales, generando a la vez representaciones de video del entorno.

El checkpoint corresponde a la receta del README con batch global 64 durante 100.000 pasos, entrenado en 4 GPU H200 (16 clips por rank, sin acumulacion de gradiente). Incorpora un termino contrastivo de distancia de acciones con mean pooling, y registra durante el entrenamiento el uso de prototipos, la entropia de estudiante y profesor, y la divergencia KL.

Es relevante porque representa un ejemplo de modelo fundacional robotico que unifica generacion de video y prediccion de acciones en una arquitectura de difusion, un enfoque en auge para aprender politicas generalistas a partir de datos de manipulacion. El repositorio ocupa 32,5 GB e incluye el checkpoint completo sin estado del optimizador, la configuracion resuelta y el procesador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Video diffusion transformer (Wan2.2-TI2V-5B) + action DiT |
| Parametros totales | No disponible (el backbone de video es Wan2.2-TI2V-5B, ~5B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robotica, sin capacidades de lenguaje) |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura hibrida de difusion: un backbone de video DiT basado en Wan2.2-TI2V-5B (texto-imagen-a-video, aproximadamente 5.000 millones de parametros) acoplado a un action DiT que modela las acciones del robot. La formulacion es de world-action model: el modelo aprende conjuntamente la dinamica visual del entorno y la distribucion de acciones, lo que permite usarlo como politica o como modelo de mundo para planificacion.

El entrenamiento se realizo sobre RoboCasa kitchen (`robocasa_mg_gr00t_300`) con batch global 64 en 4 GPU H200 (16 clips por rank, sin acumulacion de gradiente) durante 100.000 pasos. La innovacion principal es un termino contrastivo de distancia de acciones con mean pooling (actcon_mean), que empuja las representaciones de acciones hacia una estructura discriminativa. El run registra metricas de uso de prototipos y entropias/KL entre estudiante y profesor, lo que sugiere un esquema de destilacion o regularizacion con profesor. No se especifican el numero total de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Prediccion de acciones roboticas condicionada por observaciones visuales en tareas de cocina (RoboCasa).
- Generacion de video del entorno como parte del modelado de mundo (video diffusion).
- Modelado conjunto accion-video para planificacion y control.
- Aprendizaje de politicas a partir de datos de demostracion de manipulacion.
- Uso de representaciones contrastivas de acciones (mean pooling) para mejorar la discriminacion entre acciones.
- No dispone de capacidades de lenguaje natural, tool calling, agentes conversacionales, vision general ni audio.

## Casos de uso

- Politica de manipulacion en simulacion RoboCasa: el modelo recibe observaciones visuales de la cocina y genera acciones para completar tareas como abrir cajones o colocar objetos, aprovechando su entrenamiento especifico en `robocasa_mg_gr00t_300`.
- Modelo de mundo para planificacion: al generar rollouts de video condicionados por acciones candidatas, permite evaluar trayectorias antes de ejecutarlas en el robot real o simulado.
- Generacion de datos sinteticos de manipulacion: los rollouts de video del modelo pueden usarse para aumentar datasets de entrenamiento de politicas downstream.
- Investigacion en world-action models: sirve como referencia reproducible de la receta FRED (batch 64, 100K pasos, termino contrastivo de acciones) para comparar variantes de entrenamiento.
- Evaluacion de tecnicas contrastivas en robotica: el termino actcon_mean con mean pooling permite estudiar el efecto de la estructura de representacion de acciones en el rendimiento de la politica.
- Prototipado de control visual en entornos de cocina simulados: integrable en pipelines de evaluacion de RoboCasa para medir tasas de exito de tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el backbone Wan2.2-TI2V-5B de ~5B parametros en precision completa requiere del orden de 10-20 GB solo para pesos, mas activaciones de video, por lo que se estima un minimo practico de 24-40 GB en funcion de la resolucion y longitud de los clips (estimacion orientativa, no confirmada por el autor).
- GPU de entrenamiento documentadas: 4 x NVIDIA H200.
- GPU recomendadas para inferencia: H100/H200 o A100 80 GB para clips de video; en consumer GPU (RTX 4090 24 GB) solo seria viable con cuantizacion agresiva y clips cortos, sin datos confirmados.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo de robotica con action DiT, el despliegue requeriria el codigo del repositorio FRED (privado en la fecha de la ficha).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fred_robocasa_kitchen_actcon_mean_b64_100k | ~5B (backbone video) + action DiT | No disponible | No disponible | other | Hugging Face (repo 32,5 GB) |
| Wan2.2-TI2V-5B | ~5B | No disponible | No disponible | No disponible | Base del backbone de video |
| Otros world-action models para RoboCasa | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en robotica de cocina (RoboCasa); no es un modelo de lenguaje ni un asistente general.
- Sin resultados de benchmarks publicados, por lo que no se puede evaluar su rendimiento frente a alternativas.
- La licencia es "other" sin texto especifico en la informacion disponible; es necesario consultar el repositorio o contactar al autor antes de cualquier uso comercial.
- El codigo FRED referenciado es privado (`huiwon-jang/FRED`), lo que limita la reproducibilidad completa del entrenamiento y la inferencia.
- El checkpoint se distribuye sin `optimizer.pt`, por lo que no es directamente reanudable para fine-tuning desde el estado exacto del entrenamiento.
- Riesgo de sobreajuste al entorno y dataset de entrenamiento (`robocasa_mg_gr00t_300`); la transferencia a robots reales u otras cocinas no esta documentada.
- No se documentan sesgos, idiomas ni comportamiento fuera de distribucion.

## Enlaces

- Hugging Face: https://huggingface.co/huiwon/fred_robocasa_kitchen_actcon_mean_b64_100k
- Repositorio base citado (privado): huiwon-jang/FRED, rama `huiwon/robodojo`, commit `cd938dd`
- Repositorio original citado: suhyeok-jang/FRED
