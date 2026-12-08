# lahoda-dmytro/qwen3-0.6b-djinni-lora

## Resumen

El modelo `lahoda-dmytro/qwen3-0.6b-djinni-lora` es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3-0.6B. Lo desarrolla el usuario lahoda-dmytro en el marco de una asignatura universitaria de sistemas de inteligencia artificial, y resuelve una tarea muy concreta: normalizar ofertas de empleo en ucraniano a los filtros del portal de reclutamiento Djinni. A partir del texto libre de una vacante, el adaptador devuelve un objeto JSON con tres campos: `category` (una de 37 especializaciones), `experience` (uno de cinco niveles) y `english` (uno de seis niveles).

Se trata, por tanto, de un ajuste supervisado (SFT) con LoRA y no de un modelo fundacional nuevo. El modelo base Qwen3-0.6B aporta la arquitectura transformer y el conocimiento lingüístico del ucraniano; el adaptador, de apenas 10,1 millones de parámetros entrenables (1,67 % del total), especializa la salida hacia un formato estructurado y un vocabulario cerrado. Su relevancia actual es práctica: demuestra que con un modelo de 0,6B parámetros y un entrenamiento de 20 minutos en una GPU T4 se puede superar de forma clara a modelos mayores con prompting detallado en una tarea de extracción estructurada.

El repositorio pesa 0,1 GB y se distribuye bajo licencia Apache-2.0, igual que el modelo base. La ficha se centra en el adaptador; cualquier uso fuera de la tarea de normalización de vacantes requeriría descartarlo y emplear el modelo base directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA sobre todas las capas lineales |
| Parametros totales | Modelo base Qwen3-0.6B (0,6B) + adaptador de 10,1 millones de parametros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens durante el entrenamiento (el modelo base soporta mas, pero el adaptador se entreno con `max_length=1024`) |
| Tipos de cuantizacion | No especificados en la model card; el adaptador se entreno en fp16 |
| Idiomas soportados | Ucraniano (entrada y salida); el modelo base soporta multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el base Qwen3-0.6B por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-0.6B, un transformer decoder-only. La configuracion LoRA es `r=16`, `lora_alpha=32`, `lora_dropout=0.05` y `target_modules="all-linear"`, es decir, se inyectan matrices de bajo rango en todas las capas lineales del modelo. El entrenamiento se realizo con TRL `SFTTrainer`, calculando la perdida solo sobre los tokens de la respuesta del asistente y desactivando el modo de razonamiento del modelo base (`enable_thinking=False`).

Los datos provienen del dataset `lang-uk/recruitment-dataset-job-descriptions-ukrainian` (licencia MIT), con etiquetas tomadas de los campos `Primary Keyword`, `Exp Years` y `English Level` que rellena el empleador. Se eliminaron duplicados y categorias raras, se truncaron los textos a 2000 caracteres y se hizo un split sin solapamiento: 2000 ejemplos de entrenamiento, 200 de validacion y 300 de test. El entrenamiento consistio en 1 epoca (228 pasos), batch efectivo de 8 mediante acumulacion de gradientes, learning rate 2e-4 con scheduler cosine y warmup de 10 pasos, `max_length=1024`, precision fp16 y gradient checkpointing. Se ejecuto en una Tesla T4 de Google Colab en 20,5 minutos con un pico de memoria de 1,56 GB.

## Capacidades

- Extraccion estructurada: convierte el texto libre de una vacante en ucraniano en un JSON con los campos `category`, `experience` y `english`.
- Clasificacion cerrada: `category` cubre 37 especializaciones de Djinni con al menos 100 vacantes en el dataset; `experience` admite `no_exp`, `1y`, `2y`, `3y`, `5y`; `english` admite `none`, `basic`, `pre`, `intermediate`, `upper`, `fluent`.
- Generacion de JSON valido: alcanza un 99,3 % de JSON valido en el conjunto de test.
- Salida determinista en el ejemplo de uso de la model card (`do_sample=False`), adecuada para pipelines de datos.
- Modo de razonamiento desactivado: el adaptador se entreno con `enable_thinking=False`, por lo que no se espera que emita etiquetas think.
- No soporta tool calling ni function calling de forma nativa; es un adaptador de tarea unica.
- No tiene capacidades de vision, audio ni agentes multi-paso.
- Capacidad multilingue limitada a la tarea: el modelo base es multilingue, pero el adaptador solo se entreno con vacantes en ucraniano.

## Casos de uso

- Normalizacion de ofertas de empleo para portales de reclutamiento: dado el texto de una vacante en ucraniano, el adaptador devuelve la categoria, el nivel de experiencia y el nivel de ingles en el esquema exacto de Djinni, lo que permite indexar y filtrar vacantes de forma automatica.
- Enriquecimiento de bases de datos de ofertas: procesar en lote vacantes historicas o de terceros para rellenar campos estructurados que el empleador no ha rellenado manualmente, con un coste de inferencia minimo al usar un modelo de 0,6B.
- Preetiquetado asistido para moderadores: el adaptador propone una clasificacion inicial que un revisor humano valida, reduciendo el trabajo manual en el alta de vacantes.
- Construccion de datasets etiquetados: usar el adaptador como anotador debil para generar etiquetas preliminares sobre nuevos corpus de vacantes ucranianas, que despues se revisan.
- Filtrado y busqueda semantica: convertir vacantes a los campos estructurados de Djinni para alimentar un motor de busqueda con filtros por categoria, experiencia e ingles.
- Prototipado rapido y docencia: el adaptador sirve como ejemplo reproducible de SFT con LoRA en una GPU de consumo (T4), con un coste de entrenamiento de unos 20 minutos, util para cursos y laboratorios.
- Validacion de calidad de datos: detectar vacantes cuyo texto no encaja con la categoria declarada por el empleador, comparando la prediccion del adaptador con la etiqueta original.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test (300 vacantes), segun la model card:

| Metrica | Qwen3-0.6B, prompt detallado | Qwen3-1.7B, prompt detallado | Qwen3-0.6B + este adaptador |
|---|---|---|---|
| JSON valido | 85,3 % | 84,3 % | 99,3 % |
| category (acierto) | 26,7 % | 54,0 % | 74,0 % |
| experience (acierto) | 10,7 % | 32,0 % | 57,0 % |
| english (acierto) | 18,3 % | 25,7 % | 52,3 % |
| Los tres campos correctos | 1,0 % | 6,7 % | 24,3 % |

El adaptador supera al modelo base con prompting detallado y tambien a Qwen3-1.7B con prompting detallado en todas las metricas, con un coste de inferencia mucho menor.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,6B en fp16 ocupa aproximadamente 1,2 GB de pesos; en cuantizacion de 8 bits baja a unos 0,7 GB y en 4 bits a unos 0,4 GB. El adaptador anade unos 40 MB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; una Tesla T4, RTX 3060, RTX 4060 o superior es suficiente. El entrenamiento se realizo en una T4 con un pico de 1,56 GB.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con 4 GB o mas, e incluso en CPU con llama.cpp u Ollama si se fusiona el adaptador con el modelo base.
- Opciones de despliegue: transformers + PEFT (como en el ejemplo de la model card), vLLM y TGI tras fusionar el adaptador con el modelo base (`merge_and_unload`), y llama.cpp u Ollama si se exporta a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera una latencia muy baja (decenas de milisegundos por peticion en GPU), pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-0.6b-djinni-lora | 0,6B + 10,1M (adaptador) | 1024 (entrenamiento) | Normalizacion de vacantes ucranianas a JSON | Apache-2.0 | Hugging Face |
| Qwen3-0.6B (base) | 0,6B | Mayor que 1024 (segun modelo base) | Generacion de texto general | Apache-2.0 | Hugging Face |
| Qwen3-1.7B (base) | 1,7B | Mayor que 1024 (segun modelo base) | Generacion de texto general | Apache-2.0 | Hugging Face |

No se dispone de informacion sobre otros adaptadores especializados en la misma tarea de normalizacion de vacantes ucranianas.

## Limitaciones y advertencias

- Los campos `experience` y `english` a menudo no se pueden inferir del texto: el empleador los elige en un formulario del sitio. El modelo tiende a responder `none` para el ingles y a subestimar la experiencia en un nivel.
- La categoria `Other` tiene limites difusos y es la principal fuente de errores en `category`.
- El adaptador esta disenado solo para esta tarea: en consultas generales, la calidad de las respuestas del modelo base con el adaptador empeora respecto al modelo base sin adaptar.
- Los datos son vacantes de 2020 a 2023; la distribucion de categorias y requisitos cambia con el tiempo, por lo que puede requerir reentrenamiento.
- No se han publicado datos sobre sesgos especificos; al entrenarse con etiquetas de empleadores, puede heredar sesgos de clasificacion de esos empleadores.
- Riesgo de alucinacion en la salida JSON: aunque el 99,3 % de las salidas son JSON valido, los valores de los campos pueden ser incorrectos (24,3 % de acierto en los tres campos).
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-0.6B tambien debe cumplir su propia licencia Apache-2.0.
- El adaptador se entreno con `max_length=1024`; entradas mas largas pueden degradar el rendimiento aunque el modelo base soporte contextos mayores.
- No hay informacion sobre el rendimiento en idiomas distintos del ucraniano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lahoda-dmytro/qwen3-0.6b-djinni-lora
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/lang-uk/recruitment-dataset-job-descriptions-ukrainian
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria TRL: https://github.com/huggingface/trl
