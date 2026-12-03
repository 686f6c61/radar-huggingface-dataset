# 10arjan/qwen3-r1-merge

## Resumen

qwen3-r1-merge es un modelo de lenguaje de 8.190 millones de parametros creado por el usuario independiente 10arjan mediante la fusion por promedio de pesos al 50/50 de dos modelos con arquitectura identica: Qwen/Qwen3-8B y deepseek-ai/DeepSeek-R1-0528-Qwen3-8B. No se realizo ningun entrenamiento adicional; se trata exclusivamente de un merge de pesos que hereda el tokenizador y los ficheros de configuracion de Qwen3-8B, por lo que utiliza la plantilla de chat de Qwen3, incluido su modo de razonamiento (etiquetas think).

El objetivo del autor es combinar las capacidades de razonamiento matematico y generacion de codigo de ambos modelos padre en un unico checkpoint de 8B. Los resultados publicados por el autor en su model card (pruebas propias, no evaluaciones oficiales de leaderboard) muestran mejoras en GSM8K (98% frente a 91% de Qwen3-8B y 70% de DeepSeek-R1-0528-Qwen3-8B) y en HumanEval/HumanEval+ (95,1/90,9 frente a 93,9/87,8 y 90,9/87,2 respectivamente), mientras que en BBH queda practicamente empatado con Qwen3-8B (57,9% frente a 58,4%).

Es relevante ahora porque demuestra que la tecnica de model merging permite obtener ganancias medibles en tareas especificas sin coste de entrenamiento, con licencia Apache 2.0 y compatibilidad directa con transformers, vLLM y text-generation-inference. El modelo tiene 323 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion todavia muy limitada y ausencia de validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B; no se detalla en la model card) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; los ejemplos de uso configuran max_model_len=16384 en vLLM y max_new_tokens de hasta 12.288 |
| Tipos de cuantizacion | No disponible en la model card; el repo solo contiene safetensors en float16 (16,4 GB) |
| Idiomas soportados | No disponible (el campo de idiomas de Hugging Face esta vacio) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8B parametros resultante de promediar los pesos de Qwen3-8B y DeepSeek-R1-0528-Qwen3-8B al 50/50. Ambos modelos padre comparten arquitectura, requisito imprescindible para este tipo de merge. El tokenizador y los ficheros de configuracion se copian de Qwen3-8B, de modo que la plantilla de chat, el vocabulario y el comportamiento del modo thinking son los de Qwen3. La herramienta de fusion empleada fue KinetixisMM, segun declara el autor.

No hubo entrenamiento posterior, RLHF, DPO ni ajuste fino de ningun tipo: es un merge puro de pesos. La innovacion tecnica se limita, por tanto, a la propia tecnica de model averaging, que en este caso produce un checkpoint que conserva el modo de razonamiento de Qwen3 (etiquetas think) y combina las distribuciones de los dos modelos padre. No se documentan tecnicas adicionales como decodificacion especulativa, atencion lineal ni arquitecturas hibridas.

## Capacidades

- Generacion de texto conversacional en formato multi-turno mediante la plantilla de chat de Qwen3.
- Razonamiento paso a paso con modo thinking activable o desactivable (parametro enable_thinking en la plantilla de chat).
- Razonamiento matematico: resolucion de problemas aritmeticos y de enunciado con respuesta final en formato \boxed{}.
- Generacion de codigo Python: el autor reporta resultados en HumanEval, HumanEval+, MBPP y MBPP+.
- Razonamiento de sentido comun y logico evaluado en BBH (24 tareas de opcion multiple).
- Compatibilidad con text-generation-inference y endpoints_compatible, segun los tags del repositorio.
- Soporte de tool calling / function calling: no documentado en la model card (no disponible).
- Capacidades de agente y razonamiento multi-paso: no documentadas explicitamente (no disponible).
- Capacidades multilingues: no documentadas; el campo de idiomas esta vacio (no disponible).
- Vision y audio: no soportados (modelo exclusivamente de texto).

## Casos de uso

- Resolucion de problemas matematicos en produccion educativa: el modelo puede recibir enunciados y devolver el desarrollo paso a paso con la respuesta final en \boxed{}, aprovechando el 98% reportado en GSM8K para generar soluciones verificables automaticamente mediante extraccion del ultimo bloque boxed.
- Generacion de codigo en pipelines de CI/CD: con 95,1 en HumanEval y 90,9 en HumanEval+, es adecuado para tareas de autocompletado de funciones, generacion de scripts autocontenidos y correccion de codigo, siempre con validacion posterior mediante tests del propio pipeline.
- Asistente de razonamiento con modo thinking conmutable: permite activar el razonamiento extendido para consultas complejas y desactivarlo para respuestas rapidas de baja latencia, usando el mismo checkpoint.
- Prototipado rapido de aplicaciones de razonamiento en entornos con recursos limitados: al ser un modelo de 8B en float16 (16,4 GB), puede desplegarse en una unica GPU de 24 GB o en configuraciones multi-GPU pequenas, lo que facilita experimentacion economica.
- Evaluacion comparativa de tecnicas de merge: sirve como caso de estudio reproducible para investigadores que quieran medir el impacto del model averaging frente a sus modelos padre en tareas de matematicas y codigo.
- Generacion de codigo con vLLM en produccion: la model card incluye ejemplo de despliegue con vLLM en float16 con max_model_len=16384 y muestreo configurado (temperature 0.6, top_p 0.95, top_k 20), lo que permite integrarlo en servicios de inferencia de alta concurrencia.
- Tareas de razonamiento de opcion multiple: con 57,9% en BBH, puede emplearse en clasificacion de razonamiento y respuesta a preguntas de seleccion multiple, aunque sin ventaja clara frente a Qwen3-8B.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. Son pruebas propias ejecutadas en un notebook de Kaggle, no evaluaciones oficiales de leaderboard.

| Benchmark | qwen3-r1-merge | Qwen3-8B | DeepSeek-R1-0528-Qwen3-8B |
|---|---|---|---|
| GSM8K (primeras 100 preguntas, accuracy) | 98% | 91% | 70% |
| GSM8K (respuestas completadas antes de 4.096 tokens) | 98/100 | 88/100 | 70/100 |
| HumanEval (pass@1) | 95,1 | 93,9 | 90,9 |
| HumanEval+ (pass@1) | 90,9 | 87,8 | 87,2 |
| MBPP (pass@1) | 90,5 | 91,3 | 82,8 |
| MBPP+ (pass@1) | 78,0 | 77,0 | 71,2 |
| BBH (acc_norm, 3-shot) | 57,9% | 58,4% | 35,8% |

Nota: Qwen3-8B aparece en modo thinking en todas las tablas excepto donde se indica non-thinking (HumanEval 84,1; HumanEval+ 78,7; MBPP 74,6; MBPP+ 66,1). En GSM8K, la puntuacion de DeepSeek-R1-0528-Qwen3-8B se vio penalizada por respuestas truncadas antes del limite de 4.096 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 16,4 GB solo para pesos, mas overhead de KV cache y activaciones; se recomienda un minimo de 20-24 GB para contextos moderados.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB), L40S (48 GB) para produccion; en consumer, RTX 4090 (24 GB) puede alojar el modelo en float16 con contexto limitado.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en float16 con margen ajustado; en GPUs de 16 GB seria necesario cuantizar, aunque el repositorio no publica versiones cuantizadas.
- Opciones de despliegue: transformers (device_map="auto"), vLLM (el autor usa vLLM 0.9.2 en float16 con tensor parallel 2 sobre 2x T4), text-generation-inference (tag text-generation-inference) y endpoints_compatible. No se documentan versiones GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor ejecuto generaciones de hasta 12.288 tokens nuevos en 2x T4 con tensor parallel 2, pero no publica cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | HumanEval | BBH | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| qwen3-r1-merge | 8,19B | no disponible (ejemplos con 16.384) | 98% | 95,1 | 57,9% | Apache 2.0 | Hugging Face |
| Qwen3-8B | 8B | no disponible en la informacion | 91% | 93,9 | 58,4% | Apache 2.0 | Hugging Face |
| DeepSeek-R1-0528-Qwen3-8B | 8B | no disponible en la informacion | 70% | 90,9 | 35,8% | no disponible en la informacion | Hugging Face |

La comparativa se limita a los dos modelos padre, que son los unicos con datos de benchmark en la informacion proporcionada. El merge supera a ambos en GSM8K y HumanEval/HumanEval+, empata con Qwen3-8B en BBH y queda ligeramente por debajo en MBPP (90,5 frente a 91,3). No se dispone de datos frente a otras alternativas de 8B de la misma categoria.

## Limitaciones y advertencias

- Los benchmarks son pruebas propias del autor, no ejecuciones oficiales de leaderboard; GSM8K usa solo 100 preguntas y BBH aproximadamente 50 por tarea, por lo que diferencias pequenas pueden no ser significativas con muestras mayores.
- La evaluacion de BBH mide verosimilitud de la respuesta sin modo thinking ni plantilla de chat, por lo que no refleja el rendimiento del modelo cuando razona.
- Las puntuaciones de codigo de los modelos con thinking provienen de generacion con muestreo en una sola ejecucion y pueden variar entre ejecuciones.
- En GSM8K, DeepSeek-R1-0528-Qwen3-8B quedo penalizado por respuestas truncadas antes de 4.096 tokens, lo que hace que la comparacion en esa tarea no sea completamente equitativa.
- Riesgo de alucinacion: como cualquier LLM, puede producir respuestas erroneas o inventadas; el autor recomienda verificar resultados importantes.
- El modelo necesita suficiente max_new_tokens para completar el razonamiento; una respuesta truncada durante el thinking no produce resultado final.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento multilingue; el campo de idiomas del repositorio esta vacio.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3-8B y DeepSeek-R1-0528-Qwen3-8B conviene verificar las condiciones de los modelos base.
- Adopcion muy limitada (323 descargas, 0 likes) y ausencia de validacion independiente de los resultados.
- No se publican versiones cuantizadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de gama baja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/10arjan/qwen3-r1-merge
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base DeepSeek-R1-0528-Qwen3-8B: https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B
- Herramienta de merge KinetixisMM: https://kinetixis.com
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- EvalPlus (benchmark de codigo): no se proporciona enlace en la informacion disponible
- Paper de Qwen3: no se proporciona enlace en la informacion disponible
- Paper de DeepSeek-R1: no se proporciona enlace en la informacion disponible
