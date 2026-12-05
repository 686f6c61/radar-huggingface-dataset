# Kaleto/ZGCM-1-7B-NVFP4

## Resumen

ZGCM-1-7B-NVFP4 es una cuantizacion de 4 bits en formato NVFP4 (W4A16) del modelo denso zgcagi/ZGCM-1-7B, desarrollado por el usuario Kaleto. El modelo base es un transformer denso de 7,39 mil millones de parametros entrenado desde cero para razonamiento matematico y busqueda agentica, con una ventana de contexto de 262.144 tokens y modos de respuesta con y sin razonamiento explicito. Esta version cuantizada reduce el peso de 14,8 GB en BF16 a 6,0 GB, lo que permite ejecutarla en hardware de gama consumer y en dispositivos con memoria unificada como el NVIDIA DGX Spark (GB10).

La relevancia de esta ficha radica en que no existian cuantizaciones oficiales del modelo base en el momento de su publicacion, y esta version fue construida y probada especificamente en una DGX Spark, donde alcanza 34,5 tokens por segundo en decodificacion, 2,85 veces mas rapido que el original en BF16 y 1,5 veces mas rapido que FP8 en linea. La cuantizacion se realizo con nvidia-modelopt 0.43.0 usando group_size=16 y se distribuye como checkpoint de modelopt para vLLM con el kernel Marlin.

Conviene advertir desde el principio que el modelo base presenta un problema grave de degeneracion en prompts de tipo few-shot multiturno en modo sin razonamiento, que produce bucles de signos de exclamacion. Este problema no lo introduce la cuantizacion, pero condiciona seriamente su uso en produccion y debe tenerse en cuenta antes de evaluar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ZgcmForCausalLM (codigo personalizado, trust_remote_code), 32 capas, hidden 4096, 32 cabezas de consulta y 8 de clave/valor, 27 capas con sliding window de 128 tokens y 5 capas de atencion global, vocabulario 155.136 no atado |
| Parametros totales | 4.332.990.464 en el checkpoint cuantizado (el modelo base declara 7,39B; aproximadamente 6,1B estan en las 251 capas lineales cuantizadas) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (4 bits en pesos, group_size=16, W4A16); pesos en BF16 para lm_head, embed_tokens y todas las normas |
| Idiomas soportados | ingles y chino (segun la model card); el modelo base muestra aleman roto en pruebas externas |
| Licencia | MIT |
| Formato de pesos | safetensors con checkpoint modelopt (quant_method: modelopt, quant_algo: W4A16_NVFP4) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso con una arquitectura hibrida de atencion: 27 de las 32 capas usan sliding window attention con ventana de 128 tokens y las 5 restantes emplean atencion global, lo que permite sostener un contexto de 262.144 tokens con un coste de atencion reducido en la mayoria de capas. Incorpora normas de consulta y clave (q_norm, k_norm), un vocabulario no atado de 155.136 tokens y proyecciones gated en las capas con sliding window (g_proj). El modelo se entreno desde cero para razonamiento matematico y busqueda agentica, con modos de pensamiento y respuesta directa controlados por plantilla.

La cuantizacion de esta ficha convierte a NVFP4 las 251 capas lineales de atencion y MLP (q, k, v, o, g, gate, up y down), que suman unos 6,1B parametros, mientras mantiene en BF16 la cabeza de salida, los embeddings y todas las normas. No se aplico calibracion (forward_loop=None), por lo que es una cuantizacion round-to-nearest solo de pesos. El checkpoint se marco como W4A16_NVFP4 y vLLM lo ejecuta con el kernel Marlin, con pesos de 4 bits y activaciones en BF16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento matematico, con modo de pensamiento explicito activable o desactivable.
- Razonamiento multi-paso y busqueda agentica (agentic-search), segun los tags del modelo.
- Generacion de codigo, segun las pruebas de humo realizadas con prompts de Python.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos o historiales de conversacion largos.
- No se ha confirmado soporte de tool calling ni de function calling en la informacion disponible.
- No se ha confirmado soporte de vision ni de audio.
- No se ha confirmado soporte multilingue mas alla del ingles y el chino.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas aritmeticos y algebraicos paso a paso activando el modo de pensamiento, con la ventaja de que la version NVFP4 cabe en GPUs consumer y ofrece 34,5 tokens por segundo en una DGX Spark.
- Generacion de codigo en local: con 6,0 GB de pesos, puede desplegarse en una estacion de trabajo con una RTX 4090 o similar para autocompletar y explicar fragmentos de Python, aunque la calidad debe validarse contra el modelo base.
- Analisis de documentos largos: la ventana de 262.144 tokens permite procesar informes, articulos o bases de codigo completas en una sola pasada, siempre que el contenido este en ingles o chino.
- Prototipado de agentes de busqueda: los tags agentic-search y long-context sugieren su uso en pipelines donde el modelo consulta fuentes externas y sintetiza respuestas, aunque la ausencia de tool calling confirmado limita la integracion directa.
- Despliegue en dispositivos de memoria unificada: es una de las pocas opciones de 7B en 4 bits probadas explicitamente en DGX Spark (GB10), lo que la hace adecuada para entornos de borde con ese hardware.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para estudiar el impacto de NVFP4 sin calibracion en modelos de 7B con activaciones grandes, aunque el ruido del modelo base complica la interpretacion.
- Educacion y experimentacion: al ser MIT y pesar 6 GB, es accesible para estudiantes que quieran estudiar razonamiento con modelos pequenos en hardware modesto.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son de velocidad de decodificacion en una DGX Spark (GB10) con vLLM 0.26.0, batch size 1, cache KV en FP8 y modo de pensamiento.

| Variante | Pesos en memoria | Tokens/s en decodificacion | Respecto a BF16 |
|---|---:|---:|---:|
| BF16 (original) | 13,8 GiB | 12,1 | 1,00x |
| FP8 en linea | 8,1 GiB | 22,7 | 1,88x |
| NVFP4 W4A16 (esta version) | 5,58 GiB | 34,5 | 2,85x |

Tambien se publica una comparacion de divergencia KL frente a BF16 sobre 25 textos (Wikipedia en ingles y chino, MATH-500, HumanEval y MMLU-Pro), con unos 39.000 posiciones y calculo a partir de log-probabilidades top-50. Los resultados son 0,467 de KLD media y 0,0002 de mediana con el prefijo [gMASK]<sop>, y 0,750 de media y 0,022 de mediana sin prefijo. Estos numeros estan contaminados por el problema del modelo base, que predice el token "!" como mas probable en el 40-99 % de las posiciones de texto ordinario. En los cuatro textos de codigo donde el modelo base se mantiene por debajo del 5 % de "!", la KLD es de al menos 0,307, claramente peor que los ~0,06 medidos en DeepSeek-R1-Distill-70B. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) verificados para esta cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 5,58 GiB para los pesos en vLLM, mas la cache KV en FP8 para el contexto utilizado; con 262K tokens de contexto la cache crece de forma significativa y requiere planificacion.
- GPU recomendadas: NVIDIA DGX Spark (GB10), donde fue probado; tambien cabe en GPUs consumer con al menos 8-12 GB de VRAM, como RTX 4070 Ti Super, RTX 4080 o RTX 4090.
- Cabe en GPU consumer: si, siempre que se limite la longitud de contexto y se use cache KV en FP8.
- Opciones de despliegue: vLLM 0.26.0 con `--model-impl transformers --enforce-eager` y el kernel Marlin; el formato modelopt no es compatible directamente con llama.cpp u Ollama sin conversion adicional.
- Latencia y throughput: 34,5 tokens/s en decodificacion en una GB10 con batch size 1 y 350-400 tokens generados; en una RTX 4090 el rendimiento seria mayor por el mayor ancho de banda, pero no se han publicado medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZGCM-1-7B-NVFP4 | 4,33B en checkpoint (base 7,39B) | 262.144 | NVFP4 W4A16 | MIT | Hugging Face |
| zgcagi/ZGCM-1-7B (base BF16) | 7,39B | 262.144 | BF16 | MIT | Hugging Face |
| DeepSeek-R1-Distill-70B | 70B | no disponible en esta ficha | BF16 y cuantizaciones | MIT | Hugging Face |

La comparacion con DeepSeek-R1-Distill-70B solo es posible en terminos de divergencia KL de cuantizacion, donde el modelo de 70B obtiene ~0,06 frente a los 0,307 o mas de esta version en los textos de codigo. No se dispone de datos de rendimiento en tareas comparables para ZGCM-1-7B en la informacion proporcionada.

## Limitaciones y advertencias

- Degeneracion en bucles de "!" en modo sin razonamiento con prompts few-shot multiturno: en una ejecucion de MMLU-Pro con 300 preguntas colapsaron las 28 de quimica y ninguna de las 28 de derecho; en total, 135 de 2.102 respuestas en 9 tareas acabaron en bucle, 115 de ellas en tareas multiturno al estilo MMLU-Pro.
- El problema esta en el modelo base, no en la cuantizacion ni en vLLM: se reprodujo con los pesos BF16 originales en CPU y con el codigo remoto de Hugging Face.
- En prompts cortos de una sola vuelta en aleman (INCLUDE) el modelo ya escribe aleman roto antes de colapsar; no se comparo contra BF16 en ese caso.
- La cuantizacion NVFP4 sin calibracion es claramente mas lossy que en modelos grandes: KLD de al menos 0,307 en textos de codigo frente a ~0,06 en un 70B.
- El modelo base predice "!" como token mas probable en el 40-99 % de las posiciones de texto ordinario, lo que invalida las metricas de KLD y sugiere un fallo de entrenamiento o de plantilla.
- Los resultados de matematicas y benchmarks de la model card del modelo base deben considerarse no verificados para esta cuantizacion.
- Soporte limitado de idiomas: solo ingles y chino declarados; el rendimiento en otros idiomas es deficiente.
- Licencia MIT permite uso comercial, pero el estado del modelo base hace arriesgado su despliegue en produccion sin validacion exhaustiva.
- Requiere trust_remote_code y una version de vLLM con soporte de modelopt; no funciona con llama.cpp u Ollama sin conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kaleto/ZGCM-1-7B-NVFP4
- Modelo base: https://huggingface.co/zgcagi/ZGCM-1-7B
- Licencia del modelo base: https://huggingface.co/zgcagi/ZGCM-1-7B/blob/main/LICENSE
- nvidia-modelopt: https://github.com/NVIDIA/TensorRT-Model-Optimizer
- Paper referenciado (arXiv:2609.13356): https://arxiv.org/abs/2609.13356
