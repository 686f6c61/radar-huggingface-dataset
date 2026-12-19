# lanretto/llm-assignment1-v2

## Resumen

`lanretto/llm-assignment1-v2` es un repositorio educativo que contiene dos modelos de lenguaje decoder-only entrenados desde cero (estilo GPT/nanoGPT) para la asignatura *Fundamentals of LLMs* de la Universidad de Graz. El objetivo no es competir con modelos de produccion, sino realizar una ablacion controlada de profundidad: ambos modelos comparten arquitectura, datos, tokenizador, semilla y calendario de entrenamiento, y difieren unicamente en el numero de capas (8 frente a 12).

El modelo base tiene 27,8 M de parametros y el variante 40,6 M, ambos con contexto de 512 tokens y vocabulario BPE de 4.096 tokens. Se entrenaron sobre 500 M de tokens de texto web en ingles (subconjunto de FineWeb) en una unica A100 de 80 GB.

Su relevancia es metodologica: demuestra de forma reproducible (verificada con pesos identicos bit a bit entre ejecuciones) que aumentar la profundidad mejora la bits-per-byte de validacion en un 1,65 % a igual presupuesto de tokens, con un cruce de rendimiento alrededor del 13 % del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only pre-norm con RoPE (estilo GPT/nanoGPT) |
| Parametros totales | 27.795.968 (8 capas) / 40.645.120 (12 capas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (checkpoints en float32) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (checkpoint nativo); no se distribuye GGUF ni safetensors |

## Arquitectura y entrenamiento

Arquitectura decoder-only con normalizacion RMSNorm pre-norm en ambas subcapas, atencion con RoPE aplicado solo a Q y K, 8 cabezas de atencion de 64 dimensiones, anchura de modelo (`d_model`) de 512 y FFN con activacion SwiGLU (SiLU) de anchura intermedia 1.408. La proyeccion de salida esta atada (tied) a la matriz de embeddings de entrada y no se usa dropout. La unica variable entre los dos modelos es `layers` (8 frente a 12); el resto de hiperparametros es identico.

El entrenamiento se realizo sobre el dataset `idealab-cs2/fundamentals-of-llms-training-data` (subconjunto ingles de FineWeb, ~1,5 GiB), con 535.601 documentos de entrenamiento y 5.440 de validacion (split por documentos completos, fraccion de validacion 0,01, semilla 0). El tokenizador es un BPE a nivel de byte con vocabulario de 4.096 tokens, compartido por ambas ejecuciones. Se usaron 500.006.912 tokens (aproximadamente 1,09 pasadas sobre el split de entrenamiento), optimizador AdamW (beta 0,9 y 0,95; weight decay 0,1 en parametros 2-D), learning rate pico de 1e-3 con 500 pasos de warmup y decaimiento coseno hasta el 10 %, batch de 32 secuencias x 512 tokens (16.384 tokens por paso), 30.518 pasos, precision float32, clipping de gradiente con norma global 1,0 y semilla 0. El hardware fue una NVIDIA A100-SXM4-80GB: 2,50 h para el modelo de 8 capas y 3,65 h para el de 12 capas.

Como innovacion metodologica destaca la verificacion de determinismo: la configuracion de 8 capas se ejecuto dos veces en A100 distintas y los checkpoints resultaron identicos bit a bit (58 tensores, diferencia maxima 0,0), lo que convierte la comparacion en una ablacion de variable unica limpia. Una salvedad documentada por el autor: el inicializador escala las proyecciones residuales por `0.02/sqrt(2·layers)`, por lo que cambiar la profundidad altera esa constante y los pesos iniciales de las partes no modificadas no son identicos bit a bit entre ambos modelos.

## Capacidades

- Generacion de texto en ingles a nivel de modelo pequeno de investigacion (perplejidad de validacion ~25,9 en 8 capas y ~24,6 en 12 capas).
- Modelado de lenguaje causal con ventana de contexto de 512 tokens.
- Capacidad de continuacion y completado de texto sobre distribuciones cercanas al corpus de entrenamiento (texto web en ingles).
- Entrenado desde cero con vocabulario BPE de 4.096 tokens; no dispone de instrucciones, chat template ni ajuste por RLHF/DPO.
- Sin soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Sin capacidades multimodales (vision, audio) ni modo de razonamiento extendido.
- Multilingue: no; solo ingles.

## Casos de uso

- Docencia e investigacion en entrenamiento de LLMs: sirve como referencia reproducible para estudiar el efecto de la profundidad en el rendimiento, ya que incluye checkpoints, tokenizador, logs de entrenamiento, configuracion y codigo Python exacto de cada ejecucion.
- Reproduccion de experimentos de ablacion: el repositorio permite replicar la comparacion 8 vs 12 capas y verificar el determinismo del pipeline con la misma semilla y datos.
- Estudio de metricas bits-per-byte y perplejidad: util para ensenar la relacion entre bpb, bytes por token (3,49 ponderado por ocurrencias) y perplejidad en evaluacion de modelos de lenguaje.
- Prototipado de pipelines de preentrenamiento: el codigo y la configuracion sirven de plantilla para montar entrenamientos pequenos con AdamW, warmup coseno y clipping de gradiente en una sola GPU.
- Analisis de dinamica de entrenamiento: los logs permiten estudiar el cruce de rendimiento entre profundidades (alrededor del paso 4.000, ~65 M tokens) y el comportamiento de las normas de gradiente.
- Evaluacion comparativa de tokenizadores: el vocabulario de 4.096 tokens y las metricas de bytes por token documentadas permiten analizar el compromiso entre tamano de vocabulario y eficiencia de codificacion.

## Benchmarks y rendimiento

Resultados de validacion publicados en la model card (bits per byte, bpb, y perdida de validacion):

| Paso | Tokens | 8L val loss | 8L bpb | 12L val loss | 12L bpb | Delta bpb |
|---|---|---|---|---|---|---|
| 0 | 0 | 8,4175 | 3,4789 | 8,4174 | 3,4787 | -0,0002 |
| 1.000 | 16.384.000 | no disponible | 1,8219 | no disponible | 1,8523 | +0,0304 |
| 4.000 | 65.536.000 | no disponible | 1,5708 | no disponible | 1,5699 | -0,0009 |
| 12.000 | 196.608.000 | 3,5192 | 1,4545 | 3,5048 | 1,4409 | -0,0136 |
| 24.000 | 393.216.000 | 3,3091 | 1,3676 | 3,2888 | 1,3472 | -0,0205 |
| 30.518 | 500.006.912 | 3,2551 | 1,3453 | 3,2014 | 1,3231 | -0,0222 |

Datos adicionales: FLOPs por token de 191,9 M (8 capas) y 281,6 M (12 capas); perplejidad por token de ~25,9 (8 capas) y ~24,6 (12 capas); referencia de adivinanza uniforme sobre 4.096 tokens de ~3,44 bpb. El modelo de 12 capas va por detras al principio, cruza alrededor del paso 4.000 y termina con una mejora del 1,65 % en bpb a 1,46x el tiempo de reloj. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 27,8 M y 40,6 M de parametros en float32, los pesos ocupan aproximadamente 111 MB y 163 MB respectivamente, mas el estado de atencion para contexto de 512 tokens.
- GPU de entrenamiento utilizada: 1x NVIDIA A100-SXM4-80GB en ambos casos. El modelo de 12 capas no cabe en una RTX 2080 Ti de 11 GB con batch 32 y contexto 512 (error de memoria medido: 10,05 GiB de 10,57 GiB).
- Cabe en GPU consumer para inferencia: si, por el tamano reducido de los pesos; no se proporcionan medidas especificas por tarjeta.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el repositorio incluye codigo Python propio y checkpoints PyTorch.
- Latencia y throughput: no disponibles; solo se reportan tiempos de entrenamiento (2,50 h para 8 capas y 3,65 h para 12 capas en A100).

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la informacion disponible. La unica comparacion documentada es interna entre las dos variantes del propio repositorio:

| Modelo | Capas | Parametros | Contexto | Mejor bpb de validacion | Licencia |
|---|---|---|---|---|---|
| baseline (8 capas) | 8 | 27.795.968 | 512 | 1,3453 | MIT |
| variant (12 capas) | 12 | 40.645.120 | 512 | 1,3231 | MIT |

## Limitaciones y advertencias

- Modelo educativo de investigacion: no esta ajustado con instrucciones ni RLHF/DPO, por lo que no es adecuado como asistente conversacional ni para tareas de seguimiento de instrucciones.
- Ventana de contexto muy corta (512 tokens), insuficiente para la mayoria de aplicaciones de produccion.
- Entrenado unicamente en ingles; no hay capacidades multilingues.
- Presupuesto de entrenamiento de solo ~1,09 pasadas sobre el corpus: aproximadamente un tercio de los datos nunca se vio, por lo que el modelo no esta fuertemente limitado por datos y su rendimiento esta lejos de la saturacion.
- Riesgo alto de alucinacion y de generar texto incoherente fuera de distribuciones cercanas al corpus web de entrenamiento.
- Sesgos heredados del subconjunto de FineWeb (texto web en ingles) sin filtrado ni mitigacion documentada.
- Licencia MIT: permite uso comercial, pero el modelo no tiene calidad suficiente para aplicaciones de produccion.
- Salvedad de reproducibilidad: el inicializador escala las proyecciones residuales segun el numero de capas, por lo que los pesos iniciales no son identicos bit a bit entre las dos variantes.
- No se distribuyen pesos en formatos de inferencia eficiente (GGUF, safetensors con cuantizacion) ni integraciones con servidores de inferencia estandar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin pipeline declarado en Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lanretto/llm-assignment1-v2
- Codigo y memoria del proyecto: https://github.com/niyimoluga/Pretraining_LLM_v2
- Dataset de entrenamiento: https://huggingface.co/datasets/idealab-cs2/fundamentals-of-llms-training-data
