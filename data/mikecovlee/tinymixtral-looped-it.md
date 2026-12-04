# mikecovlee/tinymixtral-looped-it

## Resumen

TinyMixtral-Looped-IT (v3.0-loop-it) es un modelo de lenguaje de tipo Mixture-of-Experts con bloque recurrente, desarrollado por el usuario independiente mikecovlee y publicado en Hugging Face bajo licencia MIT. Con aproximadamente 477,5 millones de parametros totales y 276,1 millones activos (4 expertos, top-2), se trata de un experimento de escala de investigacion que explora el uso de profundidad recurrente como mecanismo de computo ajustable en inferencia. Es la version instruction-tuned del experimento de preentrenamiento con bucles construido sobre TinyMixtral v3.0.

La innovacion principal es el denominado "loop knob": las capas 4 a 12 se aplican R veces en inferencia, con una compuerta gamma inicializada a cero que reinyecta la entrada del bloque en cada pasada adicional. Con R=1 el modelo es equivalente en forward a la arquitectura v3.0 sin bucles; con R=2 (valor por defecto) y R=3 se intercambia computo adicional por calidad. El modelo fue entrenado con R aleatorio en {1,2,3} por paso, de modo que este parametro se conserva tras el SFT.

El modelo es relevante como banco de pruebas para investigacion sobre computo adaptativo en inferencia y arquitecturas recurrentes en modelos pequenos. Esta entrenado exclusivamente en ingles, con 8.050 millones de tokens de preentrenamiento y un contexto de 2048 tokens, y presenta una regresion notable en el seguimiento estricto de formatos (IFEval) respecto a su version sin bucles, aunque mejora en calidad de generacion libre y conocimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con bloque recurrente (loop block = capas 4-12) |
| Parametros totales | 477,5 M |
| Parametros activos | 276,1 M (MoE top-2 de 4 expertos) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (entrenado y recomendado en bf16) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,9 GB, libreria transformers con custom_code) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer con 16 capas, hidden size de 1024, 16 cabezas de atencion y 4 cabezas KV (GQA 4:1) con QK-norm. La capa MoE emplea 4 expertos enrutados con activacion top-2 e intermediate size de 2048. El vocabulario es de 32000 tokens. El bloque recurrente abarca las capas 4 a 12 (loop_start=4, loop_end=12), con num_loops=2 por defecto e inyeccion de entrada activada mediante una compuerta gamma inicializada a cero.

El preentrenamiento uso una mezcla de 6 fuentes (FineWeb-Edu, Cosmopedia v2, DCLM, OpenCodeInstruct, OpenWebMath y Wikipedia) con 8.050 millones de tokens, iso-token respecto a v3.0, y R aleatorio en {1,2,3}, lo que supone aproximadamente 1,44 veces los FLOPs del baseline sin bucles (E[R]=2). El SFT reutiliza la receta exacta de tinymixtral-it: 2.168.835 conversaciones en ingles descontaminadas de 10 fuentes publicas (semilla 42), 1 epoca, secuencia de 1024, learning rate 2e-5 coseno con 100 pasos de warmup, batch efectivo de 24, bf16 con gradient checkpointing y R aleatorio en {1,2,3}, durante 60.159 pasos. La plantilla ChatML esta incluida en el repositorio.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Razonamiento de varios pasos con profundidad de computo ajustable en inferencia (R=1, 2 o 3).
- Conocimiento factual y de sentido comun a escala reducida (MMLU 5-shot de 0,2480).
- Respuesta a preguntas de opcion multiple y tareas de comprension lectora.
- Generacion de codigo y matematicas de forma limitada (GSM8K flexible 5-shot de 0,0227).
- Ajuste de computo en tiempo de inferencia mediante el parametro num_loops, sin reentrenamiento.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Investigacion sobre computo adaptativo: el modelo permite comparar directamente R=1, R=2 y R=3 sobre las mismas entradas para estudiar el equilibrio entre coste y calidad en arquitecturas recurrentes.
- Experimentos academicos de arquitecturas MoE: con 4 expertos top-2 y 276,1 M parametros activos, sirve como banco de pruebas de bajo coste para estudiar enrutamiento y eficiencia.
- Prototipado de chatbots en ingles sobre una sola GPU de consumo: el peso en bf16 (1,9 GB) cabe en GPUs domesticas y permite iterar rapidamente en desarrollo.
- Generacion de texto libre y creativo en ingles: el rubric de generacion libre mejora respecto al modelo sin bucles (overall 17,8 frente a 16,5), lo que lo hace adecuado para tareas donde la fluidez importa mas que el formato estricto.
- Evaluacion de pipelines de lm-eval-harness: al estar evaluado con la version 0.4.12 y protocolo greedy, sirve como referencia reproducible para validar herramientas de evaluacion en modelos pequenos.
- Docencia y divulgacion: su tamano reducido y su knobs explicitos (num_loops, compuerta gamma) lo hacen util para explicar conceptos de MoE y recurrencia en profundidad en cursos o talleres.
- Pruebas de regresion de seguimiento de instrucciones: util para estudiar por que el bucle degrada el cumplimiento estricto de formato (IFEval prompt-strict 0,1423 frente a 0,1701) y disenar mitigaciones.

## Benchmarks y rendimiento

Resultados del harness de 7 tareas (0-shot, media canonica), comparados con la referencia v3.0-it sin bucles, con R=2 en el modelo con bucles:

| Tarea | v3.0-it | looped-it R2 |
|---|---|---|
| HellaSwag (acc_norm) | 0,3403 | 0,3454 |
| PIQA (acc_norm) | 0,6333 | 0,6453 |
| WinoGrande (acc) | 0,5312 | 0,5036 |
| ARC-Easy (acc) | 0,4524 | 0,4524 |
| ARC-Challenge (acc_norm) | 0,2568 | 0,2628 |
| OpenBookQA (acc_norm) | 0,3000 | 0,3240 |
| LAMBADA (acc) | 0,2895 | 0,2979 |
| Media | 0,4005 | 0,4045 |

Metricas de seguimiento de instrucciones, razonamiento y conocimiento:

| Metrica | v3.0-it | looped-it R2 |
|---|---|---|
| IFEval prompt-strict | 0,1701 | 0,1423 |
| IFEval inst-strict | 0,2794 | 0,2518 |
| GSM8K flexible (5-shot) | 0,0227 | 0,0227 |
| MMLU (5-shot) | 0,243 | 0,2480 |
| TruthfulQA MC2 (0-shot) | 0,412 | 0,4238 |

Rubric LLM sobre 4955 prompts reservados con juez deepseek-flash, comparacion pareada:

| Dimension | v3.0-it | looped-it R2 |
|---|---|---|
| Correctness | 16,1 | 17,2 |
| Completeness | 16,7 | 18,1 |
| Reasoning | 8,3 | 9,6 |
| Instruction-following | 24,7 | 26,3 |
| Overall | 16,5 ±0,29 | 17,8 ±0,30 |

Delta pareado de +1,37 ±0,27 (t = +5,0, n = 4955). Tasa de colapso greedy (fraccion con rubric todo a cero): 14,8 % en looped-it R2 frente a 16,7 % en v3.0-it y 20,1 % en dense-276m-it. Por numero de bucles en un subconjunto fijo de 500 prompts: R1 16,4 %, R2 15,0 %, R3 16,2 %. Perplejidad de validacion (pilot_blend30_val): tras preentrenamiento 15,94 (R1), 15,42 (R2), 15,41 (R3), 15,48 (R4); tras SFT 19,76 (R1), 19,07 (R2), 19,06 (R3), 19,17 (R4).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 1 GB para los pesos (1,9 GB de repo) mas overhead de activaciones y cache KV para 2048 tokens; cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; el autor evaluo en una RTX A5000. Tambien valido en RTX 3060, RTX 4060, RTX 4090 y superiores.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con 6 GB o mas en bf16.
- Opciones de despliegue: transformers con trust_remote_code=True (requerido por el codigo custom del bloque recurrente). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y el codigo custom y el parametro num_loops probablemente compliquen su integracion en estos motores.
- Latencia y throughput: no disponibles en la informacion proporcionada. Cabe esperar que R=2 incremente el coste de computo respecto a R=1 en la proporcion aproximada de FLOPs del bloque recurrente, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU (5-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinymixtral-looped-it (este) | 477,5 M totales / 276,1 M activos | 2048 | 0,2480 | MIT | Hugging Face |
| tinymixtral-it (v3.0-it) | no disponible en la informacion | 2048 | 0,243 | MIT (segun repo del autor) | Hugging Face |
| dense-276m-it (historico del autor) | 276 M | no disponible | no disponible | no disponible | Referenciado en la model card |

La comparacion directa con modelos de terceros de la misma categoria (por ejemplo, modelos densos de 300-500 M parametros) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El seguimiento estricto de formatos empeora respecto al modelo sin bucles: IFEval prompt-strict 0,1423 frente a 0,1701 e inst-strict 0,2518 frente a 0,2794. No es fiable para requisitos de formato exacto (numero de vinetas, palabras clave, etc.).
- Modelo exclusivamente en ingles; no soporta castellano ni otros idiomas de forma fiable.
- Escala de investigacion: 8.050 millones de tokens de preentrenamiento, con un conocimiento muy inferior al de modelos grandes; MMLU esta cerca del 25 % del azar en cuatro opciones.
- Riesgo elevado de alucinacion y de colapso en generacion greedy (14,8 % de respuestas con rubric todo a cero).
- GSM8K flexible de 0,0227: el razonamiento matematico es practicamente inexistente.
- Contexto limitado a 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Requiere trust_remote_code=True por el codigo custom del bloque recurrente, lo que implica revisar el codigo antes de ejecutarlo en entornos de produccion.
- Sin datos publicados de sesgos; al entrenarse con mezclas web (FineWeb-Edu, DCLM, Wikipedia) es probable que herede sesgos de esas fuentes, aunque no se cuantifican.
- Licencia MIT permite uso comercial, pero el estado de investigacion y las limitaciones anteriores desaconsejan su uso en produccion sin evaluacion adicional.
- El numero de bucles R debe fijarse explicitamente; el valor por defecto (R=2) no es el de mejor colapso ni el de mejor perplejidad en todos los casos, por lo que conviene validar R por tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikecovlee/tinymixtral-looped-it
- TinyMixtral v3.0 (base): https://huggingface.co/mikecovlee/tinymixtral
- tinymixtral-it (version sin bucles): https://huggingface.co/mikecovlee/tinymixtral-it
