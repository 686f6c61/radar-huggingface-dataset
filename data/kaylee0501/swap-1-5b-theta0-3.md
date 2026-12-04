# Kaylee0501/SwAP-1.5B-theta0.3

## Resumen

SwAP-1.5B-theta0.3 es un ajuste fino por aprendizaje por refuerzo de DeepSeek-R1-Distill-Qwen-1.5B, desarrollado por Kaylee0501 y presentado en el articulo "Stepwise Penalization for Length-Efficient Chain-of-Thought Reasoning" (NeurIPS 2026). El modelo aborda un problema concreto de los modelos de razonamiento: el exceso de pensamiento, es decir, la generacion de pasos de cadena de pensamiento que alargan la respuesta sin aportar progreso hacia la solucion. La propuesta, denominada SwAP, introduce una penalizacion de longitud distribuida por pasos en lugar de aplicada al total.

La innovacion tecnica consiste en medir la contribucion de cada paso mediante la ganancia de log-probabilidad que el propio modelo asigna a la respuesta correcta y redistribuir la penalizacion global de modo que los pasos menos informativos reciban penalizaciones mayores. Segun los resultados del articulo, esto reduce los tokens generados un 56,3 % mientras la precision media mejora del 42,3 % al 46,5 % sobre seis benchmarks de matematicas, ciencia y codigo.

El modelo tiene 1.777.088.000 parametros, se distribuye en safetensors y esta pensado para generacion de texto con razonamiento explicito. Es relevante ahora porque demuestra que es posible recortar de forma agresiva el coste de inferencia de los modelos de razonamiento sin sacrificar calidad, un punto critico para desplegar modelos de cadena de pensamiento en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino por RL sobre DeepSeek-R1-Distill-Qwen-1.5B |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de generacion usa max_new_tokens=32768) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; los pesos se publican en safetensors (bfloat16 en el ejemplo) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only denso de la familia Qwen2 con 1.777 millones de parametros, destilado a partir de DeepSeek-R1. Sobre esa base se aplica aprendizaje por refuerzo con GRPO utilizando el dataset agentica-org/DeepScaleR-Preview-Dataset, orientado a problemas de matematicas y razonamiento. El identificador theta0.3 del nombre sugiere un hiperparametro de intensidad de la penalizacion, aunque su significado exacto no se detalla en la informacion disponible.

La innovacion central es SwAP (Stepwise Penalization for Length-Efficient Chain-of-Thought Reasoning). En lugar de penalizar la longitud total de la respuesta, el metodo estima la contribucion de cada paso de razonamiento mediante la ganancia de log-probabilidad que ese paso aporta a la respuesta correcta, y redistribuye la penalizacion global para castigar con mayor intensidad los pasos poco informativos. Asi se preservan los pasos utiles y se eliminan los redundantes. El entrenamiento emplea las etiquetas think propias del formato de razonamiento de DeepSeek-R1.

## Capacidades

- Generacion de texto y razonamiento explicito con cadena de pensamiento en formato de etiquetas think.
- Razonamiento matematico y resolucion de problemas con salida final en cajas \boxed{}.
- Razonamiento cientifico y generacion de codigo, segun los benchmarks evaluados en el articulo.
- Razonamiento eficiente en longitud: produce cadenas de pensamiento mas cortas que el modelo base sin perder precision.
- Generacion conversacional mediante plantilla de chat (apply_chat_template).
- Compatible con text-generation-inference y endpoints compatibles segun los tags del repositorio.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Resolucion de problemas matematicos en produccion: el modelo genera cadenas de pensamiento con formato de respuesta final en \boxed{}, adecuado para sistemas de tutoria o correccion automatica donde importa el resultado final y no el desarrollo completo.
- Evaluacion de razonamiento a bajo coste: al reducir los tokens generados un 56,3 % frente al modelo base, permite procesar lotes grandes de problemas en pipelines de evaluacion o generacion de datasets sinteticos con menor factura de inferencia.
- Generacion de codigo asistida: el modelo conserva capacidades de codigo del modelo base y puede integrarse en asistentes de programacion que necesitan explicaciones breves del razonamiento.
- Servicio de chat tecnico con contexto de razonamiento: la plantilla de chat y la compatibilidad con TGI permiten desplegarlo como endpoint conversacional para consultas tecnicas de una sola vuelta o multi-turno corto.
- Investigacion en eficiencia de razonamiento: sirve como referencia reproducible del metodo SwAP para comparar tecnicas de penalizacion de longitud en modelos pequenos.
- Despliegue en hardware modesto: con 1.777 millones de parametros, es viable en una unica GPU de consumo para prototipos y demos interactivas.
- Filtrado y verificacion de soluciones: puede usarse para comprobar respuestas candidatas en sistemas de ensayo multiple, generando justificaciones cortas y verificables.

## Benchmarks y rendimiento

Resultados publicados en la tabla 1 del articulo, promediados sobre seis benchmarks de matematicas, ciencia y codigo:

| Modelo | Precision media | Tokens generados |
|---|---:|---:|
| DeepSeek-R1-Distill-Qwen-1.5B | 42,3 % | 9.988 |
| SwAP-1.5B | 46,5 % | 4.367 |

El articulo indica una reduccion del 56,3 % en tokens generados con una mejora de precision de 4,2 puntos porcentuales. No se detallan en la informacion proporcionada los resultados por benchmark individual ni comparaciones con otros modelos de razonamiento; el desglose completo se remite al repositorio de GitHub del proyecto.

## Requisitos de hardware

- VRAM estimada: en bfloat16 los pesos ocupan aproximadamente 3,5 GB; con cuantizacion a 8 bits alrededor de 1,8 GB y a 4 bits alrededor de 1 GB (estimaciones a partir del numero de parametros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para bfloat16 con contexto moderado; A100 o H100 para lotes grandes y contextos largos.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090.
- Opciones de despliegue: transformers (version 4.54.1 segun el ejemplo), text-generation-inference; llama.cpp, Ollama o vLLM no se mencionan en la informacion disponible, aunque el formato safetensors requeriria conversion para llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada. El ahorro de tokens del 56,3 % reduce proporcionalmente el coste de decodificacion frente al modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision media (6 benchmarks) | Tokens generados | Licencia |
|---|---|---:|---:|---:|---|
| SwAP-1.5B-theta0.3 | 1,78 B | no disponible | 46,5 % | 4.367 | MIT |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,78 B | no disponible | 42,3 % | 9.988 | MIT |
| Otros modelos de 1,5 B con razonamiento | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos publicados es frente al modelo base, del que SwAP mejora tanto precision como eficiencia. No hay datos en la informacion proporcionada para comparar con alternativas como Qwen2.5-1.5B-Instruct u otros destilados de razonamiento de tamano similar.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- La evaluacion se limita a seis benchmarks de matematicas, ciencia y codigo; no hay datos sobre tareas abiertas, conversacion general ni seguridad.
- Riesgo de alucinacion inherente a los modelos de razonamiento destilados: las cadenas de pensamiento pueden contener pasos plausibles pero incorrectos.
- La penalizacion por pasos puede eliminar razonamiento necesario en problemas muy complejos; el equilibrio depende del hiperparametro theta, cuyo efecto no se detalla en la informacion disponible.
- No se documentan capacidades de tool calling, agentes, vision ni audio, por lo que no es adecuado para pipelines de agentes sin verificacion adicional.
- Aunque la licencia es MIT, conviene revisar las condiciones del modelo base DeepSeek-R1-Distill-Qwen-1.5B y del dataset DeepScaleR antes de un uso comercial.
- El modelo tiene 0 likes y 628 descargas en el momento de la consulta; es un artefacto de investigacion con validacion externa limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kaylee0501/SwAP-1.5B-theta0.3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/agentica-org/DeepScaleR-Preview-Dataset
- Paper en arXiv: https://arxiv.org/abs/2603.00296
- Blog del proyecto: https://xintongli.notion.site/Stepwise-Penalization-for-Length-Efficient-Chain-of-Thought-Reasoning-4271c056671980a29a35c9aeb7ba4813
- Codigo en GitHub: https://github.com/Kaylee0501/SwAP
- Resultados completos: https://github.com/Kaylee0501/SwAP#results
- Licencia del modelo base: https://github.com/deepseek-ai/DeepSeek-R1/blob/main/LICENSE
