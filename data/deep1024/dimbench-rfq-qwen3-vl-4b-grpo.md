# deep1024/dimbench-rfq-qwen3-vl-4b-grpo

## Resumen

DimBench-RFQ Qwen3-VL-4B (GRPO) es un ajuste fino del modelo vision-lenguaje Qwen3-VL-4B-Instruct de Alibaba, especializado en la lectura de planos de fabricacion mecanica para tareas de solicitud de presupuesto (RFQ, request for quotation). Desarrollado por el usuario deep1024 (Deepesh1024), el modelo recibe una imagen de un plano y una pregunta estructurada, y devuelve en JSON el cajetin (title block), las dimensiones impresas, las llamadas de taladros y roscas, la tabla de taladros, la envolvente del material en bruto o el perfil torneado de un eje. Su rasgo diferencial es que responde `null` cuando un campo no aparece en el plano, en lugar de inventarlo, lo que reduce el riesgo de datos fabricados en el flujo de presupuestacion.

El modelo parte de la arquitectura Qwen3-VL (transformer multimodal con torre de vision y modelo de lenguaje) con 4.437.815.808 parametros totales y un repositorio de 8,9 GB en safetensors. Se ha entrenado con GRPO (Group Relative Policy Optimization) mediante TRL, con un adaptador LoRA de rango 16 fusionado en los pesos finales, sobre 4.000 planos sinteticos generados con CadQuery. La licencia es Apache 2.0, lo que permite uso comercial.

Es relevante porque aborda un problema concreto de la industria: la extraccion fiable de datos de planos tecnicos para cotizacion automatica, un cuello de botella habitual en talleres y empresas de mecanizado. Frente al modelo base sin entrenar, mejora la puntuacion parcial media en el conjunto de test sintetico del 79,6 % al 90,0 %, y en planos reales de hardware abierto del 81,7 % al 87,7 %, ademas de reducir drasticamente los campos de cajetin inventados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3-VL: torre de vision + modelo de lenguaje) |
| Parametros totales | 4.437.815.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (pesos en safetensors; compatible con cuantizacion estandar de transformers/vLLM) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-VL de Qwen/Qwen3-VL-4B-Instruct: un transformer multimodal que combina un codificador de vision con un modelo de lenguaje, disenado para entrada image-text-to-text. Sobre esta base se aplico un ajuste con GRPO usando la libreria TRL, con un adaptador LoRA de rango 16 y alpha 32 sobre las proyecciones de atencion del modelo de lenguaje; el adaptador se fusiono posteriormente en los pesos publicados. El entrenamiento consistio en 400 pasos, con 4 prompts y 8 generaciones por paso, 512 tokens nuevos por generacion, tasa de aprendizaje 1e-5 y sin termino KL (beta = 0), ejecutado en una sola NVIDIA L40S durante 4 horas y 12 minutos.

La funcion de recompensa es la puntuacion de credito parcial de la respuesta mas 0,1 si la respuesta es parseable y tiene el formato correcto. Los datos de entrenamiento son 4.000 planos sinteticos de bloques fresados y ejes torneados, construidos como solidos CAD con CadQuery y dibujados con eliminacion de lineas ocultas; la clave de respuestas proviene de los parametros de la pieza. Algunas celdas del cajetin se dejan vacias deliberadamente (respuesta `null`) con texto senuelo cerca, para ensenar al modelo a no inventar. No se usaron planos reales en el entrenamiento. Las respuestas se emiten dentro de etiquetas answer, y el modelo se entreno con una imagen y una pregunta por turno, con la pregunta formulada exactamente como en la model card.

## Capacidades

- Extraccion estructurada de datos de planos de fabricacion en JSON: cajetin (titulo, numero de plano, revision, material, acabado, tolerancia general, escala, masa, rugosidad, proyeccion), dimensiones impresas, llamadas de taladros y roscas, tabla de taladros, envolvente del material en bruto y perfil torneado de ejes.
- Respuesta `null` ante campos ausentes en el plano, con menor tendencia a inventar datos que el modelo base.
- Comprension de imagenes de planos tecnicos (image-text-to-text) con preguntas guiadas por plantilla.
- Salida estructurada parseable dentro de etiquetas answer, adecuada para pipelines automaticos.
- Capacidad conversacional de un turno por imagen (entrenado con una imagen y una pregunta por turno).
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo esta orientado a extraccion de un solo paso.
- Capacidades multilingues: solo ingles segun la model card.
- Capacidades especiales (thinking mode, vision, audio): vision si; thinking mode y audio no documentados.

## Casos de uso

- Cotizacion automatica en talleres de mecanizado: dado un plano de un bloque fresado o un eje torneado, el modelo extrae material, acabado, tolerancia general y dimensiones clave en JSON, que alimenta directamente el sistema de presupuestacion sin transcripcion manual.
- Digitalizacion de cajetines: conversion de los datos del title block de planos en papel o PDF a un registro estructurado, con `null` para campos vacios, lo que evita introducir datos falsos en el ERP.
- Generacion de tablas de taladros: a partir de la imagen del plano, el modelo reconstruye la tabla de taladros y las llamadas de rosca, reduciendo el trabajo de los tecnicos de oficina tecnica.
- Calculo de envolvente de material en bruto: extraccion de las dimensiones del stock para estimar coste de material y planificar el corte en el flujo de produccion.
- Perfil torneado de ejes: obtencion del perfil de revolución de un eje para alimentar sistemas CAM o de verificacion dimensional.
- Control de calidad documental: comparacion de los datos extraidos por el modelo con la ficha del pedido para detectar discrepancias antes de lanzar la fabricacion, apoyandose en la respuesta `null` como senal de campo no presente.
- Evaluacion de modelos VLM en el dominio de planos: uso del modelo y del benchmark dimbench_rfq con lmms-eval (`--tasks dimbench_rfq`) para medir y comparar otros modelos en la misma tarea.

## Benchmarks y rendimiento

Puntuacion media de credito parcial (cada campo se puntua por separado; los campos inventados penalizan).

| Evaluacion | Este modelo | Qwen3-VL-4B sin entrenar | Qwen3-VL-8B sin entrenar |
|---|---|---|---|
| Planos RFQ sinteticos, `test` (500) | 90,0 % | 79,6 % | 82,0 % |
| Planos RFQ sinteticos, `hard`: estilo de hoja y familia de pieza no vistos (500) | 72,3 % | 64,7 % | 71,8 % |
| Planos reales de hardware abierto (35 preguntas, 10 planos) | 87,7 % | 81,7 % | 80,9 % |

Frente al 8B sin entrenar en `test`: +8,1 puntos, p de sign-flip emparejado = 1e-05; en `hard` ambos estan igualados (p = 0,62). Frente al 4B sin entrenar en planos reales: +6,0 puntos, p = 0,0081. En los planos reales rellena 4 de 53 campos de cajetin que estan vacios en la hoja; el 4B sin entrenar rellena 12 con la misma pregunta y 33 cuando la pregunta no pide `null`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4.437.815.808 parametros, en fp16 requiere aproximadamente 9 GB de pesos mas memoria para activaciones y cache de vision, por lo que se recomienda al menos 12-16 GB de VRAM.
- GPU recomendadas: NVIDIA L40S (usada en entrenamiento), A100, H100 para despliegue en produccion; RTX 4090 y A6000 para inferencia local.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (RTX 4090, RTX 4080, RTX 3090) en fp16 o cuantizado; en T4 (16 GB) segun el notebook de Colab del autor.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText`), vLLM (`vllm serve deep1024/dimbench-rfq-qwen3-vl-4b-grpo`), y en general las herramientas compatibles con Qwen3-VL; llama.cpp, Ollama y TGI no estan documentados en la informacion disponible.
- Latencia y throughput estimados: no disponibles; el entrenamiento uso 512 tokens nuevos por generacion con decodificacion greedy (`do_sample=False`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en dimbench_rfq | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DimBench-RFQ Qwen3-VL-4B (GRPO) | 4,44 B | no disponible | 90,0 % test / 72,3 % hard / 87,7 % real | apache-2.0 | Hugging Face |
| Qwen3-VL-4B-Instruct (sin entrenar) | 4 B | no disponible | 79,6 % test / 64,7 % hard / 81,7 % real | no disponible en la informacion | Hugging Face |
| Qwen3-VL-8B-Instruct (sin entrenar) | 8 B | no disponible | 82,0 % test / 71,8 % hard / 80,9 % real | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Cobertura estrecha: solo se entreno con bloques fresados y ejes torneados en planos de una sola hoja; no ha visto secciones, vistas de detalle, marcos GD&T, chapa, ensamblajes ni PDF de varias paginas.
- Familias de pieza no vistas: en bridas torneadas, excluidas del entrenamiento, suele omitir el taladro central grande de la tabla de taladros.
- Evaluacion en planos reales limitada: solo 35 preguntas y las hojas se usaron para detectar el problema de campos vacios que este ajuste corrige, por lo que no es una prueba ciega; habitos reales como dimensiones por coordenadas y una llamada por taladro siguen causando errores.
- Uso excesivo de `null`: en 2 hojas reales respondio `null` para el titulo de la pieza, que si estaba presente.
- Un solo entrenamiento y una sola semilla, sin validacion de robustez estadistica mas alla de los tests reportados.
- Riesgo de alucinacion en campos no cubiertos por el entrenamiento; el propio autor advierte de no usar la salida para cotizar o fabricar piezas sin revision humana contra el plano.
- Idioma: solo ingles; no se documentan capacidades multilingues.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-VL-4B-Instruct tiene sus propias condiciones que conviene revisar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deep1024/dimbench-rfq-qwen3-vl-4b-grpo
- Dataset del benchmark: https://huggingface.co/datasets/deep1024/dimbench-rfq
- Repositorio GitHub: https://github.com/Deepesh1024/DimBench-RL
- Notebook de demostracion en Colab: https://colab.research.google.com/github/Deepesh1024/DimBench-RL/blob/main/demo.ipynb
- Demo web: https://dimbench-rl.vercel.app
- Preguntas de entrenamiento: https://github.com/Deepesh1024/DimBench-RL/blob/main/dimbench_rfq/questions.py
- Herramienta de evaluacion lmms-eval: https://github.com/EvolvingLMMs-Lab/lmms-eval
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
