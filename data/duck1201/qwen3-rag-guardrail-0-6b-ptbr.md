# Duck1201/Qwen3-RAG-Guardrail-0.6B-ptbr

## Resumen

Qwen3-RAG-Guardrail-0.6B-ptbr es un modelo pequeno de clasificacion (pipeline `text-ranking`) desarrollado por Duck1201 como guardrail contra alucinaciones en sistemas RAG en portugues de Brasil. A partir de una pregunta y un fragmento recuperado, devuelve la probabilidad de que el fragmento contenga explicitamente el dato solicitado. Se obtiene mediante un ajuste fino con LoRA (r=16) sobre el modelo base Qwen/Qwen3-Reranker-0.6B, con una arquitectura transformer de unos 0,6B parametros.

El modelo aborda un problema concreto de los pipelines RAG: descartar fragmentos que tratan del tema correcto pero no responden a la pregunta, de modo que el modelo generador pueda responder "no encontrado" en lugar de inventar. Su relevancia practica radica en su tamano reducido: se distribuye como GGUF Q8_0 de ~639 MB ejecutable en Ollama y llama.cpp, y como adaptador PEFT aplicable sobre el modelo base.

El contexto soportado, los idiomas adicionales y los datos de cuantizacion distintos de Q8_0 y del adaptador LoRA no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-Reranker-0.6B, ajuste LoRA r=16) |
| Parametros totales | no disponible (alcance de parametros sin verificar; no se infiere de los pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (~639 MB); adaptador LoRA PEFT en `adapter/` |
| Idiomas soportados | pt (portugues de Brasil); otros idiomas no evaluados |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, LoRA (PEFT) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA de rango 16 sobre Qwen/Qwen3-Reranker-0.6B, un reranker de la familia Qwen3 de aproximadamente 0,6B parametros. El entrenamiento se realizo durante 2 epocas sobre 18.907 pares, que se desglosan asi: 6.907 pares del dataset `rag-guardrail-ptbr` (sin los pares marcados como `flipped`, CC BY-SA 4.0), 6.000 pares de SQuAD 2.0 traducidos al portugues (CC BY-SA 4.0 en el original en ingles) y 6.000 pares de QNLI v2 del benchmark PLUE (LGPL-3.0 en Hugging Face, GPL-3.0 en GitHub).

La funcion del modelo es discriminar si un fragmento responde a una pregunta. La model card advierte que debe usarse con el prompt exacto de `judge.py` y comparando las probabilidades de los tokens "yes" y "no" en el primer token; no esta indicado como chat. No se documentan tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion de relevancia/respondibilidad: devuelve la probabilidad de que un fragmento contenga la respuesta a una pregunta.
- Filtrado de fragmentos recuperados en pipelines RAG en portugues de Brasil.
- Reranking de pasajes candidatos segun si responden a la consulta.
- Analisis de pares pregunta-fragmento con una salida numerica usable para aplicar un umbral.
- Soporte de ejecucion en Ollama y llama.cpp mediante GGUF Q8_0.
- Distribucion del adaptador LoRA para su aplicacion sobre Qwen3-Reranker-0.6B.
- No dispone de capacidades de generacion conversacional (no usar como chat), vision, audio ni tool calling segun la informacion disponible.

## Casos de uso

- Filtrado de respuestas en RAG: antes de generar, evaluar cada fragmento recuperado con el modelo y descartar los que no responden a la pregunta, reduciendo el riesgo de que el modelo principal invente datos.
- Sistemas de atencion al cliente con base de conocimiento: comprobar si un articulo o fragmento contiene la respuesta (por ejemplo, la duracion de una garantia) antes de responder al cliente.
- Generacion con abstención: integrar el guardrail para que el modelo generador emita "no encontrado" cuando todos los fragmentos obtienen probabilidad baja, en lugar de alucinar.
- Reranking dentro de pipelines de busqueda: reordenar candidatos priorizando los que responden explicitamente, como paso previo a la generacion.
- Evaluacion automatizada de respuestas en portugues: comprobar, dado un conjunto de pares pregunta-respuesta, si el pasaje fuente contiene efectivamente la respuesta.
- Despliegue en entornos con pocos recursos: usar el GGUF Q8_0 (~639 MB) en Ollama o llama.cpp como componente ligero de un sistema RAG sin necesidad de GPU grande.
- Control de calidad de datasets: revisar si los fragmentos asociados a preguntas en portugues contienen el dato solicitado.

## Benchmarks y rendimiento

Resultados medidos con el GGUF Q8_0 en Ollama, con umbral 0,5, sobre el dataset `rag-guardrail-ptbr`:

| Conjunto | Pares | AUC | Acierto | Falsos positivos | Falsos negativos | Acierto modelo original |
|---|---|---|---|---|---|---|
| test | 405 | 0,958 | 90,9% | 20 | 17 | 79,5% |
| validation | 168 | 0,955 | 83,3% | 26 | 2 | 71% |

Los valores del modelo original se midieron antes, durante el desarrollo; el conjunto de validacion guio el desarrollo del ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el GGUF Q8_0 ocupa ~639 MB y el tamano del repositorio es de 0,7 GB.
- GPU recomendadas: no se especifican en la informacion disponible.
- Cabe en GPU de consumo: si, dado el tamano del GGUF Q8_0 (~639 MB), aunque no se indican modelos concretos.
- Opciones de despliegue: Ollama (por ejemplo, `ollama pull hf.co/Duck1201/Qwen3-RAG-Guardrail-0.6B-ptbr:Q8_0`) y llama.cpp; el adaptador LoRA puede aplicarse sobre Qwen3-Reranker-0.6B mediante PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-RAG-Guardrail-0.6B-ptbr | no disponible (base ~0,6B) | no disponible | AUC 0,958 en test; 90,9% de acierto | Apache 2.0 | Hugging Face (GGUF y LoRA) |
| Qwen/Qwen3-Reranker-0.6B (base) | ~0,6B | no disponible | 79,5% acierto en test (referencia del autor) | Apache 2.0 | Hugging Face |
| Otras alternativas de guardrail o reranker | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un guardrail de seguridad: no detecta contenido ofensivo, prompt injection ni jailbreak.
- Evalua el fragmento, no la respuesta final generada por el modelo.
- Puede fallar con preguntas vagas (por ejemplo, "Cual es la garantia de la bateria?" obtiene ~0,08 aunque el fragmento responda); las preguntas especificas funcionan mejor.
- Acepta parte de fragmentos que hablan de un atributo vecino al solicitado; un umbral mas alto reduce este comportamiento.
- Los rotulos de `train` y `test` fueron generados y verificados por modelos Claude, sin revision humana sistematica.
- Disenado para portugues de Brasil; otros idiomas no han sido evaluados.
- Debe usarse con el prompt exacto de `judge.py` y con la comparacion de probabilidades "yes"/"no" en el primer token; no debe usarse como chat.
- Los datos de entrenamiento tienen licencias propias (CC BY-SA 4.0, LGPL-3.0, GPL-3.0) cuyo efecto sobre los pesos entrenados no es un punto pacifico; conviene evaluarlo antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Duck1201/Qwen3-RAG-Guardrail-0.6B-ptbr
- Dataset: https://huggingface.co/datasets/Duck1201/rag-guardrail-ptbr
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- PLUE (benchmark): https://github.com/ju-resplande/PLUE
- Cita PLUE: GOMES, J. R. S. (2020). PLUE: Portuguese Language Understanding Evaluation.
