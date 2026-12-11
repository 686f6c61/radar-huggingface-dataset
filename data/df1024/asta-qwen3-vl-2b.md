# DF1024/ASTA-Qwen3-VL-2B

## Resumen

ASTA-Qwen3-VL-2B es un adaptador LoRA publicado por el usuario DF1024 sobre el modelo base Qwen/Qwen3-VL-2B-Instruct, un modelo multimodal de tipo image-text-to-text desarrollado por Alibaba Qwen. El adaptador se entrena sobre el subconjunto ASTA-MMathCoT-20pct, formado por 13.669 ejemplos, y corresponde al resultado principal del articulo *ASTA: Answer and Step-Trajectory Alignment for Multimodal Reasoning Data Curation*, aceptado en AAAI 2027.

El objetivo del adaptador es mejorar el razonamiento matematico multimodal del modelo base mediante una curación de datos que alinea tanto la respuesta final como la trayectoria de pasos intermedios. No se trata de un modelo completo, sino de un conjunto de pesos LoRA que debe cargarse sobre Qwen3-VL-2B-Instruct con PEFT, lo que implica que hereda la arquitectura, el contexto y las capacidades del modelo base.

La relevancia actual reside en el interes creciente por el razonamiento multimodal en modelos pequenos (2B parametros) y por tecnicas de curacion de datos que permiten mejorar el rendimiento sin aumentar el tamano del modelo. El repositorio tiene un tamano de 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal Qwen3-VL (image-text-to-text) |
| Parametros totales | No disponible (el adaptador LoRA es un subconjunto; el base tiene 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen3-VL-2B-Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible (se remite a los terminos del repositorio Qwen/Qwen3-VL-2B-Instruct) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se implementa con PEFT (version recomendada 0.17.1) y se carga sobre Qwen3VLForConditionalGeneration de Transformers 4.57.3. La arquitectura subyacente es la del modelo Qwen3-VL-2B-Instruct, un transformer multimodal que procesa imagenes y texto para generar respuestas. El adaptador en si es un conjunto de matrices LoRA de bajo rango que modifican los pesos del modelo base sin alterar su estructura.

El entrenamiento se realiza sobre el subconjunto ASTA-MMathCoT-20pct, compuesto por 13.669 ejemplos derivados del dataset MMathCoT-1M (20 % del total). La innovacion metodologica del trabajo ASTA es la alineacion conjunta de la respuesta (answer) y la trayectoria de pasos (step-trajectory), lo que busca que el modelo no solo acierte el resultado final sino que produzca cadenas de razonamiento coherentes. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal: el modelo base Qwen3-VL-2B-Instruct procesa entradas de imagen y texto, y el adaptador refuerza el razonamiento matematico sobre esas entradas.
- Razonamiento matematico paso a paso: el entrenamiento con alineacion de trayectoria busca mejorar la calidad de las cadenas de razonamiento intermedias en problemas matematicos multimodales.
- Respuesta a preguntas visuales (VQA) y tareas image-text-to-text, segun el pipeline declarado.
- Capacidades del modelo base (tool calling, agentes, multilingue) no confirmadas para este adaptador en la informacion proporcionada.
- No se documentan capacidades de audio ni modos de pensamiento explicitos para el adaptador.

## Casos de uso

- Investigacion en curacion de datos multimodales: el adaptador sirve como artefacto reproducible para evaluar la metodologia ASTA frente a entrenamientos con datos sin curar, comparando la calidad de las trayectorias de razonamiento.
- Reproduccion de resultados de AAAI 2027: permite replicar el resultado principal del articulo cargando el adaptador sobre el base con las versiones exactas de Transformers y PEFT indicadas.
- Evaluacion de razonamiento matematico multimodal en modelos pequenos: util para medir cuanto puede mejorar un modelo de 2B parametros en tareas de matematicas con imagenes mediante un adaptador ligero.
- Fine-tuning incremental de bajo coste: al ser un adaptador LoRA, se puede integrar en flujos donde no es viable reentrenar el modelo completo, por ejemplo en entornos con una sola GPU consumer.
- Experimentos de alineacion respuesta-trayectoria: sirve para estudiar como la alineacion de pasos intermedios afecta a la precision final en benchmarks de matematicas multimodales.
- Base para adaptadores especializados: el adaptador puede combinarse o compararse con otros LoRA sobre Qwen3-VL-2B para tareas de VQA o razonamiento visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica; al tratarse de un adaptador LoRA sobre un modelo base de 2B parametros, los requisitos son los del base Qwen3-VL-2B-Instruct mas el pequeno overhead del adaptador.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del base (2B), es probable que quepa en GPU consumer, pero no se confirma.
- Despliegue: la model card solo documenta carga local con Transformers 4.57.3 y PEFT 0.17.1 mediante PeftModel.from_pretrained. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ASTA-Qwen3-VL-2B (este) | Adaptador sobre base 2B | No disponible | No disponible (hereda Qwen) | safetensors (LoRA) | Adaptador de investigacion, 0 descargas |
| Qwen/Qwen3-VL-2B-Instruct | 2B | No disponible en esta ficha | Terminos Qwen | safetensors | Modelo base sin adaptador |
| Otros adaptadores LoRA sobre Qwen3-VL | No disponible | No disponible | Variable | safetensors | No se dispone de datos comparativos |

No se dispone de informacion suficiente para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere descargar y cargar el base Qwen/Qwen3-VL-2B-Instruct con la revision exacta indicada (89644892e4d85e24eaac8bacfd4f463576704203).
- Dependencia de versiones concretas: Transformers 4.57.3 y PEFT 0.17.1; otras versiones pueden provocar incompatibilidades.
- Licencia no especificada en el repositorio del adaptador; el uso comercial queda sujeto a los terminos del modelo base Qwen, que deben consultarse por separado.
- Entrenado sobre un subconjunto del 20 % de MMathCoT-1M (13.669 ejemplos), lo que puede limitar la generalizacion fuera del dominio de matematicas multimodales.
- Sin datos publicados de benchmarks, sesgos o tasas de alucinacion; no se recomienda su uso en produccion sin una evaluacion propia.
- Repositorio sin descargas ni validacion de la comunidad en el momento de la consulta.
- Idiomas soportados no documentados; el comportamiento multilingue depende del modelo base.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/DF1024/ASTA-Qwen3-VL-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/DF1024/ASTA-MMathCoT-20pct
