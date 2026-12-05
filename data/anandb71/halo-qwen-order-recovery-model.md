# Anandb71/halo-qwen-order-recovery-model

## Resumen

Halo Qwen Order Recovery Model es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario Anandb71 para la competicion White Circle Halo, en la pista `ft-hf`. Su proposito concreto es la extraccion estructurada de campos tipados a partir de documentos sinteticos de compras: ordenes de compra, facturas, recibos y una politica asociada. El adaptador aborda un problema especifico de recuperacion de informacion: distinguir entre un recibo ausente y un recibo presente con cantidad registrada igual a cero, algo que los modelos genericos tienden a confundir.

El modelo no es un LLM completo, sino un adaptador PEFT de rango 16 y alpha 32 que se aplica sobre los pesos del Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4 mil millones de parametros con ventana de contexto extendida. El entrenamiento se realizo con 200 actualizaciones sobre un curriculum de 384 registros, en una sola GPU H200 de Hugging Face Jobs, con semilla 42. El resultado reportado por el autor muestra mejoras notables en exactitud de respuesta sobre cohortes sinteticas, aunque no se han publicado benchmarks estandar.

La relevancia del adaptador es acotada pero clara: demuestra un flujo de trabajo de ajuste fino ligero para una tarea de extraccion documental muy concreta, con datos sinteticos y bajo coste computacional. Es util como referencia metodologica para equipos que quieran replicar pipelines de extraccion estructurada con LoRA sobre modelos Qwen3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3-4B-Instruct-2507 |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene aproximadamente 4 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32, inicializado desde cero y entrenado durante 200 actualizaciones sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, fijado a una revision concreta del repositorio upstream. El entrenamiento se ejecuto en una unica GPU H200 de Hugging Face Jobs con semilla 42. El curriculum de entrenamiento consta de 384 registros: 72 ejemplos de recibo presente cuyas disposiciones de layout fueron reescritas, y 128 ejemplos de recibo ausente que conservan sus bytes originales. El autor indica que el entrenamiento preserva etiquetas y hechos estructurados.

La innovacion principal no esta en la arquitectura, sino en la estrategia de datos: la reescritura de layouts en los ejemplos de recibo presente busca forzar al adaptador a generalizar la distincion entre ausencia de recibo y presencia con cantidad cero, en lugar de memorizar plantillas. La evaluacion se realizo en BF16 nativo sobre la misma H200, comparando el adaptador incumbente guardado con el nuevo. No se menciona uso de RLHF ni DPO; el ajuste es supervisado sobre datos sinteticos.

## Capacidades

- Extraccion de campos tipados de ordenes de compra, facturas y recibos sinteticos.
- Distincion explicita entre recibo ausente y recibo presente con cantidad cero.
- Procesamiento de una politica asociada junto con los documentos de compra.
- Generacion de texto estructurado orientada a respuestas exactas (coincidencia exacta en evaluacion).
- Trabajo en ingles unicamente.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Extraccion de datos de facturas en un pipeline de cuentas por pagar: el adaptador puede recibir el texto de una factura sintetica o preprocesada y devolver los campos tipados esperados, aprovechando que fue entrenado especificamente para layouts de recibos y ordenes de compra.
- Validacion de recibos en flujos de conciliacion: la capacidad de distinguir entre recibo ausente y recibo con cantidad cero es directamente aplicable a sistemas que necesitan marcar discrepancias sin confundir ambos estados.
- Prototipado de agentes de procurement: sirve como componente de extraccion dentro de un sistema mayor que gestione aprobaciones, siempre que se valide antes sobre datos reales.
- Generacion de datos sinteticos etiquetados: el curriculum y el enfoque de reescritura de layouts pueden reutilizarse como plantilla para crear corpus de entrenamiento en dominios documentales similares.
- Investigacion sobre ajuste fino ligero: util como caso de estudio reproducible de LoRA con PEFT sobre Qwen3-4B, con detalles de semilla, rango, alpha y numero de actualizaciones.
- Evaluacion de robustez ante variaciones de layout: el conjunto de ejemplos reescritos permite estudiar como un adaptador pequeno generaliza a cambios de formato en documentos estructurados.
- Formacion y demos tecnicas: adecuado para talleres que muestren el ciclo completo de entrenamiento y evaluacion de un adaptador PEFT en una GPU H200.

## Benchmarks y rendimiento

Los unicos datos disponibles son los reportados por el autor en la model card, correspondientes a evaluacion BF16 nativo en una H200 comparando el adaptador incumbente con el nuevo adaptador:

| Cohorte | Incumbente | Nuevo adaptador |
|---|---|---|
| Cohorte que informo el rediseno (48 casos) | 30 respuestas exactas | 44 respuestas exactas |
| Centinela sintetico no visto (36 casos) | 8 respuestas exactas | 34 respuestas exactas |
| Cohorte independiente antiguo (24 casos) | 23 respuestas exactas | 24 respuestas exactas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor senala que la comparacion con el incumbente uso una nueva semilla de entrenamiento y que un reentrenamiento fresco sobre el corpus original seria un control separado.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen3-4B-Instruct-2507; en BF16 el base ronda los 8 GB, y el adaptador anade una cantidad marginal (repo de 0.1 GB).
- GPU recomendadas: el entrenamiento se realizo en una H200; para inferencia basta una GPU con al menos 8-10 GB en BF16, o menos si se cuantiza el base.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090 en BF16, y en GPUs de 8 GB con cuantizacion del base (no verificado en la informacion disponible).
- Opciones de despliegue: PEFT con transformers para cargar el adaptador; el base puede servirse con vLLM, TGI o llama.cpp tras fusionar o convertir los pesos (no documentado por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo Qwen Order Recovery Model (este) | Adaptador LoRA sobre base de aproximadamente 4B | no disponible | Extraccion documental de procurement | apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | Aproximadamente 4B | no disponible en esta ficha | LLM generico de instrucciones | no disponible en esta ficha | Hugging Face |
| Alternativas de extraccion documental con LoRA sobre modelos de 3-4B | Variable | Variable | Extraccion estructurada | Variable | no disponible |

No se dispone de datos de benchmarks comparables con otros adaptadores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no se garantiza comportamiento en castellano ni en otros idiomas.
- Entrenado sobre documentos sinteticos; el autor advierte explicitamente que el uso sobre registros reales de procurement requiere validacion separada.
- No se han publicado evaluaciones con benchmarks estandar, por lo que el rendimiento fuera de las cohortes sinteticas descritas es desconocido.
- Riesgo de alucinacion en campos no presentes en el documento; no se documentan mecanismos de abstenccion.
- El adaptador esta vinculado a una revision concreta del modelo base; usar otra revision puede degradar el comportamiento.
- Sin soporte documentado de tool calling, agentes ni razonamiento multi-paso.
- La licencia apache-2.0 permite uso comercial, pero la responsabilidad sobre la validacion en produccion recae en el integrador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia externa sobre su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/Anandb71/halo-qwen-order-recovery-model
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Revision fijada del base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/tree/cdbee75f17c01a7cc42f958dc650907174af0554
- Resultados agregados y pines de fuente: study.json (referenciado en el repositorio)
- Licencia y atribucion upstream: LICENSE (referenciado en el repositorio)
- Aviso: NOTICE (referenciado en el repositorio)
