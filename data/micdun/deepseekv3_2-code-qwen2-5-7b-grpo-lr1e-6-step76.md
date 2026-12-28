# micdun/deepseekv3_2-code-qwen2.5-7b-grpo-lr1e-6-step76

## Resumen

`micdun/deepseekv3_2-code-qwen2.5-7b-grpo-lr1e-6-step76` es el checkpoint final (paso 76 de 76) de un ajuste por refuerzo con GRPO sobre el modelo base `micdun/deepseekv3_2-code-qwen2.5-7b`, un distill de Qwen2.5-7B-Instruct publicado por el usuario micdun. El entrenamiento se centra en programacion competitiva: se usaron 9.783 problemas del conjunto de datos `nvidia/Nemotron-RL-coding-competitive_coding` con recompensas binarias derivadas de pruebas unitarias.

El propietario lo describe explicitamente como un checkpoint de investigacion y no como un modelo de codigo mejorado: la tasa de acierto en 128 problemas de LiveCodeBench paso del 21,3 % (modelo de partida) al 24,0 % (paso 76), una diferencia dentro del ruido de muestreo, mientras que la proporcion de respuestas finalizadas dentro del limite de 16.384 tokens subio del 35,5 % al 52,7 % y la longitud media de respuesta bajo de 11.952 a 10.223 tokens.

Su relevancia es metodologica mas que practica: documenta de forma transparente el efecto de GRPO con recompensa por pruebas unitarias y sin termino KL sobre un modelo de 7.600 millones de parametros, incluyendo checkpoints intermedios (pasos 20, 40 y 60) para trazar la evolucion. Las descargas y los likes son 0, no hay licencia declarada y el repo ocupa 30,5 GB por almacenar los pesos en fp32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (familia Qwen2.5), distill de Qwen2.5-7B-Instruct |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento limita la respuesta a 16.384 tokens; la context length nativa de la base no se indica) |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32; el README menciona carga en bf16 con `torch_dtype="auto"`) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (fp32, ~30 GB), compatible con transformers |

## Arquitectura y entrenamiento

El modelo es un Qwen2.5-7B-Instruct destilado (arquitectura transformer decoder-only de la familia Qwen2) sobre el que se aplica GRPO (Group Relative Policy Optimization) con la libreria verl 0.5. La configuracion de RL usa 4 rollouts por prompt, sin termino KL y sin bonus de entropia, clipping de 0,2/0,28 y perdida con media por token. El batch es de 128 prompts por paso con 2 actualizaciones por paso, optimizador AdamW con learning rate 1e-6, 10 pasos de warmup y luego tasa constante. El muestreo usa temperatura 1,0, top-p 1,0 y un maximo de 16.384 tokens de respuesta, sin forzar la etiqueta de cierre de razonamiento.

Los datos de entrenamiento son 9.783 problemas de programacion competitiva de `nvidia/Nemotron-RL-coding-competitive_coding`, recorridos en una sola pasada y barajados; este checkpoint ha visto aproximadamente 9.728. La recompensa es 1 si la respuesta posterior a la etiqueta think pasa todas las pruebas (hasta 64 por problema, 10 s cada una) y 0 en caso contrario; las respuestas cortadas a 16.384 tokens puntuan 0. El entrenamiento se hizo con pesos en fp32 (FSDP) y autocast en bf16. La innovacion tecnica observable es precisamente el esquema de recompensa por ejecucion de tests, que penaliza implicitamente el razonamiento excesivo al truncar respuestas largas.

## Capacidades

- Generacion de texto conversacional en formato Qwen2 (`conversational` en los tags).
- Generacion de codigo para problemas de programacion competitiva, con razonamiento previo dentro de etiquetas think.
- Razonamiento de varios pasos orientado a resolver enunciados algorítmicos seguidos de implementacion.
- Aprendizaje por refuerzo con recompensa verificable (pruebas unitarias) como senal de optimizacion.
- Compatibilidad con text-generation-inference y endpoints compatibles (tags `text-generation-inference`, `endpoints_compatible`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling, uso de agentes, vision y audio: no disponibles en la informacion proporcionada (no se documentan en el modelo base citado en la ficha).

## Casos de uso

- Investigacion en RL verifiable: replicar o comparar el efecto de GRPO con recompensa por pruebas unitarias usando los checkpoints 20, 40, 60 y 76 para estudiar la relacion entre longitud de razonamiento y tasa de acierto.
- Estudio de eficiencia de razonamiento: analizar como el entrenamiento reduce la longitud media de respuesta (de 11.952 a 10.223 tokens) y aumenta la finalizacion dentro del limite (de 35,5 % a 52,7 %), un fenomeno interesante para disenar politicas de presupuesto de tokens.
- Linea base para experimentos de codigo: servir como referencia "paso 76" frente al modelo de partida en evaluaciones propias con LiveCodeBench u otros conjuntos de programacion competitiva.
- Pruebas de infraestructura de entrenamiento: validar pipelines FSDP/fp32 con verl 0.5 y el ciclo de vida de checkpoints en el Hub antes de escalar a modelos mayores.
- Generacion de soluciones algorítmicas en entornos controlados: util como generador de candidatos en un pipeline de sintesis de datos donde luego se filtre por ejecucion de tests, dado su entrenamiento especifico en problemas competitivos.
- Evaluacion de riesgos de truncamiento: usar el modelo para medir cuantos problemas exigen mas de 16.384 tokens y disenar estrategias de chunking o presupuesto de contexto.

## Benchmarks y rendimiento

Validacion del autor sobre 128 problemas de LiveCodeBench, 4 muestras por problema y temperatura 1:

| Paso | Tasa de acierto | Finalizadas en 16.384 tokens | Tokens medios de respuesta |
|---|---|---|---|
| 0 (modelo de partida) | 21,3 % | 35,5 % | 11.952 |
| 20 | 22,5 % | 38,5 % | 11.789 |
| 40 | 21,7 % | 42,2 % | 11.460 |
| 60 | 23,4 % | 44,5 % | 10.867 |
| 76 (este checkpoint) | 24,0 % | 52,7 % | 10.223 |

El autor senala que el cambio en tasa de acierto esta dentro del ruido de muestreo y que la mayoria de las respuestas finalizadas adicionales son incorrectas. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria para inferencia: los pesos se publican en fp32 (~30 GB), por lo que cargarlos sin conversion requiere alrededor de 30 GB solo en pesos, mas la cache KV. Con `torch_dtype="auto"` se cargan en bf16, lo que reduce los pesos a unos 15,2 GB.
- GPU recomendadas: A100 40/80 GB o H100 para fp32 sin cuantizar; en bf16 caben en A100 40 GB con margen y en GPUs de 24 GB solo con cuantizacion adicional no documentada.
- GPU de consumo: no se documenta soporte de cuantizacion; en RTX 4090 (24 GB) seria necesario cuantizar a 8 bits o menos, algo no verificado en la ficha.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag) y servicios compatibles con endpoints. No se indica soporte de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput: no disponibles. A modo de referencia cualitativa, el autor informa de una media de 10.223 tokens de respuesta por muestra en validacion, lo que implica generaciones largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deepseekv3_2-code-qwen2.5-7b-grpo-lr1e-6-step76 (este) | 7.616 M | No disponible | 24,0 % en LiveCodeBench (128 problemas, 4 muestras) | No disponible | Hub de Hugging Face, 0 descargas |
| micdun/deepseekv3_2-code-qwen2.5-7b (base) | 7.616 M aprox. | No disponible | 21,3 % en el mismo LiveCodeBench | No disponible | Hub de Hugging Face |
| nvidia/Nemotron-RL-coding-competitive_coding | No aplica (dataset) | No aplica | No aplica | No disponible | Dataset en Hugging Face |
| Qwen2.5-7B-Instruct (origen del distill) | 7.616 M | 128K (segun documentacion publica del modelo original; no verificado en esta informacion) | No disponible en esta informacion | No disponible en esta informacion | Hub de Hugging Face |

## Limitaciones y advertencias

- El autor declara explicitamente que es un "research checkpoint, not an improved coding model"; la mejora de tasa de acierto respecto al modelo de partida esta dentro del ruido estadistico.
- Riesgo de alucinacion en codigo: la recompensa binaria y el limite de 16.384 tokens hacen que las respuestas truncadas puntuen 0; las respuestas finalizadas adicionales son en su mayoria incorrectas.
- Licencia no declarada: la ausencia de licencia impide certificar condiciones de uso comercial; cualquier uso en produccion requiere consultar con el autor y con la licencia del modelo base (Qwen2.5).
- Idiomas no declarados: no hay informacion sobre cobertura multilingue; parece orientado a ingles por el conjunto de datos empleado.
- Contexto de entrenamiento limitado a respuestas de 16.384 tokens: el modelo no se ha optimizado para razonamientos mas largos y puede degradarse en esos casos.
- Detalles de despliegue inconsistentes: los pesos son fp32 pero `config.json` indica bf16; hay que pasar `torch_dtype=torch.float32` para conservar los pesos exactos.
- Repositorio de 30,5 GB: coste de almacenamiento y descarga elevado para un modelo de 7,6 B de parametros.
- Sin comunidad ni validacion externa: 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b-grpo-lr1e-6-step76
- Modelo base: https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b
- Checkpoint paso 20: https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b-grpo-lr1e-6-step20
- Checkpoint paso 40: https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b-grpo-lr1e-6-step40
- Checkpoint paso 60: https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b-grpo-lr1e-6-step60
- Conjunto de datos: https://huggingface.co/datasets/nvidia/Nemotron-RL-coding-competitive_coding
