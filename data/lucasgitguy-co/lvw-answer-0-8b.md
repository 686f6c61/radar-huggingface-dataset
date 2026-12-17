# Lucasgitguy-co/LvW-Answer-0.8B

## Resumen

LvW-Answer-0.8B es un ajuste fino (LoRA) del modelo Qwen/Qwen3.5-0.8B desarrollado por Lucasgitguy-co, orientado a una tarea muy concreta: responder preguntas a partir de un conjunto reducido de fragmentos de busqueda (hasta cinco snippets) con citas numeradas, o bien rechazar la respuesta con el literal `Not in these results` cuando la informacion no esta respaldada por las fuentes. El modelo se distribuye en multiples formatos (MLX, GGUF, ONNX, safetensors) y esta pensado para despliegue local en entornos con recursos limitados, incluyendo navegador via WebGPU.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de uso especifico de generacion aumentada por recuperacion (RAG) con verificacion de citas, un patron cada vez mas demandado en aplicaciones de busqueda y asistentes. Por otro, el propio autor declara explicitamente que "the release failed the gate": las metricas de evaluacion no alcanzan los objetivos fijados (precision de citas del 62,20 % frente a un objetivo de >=90 %, y una caida de precision de respuesta de 36,92 puntos porcentuales respecto al modelo base). Es, por tanto, un modelo experimental y no apto para produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-0.8B) con adaptador LoRA |
| Parametros totales | 0.8B (modelo base Qwen3.5-0.8B; recuento de parametros no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (base MLX), Q4_K_M, Q8_0, fp16, int8 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 (adaptacion declarada tambien bajo CC BY-SA 4.0 en la seccion de entrenamiento) |
| Formato de pesos | safetensors, GGUF, MLX, ONNX |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B (Qwen Team, Apache-2.0) y se adapta mediante MLX LoRA sobre una base cuantizada a 4 bits. El ajuste usa rango 8 en las ultimas 12 capas durante 1.296 iteraciones con una tasa de aprendizaje de 0,0001. El conjunto de entrenamiento contiene 648 ejemplos (265 de NQ-open, 383 de HotpotQA y 162 no respondibles), con un split de validacion de 32 ejemplos (12 de NQ-open, 20 de HotpotQA y 8 no respondibles). Las preguntas provienen de NQ-open (CC BY-SA 3.0) y HotpotQA (CC BY-SA 4.0), y los textos de Wikipedia via HotpotQA, busquedas locales en SearXNG y el dataset `wiki-model-facts`. Los snippets se acortaron, se mezclaron con distractores y se barajaron.

El pipeline de generacion de datos uso etiquetas automaticas producidas por una conversion MLX de 4 bits de Qwen3.5-9B como profesor, con una segunda pasada que verificaba la equivalencia con la referencia y el respaldo de cada cita en su snippet correspondiente. Los rechazos exigieron un juicio negativo de respondibilidad separado. El autor advierte que estas etiquetas automaticas pueden ser erroneas, especialmente en preguntas multi-salto. Se excluyeron TriviaQA (licencia no verificable) y MS MARCO (restringido a evaluacion no comercial).

## Capacidades

- Generacion de respuestas extractivas y breves a partir de hasta cinco fragmentos de busqueda.
- Citado numerado obligatorio: cada afirmacion debe terminar en citas numeradas o en el literal de rechazo `Not in these results`.
- Rechazo explicito ante preguntas no respondibles segun las fuentes proporcionadas.
- Modo de razonamiento desactivado por recomendacion del autor (etiquetas think deshabilitadas) y decodificacion greedy.
- Soporte de inferencia en multiples runtimes: mlx-lm, llama.cpp, Webia (WebGPU via wllama) y ONNX Runtime CPU.
- Capacidad conversacional basica (tag `conversational`), aunque el uso previsto es de un unico mensaje de usuario con el formato de entrada del repositorio.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Respuesta con citas en un motor de busqueda interno: el modelo recibe las cinco mejores snippets de un indice local y devuelve una respuesta con citas numeradas, lo que permite mostrar al usuario la procedencia de cada afirmacion. Es adecuado porque su formato de salida esta entrenado especificamente para ese patron, aunque la precision de citas (62,20 %) obliga a verificacion posterior.
- Filtro de no respondibilidad en pipelines RAG: antes de generar, el modelo puede decidir si las fuentes recuperadas contienen la respuesta (80 % de rechazos correctos en el conjunto de evaluacion). Util como primera capa para evitar respuestas inventadas cuando la recuperacion falla.
- Asistente de consulta documental en navegador: los GGUF Q4_K_M (529 MB) y Q8_0 (812 MB) permiten ejecucion en WebGPU con Webia, con un throughput medido de 37,05 tokens/s en un Apple M4 (13,46 tokens/s compartiendo GPU con un baseline de 2B). Apto para demos y prototipos sin servidor.
- Extraccion de respuestas en tareas de control de calidad sobre articulos de Wikipedia: el modelo cita el fragmento exacto que respalda cada dato, lo que facilita la revision humana en flujos de anotacion.
- Evaluacion comparativa de tecnicas de LoRA y cuantizacion: el repositorio publica paridad exacta de texto entre formatos (3/3 coincidencias en smoke tests greedy para mlx, Q4_K_M, Q8_0, fp16 e int8), lo que lo convierte en un banco de pruebas util para estudiar el impacto de la cuantizacion en modelos pequenos.
- Prototipado de asistentes de busqueda multi-salto: pese a las limitaciones documentadas en HotpotQA, sirve para iterar sobre prompts y formatos de entrada en entornos de investigacion con presupuesto de computo minimo.
- Clasificacion de respondibilidad en conjuntos de datos: el split de entrenamiento incluye 162 ejemplos no respondibles, por lo que el modelo puede usarse como clasificador binario de respondibilidad en tareas de curación de datasets.

## Benchmarks y rendimiento

Evaluacion sobre un conjunto congelado local de 300 busquedas reales en SearXNG con preguntas de NQ-open dev; el juez marco 130 como respondibles. Ambas columnas usan MLX con el mismo prompt. Los valores de "LoRA" corresponden al adaptador; el GGUF de release puede producir texto distinto.

| Metrica | Qwen3.5-0.8B | LoRA | Objetivo |
|---|---:|---:|---:|
| Precision de citas | 38,14 % | 62,20 % | >=90 % |
| Rechazo correcto | 0,00 % | 80,00 % | >=80 % |
| Falso rechazo | 0,00 % | 63,08 % | <=10 % |
| Precision de respuesta | 59,23 % | 22,31 % | +15 puntos porcentuales |

La precision de respuesta cae 36,92 puntos porcentuales respecto al modelo base. El autor indica que "the release failed the gate" y que el GGUF de release puede diferir del adaptador evaluado.

Paridad de texto exacto frente al adaptador (smoke test greedy):

| Formato | Bytes de pesos o grafo | Coincidencias exactas |
|---|---:|---:|
| mlx | 1.504.827.913 | 3/3 |
| LvW-Answer-0.8B-Q4_K_M.gguf | 529.296.992 | 3/3 |
| LvW-Answer-0.8B-Q8_0.gguf | 811.843.168 | 3/3 |
| fp16 | 1.506.143.417 | 3/3 |
| int8 | 755.583.168 | 3/3 |

Throughput medido: Q4_K_M genero 37,05 tokens/s en un M4 con Chromium usando Webia wllama (WebGPU), excluyendo prefill y el primer chunk; en una segunda ejecucion compartiendo GPU con el baseline de 2B se midieron 13,46 tokens/s. Objetivo de despliegue: >=15 tokens/s y <=1,5 GB para el GGUF. El gate SHA-256 es `cbb88ec678ed78a0c1754fde8a8826f5af8d7bc588657428a1d5b3ac6ebcd2fb`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB con Q4_K_M (529 MB de pesos), 0,8 GB con Q8_0 (812 MB), 0,76 GB con int8 y 1,5 GB con fp16 o MLX. El objetivo declarado para el GGUF de despliegue es <=1,5 GB.
- GPU recomendadas: no se especifican modelos concretos; el autor midio en Apple M4 con WebGPU y en ONNX Runtime CPU.
- Cabe en GPU de consumo: si, en cualquier GPU con >=2 GB de VRAM para las cuantizaciones Q4_K_M y Q8_0; fp16 requiere alrededor de 2 GB.
- Opciones de despliegue: mlx-lm (directorio `mlx/`), llama.cpp y Webia (GGUF), ONNX Runtime CPU (decoder ONNX con archivo de datos externo asociado). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 37,05 tokens/s en M4 con Webia wllama (WebGPU) para Q4_K_M; 13,46 tokens/s en ejecucion compartida con un baseline de 2B. No hay datos de latencia en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LvW-Answer-0.8B | 0.8B (LoRA sobre Qwen3.5-0.8B) | no disponible | RAG con citas y rechazo | Apache-2.0 / CC BY-SA 4.0 | Hugging Face, formatos MLX/GGUF/ONNX/safetensors |
| Qwen3.5-0.8B (base) | 0.8B | no disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| Qwen3.5-9B | 9B | no disponible | Modelo generalista (usado como profesor) | Apache-2.0 | Hugging Face |

El modelo base Qwen3.5-0.8B obtiene mejor precision de respuesta (59,23 % frente a 22,31 %) pero ninguna capacidad de rechazo (0,00 %) y menor precision de citas (38,14 % frente a 62,20 %). El modelo de 9B se uso unicamente como profesor en la generacion de etiquetas, no como alternativa de despliegue. No se dispone de comparativas frente a otros modelos especializados en RAG con citas.

## Limitaciones y advertencias

- El autor declara que el release no supero el gate de calidad: precision de citas del 62,20 % frente al objetivo de >=90 %, falsos rechazos del 63,08 % frente al maximo del 10 % y caida de precision de respuesta de 36,92 puntos porcentuales respecto al base.
- Riesgo elevado de alucinacion en citas: el 37,8 % de las respuestas no tienen todas sus citas respaldadas por los snippets.
- Sesgo hacia el rechazo: con un 63,08 % de falsos rechazos, el modelo responde `Not in these results` aunque la informacion este presente.
- Las etiquetas de entrenamiento son automaticas (generadas por un profesor de 4 bits) y pueden ser erroneas, especialmente en preguntas multi-salto.
- Solo soporta ingles; no hay evaluacion multilingue.
- La longitud de contexto no esta documentada, lo que impide planificar cargas con mas de cinco snippets o documentos largos.
- Licencia mixta: el modelo base y el adaptador se declaran Apache-2.0, pero la seccion de entrenamiento indica que la adaptacion se publica bajo CC BY-SA 4.0. Los datos de entrenamiento tienen terminos separados (CC BY-SA 3.0 y CC BY-SA 4.0). Verificar antes de uso comercial.
- Los tests de paridad entre formatos son smoke tests greedy de 3 prompts; diferencias de cuantizacion, punto flotante y plantillas de runtime pueden alterar la salida.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- No apto para produccion sin verificacion humana de cada fuente citada, tal como recomienda el propio autor.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Lucasgitguy-co/LvW-Answer-0.8B
- Repositorio de codigo (formateador de entrada y verificador): https://github.com/Gitguy268/lvw-answer
- Script de formateo de entrada: https://github.com/Gitguy268/lvw-answer/blob/main/answer.py
- Script de verificacion e inicializacion de estado: https://github.com/Gitguy268/lvw-answer/blob/main/verify.py
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/Lucasgitguy-co/LvW-Answer
- Dataset auxiliar wiki-model-facts: https://huggingface.co/datasets/Lucasgitguy-co/wiki-model-facts
- NQ-open: https://huggingface.co/datasets/google-research-datasets/nq_open
- HotpotQA: https://hotpotqa.github.io/
- Aviso de licencia de MS MARCO: https://microsoft.github.io/msmarco/Notice.html
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
