# kiplingliu/akg-opd-qwen3-0.6b

## Resumen

akg-opd-qwen3-0.6b es un modelo de generacion de texto de 596 millones de parametros derivado de Qwen3-0.6B mediante un proceso de destilacion on-policy multi-turno. Lo desarrolla el usuario kiplingliu como parte de una linea de experimentos sobre generacion agentica de kernels CUDA (proyecto agentic-kernel-generation-distiled). El modelo parte de un checkpoint ya ajustado (akg-sft-qwen3-0.6b) y se entrena destilando las predicciones token a token de un profesor de 8B (hkust-nlp/drkernel-8b) sobre trayectorias de 32 tareas KernelGYM por paso.

La relevancia de esta ficha es fundamentalmente documental: el propio autor declara que el entrenamiento fallo. El modelo degenera en bucles de repeticion literales a partir del paso 20 y no mejora la correccion en la tarea objetivo. Se publica como registro del modo de fallo, no como modelo util para generacion de kernels.

Arquitectura transformer densa heredada de Qwen3, contexto nativo de Qwen3-0.6B, licencia Apache 2.0 y pesos en safetensors bf16. Cualquier uso en produccion debe considerar que el checkpoint esta degradado respecto a su modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Qwen3-0.6B; el entrenamiento limita secuencias a 20480 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; sin GGUF oficial) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de Qwen3-0.6B, afinado previamente con SFT (akg-sft-qwen3-0.6b) y despues sometido a destilacion on-policy multi-turno desde el profesor hkust-nlp/drkernel-8b. El procedimiento, implementado en scripts/opd.py del repositorio arianbeh/agentic-kernel-generation-distiled, funciona asi: en cada paso el estudiante ejecuta 32 tareas KernelGYM con 3 turnos por tarea, recibiendo feedback de compilacion, correccion y tiempos entre turnos, con plantilla de chat sin thinking, temperatura 1.0, top_p 1.0 y un maximo de 8192 tokens por turno. El profesor puntua cada token del estudiante y este aplica un paso de AdamW sobre el gradiente de politica con reverse-KL por token, A_t = log p_teacher - log p_student. No se usa recompensa explicita.

La configuracion concreta: 50 pasos de 32 tareas (cada tarea usada una sola vez), learning rate 2e-6 con 3 pasos de warmup y despues constante, sin weight decay, grad clip 1.0, pesos maestros en fp32 con autocast bf16 y secuencias limitadas a 20480 tokens. El resultado es un fallo documentado: la reverse-KL de rollout baja de 0.413 (paso 1) a 0.290 (paso 50), pero la correccion no sube. Desde el paso 20 el estudiante termina turnos en bucles literales (por ejemplo, las mismas dos lineas de comentario repetidas hasta el limite de tokens); dentro del bucle el profesor tambien predice la repeticion, de modo que la KL por token es baja y la perdida apenas la penaliza. La caida de la KL media refleja en parte ese artefacto, no cercania real al profesor. Los checkpoints intermedios estan en las ramas step-10, step-20, step-30 y step-40.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen3-0.6B.
- Generacion de codigo orientada a kernels CUDA dentro del bucle agente de KernelGYM (objetivo del entrenamiento, aunque no alcanzado).
- Uso de feedback de herramientas entre turnos (compilacion, correccion, tiempos) en el formato del pipeline de entrenamiento.
- Plantilla de chat sin thinking (etiquetas think vacias); no se entrena ni evalua el modo con razonamiento explicito.
- Tool calling y function calling: no disponible de forma verificada en esta variante.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no soportados.

## Casos de uso

- Estudio de modos de fallo en destilacion on-policy: el checkpoint sirve como caso controlado de degeneracion en bucles de repeticion bajo reverse-KL por token, util para disenar penalizaciones de repeticion o filtros de trayectoria.
- Investigacion sobre recompensas implicitas: permite reproducir el fenomeno de que el profesor puntua sus propias repeticiones y la KL por token deja de senalar el error, con los checkpoints intermedios como referencia.
- Reproducibilidad de experimentos: junto al repositorio y al dataset kiplingliu/akg-eval, permite reejecutar la evaluacion en KernelBench Level 2 y comparar con el SFT base.
- Docencia y divulgacion: ejemplo real de que una metrica de entrenamiento descendente (KL 0.413 a 0.290) no implica mejora funcional (correccion 0 por ciento a 1 por ciento).
- Analisis de robustez de pipelines de generacion de codigo: el modelo puede usarse como entrada adversa para probar detectores de bucles y limites de tokens en sistemas de agentes.
- Baseline negativo en evaluaciones de generacion de kernels: util para verificar que un banco de pruebas distingue modelos utiles de modelos degenerados.
- No se recomienda su uso para atencion al cliente, generacion de codigo en produccion ni ninguna tarea que requiera respuestas fiables, dado el fallo declarado por el autor.

## Benchmarks y rendimiento

Evaluacion en KernelBench Level 2 (100 tareas, 3 turnos, 1 muestra, GPU A100), segun la model card:

| Modelo | Correctas (mejor en turno 3) | Turnos que alcanzan el limite de 8192 tokens | Turnos que acaban en bucle literal |
|---|---|---|---|
| akg-sft-qwen3-0.6b | 0% | 3% | 2% |
| este modelo, step 30 (revision step-30) | 0% | 72% | 65% |
| este modelo, step 50 (main) | 1% | 70% | 64% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 1,2 GB solo para pesos (596 millones de parametros), mas KV cache y overhead; en la practica cabe holgadamente en GPUs de 8 GB.
- En cuantizacion de 8 bits o 4 bits (no publicada oficialmente, conversion manual con herramientas estandar) el peso baja a menos de 1 GB, aunque no hay artefactos GGUF verificados.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para lotes grandes o el pipeline de evaluacion multi-turno con 8192 tokens por turno conviene A100 o H100 por memoria de KV cache.
- Despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles segun los tags; vLLM y llama.cpp no estan verificados para este checkpoint.
- Latencia y throughput: no disponibles. Advertencia: con alta probabilidad el modelo agotara el limite de tokens por turno por los bucles de repeticion (70 por ciento de turnos en la evaluacion), lo que dispara el coste de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KernelBench L2 (correctas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| akg-opd-qwen3-0.6b (este) | 596 M | no disponible | 1% (step 50); 0% (step 30) | Apache 2.0 | Hugging Face |
| akg-sft-qwen3-0.6b (base) | no disponible | no disponible | 0% | Apache 2.0 | Hugging Face |
| hkust-nlp/drkernel-8b (profesor) | 8 B (aproximado por el nombre) | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3-0.6B (modelo original) | 596 M (aproximado) | no disponible | no disponible | Apache 2.0 | Hugging Face |

No hay datos de benchmarks generales para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Fallo de entrenamiento declarado por el autor: el modelo degenera en bucles de repeticion literales desde aproximadamente el paso 20; el 64 por ciento de los turnos acaban en bucle en la evaluacion del paso 50.
- Correccion practicamente nula en la tarea objetivo (1 por ciento en KernelBench Level 2), por debajo de lo util.
- Riesgo muy alto de alucinacion y de respuestas truncadas por el limite de tokens; no apto para produccion.
- La metrica de entrenamiento (reverse-KL descendente) no refleja mejora funcional; no debe usarse como criterio de calidad.
- Idiomas soportados no documentados; el comportamiento fuera del dominio de kernels CUDA es incierto.
- Licencia Apache 2.0 permite uso comercial, pero el estado del checkpoint hace inviable ese uso en la practica.
- Requiere servir con la plantilla de chat sin thinking (chat_template.jinja, etiquetas think vacias); usarlo con otra plantilla puede agravar la degeneracion.
- El modelo base Qwen3-0.6B puede arrastrar sesgos propios no evaluados en esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiplingliu/akg-opd-qwen3-0.6b
- Modelo base SFT: https://huggingface.co/kiplingliu/akg-sft-qwen3-0.6b
- Modelo profesor: https://huggingface.co/hkust-nlp/drkernel-8b
- Variante de 1.7B con el mismo metodo: https://huggingface.co/kiplingliu/akg-opd-qwen3-1.7b
- Repositorio del metodo: https://github.com/arianbeh/agentic-kernel-generation-distiled
- Dataset de evaluacion: https://huggingface.co/datasets/kiplingliu/akg-eval
