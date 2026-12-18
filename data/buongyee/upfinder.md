# buongyee/UPFinder

## Resumen

UPFinder es un conjunto de adaptadores LoRA publicados por el usuario buongyee sobre el modelo base `meta-llama/Llama-3.2-1B`, configurado como clasificador de secuencias (`AutoModelForSequenceClassification`). Su proposito es clasificar alimentos a partir de su descripcion textual y su lista de ingredientes, asignandoles una categoria de procesamiento NOVA (1 a 4) o una subcategoria alimentaria (18 clases). El entrenamiento se realizo con datos de recuerdo dietetico de 24 horas del estudio NHANES.

El repositorio incluye dos subcarpetas de adaptadores: `nova/`, con 4 etiquetas (la salida 0-3 se mapea a NOVA 1-4 mediante `pred + 1`), y `subcategories/`, con 18 etiquetas. La entrada esperada sigue la plantilla `"Food description: {desc}. Ingredients: {ingredients}"` con una longitud maxima de 128 tokens. El modelo base Llama-3.2-1B tiene 1.240 millones de parametros y una ventana de contexto de 128.000 tokens, aunque en esta aplicacion el texto se trunca a 128 tokens.

Es relevante porque aplica un LLM pequeno mediante PEFT/LoRA a una tarea de clasificacion estructurada en el ambito de la nutricion, un caso de uso poco cubierto por modelos generalistas. No obstante, el repositorio no presenta descargas ni likes, no declara licencia propia y no publica metricas de evaluacion, por lo que debe considerarse un artefacto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 1B) con cabecera de clasificacion de secuencias y adaptadores LoRA (PEFT) |
| Parametros totales | 1.240 millones en el modelo base; tamano del repo 1,1 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; truncado a 128 tokens en la plantilla de entrada del adaptador |
| Tipos de cuantizacion | no disponible (pesos en safetensors; los adaptadores LoRA pueden cargarse sobre el base cuantizado, aunque no se documenta) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible en el repositorio; el modelo base requiere aceptar la licencia Llama 3.2 en Hugging Face |
| Formato de pesos | safetensors (adaptadores LoRA via PEFT) |
| Tarea | text-classification |
| Etiquetas | 4 (NOVA) y 18 (subcategorias) |
| Biblioteca | peft |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-1B`, un transformer decoder-only de 1.240 millones de parametros con atencion causal y RoPE, al que se anade una cabecera de clasificacion de secuencias (`num_labels` de 4 o 18 segun la subcarpeta). Sobre esa base se entrenan adaptadores LoRA de bajo rango mediante la libreria PEFT, lo que permite ajustar la tarea sin modificar los pesos del modelo base. El tokenizador se carga desde el propio repositorio y se redimensionan los embeddings del base para alinearlos con el vocabulario del adaptador.

Los datos de entrenamiento proceden de los recuerdos dieteticos de 24 horas del estudio NHANES, un conjunto de encuestas nutricionales de poblacion estadounidense. No se documenta el numero de ejemplos, la composicion exacta del dataset, el proceso de etiquetado ni si se aplico algun tipo de ajuste adicional (RLHF, DPO u otro). Tampoco se especifican hiperparametros del entrenamiento LoRA (rango, alpha, tasa de aprendizaje, epocas) ni detalles sobre la estrategia de truncado a 128 tokens.

## Capacidades

- Clasificacion de alimentos en categorias NOVA (1 a 4) a partir de descripcion e ingredientes.
- Clasificacion de alimentos en 18 subcategorias alimentarias.
- Procesamiento de texto en formato estructurado (`Food description` + `Ingredients`) con truncado a 128 tokens.
- Inferencia mediante `transformers` + `peft` sobre el modelo base Llama-3.2-1B.
- No es un modelo generativo en esta configuracion: la cabecera de clasificacion devuelve logits sobre las clases definidas.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: no disponibles (los datos de entrenamiento provienen de NHANES, en ingles).

## Casos de uso

- Etiquetado automatico de alimentos en estudios epidemiologicos: el adaptador `nova/` permite asignar la categoria NOVA a registros dieteticos de encuestas como NHANES, acelerando el procesamiento de grandes volumenes de recuerdos de 24 horas que de otro modo requieren revision manual.
- Clasificacion de subcategorias en bases de datos nutricionales: con el adaptador `subcategories/` se pueden agrupar descripciones e ingredientes en 18 subcategorias para construir o depurar bases de datos de composicion de alimentos.
- Analisis de dietas en aplicaciones de salud: integrado en un pipeline que recibe la descripcion de una comida y sus ingredientes, el modelo devuelve la categoria NOVA para estimar la proporcion de alimentos ultraprocesados en la dieta de un usuario.
- Filtrado y auditoria de catalogos de productos: en plataformas de comercio o de etiquetado nutricional, el modelo puede preclasificar productos a partir de su descripcion e ingredientes antes de la revision humana.
- Investigacion en nutricion y salud publica: permite reproducir o ampliar clasificaciones NOVA sobre conjuntos historicos de datos dieteticos con un coste computacional bajo, dado que el modelo base es de 1B parametros.
- Prototipado de asistentes nutricionales: como componente de clasificacion dentro de un sistema mayor que genere recomendaciones, el adaptador aporta la etiqueta de procesamiento del alimento sin requerir un LLM grande.
- Docencia y experimentacion con PEFT: el repositorio sirve como ejemplo practico de ajuste LoRA de un modelo Llama 3.2 1B para clasificacion de secuencias con dos cabeceras distintas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de exactitud, F1, matriz de confusion ni comparaciones con otros clasificadores de alimentos o de categorias NOVA.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Llama-3.2-1B en precision completa (fp32) ocupa aproximadamente 5 GB; en bf16/fp16, unos 2,5 GB; en cuantizacion de 8 bits, alrededor de 1,3 GB, y en 4 bits, en torno a 0,7-0,9 GB. A esto se suman los adaptadores LoRA, de tamano reducido (el repo completo ocupa 1,1 GB, incluyendo ambos adaptadores y el tokenizador).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM puede ejecutar el modelo en bf16 o cuantizado (RTX 3060, RTX 4060, RTX 4090). Para lotes grandes o entrenamiento, se recomiendan A100, H100 o L40S.
- Cabe en GPU consumer: si, en tarjetas como RTX 3050 8 GB, RTX 3060 12 GB, RTX 4060 8 GB o superiores, incluso en fp16.
- Opciones de despliegue: `transformers` + `peft` (metodo documentado en la model card). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, aunque al ser un modelo Llama 3.2 1B con cabecera de clasificacion, la conversion a GGUF para llama.cpp requeriria adaptar la cabecera de clasificacion.
- Latencia y throughput estimados: no disponibles. Con 1B parametros y entradas de 128 tokens, la inferencia en una GPU consumer deberia ser del orden de milisegundos por ejemplo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia estructural, el modelo se apoya en `meta-llama/Llama-3.2-1B` (1.240 millones de parametros, contexto de 128.000 tokens, licencia Llama 3.2), pero no se conocen otros adaptadores LoRA publicos para clasificacion NOVA de alimentos con los que compararlo directamente.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UPFinder (buongyee) | 1.240 M (base) + LoRA | 128 tokens en la plantilla | Clasificacion NOVA y subcategorias | no disponible | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-1B | 1.240 M | 128.000 tokens | Generacion de texto | Llama 3.2 | Hugging Face (requiere aceptar licencia) |
| Alternativas de clasificacion NOVA | no disponible | no disponible | Clasificacion NOVA | no disponible | no disponible |

## Limitaciones y advertencias

- No se declara licencia en el repositorio. El uso comercial queda condicionado por la licencia del modelo base Llama 3.2, que debe aceptarse en Hugging Face y que establece restricciones especificas (incluida la politica de uso aceptable de Meta).
- El modelo se entrena con datos de NHANES, de poblacion estadounidense, por lo que puede presentar sesgos hacia alimentos, marcas y descripciones tipicas de ese contexto y no generalizar bien a otras poblaciones o idiomas.
- La entrada se trunca a 128 tokens, lo que puede perder informacion relevante en descripciones o listas de ingredientes largas.
- No se publican metricas de evaluacion, por lo que se desconoce la exactitud real del clasificador y el riesgo de errores de clasificacion en categorias NOVA o subcategorias.
- El modelo no es generativo en esta configuracion: no produce explicaciones ni texto, solo etiquetas; no debe usarse para recomendaciones nutricionales directas sin validacion humana.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026, lo que sugiere que no ha sido validado por la comunidad.
- Los adaptadores requieren cargar el modelo base y redimensionar los embeddings del tokenizador; un uso incorrecto de `pad_token_id` o del mapeo `pred + 1` para NOVA puede producir etiquetas erroneas.
- No se documenta el proceso de etiquetado de los datos de entrenamiento, por lo que la calidad de las etiquetas de referencia es desconocida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/buongyee/UPFinder
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Estudio NHANES (referencia de los datos de entrenamiento): https://www.cdc.gov/nchs/nhanes/index.htm
- Libreria PEFT: https://huggingface.co/docs/peft/index
- Libreria Transformers: https://huggingface.co/docs/transformers/index
