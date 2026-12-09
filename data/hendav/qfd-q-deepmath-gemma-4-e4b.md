# HenDav/qfd-q-deepmath-gemma-4-e4b

## Resumen

QFD Q-head DeepMath × Gemma 4 E4B es un artefacto de decodificación, no un modelo de lenguaje completo. Lo publica Hen Davidov (usuario HenDav) como parte del trabajo «Q-Filtered Decoding: Tuning LLMs While Retaining Their Strengths», firmado junto a Bat-Sheva Einbinder, Yarin Gal, Yaniv Romano, Yee Whye Teh y Patrick Rebeschini. El repositorio contiene una única matriz de 2560 × 2560 que estima la probabilidad de fallo de cada token candidato durante la generación, aplicada sobre el estado oculto de la última capa de google/gemma-4-E4B-it y proyectada con la cabeza LM congelada del propio modelo base.

El problema que resuelve es concreto: mejorar la tasa de acierto en razonamiento matemático sin reentrenar los pesos del modelo. En cada paso de decodificación, QFD descarta los tokens cuya probabilidad estimada de conducir a una generación fallida supera un umbral (calibrado por nivel α mediante cuantiles conformales) y muestrea del resto en sus proporciones originales. Sobre el conjunto de test de DeepMath, el modelo base acierta el 69,2 % y QFD alcanza hasta el 72,7 % en el nivel α = 0,85.

Es relevante porque demuestra una vía de ajuste en tiempo de inferencia con un coste de almacenamiento mínimo (una matriz de 6,55 millones de parámetros) y sin tocar el modelo base. La contrapartida es que el artefacto solo tiene sentido acoplado a una revisión concreta de Gemma 4 E4B y a una configuración de muestreo fija (temperatura 1, top-k 64, top-p 0,95, razonamiento activado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matriz lineal (2560 × 2560) sobre el estado oculto de la última capa del modelo base; estimador de la función Q |
| Parametros totales | 6.553.600 (un único tensor `weight`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de google/gemma-4-E4B-it, no especificada en la información disponible) |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (los del modelo base, no declarados en el repositorio) |
| Licencia | MIT (la matriz); el modelo base se rige por su propia licencia y términos de uso |
| Formato de pesos | safetensors (`model.safetensors` con un tensor `weight`) más `config.json` |

## Arquitectura y entrenamiento

El artefacto no es un transformer: es una matriz M de 2560 × 2560 que se aplica al estado oculto h de la última capa de Gemma 4 E4B y se pasa por la cabeza LM congelada del modelo base, de modo que la puntuación de fallo de cada token candidato se calcula como 1 − σ(W_LM · M · h) en una sola pasada. El modelo base referenciado es la revisión `ee0ef6023621` de google/gemma-4-E4B-it, con arquitectura, tamaño y contexto propios que no se detallan en la información disponible.

El entrenamiento se basa en rollouts del modelo base sobre los prompts de entrenamiento de DeepMath (8 por prompt; 2 por prompt en validación), etiquetados según el criterio de éxito: que la respuesta final tras el razonamiento sea matemáticamente equivalente a la de referencia. El objetivo es entropía cruzada binaria entre el logit de cada token muestreado y la etiqueta de fallo de la generación (media sobre los tokens de una generación y después sobre el lote). Se optimiza un máximo de 30 épocas con tasa de aprendizaje 0,0001, 1000 pasos de warm-up, lote de 8 generaciones, parada temprana con paciencia 3 y semilla 0. La calibración usa el cuantil conformal de la probabilidad máxima de fallo por generación sobre las generaciones correctas de validación del modelo base (286 de 398), con un AUC de validación de 0,724 para predecir el fallo.

## Capacidades

- Filtrado de tokens en decodificación para mejorar la corrección en problemas de razonamiento matemático (tarea DeepMath).
- Estimación de la probabilidad de fallo por token candidato en una sola pasada, sin coste de múltiples evaluaciones por paso.
- Preservación explícita de las fortalezas del modelo base: el nivel α controla qué fracción de las generaciones correctas del base se conservan (del 97,2 % en α = 0,05 al 27,2 % en α = 0,85).
- Integración con la biblioteca value-steer mediante `QHead`, `make_engine` y `generate`, con control de semilla y detección de generaciones divergentes respecto al base (`forked`).
- No soporta tool calling, function calling, agentes, visión ni audio por sí mismo; cualquier capacidad de ese tipo dependería exclusivamente del modelo base, no documentada aquí.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de razonamiento matemático en investigación: usar el Q-head para medir cuánto se gana en tasa de acierto sobre DeepMath sin reentrenar Gemma 4 E4B, comparando niveles α y calculando la retención de aciertos del base.
- Reproducción de experimentos del paper: la biblioteca HenDav/qfd contiene los experimentos originales, y este repositorio permite replicar la curva α frente a tasa de éxito con la configuración de muestreo calibrada.
- Ajuste fino de políticas de decodificación en producción matemática: si el sistema ya sirve Gemma 4 E4B con temperatura 1, top-k 64 y top-p 0,95, el Q-head añade un filtro de bajo coste de memoria (una matriz de 6,55 M de parámetros) para reducir respuestas incorrectas.
- Estudio de calibración conformal: el artefacto sirve como ejemplo práctico de umbrales por nivel α derivados de cuantiles conformales sobre generaciones correctas de validación, útil para docencia o auditoría de métodos de control de riesgo.
- Análisis de divergencia base vs. filtrado: el campo `forked` de la salida permite identificar en qué generaciones QFD se separa del modelo base y estudiar si la separación correlaciona con correcciones o con regresiones.
- Base para transferir QFD a otras tareas o modelos: la metodología (rollouts etiquetados, BCE por token, calibración conformal) es reutilizable, y este repositorio sirve de plantilla de formato (`model.safetensors` + `config.json`) para publicar nuevos Q-heads.
- Comparación de coste/beneficio frente a fine-tuning completo: útil para decidir si merece la pena un ajuste en inferencia (sin tocar pesos) frente a un SFT/RLHF sobre el modelo base en dominios matemáticos acotados.

## Benchmarks y rendimiento

Resultados publicados en la model card para DeepMath sobre google/gemma-4-E4B-it (tasa de éxito del base: 0,692):

| α | Umbral de fallo | c sobre Q | Tasa de éxito QFD | Ganancia sobre base | Fracción de aciertos del base retenidos |
|---|---|---|---|---|---|
| 0,05 | 0,994137 | 0,005863 | 0,693 | +0,001 | 0,972 |
| 0,25 | 0,977745 | 0,022255 | 0,702 | +0,010 | 0,848 |
| 0,45 | 0,953163 | 0,046837 | 0,706 | +0,014 | 0,675 |
| 0,65 | 0,903292 | 0,096708 | 0,712 | +0,020 | 0,448 |
| 0,85 | 0,813288 | 0,186712 | 0,727 | +0,035 | 0,272 |

Dato adicional de validación: AUC de 0,724 para la probabilidad máxima de fallo como predictor de fallo, sobre 286 generaciones correctas de validación (de 398). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para el Q-head: despreciable; 6,55 M de parámetros en safetensors ocupan aproximadamente 26 MB en fp32 (13 MB en fp16), aunque el repositorio figura con 0,0 GB de tamaño.
- VRAM total: dominada por google/gemma-4-E4B-it, cuyos requisitos no se detallan en la información disponible.
- GPU recomendadas: no disponibles para el modelo base; el Q-head en sí no impone requisitos y puede ejecutarse en cualquier GPU que aloje el modelo base.
- ¿Cabe en GPU de consumo? El Q-head sí; el modelo base depende de su tamaño efectivo, no especificado aquí.
- Despliegue: la vía documentada es la biblioteca value-steer (`QHead.from_pretrained`, `make_engine`, `generate`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI; el formato de pesos es safetensors, no GGUF.
- Latencia y throughput: no disponibles. El método añade una multiplicación matriz-vector de 2560 × 2560 por paso de decodificación, pero no se publican cifras de latencia.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada artefactos comparables de QFD para otros modelos o tareas, ni alternativas de ajuste en inferencia con métricas equivalentes sobre DeepMath. La comparación natural sería contra el propio modelo base sin QFD (tasa de éxito 0,692), que ya aparece en la tabla de benchmarks.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere google/gemma-4-E4B-it en la revisión `ee0ef6023621`; con otra revisión o con pesos modificados los umbrales dejan de estar calibrados.
- Los umbrales están calibrados para una configuración de muestreo concreta (temperatura 1, top-k 64, top-p 0,95, razonamiento activado); cambiarla invalida la calibración.
- La ganancia es modesta y con compromiso: en α = 0,85 se gana 3,5 puntos de éxito pero se pierde el 72,8 % de las generaciones correctas del base; en α = 0,05 apenas se gana 0,1 punto.
- El AUC de validación (0,724) indica una capacidad predictiva de fallo moderada, con margen de error en la estimación por token.
- Dominio estrecho: solo matemáticas (DeepMath); no hay evidencia de transferencia a otras tareas.
- Riesgo de alucinación: el Q-head no verifica la corrección factual, solo estima la probabilidad de éxito según el criterio de equivalencia matemática; una respuesta puede pasar el filtro y seguir siendo incorrecta.
- Sesgos: no documentados; al no modificar los pesos, hereda los del modelo base.
- Idiomas: no declarados; el filtro se entrenó sobre prompts de DeepMath, presumiblemente en inglés, y no hay garantía en otros idiomas.
- Licencia: la matriz es MIT, pero el uso comercial exige cumplir la licencia y términos de google/gemma-4-E4B-it, que pueden ser más restrictivos.
- Madurez: 30 descargas y 0 likes en el momento de la consulta; repositorio de investigación, sin pipeline declarado ni garantías de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HenDav/qfd-q-deepmath-gemma-4-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Paper en arXiv: https://arxiv.org/abs/2612.11172
- Página del paper en Hugging Face: https://huggingface.co/papers/2612.11172
- Blog post: https://hendavidov.com/qfd/
- Biblioteca value-steer: https://github.com/HenDav/value-steer
- Experimentos del paper: https://github.com/HenDav/qfd
