# GiaphuNg/smolvlm2-2.2b-htkt-ocr-lora-v1

## Resumen

GiaphuNg/smolvlm2-2.2b-htkt-ocr-lora-v1 es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base HuggingFaceTB/SmolVLM2-2.2B-Instruct, un modelo vision-language de 2.200 millones de parametros desarrollado por Hugging Face. El nombre del adaptador sugiere un ajuste orientado a tareas de OCR (reconocimiento optico de caracteres), aunque la model card no documenta explicitamente el objetivo, los datos de entrenamiento ni los resultados obtenidos.

El modelo se distribuye como un repositorio PEFT de aproximadamente 0,1 GB, lo que corresponde a los pesos del adaptador y no al modelo completo. Para utilizarlo es necesario cargar primero el modelo base SmolVLM2-2.2B-Instruct y aplicar despues los pesos LoRA. La libreria declarada es PEFT y el pipeline_tag es text-generation, aunque al tratarse de un adaptador sobre un modelo multimodal, la inferencia real puede incluir entradas de imagen.

La relevancia de esta ficha es limitada: se trata de un adaptador con cero descargas y cero likes en el momento de la consulta, sin licencia declarada, sin idiomas especificados y con una model card que es practicamente la plantilla por defecto de Hugging Face sin rellenar. Cualquier evaluacion rigurosa debe considerar estos vacios documentales como un riesgo significativo para su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre SmolVLM2-2.2B-Instruct (transformer multimodal vision-language) |
| Parametros totales | 2.200 millones en el modelo base; el adaptador LoRA ocupa aproximadamente 0,1 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (depende del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |
| Libreria | PEFT 0.22.0 |
| Modelo base | HuggingFaceTB/SmolVLM2-2.2B-Instruct |

## Arquitectura y entrenamiento

El adaptador se basa en la tecnica LoRA, que congela los pesos del modelo original e inyecta matrices de bajo rango en determinadas capas para adaptar el comportamiento con un coste computacional reducido. El modelo subyacente, SmolVLM2-2.2B-Instruct, es un transformer multimodal de la familia SmolVLM de Hugging Face, disenado para procesar imagenes y texto y generar respuestas conversacionales. La combinacion de un modelo vision-language con un adaptador orientado a OCR sugiere un uso previsto de extraccion de texto a partir de imagenes o documentos escaneados.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos, el regimen de precision (fp16, bf16, etc.), la existencia de RLHF o DPO, ni sobre innovaciones tecnicas adicionales. La model card no incluye hiperparametros de entrenamiento, tiempos de ejecucion ni detalles del procedimiento de ajuste. La unica referencia tecnica concreta es la version de PEFT empleada (0.22.0) y la cita generica al paper de Lacoste et al. (2019) sobre emisiones de carbono, que aparece en la plantilla por defecto y no aporta informacion sobre este modelo.

## Capacidades

- Generacion de texto conversacional heredada del modelo base SmolVLM2-2.2B-Instruct.
- Procesamiento de entradas visuales (imagenes) segun las capacidades del modelo base multimodal.
- Extraccion de texto a partir de imagenes, inferida del nombre del adaptador ("ocr"), aunque no documentada en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de documentos escaneados: el adaptador, si cumple su proposito inferido de OCR, podria aplicarse sobre imagenes de facturas, formularios o libros para extraer texto estructurado, aprovechando la naturaleza multimodal del modelo base.
- Procesamiento de tickets y recibos en aplicaciones de gestion de gastos: el modelo podria transcribir campos clave (importe, fecha, comercio) a partir de fotografias, aunque la ausencia de benchmarks impide garantizar su precision.
- Accesibilidad para personas con discapacidad visual: conversion de texto presente en imagenes (carteles, etiquetas, menus) en texto legible o voz, apoyandose en la capacidad vision-language del modelo base.
- Extraccion de datos de imagenes en pipelines de automatizacion: integracion en flujos que reciban imagenes y necesiten devolver texto, siempre que se valide el adaptador con datos propios antes de produccion.
- Prototipado rapido de aplicaciones OCR: al ser un adaptador ligero (0,1 GB) sobre un modelo de 2.2B, permite experimentar en entornos con recursos limitados sin necesidad de desplegar modelos de mayor tamano.
- Investigacion sobre adaptadores LoRA multimodales: util como caso de estudio para comparar el rendimiento de un ajuste de bajo rango frente al modelo base en tareas de reconocimiento de texto en imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; al tratarse de un adaptador LoRA, el modelo base SmolVLM2-2.2B-Instruct requiere cargarse completo. Como referencia orientativa para un modelo de 2.2B en precision bf16, se necesitan aproximadamente 4-5 GB de VRAM, mas el espacio para el adaptador y las activaciones.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del modelo base, una GPU consumer con 8 GB o mas de VRAM podria ser suficiente, pero este dato no esta confirmado por el autor.
- Cabe en consumer GPU: probablemente si, segun el tamano del modelo base, aunque no hay confirmacion oficial.
- Opciones de despliegue: transformers con PEFT (libreria declarada); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GiaphuNg/smolvlm2-2.2b-htkt-ocr-lora-v1 | 2.2B (base) + LoRA | no disponible | no disponible | Hugging Face (0 descargas) |
| HuggingFaceTB/SmolVLM2-2.2B-Instruct | 2.2B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (modelo base oficial) |
| Otros adaptadores OCR sobre SmolVLM2 | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con alternativas de la misma categoria. El unico punto de referencia solido es el modelo base SmolVLM2-2.2B-Instruct, del que este adaptador hereda arquitectura y parametros, pero no se conocen datos de rendimiento comparativo.

## Limitaciones y advertencias

- Model card practicamente vacia: la mayoria de campos contienen "[More Information Needed]", lo que impide conocer el proposito exacto, los datos de entrenamiento y las metricas de evaluacion.
- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido; es imprescindible contactar con el autor o consultar la licencia del modelo base antes de cualquier despliegue en produccion.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validacion por terceros.
- Riesgo de alucinacion: inherente a los modelos generativos; en tareas OCR puede producir texto plausible pero incorrecto, especialmente en imagenes de baja calidad.
- Idiomas no especificados: se desconoce si el adaptador funciona correctamente en castellano u otros idiomas distintos del ingles.
- Dependencia del modelo base: cualquier limitacion de SmolVLM2-2.2B-Instruct (sesgos, contexto maximo, capacidades multilingues) se hereda en este adaptador.
- Sin benchmarks publicados: no es posible estimar su precision en OCR ni compararla con alternativas especializadas.
- Fecha de creacion futura (2026-12-11): la metadata indica una fecha posterior a la actual, lo que sugiere un posible error de registro o un repositorio de prueba; conviene verificar la integridad de los pesos antes de usarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GiaphuNg/smolvlm2-2.2b-htkt-ocr-lora-v1
- Modelo base SmolVLM2-2.2B-Instruct: https://huggingface.co/HuggingFaceTB/SmolVLM2-2.2B-Instruct
- Paper citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental: https://mlco2.github.io/impact
