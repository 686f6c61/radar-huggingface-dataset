# ghqi/UPFinder

## Resumen

UPFinder es un conjunto de adaptadores LoRA publicados por el usuario ghqi sobre el modelo base `meta-llama/Llama-3.2-1B`, configurado como clasificador de secuencias (`text-classification`) para analizar alimentos a partir de su descripcion e ingredientes. El modelo resuelve dos tareas concretas: asignar la categoria NOVA de procesamiento industrial (4 clases) y predecir la subcategoria alimentaria (18 clases). Fue entrenado con datos de recuerdo dietetico de 24 horas de la encuesta NHANES.

El repositorio contiene dos subcarpetas independientes (`nova/` y `subcategories/`), cada una con su propio adaptador LoRA. El modelo base es un transformer decoder-only de 1.000 millones de parametros con ventana de contexto de 128.000 tokens, aunque la plantilla de entrada del adaptador limita el texto a 128 tokens. El pipeline declarado es `text-classification` y la libreria es PEFT.

Su relevancia es limitada pero especifica: ofrece una aproximacion reproducible a la clasificacion automatica de alimentos ultraprocesados (NOVA) y subcategorias dieteticas, un problema relevante en epidemiologia nutricional y en el analisis de encuestas alimentarias. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y no declara licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 1B) con adaptadores LoRA para clasificacion de secuencias |
| Parametros totales | 1.000 millones en el modelo base (adaptadores LoRA adicionales, tamano no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; la plantilla de entrada del adaptador usa `max_length=128` |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible en la model card; el modelo base requiere aceptar la licencia Llama 3.2 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

UPFinder no es un modelo entrenado desde cero, sino dos adaptadores LoRA (Low-Rank Adaptation) montados sobre `meta-llama/Llama-3.2-1B` con una cabeza de clasificacion de secuencias. El modelo base es un transformer decoder-only de 1.000 millones de parametros con atencion causal estandar y un vocabulario amplio; los adaptadores congelan los pesos del base y entrenan matrices de bajo rango para las dos tareas de clasificacion.

El entrenamiento se realizo sobre datos de recuerdo dietetico de 24 horas de NHANES (National Health and Nutrition Examination Survey). La entrada sigue la plantilla `"Food description: {desc}. Ingredients: {ingredients}"` con truncado a 128 tokens. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Clasificacion de alimentos en la categoria NOVA de procesamiento industrial (4 clases: NOVA 1 a 4; la salida del modelo es 0-3 y se mapea con `pred + 1`).
- Clasificacion de alimentos en 18 subcategorias dieteticas.
- Procesamiento de texto corto (hasta 128 tokens) con descripcion del alimento e ingredientes.
- No es un modelo generativo en su uso declarado: el pipeline es `text-classification` y devuelve logits sobre las clases.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: no disponibles (la model card no declara idiomas; la plantilla de entrada esta en ingles).

## Casos de uso

- Clasificacion automatica de alimentos en encuestas dieteticas: el adaptador `nova/` permite etiquetar cada alimento de un recuerdo de 24 horas con su categoria NOVA, agilizando el analisis epidemiologico de consumo de ultraprocesados en cohortes grandes.
- Analisis de bases de datos de ingredientes: el adaptador `subcategories/` asigna una de 18 subcategorias a partir de la descripcion y los ingredientes, util para normalizar catalogos de productos alimentarios.
- Investigacion en nutricion y salud publica: clasificar alimentos en NOVA 4 (ultraprocesados) para estudiar asociaciones con obesidad, diabetes o enfermedades cardiovasculares en estudios observacionales.
- Enriquecimiento de etiquetado en aplicaciones de dietetica: integrar el clasificador en un pipeline que reciba la descripcion textual de un alimento introducido por el usuario y devuelva su nivel de procesamiento.
- Validacion de modelos de clasificacion alimentaria: servir como linea base reproducible (LoRA sobre Llama 3.2 1B) para comparar con clasificadores entrenados desde cero o con modelos mas grandes.
- Filtrado de catalogos de e-commerce o bases de datos de recetas: detectar productos ultraprocesados a partir de la lista de ingredientes para sistemas de recomendacion o etiquetado nutricional.
- Preprocesamiento para estudios de cohorte: procesar lotes de registros dieteticos de forma local con un modelo de 1B parametros, sin requerir GPU de gran memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de exactitud, F1, matriz de confusion ni comparaciones con otros clasificadores.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision completa (fp16/bf16) el modelo base de 1B requiere aproximadamente 2-3 GB de VRAM; con cuantizacion de 8 bits alrededor de 1,5 GB y en 4 bits cerca de 1 GB. Los adaptadores LoRA anaden una cantidad minima de memoria.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4090); tambien funciona en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers + PEFT (uso documentado en la model card), vLLM, llama.cpp u Ollama para el modelo base, TGI. Para clasificacion de secuencias con adaptadores LoRA, la ruta documentada es `transformers` con `PeftModel`.
- Latencia y throughput estimados: no disponibles. Al tratarse de entradas de 128 tokens y un modelo de 1B, la latencia esperada es baja en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia estructural, el propio modelo base `meta-llama/Llama-3.2-1B` es la alternativa natural para quien quiera reproducir el ajuste con sus propios datos, y los clasificadores especificos de alimentos basados en BERT o en modelos de lenguaje pequenos serian comparables en tarea, pero no se han encontrado datos que permitan una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UPFinder (ghqi/UPFinder) | 1B base + LoRA | 128.000 (base); 128 en el adaptador | Clasificacion NOVA y subcategorias | No disponible | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-1B | 1B | 128.000 | Generacion de texto | Llama 3.2 | Hugging Face (requiere aceptar licencia) |
| Otros clasificadores de alimentos | No disponible | No disponible | Clasificacion alimentaria | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento con datos NHANES (poblacion estadounidense) puede introducir sesgo hacia alimentos y categorias habituales en esa encuesta; no se documenta analisis de sesgo.
- Riesgo de alucinacion: al ser un clasificador de secuencias, no genera texto, pero puede asignar categorias incorrectas con alta confianza; no se publican metricas de calibracion ni de exactitud.
- Limitaciones de contexto o idioma: la plantilla de entrada esta en ingles y se trunca a 128 tokens, por lo que descripciones e ingredientes largos pueden perder informacion relevante. No se declaran idiomas soportados.
- Restricciones de licencia: la licencia del adaptador no esta disponible; el modelo base `meta-llama/Llama-3.2-1B` exige aceptar la licencia Llama 3.2 en Hugging Face, lo que condiciona el uso comercial del conjunto.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, no incluye metricas de evaluacion ni documentacion de hiperparametros de entrenamiento; el mapeo de etiquetas NOVA requiere aplicar `pred + 1`. El tamano del repo (1,1 GB) es notable para adaptadores LoRA, probablemente por incluir copias de tokenizador o pesos auxiliares. No se recomienda su uso en produccion sin una evaluacion propia sobre datos del dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/ghqi/UPFinder
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- NHANES (fuente de datos): https://www.cdc.gov/nchs/nhanes/index.htm
- NOVA food classification (referencia conceptual): no disponible en la informacion proporcionada
