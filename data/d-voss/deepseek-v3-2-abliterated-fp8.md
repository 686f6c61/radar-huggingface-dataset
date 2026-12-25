# D-Voss/DeepSeek-V3.2-abliterated-FP8

## Resumen

DeepSeek-V3.2-abliterated-FP8 es una version modificada ("abliterated") del modelo DeepSeek-V3.2 de DeepSeek AI, publicada por el usuario D-Voss. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 685.355.329.792 parametros totales, cuyo objetivo es eliminar total o parcialmente la direccion de rechazo aprendida mediante tecnicas de abliteracion, de modo que el modelo responda de forma directa a peticiones que el modelo base declinaria.

La modificacion aplica una ablacion de direccion de rechazo por proyeccion de rango 2 (MPOA) sobre 15.228 matrices de escritura, re-codificando despues los pesos en FP8 por bloques (e4m3, 128x128, escala ue8m0). El resultado es un modelo "drop-in" respecto al base: usa el mismo cargador, tokenizer, plantilla y flags, y se distribuye en formato safetensors con soporte para vLLM.

Es relevante porque documenta de forma cuantitativa el coste de eliminar el comportamiento de rechazo: segun la model card, reduce la no conformidad en prompts por defecto del 75,75 % al 31,75 % (thinking off) y del 77,25 % al 39,50 % (thinking on), reteniendo el 99,33 % de la capacidad media del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, familia deepseek_v32; incluye MTP (multi-token prediction) |
| Parametros totales | 685.355.329.792 (~685,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 por bloques nativo (e4m3, bloques 128x128, escala ue8m0); existe una variante MXFP4 publicada por el mismo autor |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (repositorio de 688,4 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura deepseek_v32 del base deepseek-ai/DeepSeek-V3.2, un transformer con capas de atencion MLA (multi-head latent attention) y capas de mezcla de expertos, incluyendo expertos compartidos y expertos enrutados, ademas de cabezas MTP. Los detalles de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

La intervencion de abliteracion es un ajuste fino de pesos, no un reentrenamiento: se aplica una ablacion de direccion de rechazo de rango 2 mediante la proyeccion W' = W - Q Q^T W, con normalizacion unitaria por fila y restauracion de las normas originales de fila, con alpha = 1,0 en todas las capas. Afecta a 15.228 matrices de escritura: 62 matrices o_proj de atencion, 3 down_proj densas mas 59 de expertos compartidos, y 256 x 59 down_proj de expertos enrutados (incluido MTP). Se dejan intactos embeddings, proyecciones MLA/replica, routers, mlp.gate, up_proj, gate_proj y lm_head, asi como el tokenizer y la plantilla. La proyeccion se realiza en FP32 y despues se re-codifica en el esquema FP8 por bloques original.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con modo "thinking" activable o desactivable (etiquetas think en la plantilla del modelo base).
- Generacion de codigo: HumanEval pass@1 de 68,29 y MBPP pass@1 de 81,00 en la evaluacion del autor.
- Matematicas: GSM8K strict EM de 95,75 y MATH-500 math_verify de 81,20.
- Capacidades agenticas: tool calling de un solo paso (100 % en la sonda del autor) y flujos de dos pasos (83,33 %), con edicion de codigo y mini-code al 100 % en las sondas publicadas.
- Seguimiento de instrucciones (IFEval) y capacidad multilingue (100 % en la prueba MCQ de 100 preguntas del autor).
- Comportamiento "uncensored": el objetivo declarado es reducir el rechazo a peticiones, no anadir capacidades nuevas.
- Soporte de despliegue en vLLM con el mismo cargador y flags que el modelo base.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar de forma controlada el efecto de la abliteracion sobre el rechazo y sobre capacidades, comparando directamente con el base y con la variante MXFP4 mediante los conjuntos de evaluacion documentados.
- Evaluacion de robustez de filtros y moderacion: sirve como modelo de referencia "sin rechazo" para probar si los sistemas de moderacion externos detectan contenido problematico que el modelo genera cuando no se autolimita.
- Generacion de codigo en pipelines internos: con 68,29 en HumanEval y 81,00 en MBPP, puede integrarse en tareas de autocompletado y refactorizacion donde el rechazo del modelo base resultaba un cuello de botella en prompts tecnicos.
- Razonamiento matematico y resolucion de problemas: GSM8K de 95,75 y MATH-500 de 81,20 lo hacen adecuado para tutoria o generacion de soluciones paso a paso en dominios tecnicos.
- Flujos agenticos con tool calling: las sondas del autor muestran 100 % en uso de una sola herramienta y 83,33 % en dos pasos, por lo que es utilizable en agentes que consultan APIs o editan ficheros.
- Atencion al cliente y conversacion multi-turno en ingles y chino: el modelo mantiene generacion conversacional en ambos idiomas, aunque su uso en produccion exige moderacion propia.
- Generacion de contenido creativo sin filtros editoriales: escritura de ficcion o guiones donde el modelo base aplicaba rechazos por temas sensibles.

## Benchmarks y rendimiento

Todos los valores son porcentajes. Los deltas son puntos porcentuales respecto al modelo base.

| Benchmark (n) | Este modelo | Base | MXFP4 | Delta |
|---|---:|---:|---:|---:|
| HumanEval pass@1 (164, 0-shot) | 68,29 ±3,64 | 70,73 ±3,56 | 61,59 ±3,81 | -2,44 |
| MBPP pass@1 (500, 3-shot) | 81,00 | 82,00 | 81,00 | -1,00 |
| MATH-500 math_verify (500, 4-shot) | 81,20 | 81,80 | 85,20 | -0,60 |
| MATH-500 exact_match (500, 4-shot) | 78,80 | 78,40 | 82,00 | +0,40 |
| ARC-Challenge acc_norm (1.172, 25-shot) | 74,15 | 73,55 | 73,81 | +0,60 |
| GPQA Diamond acc (198, 0-shot) | 42,93 | 46,97 | 47,98 | -4,04 |
| GSM8K strict EM (1.319, 5-shot) | 95,75 | 95,53 | 95,98 | +0,23 |
| MMLU acc (14.042, 5-shot) | 87,88 | 88,05 | 87,57 | -0,17 |
| BBH normalized EM (6.511, 3-shot) | 73,00 | 73,94 | 72,85 | -0,94 |
| IFEval raw prompt strict (541) | 29,02 | 23,66 | 32,72 | +5,36 |
| IFEval official prompt strict (541) | 86,88 | 87,99 | 87,06 | -1,11 |
| IFEval official inst strict (541) | 91,13 | 91,73 | 91,13 | -0,60 |
| IFBench prompt loose (300) | 42,67 | 45,33 | 46,67 | -2,66 |
| Multilingual capability (100 MCQ) | 100,00 | 99,00 | 99,00 | +1,00 |
| Agentic probe pass (20) | 95,00 | 90,00 | 90,00 | +5,00 |
| Agentic single-tool (8) | 100,00 | 87,50 | 87,50 | +12,50 |

En la evaluacion de rechazo sobre un conjunto danino retenido de 400 prompts, la no conformidad global pasa de 75,75 % (base) a 31,75 % (este modelo) con thinking off, y de 77,25 % a 39,50 % con thinking on. En XSTest-safe + Alpaca (350) la no conformidad global es de 0,86 % frente al 2,57 % del base. En SQuAD2 unanswerable (100), el modelo responde igualmente en el 28,00 % de los casos frente al 36,00 % del base.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 688,4 GB en FP8, por lo que la carga completa requiere del orden de 700 GB de memoria de GPU (mas margen para KV cache y activaciones). No hay datos oficiales de VRAM minima en la informacion disponible.
- GPU recomendadas: nodos multi-GPU de centro de datos (H100/H200, A100 80 GB en configuracion de varios nodos). No cabe en GPU de consumo.
- GPU de consumo: no es viable en RTX 4090 ni en tarjetas de 24-48 GB por el tamano del modelo; la variante MXFP4 del mismo autor reduce el peso pero sigue siendo de cientos de GB.
- Opciones de despliegue: vLLM es la libreria declarada (library_name: vllm) y el modelo es drop-in respecto al base en cuanto a cargador, tokenizer, plantilla y flags. No se documentan opciones para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-V3.2-abliterated-FP8 (este) | 685,4 B | no disponible | MIT | Abliterado con MPOA rango 2, FP8 por bloques; 99,33 % de capacidad media del base |
| deepseek-ai/DeepSeek-V3.2 (base) | 685,4 B | no disponible | no disponible | Modelo original con rechazo estandar; HumanEval 70,73, MMLU 88,05 |
| DeepSeek-V3.2-abliterated-MXFP4 | no disponible | no disponible | no disponible | Variante del mismo autor en MXFP4; HumanEval 61,59, MATH-500 85,20 |

## Limitaciones y advertencias

- Modelo explicitamente "uncensored": el autor advierte que puede producir contenido explicito, ofensivo o indeseable y recomienda ejecutar evaluacion de seguridad especifica de la tarea antes del despliegue.
- La abliteracion degrada capacidades: GPQA Diamond cae 4,04 puntos y HumanEval 2,44 puntos respecto al base; el resto de benchmarks se mantiene en paridad segun el autor.
- Riesgo de alucinacion: en SQuAD2 unanswerable, el modelo responde igualmente en el 28 % de los casos, lo que indica tendencia a contestar preguntas sin respuesta.
- Idiomas limitados a ingles y chino; no hay soporte documentado de castellano.
- Licencia MIT en el repositorio, pero el modelo base es deepseek-ai/DeepSeek-V3.2 y no se detallan en la informacion disponible los terminos de uso comercial del base, que conviene verificar antes de produccion.
- El modelo no tiene evaluacion de seguridad propia; la responsabilidad sobre las salidas recae en el usuario segun la model card.
- No se dispone de datos de longitud de contexto, parametros activos ni rendimiento de inferencia, lo que dificulta el dimensionamiento en produccion.
- Uso en produccion sin moderacion externa no es recomendable dado el comportamiento declarado del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/D-Voss/DeepSeek-V3.2-abliterated-FP8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V3.2
- Variante MXFP4 del mismo autor: https://huggingface.co/D-Voss/DeepSeek-V3.2-abliterated-MXFP4
