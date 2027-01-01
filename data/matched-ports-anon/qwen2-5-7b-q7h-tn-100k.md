# matched-ports-anon/Qwen2.5-7B-q7h-TN-100k

## Resumen

Qwen2.5-7B-q7h-TN-100k es un checkpoint de referencia publicado por el usuario anonimo `matched-ports-anon` como parte del benchmark del articulo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (en revision, 2027). Se trata del modelo objetivo `Qwen2.5-7B-q7h-target` (derivado de `Qwen/Qwen2.5-7B` con preentrenamiento continuado sobre OpenWebMath en su variante "hard") despues de aplicar la receta completa de ajuste por instrucciones del benchmark, con 100.000 ejemplos.

El modelo resuelve un problema metodologico concreto: servir de referencia nativa "reentrenada" (T_N) para medir y comparar metodos de portabilidad de vectores de chat o ajuste entre modelos emparentados. Al haberse entrenado con los mismos lotes y en el mismo orden que el resto de objetivos de la familia, permite reproducir las puntuaciones de referencia del benchmark y analizar diferencias de pesos entre ejecuciones emparejadas.

Es relevante ahora porque muchos equipos intentan transferir adaptadores o comportamientos conversacionales entre checkpoints emparentados sin una linea base solida; este checkpoint proporciona esa linea base. No obstante, sus autores advierten explicitamente de que no es un producto conversacional: solo ha recibido SFT supervisado, sin RLHF, DPO ni ajuste de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen2 (Qwen2.5), atencion eager |
| Parametros totales | 7.615.616.512 (7,6 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la documentacion del checkpoint; ventana de entrenamiento de 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se lista variantes GGUF ni cuantizaciones) |
| Idiomas soportados | No disponibles; la documentacion indica que los datos de entrenamiento son mayoritariamente en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (fragmentados), con `config.json`, `generation_config.json`, tokenizer y `chat_template.jinja` |

## Arquitectura y entrenamiento

La arquitectura es la de `Qwen/Qwen2.5-7B` (revision `d149729398750b98c0af14eb82c78cfe92750796`): transformer denso de 7,6 mil millones de parametros, con atencion eager segun la configuracion del modelo. El checkpoint parte del modelo objetivo `matched-ports-anon/Qwen2.5-7B-q7h-target`, que a su vez proviene de un preentrenamiento continuado sobre OpenWebMath (variante hard, matematica) sobre la base de la familia.

El entrenamiento consistio en un ajuste fino completo supervisado (SFT, `SFTTrainer` de TRL con transformers 5.17.0) sobre la mezcla SFT de Tulu 3 tal y como se publico con OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split train), mezclada con semilla 0 y filtrada a las primeras 100.000 conversaciones que terminan en turno de asistente y con un maximo de 6.000 caracteres. Se uso la plantilla de chat de `Qwen/Qwen2.5-7B-Instruct` y su tokenizer, con perdida sobre tokens de prompt y de respuesta y secuencias truncadas a 1.024 tokens. La optimizacion fue de una epoca (3.125 pasos de optimizador, lote efectivo 32, AdamW con betas 0,9/0,999, epsilon 1e-8, sin decaimiento de pesos, clipping de gradiente en 1,0), tasa de aprendizaje maxima de 5e-6 con 10 pasos de calentamiento y decaimiento lineal hasta cero. Los pesos de entrenamiento se mantuvieron en float32 con autocast bfloat16 y checkpointing de gradientes. El coste computacional fue de unas 3,6 horas de GPU en una unica NVIDIA H200 por ejecucion completa. El checkpoint publicado es una copia en bfloat16 (redondeo al par mas cercano) de los pesos de entrenamiento en float32.

## Capacidades

- Generacion de texto autoregresiva y mantenimiento de conversaciones multiturno siguiendo la plantilla de chat de Qwen2.5.
- Cumplimiento de instrucciones con restricciones (IFEval), con un 53,4 % en modo estricto a nivel de prompt sobre 541 prompts en evaluacion voraz.
- Razonamiento de caracter general heredado de Qwen2.5-7B y del preentrenamiento continuado en matematica (OpenWebMath hard).
- Capacidad de generacion de codigo y matematicas derivada del modelo base, aunque no se han publicado evaluaciones especificas en este checkpoint.
- Soporte de plantilla de chat mediante `chat_template.jinja` y tokenizer de Qwen2.5.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Idiomas: principalmente ingles en los datos de entrenamiento; el rendimiento en otros idiomas no se ha medido.

## Casos de uso

- Reproduccion de las puntuaciones de referencia del benchmark: cargar el checkpoint con transformers 5.x o vLLM y ejecutar los scorers del benchmark en modo voraz y bfloat16 para obtener la linea base T_N.
- Comparacion de metodos de portabilidad de ajuste: usar este modelo como denominador en la metrica del benchmark `(metodo - sin ajustar) / (este modelo - sin ajustar)` para evaluar tecnicas de transferencia de chats o vectores de chat entre checkpoints emparentados.
- Analisis de diferencias de pesos entre ejecuciones emparejadas: al compartir lotes, orden y semillas con el donante (`Qwen2.5-7B-donor-B-100k`), permite estudiar el efecto aislado del preentrenamiento continuado objetivo sobre los pesos resultantes.
- Investigacion sobre sensibilidad de metricas de evaluacion: sirve como caso de estudio para medir la variabilidad de IFEval por semilla, por trabajo de evaluacion y por tipo de GPU (variaciones reportadas de 1,7 a 3,2 puntos).
- Estudio de la receta SFT con mezcla Tulu 3: al haberse entrenado con una receta publica y trazable (TRL SFTTrainer, lote 32, lr 5e-6, 1 epoca), sirve para replicar o diagnosticar la influencia de la mezcla de datos en modelos de 7B.
- Linea base para metodos de portabilidad evaluados en tareas de instrucciones restringidas: al haber incorporado Persona-IF en la receta, ejemplifica como una mejora en IFEval puede deberse a cobertura de datos y no a una capacidad general superior.
- Analisis de coste computacional de recetas de ajuste completo: con 3,6 horas de H200 por ejecucion, permite calibrar presupuestos de entrenamiento para experimentos controlados en familias de modelos emparentados.

## Benchmarks y rendimiento

| Benchmark | Modo de evaluacion | Qwen2.5-7B-q7h-target sin ajustar | Qwen2.5-7B-q7h-TN-100k | Referencia T5 (primer 5 % de la ejecucion) |
|---|---|---|---|---|
| IFEval (prompt-level strict, 541 prompts) | Voraz, bfloat16, vLLM 0.31.0, lm-eval-harness 0.4.13, corte en el primer token de fin de turno, semilla 0 | 17,0 % | 53,4 % | 35,3 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, aproximadamente 15,2 GB solo para los pesos, mas cache KV y overhead del runtime; el tamano del repositorio en el Hub es de 15,2 GB.
- GPU recomendadas: los autores usaron una NVIDIA H200 para el entrenamiento (3,6 horas por ejecucion completa, 0,2 horas para los primeros 156 pasos); para inferencia se recomienda al menos 24 GB de VRAM en bfloat16.
- Cabida en GPU de consumo: un modelo de 7,6B en bfloat16 no cabe en GPUs de consumo de gama media; solo cabe en tarjetas de 24 GB o superiores (por ejemplo, RTX 3090/4090) con margen reducido, o en GPUs de consumo menores si se cuantiza, aunque la documentacion no publica cuantizaciones.
- Opciones de despliegue: soporte explicito para transformers 5.x (la configuracion usa `rope_parameters` y `dtype`) y para vLLM, version usada por el benchmark (0.31.0). No se listan opciones compatibles con llama.cpp ni Ollama al no haber pesos GGUF publicados.
- Latencia y throughput: no disponibles en la documentacion del checkpoint. El protocolo de evaluacion fija modo voraz (greedy) en bfloat16, sin datos de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento IFEval strict | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-q7h-TN-100k | 7,6B | Entrenado con secuencias de 1.024 tokens | 53,4 % | Apache 2.0 | Hugging Face, 58 descargas |
| Qwen2.5-7B-q7h-target (sin ajustar) | 7,6B | Modelo base Qwen2.5 | 17,0 % | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-donor-B-100k (donante, semilla 0) | 7,6B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 131.072 tokens (modelo base Qwen2.5) | No disponible en esta informacion | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Uso previsto restringido: es una referencia de benchmark, no un asistente ni un componente de producto. Sus autores descartan explicitamente su uso en productos, medicina, derecho o finanzas.
- Solo se ha aplicado SFT supervisado: no hay optimizacion de preferencias, ni ajuste de seguridad, ni evaluacion de seguridad; puede generar texto falso, danino u ofensivo.
- Una unica receta y una unica semilla de entrenamiento: reentrenar con otra semilla movio IFEval hasta 3,2 puntos en los pares de semillas del articulo.
- Sensibilidad de la evaluacion: puntuar el mismo modelo en otro trabajo de evaluacion movio IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos; los metodos solo deben compararse dentro de un mismo trabajo de evaluacion.
- Sesgo favorable en IFEval: la receta incluye Persona-IF, escrito para los tipos de restriccion que evalua IFEval, por lo que parte de la mejora es esperable; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo y IFEval.
- Idioma: los datos de entrenamiento son mayoritariamente en ingles; la calidad en castellano u otros idiomas no se ha medido.
- Plantilla de chat: el benchmark puntuo todos los modelos de la familia con la plantilla de `Qwen/Qwen2.5-7B-Instruct` en un commit fijado, mientras que el `chat_template.jinja` publicado es el guardado con el tokenizer en el momento del entrenamiento; pueden diferir.
- Precision: los pesos float32 originalen no se publican; solo hay una copia en bfloat16, con diferencias al nivel del redondeo de bfloat16.
- Licencia y datos: el modelo es Apache 2.0, pero la mezcla SFT de Tulu 3 (publicada con OLMo 2) no declara una licencia unica en su tarjeta y algunos subconjuntos fueron generados por modelos de terceros cuyos terminos aplican a sus salidas; conviene revisarlos antes de cualquier uso fuera de investigacion.
- Longitud de contexto: el entrenamiento trunca a 1.024 tokens; aunque la familia Qwen2.5 soporta ventanas mayores, no hay datos sobre el comportamiento del checkpoint con secuencias largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-q7h-TN-100k
- Modelo objetivo: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-q7h-target
- Donante (semilla 0): https://huggingface.co/matched-ports-anon/Qwen2.5-7B-donor-B-100k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Tokenizer y plantilla de chat: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Articulo de referencia: "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (anonimo, en revision, 2027); sin enlace publico disponible
- Repositorio del benchmark: no disponible
- Demos: no disponibles
