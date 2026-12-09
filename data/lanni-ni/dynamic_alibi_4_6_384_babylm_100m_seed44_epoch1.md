# Lanni-ni/dynamic_alibi_4_6_384_babylm_100m_seed44_epoch1

## Resumen

El modelo `dynamic_alibi_4_6_384_babylm_100m_seed44_epoch1`, publicado por el usuario Lanni-ni en Hugging Face, es un modelo de generacion de texto de tipo transformer con atencion ALiBi dinamica (dynamic ALiBi) y codigo personalizado (`custom_code`). Con 45.694.080 parametros reales segun los pesos en safetensors, se enmarca en la categoria de modelos pequenos orientados a investigacion, no a produccion. El nombre del checkpoint sugiere que fue entrenado sobre el corpus BabyLM (un conjunto de datos de escala infantil, del orden de 100 millones de palabras) durante una epoca, con una semilla concreta (44) y una configuracion de cabezas y dimensiones denotada como 4_6_384.

La relevancia de este checkpoint es fundamentalmente experimental: permite estudiar como se comporta la atencion ALiBi dinamica frente a la atencion posicional estandar en regimenes de datos limitados, un tema activo en la investigacion sobre eficiencia de datos y adquisicion del lenguaje en modelos pequenos. No se trata de un modelo de proposito general ni de un asistente conversacional: su tamano y su regimen de entrenamiento lo sitúan como una pieza de laboratorio para ablaciones y comparativas.

La model card es la plantilla automatica de Hugging Face y no aporta informacion sustantiva sobre datos, licencia, idiomas ni evaluacion. Todos los datos tecnicos de esta ficha proceden de los metadatos del repositorio, de los tensores publicados y de la interpretacion del identificador del checkpoint, y se marcan como no disponibles aquellos que no constan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion ALiBi dinamica (dynamic_alibi); codigo personalizado (`custom_code`) |
| Parametros totales | 45.694.080 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el identificador sugiere 384, sin confirmar) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican versiones GGUF) |
| Idiomas soportados | no disponible (entrenamiento probable en ingles via BabyLM, sin confirmar) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con atencion ALiBi dinamica, implementada mediante codigo personalizado que debe cargarse con `trust_remote_code=True`. ALiBi (Attention with Linear Biases, paper arXiv:1910.09700) sustituye los embeddings posicionales por un sesgo lineal aplicado a las puntuaciones de atencion en funcion de la distancia entre tokens; la variante "dinamica" ajusta ese sesgo durante la inferencia, lo que en principio permite extrapolar a longitudes mayores que las vistas en entrenamiento. El identificador `4_6_384` apunta a una configuracion de 4 cabezas de atencion, 6 capas y dimension de modelo o de contexto de 384, aunque esta interpretacion no esta confirmada por el autor.

El entrenamiento se realizo sobre el corpus BabyLM (aproximadamente 100 millones de palabras, escala comparable a la exposicion linguistica infantil) durante una sola epoca, con semilla 44. No consta informacion sobre tokens exactos procesados, composicion del dataset, uso de RLHF o DPO, ni hiperparametros de entrenamiento. El prefijo `100m` del identificador es coherente con el regimen de datos de BabyLM mas que con el numero de parametros, que es de 45,7 millones.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el tamano del modelo y la escasez de datos de entrenamiento.
- Modelado del lenguaje en el dominio del corpus BabyLM (texto infantil y narrativo en ingles, presumiblemente).
- Extrapolacion posicional potencial gracias a ALiBi dinamica, aunque sin validacion publicada.
- No consta soporte de tool calling ni de function calling.
- No consta soporte de agentes ni de razonamiento multi-paso.
- No consta capacidad multilingue; el entrenamiento en BabyLM sugiere un sesgo fuerte hacia el ingles.
- No consta modo thinking, vision ni audio.

## Casos de uso

- Investigacion en eficiencia de datos: servir como linea base para comparar ALiBi dinamica frente a posiciones absolutas o rotatorias en regimenes de 100 millones de palabras, midiendo perplejidad en validacion de BabyLM.
- Ablaciones de sesgo posicional: entrenar variantes con la misma semilla y configuracion cambiando solo el mecanismo de atencion para aislar el efecto de ALiBi dinamica en tareas de dependencias largas.
- Estudio de extrapolacion de contexto: evaluar si el sesgo dinamico permite generar coherentemente mas alla de la longitud vista en entrenamiento, con prompts de longitud creciente.
- Analisis de adquisicion del lenguaje: comparar las curvas de aprendizaje y los errores sintacticos del modelo con datos de desarrollo infantil, en linea con la motivacion de BabyLM.
- Docencia y practicas: ejemplo compacto de transformer con codigo personalizado para ensenar como se implementa y se carga una variante de atencion no estandar en `transformers`.
- Generacion de texto controlada en dominios simples: completar frases o parrafos cortos de estilo narrativo o infantil para prototipos de bajo coste, aceptando la calidad limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion cumplimentada ni metricas de perplejidad, BLiMP, GLUE o similares.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,18 GB (45,7 M de parametros x 4 bytes), mas activaciones y cache KV, en torno a 0,5-1 GB en total para contextos cortos.
- VRAM estimada en fp16/bf16: aproximadamente 0,09 GB de pesos; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, T4, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en CPU: la inferencia en CPU es viable con latencias de decenas de milisegundos por token.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la via principal; llama.cpp, Ollama y vLLM requeririan conversion o soporte del codigo personalizado, no confirmado.
- Latencia y throughput: no disponibles; por tamano, se espera un throughput alto (cientos de tokens por segundo en GPU consumer) y una latencia por token muy baja.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dynamic_alibi_4_6_384_babylm_100m_seed44_epoch1 | 45,7 M | no disponible | ALiBi dinamica, BabyLM | no disponible | Hugging Face |
| Modelos BabyLM de referencia (p. ej. variantes GPT-2 pequenas del benchmark) | 10-100 M | 512-1024 | Posiciones absolutas o rotatorias | variable | Hugging Face |
| GPT-2 small | 124 M | 1024 | Transformer clasico | MIT | Hugging Face |

La comparativa cuantitativa de rendimiento no esta disponible porque el autor no publica evaluacion. Frente a GPT-2 small, este checkpoint tiene menos de la mitad de parametros y un regimen de entrenamiento mucho mas corto, por lo que no es un sustituto funcional; su interes es metodologico.

## Limitaciones y advertencias

- La model card es la plantilla automatica y no documenta sesgos, riesgos ni recomendaciones de uso.
- Riesgo alto de alucinacion y de texto incoherente por el reducido volumen de entrenamiento (una epoca sobre ~100 M de palabras) y el bajo numero de parametros.
- Sesgo linguistico probable hacia el ingles y hacia el registro del corpus BabyLM; el rendimiento en castellano es previsiblemente muy pobre.
- Licencia no disponible: no se puede asumir uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; auditar el repositorio antes de cargarlo.
- No apto para produccion, atencion al cliente, generacion de codigo ni tareas que exijan fiabilidad.
- La interpretacion de la configuracion (4 cabezas, 6 capas, 384) y de la longitud de contexto es inferida del identificador y no esta confirmada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lanni-ni/dynamic_alibi_4_6_384_babylm_100m_seed44_epoch1
- Paper de ALiBi (referenciado en los tags): https://arxiv.org/abs/1910.09700
- Proyecto BabyLM: https://babylm.github.io/
- Calculadora de impacto medioambiental citada en la model card: https://mlco2.github.io/impact
