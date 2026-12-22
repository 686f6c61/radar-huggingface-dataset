# deep1024/dimbench-rfq-qwen3-vl-4b-grpo

## Resumen

DimBench-RFQ Qwen3-VL-4B (GRPO) es un modelo vision-language de 4.000 millones de parametros derivado de Qwen/Qwen3-VL-4B-Instruct, ajustado mediante GRPO (reinforcement learning) por el autor deep1024 para leer planos de fabricacion mecanica como lo haria un ingeniero de presupuestos. Dada la imagen de un plano, devuelve en JSON el cajetin (title block), las dimensiones impresas, las llamadas de taladros y roscas, la tabla de taladros, el tamano de material en bruto o el perfil torneado de un eje. Cuando un campo del cajetin no aparece en el plano, responde `null` en lugar de inventarlo.

El modelo esta pensado para extraer datos de presupuestacion (numero de pieza, material, acabado, tolerancias, llamadas de taladro/rosca y tamano de material) en formato JSON consumible por una hoja de cotizacion o un ERP. Es un modelo pequeno (4B) especializado en bloques fresados y ejes torneados, con un benchmark propio publicado en el dataset `deep1024/dimbench-rfq`. Su relevancia actual radica en que demuestra que un ajuste por RL de bajo coste (LoRA + GRPO, 4 h en una L40S) puede superar a un modelo base 8B sin entrenar en una tarea industrial concreta, manteniendo la licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (base Qwen3-VL-4B-Instruct), con adaptador LoRA fusionado en las proyecciones de atencion del modelo de lenguaje |
| Parametros totales | 4B (denominacion del modelo base; recuento exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | Ingles (`en`) segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-4B-Instruct, un vision-language model de tipo image-text-to-text. El ajuste se realizo con GRPO mediante TRL, usando LoRA con r = 16 y alpha 32 aplicado sobre las proyecciones de atencion del modelo de lenguaje; el adaptador se fusiono en los pesos finales. La ejecucion consistio en 400 pasos, con 4 prompts x 8 generaciones por paso, 512 tokens nuevos, learning rate 1e-5 y sin termino KL (beta 0), completandose en 4 h 12 min sobre una NVIDIA L40S.

La recompensa combina la puntuacion de credito parcial de la respuesta (cada campo se evalua por separado y los campos inventados penalizan) mas 0,1 si la respuesta es parseable y tiene el formato correcto. Los datos de entrenamiento son 4.000 planos sinteticos de bloques fresados y ejes torneados, construidos como solidos CAD con CadQuery y dibujados con eliminacion de lineas ocultas; la clave de respuestas proviene de los parametros de la pieza. Algunas celdas del cajetin se dejan vacias (respuesta `null`) con texto senuelo cerca. No se usaron planos reales en el entrenamiento. El modelo se entreno con una imagen y una pregunta por turno, con la pregunta formulada exactamente como se describe en la model card, y las respuestas se devuelven dentro de etiquetas answer.

## Capacidades

- Generacion de texto y comprension de imagenes de planos tecnicos (image-text-to-text).
- Extraccion estructurada en JSON del cajetin: titulo, numero de plano, revision, material, acabado, tolerancia general, escala, masa, rugosidad y proyeccion (primera o tercera).
- Extraccion de dimensiones impresas, llamadas de taladros y roscas, tabla de taladros, envolvente de material en bruto y perfil torneado de ejes.
- Gestion explicita de campos ausentes mediante `null` en lugar de alucinar valores.
- Salida conversacional restringida al formato JSON dentro de etiquetas answer.
- Soporte de despliegue via transformers (`AutoModelForImageTextToText`) y vLLM (`vllm serve`).
- Capacidad de ejecucion en GPU consumer (T4 gratuita en Colab segun la model card).
- Soporte multilingue: solo ingles declarado.
- Tool calling, function calling, agentes multi-paso, modo thinking, audio y vision general fuera del dominio de planos: no disponibles o no documentados.

## Casos de uso

- Presupuestacion automatica de RFQ: el modelo lee el cajetin y las notas de un plano y devuelve un JSON con numero de pieza, material, acabado y tolerancias, que se puede volcar directamente en una hoja de cotizacion o en un ERP sin transcripcion manual.
- Alimentacion de ERP o sistema de gestion de produccion: la salida JSON estructurada permite mapear campos a columnas de base de datos y automatizar la creacion de ordenes de fabricacion a partir de planos recibidos por correo.
- Extraccion de tabla de taladros para programacion CNC: el modelo devuelve la tabla de taladros en JSON, reduciendo el tiempo de preparacion de maquinas y evitando errores de lectura manual de diametros y roscas.
- Calculo de material en bruto: la extraccion de la envolvente de stock permite estimar costes de materia prima en el presupuesto de forma automatica.
- Perfil torneado de ejes: para piezas torneadas, el modelo devuelve el perfil de revolucion, util para generar rutas de mecanizado o comprobar cotas frente a un modelo 3D del cliente.
- Integracion en pipeline CADGlance: la model card menciona CadGlance, que lee el plano con este modelo, lo compara con el modelo 3D del cliente y mapea el presupuesto sobre la pieza.
- Evaluacion comparativa de modelos de vision: el benchmark `deep1024/dimbench-rfq` permite puntuar cualquier modelo con lmms-eval (`--tasks dimbench_rfq`) sobre planos sinteticos y reales.

## Benchmarks y rendimiento

Puntuacion media de credito parcial (cada campo se evalua por separado; los campos inventados penalizan):

| Evaluacion | Este modelo | Qwen3-VL-4B sin entrenar | Qwen3-VL-8B sin entrenar |
|---|---|---|---|
| Planos RFQ sinteticos, `test` (500) | 90,0 % | 79,6 % | 82,0 % |
| Planos RFQ sinteticos, `hard` (estilo y familia no vistos, 500) | 72,3 % | 64,7 % | 71,8 % |
| Planos reales, set 1 (35 preguntas, 10 planos) | 87,7 % | 81,7 % | 80,9 % |
| Planos reales, set 2 (mas nuevos y dificiles, 113 preguntas, 34 planos) | 63,9 % | 57,9 % | 57,5 % |

Notas del autor sobre significancia: frente al 8B sin entrenar en `test`, +8,1 puntos (p = 1e-05); en `hard` empatan (p = 0,62). Frente al 4B sin entrenar en set 1 real, +6,0 puntos (p = 0,0081). En set 2 real, +6,4 puntos frente al 8B (p = 0,019) y +6,0 frente al 4B (p = 0,0002); casi toda la mejora proviene de las tablas de taladros (68 % frente a 36 % y 41 %), mientras que las llamadas de taladro/rosca se mantienen alrededor del 50 % en todos los modelos. En set 1 real, el modelo rellena 4 de 53 campos de cajetin vacios en el plano; el 4B sin entrenar rellena 12 con la misma pregunta y 33 cuando la pregunta no pide `null`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repositorio es de 8,9 GB, lo que da una referencia del orden de magnitud para pesos en precision completa.
- GPU recomendadas: la model card indica que el modelo se puede ejecutar en una T4 gratuita de Colab; para entrenamiento se uso una NVIDIA L40S.
- GPU consumer: si, segun la model card cabe en una T4 (16 GB); no se detallan otros modelos consumer.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText` con `device_map="auto"`), vLLM (`vllm serve deep1024/dimbench-rfq-qwen3-vl-4b-grpo`) y endpoints compatibles (tag `endpoints_compatible`). No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en DimBench (set 2 real) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DimBench-RFQ Qwen3-VL-4B (GRPO) | 4B | No disponible | 63,9 % | Apache 2.0 | Hugging Face |
| Qwen3-VL-4B-Instruct (sin entrenar) | 4B | No disponible | 57,9 % | Apache 2.0 | Hugging Face |
| Qwen3-VL-8B-Instruct (sin entrenar) | 8B | No disponible | 57,5 % | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos evaluados por el autor en el benchmark DimBench. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Cobertura estrecha: entrenado solo con bloques fresados y ejes torneados en planos de una sola hoja. No ha visto secciones, vistas de detalle ni otras familias de piezas (la model card se interrumpe en este punto, por lo que la lista de limitaciones puede estar incompleta).
- Riesgo de alucinacion en campos del cajetin: aunque el modelo responde `null` cuando el campo no esta, la model card reporta que en set 1 real rellena 4 de 53 campos vacios; el riesgo persiste y debe validarse en produccion.
- Rendimiento inferior en planos reales mas dificiles: 63,9 % en set 2 frente a 87,7 % en set 1, lo que indica una brecha significativa entre datos sinteticos y planos reales complejos.
- Llamadas de taladro y rosca: precision estancada alrededor del 50 % en todos los modelos evaluados, por lo que no son fiables sin revision humana.
- Idioma: solo ingles declarado; no se documenta soporte multilingue.
- Entrenamiento solo con datos sinteticos: no se usaron planos reales en el entrenamiento, lo que puede limitar la generalizacion a estilos de plano no representados en la generacion CAD.
- Requisito de formato: el modelo fue entrenado con preguntas formuladas de forma exacta (misma primera y ultima frase, imagenes de unos 1400 px en el lado largo); desviarse de ese formato puede degradar la calidad de la salida.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones del modelo base Qwen3-VL-4B-Instruct.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deep1024/dimbench-rfq-qwen3-vl-4b-grpo
- Dataset del benchmark: https://huggingface.co/datasets/deep1024/dimbench-rfq
- Repositorio GitHub: https://github.com/Deepesh1024/DimBench-RL
- Notebook de demo en Colab: https://colab.research.google.com/github/Deepesh1024/DimBench-RL/blob/main/demo.ipynb
- Demo web: https://dimbench-rl.vercel.app
- Aplicacion CADGlance: https://cadglance.vercel.app
- Codigo fuente de CADGlance: https://github.com/Deepesh1024/cad-glance
- Preguntas de entrenamiento: https://github.com/Deepesh1024/DimBench-RL/blob/main/dimbench_rfq/questions.py
- lmms-eval: https://github.com/EvolvingLMMs-Lab/lmms-eval
