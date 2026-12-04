# kashif/weathernext2-mini-jax

## Resumen

WeatherNext Cyclones Mini es un modelo de predicción meteorológica desarrollado por Google DeepMind y Google Research, publicado originalmente como parte del proyecto WeatherNext. Este repositorio de Hugging Face, mantenido por el usuario kashif, es un espejo byte a byte del checkpoint original en formato JAX (`params.npz`), acompanado de su configuracion Fiddle correspondiente (`WeatherNextCyclones_Mini.json`) que incluye las estadisticas de normalizacion. No se trata de un modelo de lenguaje, sino de un modelo numerico de prediccion del tiempo con enfasis en ciclones tropicales.

El modelo opera a una resolucion de 1 grado (la variante "Mini") y fue entrenado con datos hasta 2023. El checkpoint se distribuye en su formato nativo JAX/Haiku, no en safetensors ni GGUF, y su tamano de repositorio es de aproximadamente 0,2 GB, lo que sugiere un modelo compacto orientado a inferencia rapida mas que a maxima resolucion. Para uso con la libreria Transformers, el autor remite a un checkpoint PyTorch convertido mantenido por la comunidad (weathernext-community/weathernext2-mini).

Es relevante porque expone de forma abierta (licencia CC BY 4.0) un checkpoint de investigacion de un modelo meteorologico de DeepMind, permitiendo a investigadores reproducir y experimentar con prediccion de ciclones sin depender de infraestructura propietaria. No obstante, es un modelo de investigacion y no sustituye a las agencias meteorologicas oficiales para emision de avisos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de prediccion meteorologica (JAX/Haiku; detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoint en precision nativa, `params.npz`) |
| Idiomas soportados | no disponible (modelo numerico, sin interfaz de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | `params.npz` (JAX/NumPy); checkpoint PyTorch alternativo en la comunidad |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna (numero de capas, tipo de bloque, mecanismos de atencion o convoluciones). Se sabe que el modelo esta implementado en JAX con Haiku y que se distribuye como un checkpoint de parametros en formato `.npz` junto a una configuracion Fiddle que define la estructura y las estadisticas de normalizacion. La resolucion espacial es de 1 grado (variante Mini) y los datos de entrenamiento abarcan hasta 2023.

No se especifican en la informacion proporcionada el numero de tokens, la composicion del dataset, ni si hubo tecnicas de RLHF/DPO (no aplicables a un modelo meteorologico). Tampoco se documentan innovaciones tecnicas concretas como decodificacion especulativa o attention linear, que no tienen sentido en este dominio. El SHA-256 del checkpoint original es `a1bb151457077248d70a458b1a7b19deacd2926fbcb46eee4ff2691444e3596e`, lo que permite verificar la integridad de la copia.

## Capacidades

- Prediccion meteorologica a resolucion de 1 grado, con enfasis en ciclones tropicales.
- Generacion de pronosticos numericos a partir de condiciones iniciales (no genera texto).
- Integracion con el ecosistema JAX/Haiku mediante la configuracion Fiddle incluida.
- Uso con Transformers a traves del checkpoint PyTorch convertido de la comunidad.
- Capacidades multilingues: no aplica (modelo numerico).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en prediccion de ciclones tropicales: el modelo permite reproducir experimentos de DeepMind sobre trayectorias y formacion de ciclones a baja resolucion, util para validar metodologias antes de escalar a variantes de mayor resolucion.
- Benchmarking de modelos meteorologicos: al ser un checkpoint abierto y verificable (SHA-256 documentado), sirve como linea base reproducible en comparaciones academicas frente a modelos numericos tradicionales.
- Desarrollo de pipelines de inferencia en JAX: equipos que ya trabajan con JAX/Haiku pueden integrar el checkpoint directamente en sus flujos sin conversion de formato.
- Prototipado rapido de servicios de pronostico: su tamano reducido (0,2 GB) permite desplegarlo en entornos con recursos limitados para pruebas de concepto, siempre con caracter de investigacion.
- Educacion y divulgacion: util para cursos y talleres sobre modelos meteorologicos de aprendizaje profundo, dado que el checkpoint y la configuracion son publicos y ligeros.
- Validacion cruzada con el checkpoint PyTorch: investigadores que usan Transformers pueden comparar resultados entre la implementacion JAX original y la conversion PyTorch para detectar discrepancias de conversion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,2 GB, por lo que el checkpoint cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: no disponible; por el tamano del checkpoint, una GPU consumer (por ejemplo, RTX 3060 o superior) deberia ser suficiente, aunque no se confirma en la informacion.
- Cabe en GPU consumer: probablemente si, dado el tamano del repositorio, aunque no se especifica oficialmente.
- Opciones de despliegue: JAX/Haiku nativo; Transformers mediante el checkpoint PyTorch de la comunidad. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Resolucion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| WeatherNext Cyclones Mini (este) | 1 grado | JAX (`params.npz`) | CC BY 4.0 | Hugging Face + GCS |
| WeatherNext2 Mini (PyTorch) | 1 grado (presumible) | PyTorch / Transformers | no disponible en la informacion | Hugging Face (weathernext-community) |
| Otras variantes WeatherNext | no disponible | no disponible | no disponible | Repositorio google-deepmind/weathernext |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: no debe usarse para emitir avisos meteorologicos; el propio autor remite a las agencias oficiales.
- Resolucion limitada a 1 grado (variante Mini), insuficiente para pronosticos locales de alta precision.
- Entrenado con datos hasta 2023; puede no reflejar cambios recientes en patrones climaticos.
- Formato nativo JAX/Haiku: requiere conversion o el checkpoint PyTorch para usarse con Transformers.
- No se documentan sesgos especificos, pero al ser un modelo numerico entrenado con datos historicos puede heredar sesgos de la distribucion del dataset de entrenamiento.
- Riesgo de alucinacion no aplica en el sentido de modelos de lenguaje, pero si existe riesgo de predicciones erroneas fuera de la distribucion de entrenamiento.
- Licencia CC BY 4.0 permite uso comercial con atribucion a los autores de WeatherNext (Google DeepMind y Google Research); verificar terminos de los datos subyacentes.
- No se especifican limitaciones de idioma (no aplica) ni restricciones adicionales de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kashif/weathernext2-mini-jax
- Proyecto original WeatherNext: https://github.com/google-deepmind/weathernext
- Checkpoint original en Google Cloud Storage: https://storage.googleapis.com/dm_graphcast/weathernext2/params/WeatherNextCyclones_Mini_%3C2024.npz
- Configuracion original en el repositorio: https://github.com/google-deepmind/weathernext/blob/f2f2c5117d2f864e2d5e7c2f9f220db5e1049dd3/weathernext/weathernext2/configs/WeatherNextCyclones_Mini.json
- Checkpoint PyTorch convertido: https://huggingface.co/weathernext-community/weathernext2-mini
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
