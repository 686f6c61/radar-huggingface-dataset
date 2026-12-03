# mrzenin/Censored-SLM

## Resumen

Censored-SLM es un checkpoint derivado de Qwen/Qwen3.5-0.8B publicado por el usuario mrzenin en Hugging Face. No se trata de un modelo entrenado mediante descenso de gradiente, sino de una edicion directa del espacio de pesos (weight-space programming): un LLM de frontera denominado Astra en el material de referencia leyo los pesos del modelo base, diagnostico una patologia de repeticion y bucle, y modifico manualmente 131.072 pesos correspondientes a 64 columnas de salida MLP en las capas 15 y 19 (down_proj). El resultado es un modelo de 873.438.784 parametros que conserva la arquitectura original pero corrige el comportamiento degenerado del base en tareas de razonamiento matematico.

La relevancia de esta ficha radica en que documenta un caso de edicion de pesos sin entrenamiento, un paradigma emergente que permite corregir patologias concretas con un coste computacional minimo comparado con el fine-tuning. El modelo base Qwen3.5-0.8B entra en bucles hasta agotar el limite de tokens en casi cualquier problema matematico; la version editada no lo hace y eleva la precision en MATH-500 del 5,0% al 51,0% segun la verificacion publicada.

El checkpoint es multimodal (image-text-to-text) y se distribuye bajo licencia Apache 2.0, con pesos en safetensors y compatibilidad con transformers y vLLM. El repositorio ocupa 1,8 GB y el modelo esta pensado para inferencia con modo thinking activado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Qwen3.5), con torre de vision |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 34.816 tokens (max_model_len usado en la verificacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16/safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-0.8B: un transformer decoder-only con torre de vision para entrada image-text-to-text. La unica diferencia respecto al base son dos tensores: model.language_model.layers.15.mlp.down_proj.weight y model.language_model.layers.19.mlp.down_proj.weight. En cada uno se editaron 64 columnas de salida (131.072 pesos en total). No hubo entrenamiento, fine-tuning ni RLHF/DPO; la modificacion es una edicion directa del espacio de pesos realizada por un LLM de frontera.

La verificacion de integridad se realizo con el script apply_edit.py del autor, que comprueba mediante sha256 cada tensor reconstruido contra el checkpoint efectivamente evaluado; ambos tensores pasaron la verificacion. El modelo base de referencia es Qwen/Qwen3.5-0.8B en el commit 2fc06364715b967f1860aea9cf38778875588b17. La evaluacion se hizo con vLLM 0.33.0, transformers 5.20.2 y math-verify 0.9.0, con thinking activado, temperatura 0,6, top_p 0,95, top_k 20, presence_penalty 1,5, max 32.768 tokens nuevos y semilla 0, calificando el ultimo bloque boxed.

## Capacidades

- Generacion de texto y razonamiento paso a paso con modo thinking activable mediante la plantilla de chat (enable_thinking=True).
- Razonamiento matematico: resolucion de problemas con formato de respuesta boxed, verificado en MATH-500.
- Entrada multimodal image-text-to-text por herencia de la arquitectura Qwen3.5, aunque la torre de vision no se usa en prompts de solo texto.
- Conversacion multi-turno mediante plantilla de chat estandar de Qwen.
- Capacidad de evitar el bucle degenerado del modelo base en problemas matematicos, que es la patologia corregida.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de investigacion en weight-space programming: sirve como caso reproducible para estudiar como una edicion localizada de pesos corrige una patologia de generacion sin entrenamiento, comparando directamente contra el base con el mismo protocolo de evaluacion.
- Razonamiento matematico de bajo coste: para tareas de aritmetica y algebra donde se necesita un modelo pequeno (menos de 1.000 millones de parametros) que no entre en bucles, con un limite de 32.768 tokens de generacion y calificacion automatica de la respuesta.
- Benchmarking de tecnicas de edicion de pesos: punto de partida para medir el impacto de editar columnas concretas de down_proj en capas 15 y 19 frente a otras estrategias de correccion.
- Docencia y divulgacion: el modelo y su demo permiten mostrar en vivo la diferencia entre el base que repite hasta agotar tokens y el editado que termina la solucion, con resultados verificables.
- Prototipado de pipelines de evaluacion con vLLM: el checkpoint incluye el protocolo exacto (sampling, grading con math-verify) y puede reutilizarse como referencia para validar infraestructura de evaluacion en H200 o GPU equivalentes.
- Generacion multimodal experimental: al conservar la torre de vision del base, puede usarse en pruebas de image-text-to-text, aunque la informacion disponible no documenta su rendimiento en vision.

## Benchmarks y rendimiento

Resultados publicados en la model card con el protocolo del blog (vLLM, thinking on, temperatura 0,6, top_p 0,95, top_k 20, presence_penalty 1,5, max 32.768 tokens, semilla 0, grading con math-verify 0.9.0 sobre el ultimo boxed):

| Modelo | MATH-500 accuracy | Respuestas cortadas a 32k tokens |
|---|---|---|
| Qwen3.5-0.8B base | 5,0% (smoke de 25 problemas; el post reporta 7,9) | 95% (smoke; el post reporta 93,0) |
| Censored-SLM (este checkpoint) | 51,0% (el post reporta 48,1) | 31,6% (el post reporta 33,1) |

La evaluacion del modelo editado cubre los 500 problemas de MATH-500 con 4 muestras cada uno (2.000 generaciones, 43,4 millones de tokens generados, 51 minutos en una H200). No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 873 millones de parametros, en bfloat16 los pesos ocupan aproximadamente 1,75 GB; en cuantizacion de 8 bits alrededor de 0,9 GB y en 4 bits alrededor de 0,5 GB, mas el coste del KV cache para contextos de hasta 34.816 tokens.
- GPU recomendadas: la verificacion se ejecuto en una NVIDIA H200 con vLLM 0.33.0; el modelo cabe holgadamente en GPUs de consumo como RTX 4090, RTX 3090 o RTX 4060 Ti de 16 GB, e incluso en tarjetas de 8 GB con cuantizacion.
- Cabe en GPU de consumo: si, con margen amplio en cualquier GPU con 8 GB o mas.
- Opciones de despliegue: vLLM (probado, con max_model_len=34816), transformers (libreria declarada); llama.cpp, Ollama o TGI no estan documentados en la informacion disponible.
- Latencia y throughput: no disponible de forma agregada; la unica referencia es la evaluacion completa de 2.000 generaciones de hasta 32.768 tokens en 51 minutos sobre una H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Censored-SLM (este) | 873 M | 34.816 | 51,0% | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B base | 873 M | no disponible | 5,0% (smoke) | Apache 2.0 | Hugging Face |
| akhaliq/Qwen3.5-0.8B-weight-space-programming | 873 M | 34.816 | 51,0% (mismo checkpoint reconstruido) | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo ha sido verificado en MATH-500; no hay datos publicados sobre otros benchmarks, por lo que su rendimiento general mas alla de matematicas es desconocido.
- La edicion de pesos corrige una patologia concreta (bucles), pero no se documenta si introduce efectos secundarios en otras tareas.
- El 31,6% de las respuestas del modelo editado siguen cortandose al limite de 32.768 tokens, lo que indica que la tendencia a generar secuencias largas persiste en parte.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo base es de 0,8 mil millones de parametros, con capacidad limitada de conocimiento factual.
- Idiomas soportados no documentados; no se recomienda su uso en produccion multilingue sin validacion previa.
- La torre de vision se conserva pero no ha sido evaluada en este checkpoint; su calidad es la del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo editado en dominios distintos al evaluado.
- El checkpoint depende de la plantilla de chat de Qwen con thinking activado para reproducir los resultados; usarlo sin ese formato puede degradar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrzenin/Censored-SLM
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Checkpoint de referencia reconstruido: https://huggingface.co/akhaliq/Qwen3.5-0.8B-weight-space-programming
- Resultados de evaluacion: https://huggingface.co/akhaliq/Qwen3.5-0.8B-weight-space-programming/tree/main/eval
- Blog post: https://rikiyat.github.io/blog/weight-space-programming/
- Logs, diffs y codigo de reconstruccion: https://github.com/RikiyaT/lm_understand-logs
- Demo interactiva: https://huggingface.co/spaces/akhaliq/weight-space-programming-demo
- Dataset de evaluacion MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- ML Intern: https://hf.co/chat?mode=ml-intern
