# deep1024/dimbench-rfq-qwen3-vl-4b-grpo

## Resumen

DimReader-4B (identificador de repositorio `deep1024/dimbench-rfq-qwen3-vl-4b-grpo`, renombrado a `deep1024/DimReader-4B`) es un modelo de lenguaje y vision de 4.000 millones de parametros derivado de Qwen3-VL-4B-Instruct, ajustado por el autor `deep1024` para leer planos de mecanizado como lo haria un ingeniero de presupuestos. Dada la imagen de un plano, devuelve en JSON el cajetin (title block), las cotas impresas, los llamados de taladros y roscas, la tabla de taladros, la envolvente de material o el perfil torneado de un eje. Cuando un campo del cajetin no aparece en el plano, responde `null` en lugar de inventarlo.

El modelo resuelve un problema muy concreto del sector de fabricacion: extraer datos de solicitud de oferta (RFQ) a partir de imagenes de planos para alimentar hojas de presupuesto o sistemas ERP. Se entrena con aprendizaje supervisado sobre 7.987 planos sinteticos en nueve pasos y, despues, con aprendizaje por refuerzo GRPO (400 pasos, 4 preguntas con 8 respuestas cada una sobre 1.600 planos adicionales). Su relevancia actual radica en que la version 2 (29 de diciembre de 2026) eleva la precision en 30 planos reales nuevos de 58,3% a 82,2%, un salto de 23,8 puntos, todo ello con pesos publicados bajo licencia Apache 2.0.

El modelo esta limitado deliberadamente a bloques fresados y ejes torneados; el propio autor advierte de que 24 de los 30 planos reales de la prueba tienen al menos una respuesta incorrecta, por lo que no debe usarse sin verificacion humana en flujos de presupuestacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (familia Qwen3-VL, pipeline `image-text-to-text`) |
| Parametros totales | 4B (segun nombre del modelo y modelo base Qwen3-VL-4B-Instruct; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (longitud maxima de respuesta observada: 2.048 tokens en evaluacion) |
| Tipos de cuantizacion | No disponible en la model card; pesos en safetensors y adaptadores PEFT/LoRA |
| Idiomas soportados | Ingles (`en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); adaptadores PEFT/LoRA en subcarpetas `v2/part1` y `v2/part2` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct, un modelo de vision-lenguaje de 4.000 millones de parametros con capacidad de procesar imagenes y texto y generar respuestas estructuradas. Sobre el se aplica un ajuste especifico del dominio: la version 2 se entrena en dos fases. La primera es aprendizaje supervisado con 7.987 planos sinteticos generados en nueve pasos de dificultad creciente (desde llamados aislados hasta planos completos con secciones, vistas de detalle, marcos de tolerancia, tablas de revisiones y listas de piezas), mostrados en orden mixto, con 998 actualizaciones de 8 planos y tasa de aprendizaje 5e-5. Tras esta fase el modelo ya alcanzaba el 83,1% en los 30 planos reales de prueba.

La segunda fase es aprendizaje por refuerzo con GRPO: 400 pasos de 4 preguntas con 8 respuestas cada una sobre 1.600 planos sinteticos adicionales, tasa de aprendizaje 1e-5. El incentivo penaliza los campos vacios (la model card describe esta parte de forma incompleta). Ademas, la version 2 introduce un truco de inferencia: muestra al modelo cinco imagenes (la hoja completa y sus cuatro cuadrantes), lo que mejora notablemente la lectura de texto pequeno. Los adaptadores se cargan con PEFT y se fusionan en orden (`v2/part1` y despues `v2/part2`) mediante `merge_and_unload()`.

## Capacidades

- Lectura de planos de mecanizado y extraccion estructurada en JSON de cajetin, cotas, llamados de taladros y roscas, tabla de taladros, envolvente de material y perfil torneado de ejes.
- Respeto de campos ausentes: devuelve `null` cuando el campo no esta en el plano, en lugar de alucinar un valor.
- Comprension de documentos tecnicos: OCR de texto pequeno, tablas, secciones, vistas de detalle y tablas de revisiones.
- Procesamiento de multiples vistas de un mismo plano (hoja completa y cuadrantes) en el flujo de la version 2.
- Conversacion multi-turno (etiqueta `conversational`).
- Extraccion de datos verificables: cada campo devuelto puede contrastarse con el plano original.
- No es un modelo de proposito general en el dominio industrial: no esta validado para marcos de tolerancia (el autor recomienda DimReader-GDT-8B para eso) ni para geometrias distintas de bloques fresados y ejes torneados.

## Casos de uso

- Presupuestacion de RFQ: el modelo extrae numero de pieza, material, acabado, tolerancias, llamados de taladros y dimension de material en JSON que se vuelca directamente en una hoja de presupuesto o en el ERP del taller.
- Integracion en ERP o CRM industrial: al recibir una solicitud de oferta en imagen, un pipeline que cargue `v2/part1` y `v2/part2` sobre Qwen3-VL-4B-Instruct devuelve los campos del cajetin en ~2.048 tokens por respuesta, listos para la base de datos de cotizaciones.
- Revision de planos de cliente frente a modelo 3D: el proyecto asociado CADGlance lee el plano con este modelo y lo contrasta con el modelo 3D del cliente para mapear la cotizacion sobre la pieza.
- Automatizacion de tablas de taladros y roscas: el modelo devuelve la tabla de taladros y los llamados como JSON, lo que permite generar hojas de ruta de mecanizado sin transcripcion manual.
- Extraccion de dimensiones de material y perfil torneado: para ejes torneados, el modelo devuelve el perfil torneado, lo que sirve de punto de partida para calcular tiempos de torneado o consumibles.
- Archivado y busqueda de planos historicos: indexar cajetines y dimensiones clave de PDF con planos escaneados permite responder consultas tipo "que piezas tienen acabado anodizado y material 6061" sin leerlos a mano.
- Doble verificacion asistida: como el modelo devuelve `null` en campos ausentes, puede usarse para detectar cajetines incompletos o campos que faltan antes de enviar una oferta.
- Benchmark de carpetas de proveedor: la puntuacion del modelo sobre planos propios (via `lmms-eval --tasks dimbench_rfq`) sirve para decidir si la precision en un flujo de fabricacion concreto es suficiente.

## Benchmarks y rendimiento

Resultados publicados por el autor (version 2 comparada con version 1, mismas preguntas y mismas imagenes):

| Prueba | Preguntas | Version 1 | Version 2 |
|---|---|---|---|
| 30 planos reales nuevos, con cuadrantes | 94 | 58,3% | 82,2% |
| 20 planos reales LIGO, con cuadrantes | 40 | 63,4% | 84,0% |
| 20 planos reales LIGO, solo hoja completa | 40 | 54,1% | 69,0% |
| Planos reales, conjunto 1 (solo hoja) | 35 | 87,0% | 87,7% |
| Planos reales, conjunto 2 (solo hoja) | 113 | 66,6% | 71,9% |
| Planos sinteticos mas variados (solo hoja) | 500 | 70,8% | 88,1% |

Detalles de la prueba principal (30 planos de 12 fabricantes no vistos en el entrenamiento): mejora de 23,8 puntos (rango del 95%: 18,1 a 29,8; p < 0,0001), mejor en 28 de los planos y peor en 1. Responde completamente bien 52 de las 94 preguntas (version 1: 14) y acierta todas las respuestas en 6 de los 30 planos (version 1: ninguno). En la primera fila los campos de cajetin vacios no puntuan; el resto usa la puntuacion propia del benchmark. Recuento de taladros en varias vistas: 46% en 5 preguntas. Los 30 planos y sus respuestas no son publicos.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Por tamano del repositorio (9,0 GB) y el uso de bfloat16 indicado en el codigo de carga, la inferencia en bfloat16 requiere del orden de 10 GB de peso; el autor demuestra el uso en una GPU T4 gratuita de Colab.
- GPU recomendadas: no especificadas por el autor. Una T4 basta para el flujo de demostracion con cinco imagenes (hoja completa y cuadrantes).
- Cabe en GPU de consumo? Si, el autor indica que funciona en una T4 gratuita de Colab, por lo que tambien cabe en GPUs consumer con VRAM equivalente o superior (no se detallan modelos).
- Despliegue: transformers con `AutoModelForImageTextToText` y `AutoProcessor`; adaptadores PEFT cargados con `PeftModel.from_pretrained` y fusionados con `merge_and_unload()`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La longitud maxima de respuesta en evaluacion se fija en 2.048 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en dom. planos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DimReader-4B v2 | 4B | no disponible | 82,2% en 30 planos reales nuevos | Apache 2.0 | HF, con adaptadores PEFT |
| Qwen3-VL-4B-Instruct (base) | 4B | no disponible | no disponible en este benchmark | no disponible | HF |
| DimReader-CAD-4B | no disponible | no disponible | no disponible | no disponible | HF, construido sobre los pesos v1 |
| DimReader-GDT-8B | 8B | no disponible | no disponible (recomendado para marcos de tolerancia) | no disponible | HF |

Los tres modelos comparables proceden del mismo autor y familia, por lo que la comparativa se limita a estos. No se han encontrado resultados de modelos de terceros en el mismo benchmark en la informacion disponible.

## Limitaciones y advertencias

- 24 de los 30 planos reales de la prueba principal tienen al menos una respuesta incorrecta; el autor pide verificar todo antes de presupuestar o fabricar.
- El recuento de taladros en varias vistas solo alcanza el 46% en 5 preguntas: es el punto mas debil identificado.
- Los marcos de tolerancia solo aparecieron en 4 preguntas de la prueba, por lo que no hay evidencia suficiente; para ese caso se recomienda DimReader-GDT-8B.
- En el conjunto real 1 la version 2 rinde practicamente igual que la version 1.
- Un solo entrenamiento con una sola semilla; la clave de respuestas fue escrita y releida por un lector que no es mecanico.
- La version 2 necesita cinco imagenes (hoja y cuatro cuadrantes) y carga dos adaptadores; la demo y CADGlance todavia usan la version 1.
- El modelo esta limitado a bloques fresados y ejes torneados; no se garantiza su comportamiento en otras geometrias.
- No hay datos de sesgo, de comportamiento en idiomas distintos del ingles ni de contexto disponible.
- La licencia Apache 2.0 permite uso comercial, pero las advertencias de exactitud son responsabilidad del integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deep1024/dimbench-rfq-qwen3-vl-4b-grpo
- Modelo renombrado (v2): https://huggingface.co/deep1024/DimReader-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset del benchmark: https://huggingface.co/datasets/deep1024/dimbench-rfq
- Repositorio de entrenamiento: https://github.com/Deepesh1024/DimBench-RL
- Notebook de demostracion: https://colab.research.google.com/github/Deepesh1024/DimBench-RL/blob/main/demo.ipynb
- Demo web: https://dimbench-rl.vercel.app
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/deep1024/dimbench-rl-demo
- Aplicacion CADGlance: https://cadglance.vercel.app
- Codigo de CADGlance: https://github.com/Deepesh1024/cad-glance
- Modelo DimReader-CAD-4B: https://huggingface.co/deep1024/DimReader-CAD-4B
- Modelo DimReader-GDT-8B: https://huggingface.co/deep1024/DimReader-GDT-8B
- Evaluador lmms-eval: https://github.com/EvolvingLMMs-Lab/lmms-eval
