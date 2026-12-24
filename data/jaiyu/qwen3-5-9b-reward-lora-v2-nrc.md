# jaiyu/Qwen3.5-9B-reward-lora-v2-NRC

## Resumen

Qwen3.5-9B-reward-lora-v2-NRC es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen3.5-9B para una tarea muy concreta: la prediccion de valoraciones numericas en escala 1-7 para palabras individuales, conocida en la model card como tarea de "reward" o "word-ratings". Lo publica el usuario jaiyu en Hugging Face bajo licencia Apache 2.0 y ocupa un repositorio minimo (0,0 GB), coherente con un adaptador de ~1,97 millones de parametros entrenables.

El adaptador se ha ajustado sobre los splits filtrados de NRC de WorryWords (4.313 palabras de entrenamiento, 479 de validacion y 1.000 de test aisladas y nunca vistas durante el entrenamiento ni la seleccion). En el conjunto de test alcanza un MAE de 0,376 y una correlacion Pearson de 0,900 frente a la media de los anotadores humanos, lo que lo posiciona como una alternativa ligera y replicable a modelos especializados para evaluar palabras en tareas de motivacion y procesamiento emocional.

Su relevancia actual es metodologica: muestra un pipeline completo (prompt zero-shot, sin modo de razonamiento activado, decodificacion greedy, hiperparametros documentados y validacion por epocas) que permite reproducir la evaluacion y aplicar el adaptador como funcion de recompensa o analisis lexico en castellano y otros idiomas segun la cobertura del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3.5-9B, arquitectura hibrida de 32 capas con 8 capas de atencion completa |
| Parametros totales | 1.966.080 parametros entrenables en el adaptador; el modelo base Qwen3.5-9B no se incluye en el repositorio |
| Parametros activos | No aplica (no es un modelo MoE; el adaptador es denso y se aplica sobre capas de atencion completa) |
| Longitud de contexto | Entrenado con max_length 1024; la ventana nativa del modelo base no se detalla en la model card |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base cargado) |
| Idiomas soportados | No disponible (depende del modelo base Qwen/Qwen3.5-9B) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

Hiperparametros relevantes del adaptador: LoRA con r=8, alfa=16, dropout=0,0, aplicado a los modulos q_proj, k_proj, v_proj y o_proj; tasa de aprendizaje 1e-4 con planificador constante, batch efectivo 16 (micro-batch 8 con acumulacion de gradientes 2), semilla 42 y 3 epocas planificadas y ejecutadas.

## Arquitectura y entrenamiento

El adaptador se entrena sobre el modelo base Qwen/Qwen3.5-9B, que segun la model card es un modelo hibrido de 32 capas en el que solo 8 capas emplean atencion completa (full-attention) y el resto usa una variante de atencion alternativa; el adaptador se aplica unicamente a los modulos de proyeccion (q, k, v, o) de esas 8 capas. No se utiliza el checkpoint Open-Jev ni la "cabeza Jev", es decir, el adaptador no incluye ninguna cabecera especifica de la tarea y debe combinarse con el modelo base.

El entrenamiento emplea los splits filtrados de NRC de la tarea de reward (4.313 ejemplos de entrenamiento, 479 de validacion, 1.000 de test aisladas) con el prompt zero-shot numero 0 del experimento de valoracion del 13 de julio de 2026, que incluye un mensaje de sistema y un mensaje de usuario con la forma "Word: <word>", renderizado con `enable_thinking=False` (etiquetas think desactivadas) y decodificacion greedy. Se eligio la epoca 3 por mejor MAE de validacion (0,380 frente a 0,441 y 0,390 en las anteriores), con RMSE 0,475 y Pearson 0,894 en validacion; el test final sobre 1.000 palabras obtiene MAE 0,376, RMSE 0,478, Pearson 0,900 y Spearman 0,895. No se documentan tecnicas de RLHF, DPO ni datos sinteticos; el objetivo de entrenamiento es de ajuste supervisado sobre las valoraciones humanas medias.

## Capacidades

- Prediccion de valoraciones numericas 1-7 para palabras individuales (tarea de "word-ratings" / "reward"), devueltas en el formato `{"<word>": <rating>}`.
- Clasificacion de palabras en contextos de worry y motivacion (WorryWords / NRC) mediante la combinacion del adaptador con el modelo base.
- Ejecucion determinista con decodificacion greedy (equivalente a temperatura 0), lo que facilita la reproducibilidad de evaluaciones.
- Funcionamiento sin modo de razonamiento explícito (etiquetas think desactivadas), reduciendo longitud de salida y latencia.
- Mantiene las capacidades generativas subyacentes del modelo base Qwen3.5-9B (multimodalidad entrada de imagen y texto segun la API `AutoModelForImageTextToText`), aunque el adaptador solo fue entrenado y validado para la tarea de valoracion.
- No se documenta soporte especifico de tool calling, function calling, agentes o razonamiento multi-paso en este adaptador.

## Casos de uso

- Evaluacion lexica automatizada en estudios de psicologia: puntuar una lista de palabras con la escala 1-7 usando el prompt zero-shot documentado, obteniendo valores comparables a la media de anotadores humanos (MAE 0,376 sobre 1.000 palabras de test aisladas).
- Construccion de funciones de recompensa (reward models) para entrenamiento con RL: usar la valoracion generada como señal escalar en pipelines de ajuste (por ejemplo, PPO, GRPO y similares) donde el objetivo sea preservar o aumentar un rasgo semantico medido en palabras.
- Filtrado de vocabularios para aplicaciones conversacionales: puntuar listas de terminos (por ejemplo, hospitales, finanzas, salud mental) para seleccionar terminologia con cierta carga emotiva o motivacional antes de construir prompts y guiones.
- Sistemas de analisis de opinion y salud mental: combinar el adaptador con el modelo base para asignar una puntuacion 1-7 a palabras clave extraidas de textos y agregar resultados por documento.
- Benchmarking de modelos grandes: emplear el adaptador como referencia reproducible (prompt, semilla y epocas documentadas) para comparar otros modelos o adaptadores en la misma tarea de word-ratings usando el mismo split de 1.000 palabras.
- Validacion de investigaciones sobre léxico emocional: auditar anotaciones humanas mediante la prediccion del modelo, detectando palabras con discrepancias altas entre valoracion humana y prediccion.
- Docencia y experimentacion con PEFT: usar el repositorio como ejemplo completo de adaptador LoRA (r=8, alfa=16) con hiperparametros, histograma de validacion por epoca y script de uso con transformers y peft.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test aislado de 1.000 palabras (la model card indica que estas 1.000 palabras nunca se tocaron durante entrenamiento ni seleccion):

| Conjunto | n | MAE | RMSE | Pearson | Spearman |
|---|---:|---:|---:|---:|---:|
| Test (1.000 palabras) | 1.000 | 0,376 | 0,478 | 0,900 | 0,895 |
| Validacion, epoca 1 | 479 | 0,441 | 0,552 | 0,873 | 0,875 |
| Validacion, epoca 2 | 479 | 0,390 | 0,491 | 0,883 | 0,888 |
| Validacion, epoca 3 (seleccionada) | 479 | 0,380 | 0,475 | 0,894 | 0,896 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones numericas directas con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa ~8 MB (1,97 M parametros en bfloat16) y el modelo base Qwen3.5-9B domina el consumo. En bfloat16, un modelo de 9B requiere aproximadamente 18-20 GB de VRAM para pesos, mas overhead de contexto; en cuantizacion 8 bits, unos 9-10 GB; en 4 bits, unos 5-6 GB. No hay cifras oficiales de la model card.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S 48 GB para bfloat16 con contexto de 1024 tokens y margen holgado; RTX 4090 24 GB puede ejecutar el modelo en bfloat16 si se ajusta el contexto y se usa FlashAttention o una cuantizacion 8 bits.
- GPU de consumo popular: el modelo en 4 bits puede caber en tarjetas de 8-12 GB como RTX 4070 o RTX 3060 Ti, siempre que el framework de inferencia soporte cuantizacion y el modelo base se cargue en ese formato.
- Opciones de despliegue: transformers con peft (segun el ejemplo de la model card), vLLM (soporta adaptadores LoRA), TGI (con soporte de adaptadores), y para GPU de consumo llama.cpp si existe una distribucion GGUF del modelo base Qwen3.5-9B combinable con el adaptador en formato compatible. La model card solo documenta el uso con transformers y peft.
- Latencia y throughput: no se han publicado mediciones. Con contexto corto (1024 tokens) y decodificacion greedy, la latencia dominante vendra del modelo base; el adaptador anade una sobrecarga minima.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-reward-lora-v2-NRC | 1,97 M entrenables sobre base 9B | 1024 (entrenamiento) | Test MAE 0,376, Pearson 0,900 | Apache 2.0 | Hugging Face (repo propio) |
| Qwen/Qwen3.5-9B base | 9B | no disponible | Sin adaptador de valoracion documentado | segun model card del base | Hugging Face |
| Checkpoint Open-Jev (mencionado como alternativa) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otros adaptadores LoRA de la misma familia (Qwen2.5) | no disponible | no disponible | la model card menciona que se utilizo diferentemente el batch (2 x 8 frente a 8 x 2) | no disponible | no disponible |

La informacion disponible no permite comparar de forma directa con otros modelos de la misma categoria, ya que solo se cita el base Qwen3.5-9B y el checkpoint Open-Jev sin estadisticas propias.

## Limitaciones y advertencias

- El adaptador solo esta entrenado y evaluado para la tarea de valoracion 1-7 de palabras en el conjunto WorryWords/NRC; usarlo fuera de ese dominio puede dar predicciones sin validez.
- Requiere cargar el modelo base Qwen/Qwen3.5-9B (9B) y no funciona de forma autonoma; el repositorio no incluye los pesos base.
- No se documentan los idiomas soportados ni la composicion linguistica del dataset de entrenamiento, por lo que el comportamiento fuera del ingles es incierto.
- No se han publicado analisis de sesgos; se desconoce el sesgo del adaptador en subgrupos demograficos o tipos de palabras (jerga, terminos tecnicos, palabras en otros idiomas).
- Riesgo de alucinacion y de valores fuera de rango si se cambia el prompt, se activa el pensamiento (etiquetas think) o se usa decodificacion con muestreo; el entrenamiento se hizo con prompt concreto, etiquetas think desactivadas y decodificacion greedy.
- El entrenamiento se realizo con max_length 1024 y solo 3 epocas sobre 4.313 ejemplos; el modelo puede sobreajustar o degradarse en dominios con distribuciones distintas a las de NRC/WorryWords.
- Licencia Apache 2.0 del adaptador (uso comercial permitido), pero el uso comercial queda supeditado a lo que establezca la licencia del modelo base Qwen/Qwen3.5-9B, que debe verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo dia; no hay historial de uso ni de mantenimiento.
- El tamano del repositorio es 0,0 GB, lo que debe interpretarse como que solo contiene el adaptador, no los pesos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/jaiyu/Qwen3.5-9B-reward-lora-v2-NRC
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper o blog del modelo base y del adaptador: no disponible en la informacion proporcionada
