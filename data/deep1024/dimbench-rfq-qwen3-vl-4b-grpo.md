# deep1024/dimbench-rfq-qwen3-vl-4b-grpo

## Resumen

DimBench-RFQ Qwen3-VL-4B (GRPO) es un ajuste fino del modelo vision-lenguaje Qwen3-VL-4B-Instruct de Alibaba, desarrollado por el autor independiente deep1024 (Deepesh1024) para una tarea muy concreta: leer planos de fabricacion mecanica como lo haria un ingeniero de presupuestos (quotation engineer) y devolver la informacion estructurada en JSON. El modelo recibe una imagen de un plano (bloque mecanizado o eje torneado), extrae el cajetin (title block), las cotas impresas, las llamadas de taladros y roscas, la tabla de taladros, la envolvente de material o el perfil torneado de un eje, y responde con un objeto JSON. Cuando un campo del cajetin no aparece en el plano, devuelve `null` en lugar de inventarlo.

El modelo parte de Qwen3-VL-4B-Instruct (4.437.815.808 parametros segun los pesos en safetensors) y se ha entrenado con GRPO (Group Relative Policy Optimization) mediante TRL, con un adaptador LoRA r=16 fusionado en los pesos finales. El entrenamiento se realizo sobre 4.000 planos sinteticos generados como solidos CAD con CadQuery y renderizados con eliminacion de lineas ocultas, con la clave de respuestas derivada de los parametros de la pieza. El objetivo declarado es reducir las alucinaciones en la extraccion de campos del cajetin, un problema habitual en modelos vision-lenguaje aplicados a documentacion tecnica.

La relevancia de este modelo es doble. Por un lado, demuestra que un ajuste con RL sobre un modelo de 4B puede superar a un modelo base de 8B en una tarea vertical concreta (90,0% frente a 82,0% en el conjunto `test`). Por otro, aborda de forma explicita el problema de los campos inventados: en planos reales, el modelo rellena 4 de 53 campos de cajetin que estan vacios en la hoja, frente a 12 del 4B sin entrenar. Es un modelo de investigacion, no de produccion, y su cobertura es estrecha (solo bloques mecanizados y ejes torneados en hojas unicas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3-VL), ajuste fino con GRPO sobre LoRA fusionado |
| Parametros totales | 4.437.815.808 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-VL-4B-Instruct; el autor no la especifica) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no publica variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (el autor no declara lista de idiomas; las preguntas de entrenamiento estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3-VL-4B-Instruct, un transformer vision-lenguaje multimodal que procesa imagenes y texto para generar respuestas. Sobre esa base se aplico GRPO con TRL usando un adaptador LoRA de rango 16 y alpha 32 sobre las proyecciones de atencion del modelo de lenguaje; el adaptador se fusiono en los pesos finales, por lo que el repositorio contiene un modelo denso de 4.437.815.808 parametros sin capas adicionales. El entrenamiento consistio en 400 pasos, con 4 prompts y 8 generaciones por paso, 512 tokens nuevos, tasa de aprendizaje 1e-5 y sin termino KL (beta 0), ejecutado en una sola NVIDIA L40S durante 4 horas y 12 minutos.

La innovacion principal esta en la funcion de recompensa y en los datos. La recompensa es la puntuacion de credito parcial de la respuesta (cada campo se puntua por separado y los campos inventados penalizan) mas 0,1 por una respuesta parseable en el formato correcto. Los datos son 4.000 planos sinteticos de bloques mecanizados y ejes torneados, construidos como solidos CAD con CadQuery y dibujados con eliminacion de lineas ocultas; la clave de respuestas proviene de los parametros de la pieza. Algunas celdas del cajetin se dejan vacias deliberadamente (la respuesta correcta es `null`), con texto senuelo cerca. No se usaron planos reales en el entrenamiento. El modelo se entreno con una imagen y una pregunta por turno, con la pregunta formulada exactamente como en la model card, y las respuestas se devuelven dentro de etiquetas answer.

## Capacidades

- Extraccion estructurada de informacion de planos de fabricacion: devuelve JSON con campos del cajetin (titulo, numero de plano, revision, material, acabado, tolerancia general, escala, masa, rugosidad, proyeccion).
- Lectura de cotas impresas, llamadas de taladros y roscas, tabla de taladros, envolvente de material (stock envelope) y perfil torneado de un eje.
- Abstencion controlada: responde `null` cuando un campo no aparece en el plano, en lugar de inventarlo (comportamiento entrenado explicitamente).
- Generacion en formato JSON dentro de etiquetas answer, con instruccion fija de pregunta.
- Procesamiento de imagen y texto (image-text-to-text) con una imagen por turno.
- Capacidades heredadas de Qwen3-VL-4B-Instruct no verificadas en esta ficha: el autor no documenta tool calling, agentes, razonamiento multi-paso ni modo thinking para este ajuste.
- Capacidades multilingues: no documentadas por el autor; las preguntas de entrenamiento estan en ingles.

## Casos de uso

- Extraccion automatica de datos de cajetin en flujos de RFQ: el modelo recibe el plano y devuelve un JSON con titulo, material, tolerancia y demas campos, que se puede volcar directamente a un ERP o a una hoja de calculo de presupuestos. Es adecuado porque devuelve `null` en campos ausentes, lo que reduce la contaminacion de datos aguas abajo.
- Pre-relleno de fichas de presupuesto en talleres de mecanizado: a partir de la envolvente de material y la masa, el modelo aporta los datos iniciales que el presupuestador revisa y corrige. Encaja en la fase de triaje de solicitudes, donde el volumen impide leer cada plano a mano.
- Digitalizacion de tablas de taladros y llamadas de rosca: el modelo extrae la tabla de taladros y las llamadas de rosca en JSON para alimentar una base de datos de utillaje o una lista de operaciones de mecanizado.
- Control de calidad documental: comparar los campos extraidos con los metadatos del sistema PLM para detectar cajetines incompletos o inconsistentes antes de lanzar la fabricacion.
- Asistencia a ingenieros noveles: dado un plano de bloque o eje, el modelo resume los datos clave en formato estructurado y senala explicitamente que campos faltan (`null`), lo que sirve como lista de comprobacion.
- Investigacion en RL para documentacion tecnica: el repositorio y el codigo asociado (DimBench-RL) permiten reproducir el pipeline de GRPO con recompensa de credito parcial y evaluar variantes sobre el mismo conjunto sintetico.
- Generacion de datos sinteticos de entrenamiento: el pipeline CadQuery mas eliminacion de lineas ocultas descrito por el autor se puede reutilizar para crear pares plano-respuesta etiquetados en otras familias de piezas.

## Benchmarks y rendimiento

Puntuacion media de credito parcial (cada campo se puntua por separado; los campos inventados penalizan).

| Evaluacion | Este modelo | Qwen3-VL-4B sin entrenar | Qwen3-VL-8B sin entrenar |
|---|---|---|---|
| Planos RFQ sinteticos, `test` (500) | 90,0% | 79,6% | 82,0% |
| Planos RFQ sinteticos, `hard`: estilo de hoja y familia de pieza no vistos (500) | 72,3% | 64,7% | 71,8% |
| Planos reales de hardware abierto (35 preguntas, 10 planos) | 87,7% | 81,7% | 80,9% |

Notas del autor: frente al 8B sin entrenar en `test`, +8,1 puntos con p = 1e-05 (prueba de signos emparejada); en `hard` ambos estan igualados (p = 0,62). Frente al 4B sin entrenar en planos reales, +6,0 puntos con p = 0,0081. En planos reales rellena 4 de 53 campos de cajetin que estan vacios en la hoja; el 4B sin entrenar rellena 12 con la misma pregunta y 33 cuando la pregunta no pide `null`.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.437.815.808 parametros en safetensors, en BF16 se necesitan aproximadamente 8,9 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 12 y 16 GB para una imagen de unos 1400 px y 512 tokens de salida.
- Cuantizacion: el autor no publica variantes cuantizadas; habria que generarlas (por ejemplo, con llama.cpp o AWQ) para reducir requisitos, sin garantia de preservar el comportamiento entrenado.
- GPU recomendadas: el autor entreno en una NVIDIA L40S (48 GB); para inferencia, una RTX 4090 (24 GB) o una A100/H100 son suficientes y sobradas. Una RTX 3090 (24 GB) tambien deberia cubrir el modelo en BF16.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (RTX 3090, 4090) en BF16; en tarjetas de 16 GB probablemente requiera cuantizacion o descarga parcial a CPU.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` y `AutoProcessor` (ejemplo en la model card), y vLLM mediante `vllm serve deep1024/dimbench-rfq-qwen3-vl-4b-grpo`. El autor no documenta Ollama, llama.cpp ni TGI para este modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento de 400 pasos con 4 prompts x 8 generaciones tardo 4 h 12 min en una L40S, dato de entrenamiento, no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DimBench-RFQ Qwen3-VL-4B (GRPO) | 4,44B | No disponible | 90,0% en `test`, 72,3% en `hard`, 87,7% en reales | Apache 2.0 | Hugging Face (deep1024) |
| Qwen3-VL-4B-Instruct (base) | ~4B | No disponible en esta ficha | 79,6% en `test`, 64,7% en `hard`, 81,7% en reales | Apache 2.0 (heredada) | Hugging Face (Qwen) |
| Qwen3-VL-8B-Instruct (base) | ~8B | No disponible en esta ficha | 82,0% en `test`, 71,8% en `hard`, 80,9% en reales | Apache 2.0 (heredada) | Hugging Face (Qwen) |

La comparativa se limita a los tres modelos evaluados por el autor en su propia tarea; no hay datos publicados que permitan comparar con otros ajustes verticales de extraccion de planos.

## Limitaciones y advertencias

- Cobertura estrecha: solo se entreno con bloques mecanizados y ejes torneados en hojas unicas. No ha visto secciones, vistas de detalle, marcos GD&T, chapa metalica, ensamblajes ni PDF multipagina.
- Familias de pieza no vistas: en bridas torneadas (excluidas del entrenamiento) suele omitir el taladro central grande de la tabla de taladros.
- Evaluacion en planos reales limitada: solo 35 preguntas sobre 10 planos, y esas hojas se usaron para detectar el problema de campos vacios que este ajuste corrige, por lo que no son una prueba ciega. Habitos de planos reales como cotas por ordenadas o una llamada por taladro siguen provocando errores.
- Sobreuso de `null`: en 2 planos reales respondio `null` para el titulo de la pieza, que si estaba presente.
- Un solo entrenamiento y una sola semilla: no hay evidencia de robustez estadistica mas alla de los intervalos reportados.
- Riesgo de alucinacion: aunque el entrenamiento penaliza campos inventados, el modelo sigue rellenando algunos campos vacios en planos reales (4 de 53); no debe usarse para presupuestar o fabricar sin revision humana.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor declara explicitamente que es un modelo de investigacion y que no se use su salida para cotizar o fabricar piezas sin verificacion humana contra el plano.
- Idiomas: no documentados; las preguntas de entrenamiento estan en ingles y el formato de pregunta es fijo, lo que limita su uso fuera de esa plantilla.
- Formato de interaccion rigido: una imagen y una pregunta por turno, con la pregunta formulada exactamente como en la model card; desviarse del formato puede degradar la calidad de la respuesta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deep1024/dimbench-rfq-qwen3-vl-4b-grpo
- Repositorio del proyecto (codigo, benchmark y write-ups): https://github.com/Deepesh1024/DimBench-RL
- Definicion de preguntas de entrenamiento: https://github.com/Deepesh1024/DimBench-RL/blob/main/dimbench_rfq/questions.py
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
