# JoaoZaokk/eagle-spark-lfm3-1.7b

## Resumen

EagleSpark-LFM3-1.7B-R3 es un borrador (*drafter*) de decodificacion especulativa desarrollado por el usuario JoaoZaokk, disenado para acelerar la inferencia del modelo objetivo LiquidAI/LFM3-1.7B. No es un modelo generativo autonomo: se acopla a las capas congeladas [2, 14, 22, 23] del LFM3-1.7B y propone tokens candidatos que el modelo base verifica en paralelo, reduciendo el numero de pasos de decodificacion necesarios.

El checkpoint ocupa 296,95 MB (284 MiB) y contiene 147.869.506 parametros: un backbone transformer COD de 4 capas al estilo P-EAGLE (113,45 M), una cabeza Markov secuencial con puerta (r = 256, top-64 en inferencia) y una cabeza de calibracion de confianza en FP32. Fue entrenado durante 45.056.000 tokens con el modelo base completamente congelado (0 % de mutacion de pesos), y reporta una aceptacion media greedy de tau = 5,0 en contexto estandar y de 5,4 en extrapolacion zero-shot a 64K y 128K.

Su relevancia practica es acotada pero concreta: demuestra que un drafter de ~148 M puede duplicar o casi triplicar la longitud media de aceptacion frente a un borrador base sin cabeza Markov (tau = 4,57), manteniendo latencias de 2,9-3,2 ms por paso en una RTX 3090. Es un componente de investigacion, no un modelo listo para produccion, y depende estrictamente de la version concreta del LFM3-1.7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer COD de 4 capas (P-EAGLE) + cabeza Markov secuencial con puerta + cabeza de calibracion FP32 |
| Parametros totales | 147.869.506 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana deslizante W = 4096 con S = 64 sinks fijados; el modelo base soporta contexto largo (evaluado a 64K y 128K) |
| Tipos de cuantizacion | no disponible (checkpoint en bf16 + cabeza de confianza en fp32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (diccionario con claves `step`, `tokens_seen`, `config`, `state_dict`, `meta`; 81 tensores en bf16 + fp32) |

## Arquitectura y entrenamiento

El drafter combina tres componentes. El primero es un backbone transformer COD de 4 capas con 113,45 M de parametros que consume los taps de las capas [2, 14, 22, 23] del LFM3-1.7B congelado (d_model = 2048, vocab_size = 128.000, partial_rotary_factor = 0,5, rope_theta = 1.000.000,0). Incorpora 64 sinks fijados, ventana deslizante de 4096 tokens e invarianza posicional por desplazamiento de ancla con delta uniforme en [64, 262144], lo que permite extrapolar a contextos mucho mayores que los vistos en entrenamiento. El segundo es una cabeza Markov secuencial con rango 256, recogida top-64 en inferencia y dropout del token previo de 0,20, que modela dependencias locales entre tokens consecutivos. El tercero es una cabeza de calibracion de confianza en FP32 que predice la probabilidad de aceptacion por slot.

El entrenamiento cubrio 45.056.000 tokens (step = 5500) con los pesos del LFM3-1.7B totalmente congelados y una perdida auxiliar KL sobre el modelo base con peso w_base_aux = 0,6. No se detalla la composicion del dataset ni si hubo fases de RLHF o DPO. La evaluacion se realizo sobre `eval_heldout.bin` con tamano de bloque K = 8 (tau maximo teorico 9,0), comparando tres modos de cabeza: `eaglespark_topk64`, `eaglespark_dense` y `eaglespark_base` sin Markov.

## Capacidades

- Decodificacion especulativa: propone hasta 8 tokens candidatos por paso (tau maximo 9,0) que el modelo base verifica.
- Aceptacion greedy de tau = 5,0000 en contexto estandar con `eaglespark_topk64` y tau = 5,4000 en extrapolacion zero-shot a 64K.
- Precision top-1 por posicion (k = 1..8): 77,08 %, 73,44 %, 71,35 %, 66,15 %, 59,90 %, 60,94 %, 55,73 % y 48,44 %.
- Extrapolacion de contexto largo sin reentrenamiento: evaluado a 64K y 128K con tau = 5,4167.
- Calibracion de confianza por slot: Brier de 0,1157 y 84,18 % de precision en decision binaria en contexto estandar; Brier de 0,1043 a 64K.
- Buen rendimiento relativo en tareas de tool calling (tau = 6,7969 en contexto estandar, 8,1500 a 64K y 128K) y compactacion (tau = 5,1875).
- Inferencia acelerada con top-64 gather: 1,282x mas rapido que el modo dense a prefijo 256 y 1,269x a prefijo 2048.
- No dispone de generacion autonoma de texto, vision, audio, tool calling propio ni capacidades multilingues declaradas: hereda el comportamiento del modelo base al que acompana.

## Casos de uso

- Aceleracion de servidores de inferencia con LFM3-1.7B: el drafter se integra en el bucle de decodificacion especulativa para reducir el numero de pasos del modelo base, con tau medio de 5,0 en contexto estandar y 5,4 en contextos de 64K-128K.
- Procesamiento de documentos largos: la extrapolacion zero-shot a 128K con tau = 5,4167 permite servir resumenes, extraccion de entidades o QA sobre contexto extenso sin reentrenar el drafter.
- Agentes con tool calling: el tau de 6,7969 en contexto estandar y 8,1500 a 64K-128K indica que las secuencias de llamadas a herramientas son especialmente predecibles, lo que acelera pipelines de agentes con multiples invocaciones.
- Compactacion de contexto en pipelines de memoria: el tau de 5,1875 en tareas de compactacion hace viable comprimir historiales largos en tiempo real.
- Investigacion en decodificacion especulativa: el repositorio incluye el modulo `models/` completo (eaglespark.py, common.py, dspark.py, peagle.py, losses.py) y los JSON de evaluacion, lo que permite reproducir y extender los experimentos.
- Control de calidad en generacion: la cabeza de confianza en FP32 (84,18 % de precision binaria) puede usarse como filtro para descartar borradores con baja probabilidad de aceptacion antes de enviarlos al modelo base.
- Despliegue en GPU de gama media: con 284 MiB de checkpoint y latencias de 2,9-3,2 ms por paso en RTX 3090, el drafter cabe holgadamente junto al modelo base en tarjetas de 24 GB.

## Benchmarks y rendimiento

Resultados medidos en una unica RTX 3090 con el modelo base congelado (step = 5500, 45.056.000 tokens de entrenamiento, K = 8, tau maximo 9,0):

| Regimen de contexto | Modo de cabeza | tau greedy | Borrador aceptado | Top-1 k=1 | Racha 8/8 | E[tau] T=0,6 | tau Coding | tau Compaction | tau ToolCall |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Estandar (0) | eaglespark_topk64 | 5,0000 | 4,0000 | 77,08 % | 31,25 % | 4,7951 | 3,0156 | 5,1875 | 6,7969 |
| Estandar (0) | eaglespark_dense | 5,0052 | 4,0052 | 77,08 % | 31,77 % | 4,8052 | 3,0156 | 5,2031 | 6,7969 |
| Estandar (0) | eaglespark_base (sin Markov) | 4,5677 | 3,5677 | 77,08 % | 26,04 % | 4,5637 | 2,5938 | 4,6875 | 6,4219 |
| Zero-shot 64K | eaglespark_topk64 | 5,4000 | 4,4000 | 75,00 % | 38,33 % | 5,1490 | 2,1000 | 5,9500 | 8,1500 |
| Zero-shot 64K | eaglespark_dense | 5,4167 | 4,4167 | 75,00 % | 40,00 % | 5,3161 | 2,1000 | 6,0000 | 8,1500 |
| Zero-shot 128K | eaglespark_topk64 | 5,4167 | 4,4167 | 75,00 % | 40,00 % | 5,0235 | 2,1000 | 6,0000 | 8,1500 |
| Zero-shot 128K | eaglespark_dense | 5,4167 | 4,4167 | 75,00 % | 40,00 % | 5,2977 | 2,1000 | 6,0000 | 8,1500 |

Latencia de borrador por lote (B = 1) y paridad de cache exacta:

| Longitud de prefijo | eaglespark_topk64 (mediana / media / P95) | eaglespark_dense (mediana / P95) | base_only (mediana) | Aceleracion top-64 vs dense |
|---|---:|---:|---:|---:|
| P = 256 | 2,8804 ms / 2,9766 ms / 3,5564 ms | 3,6922 ms / 4,3028 ms | 2,4072 ms | 1,282x |
| P = 2048 | 3,2369 ms / 3,3092 ms / 4,0079 ms | 4,1073 ms / 4,7411 ms | 2,7986 ms | 1,269x |

Calibracion de la cabeza de confianza:

| Split | Slots | Prob. predicha media | Tasa de aceptacion empirica | Brier | Precision binaria |
|---|---:|---:|---:|---:|---:|
| Estandar (offset = 0) | 1.536 | 0,6541 | 0,6413 | 0,1157 | 84,18 % |
| Zero-shot 64K | 480 | 0,6427 | 0,6542 | 0,1043 | 84,17 % |
| Zero-shot 128K | 480 | 0,6418 | 0,6521 | 0,1041 | 84,38 % |

La puerta de falsacion frente a la ronda 2 (P-EAGLE con tau = 3,9219 y DSpark con tau = 3,4167) paso 7 de 7 comprobaciones, con una mejora de +1,0781 en tau greedy y +1,5938 en ToolCall tau. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el drafter: 284 MiB de checkpoint; en inferencia con bf16 y activaciones de ventana deslizante de 4096 tokens, el uso adicional es de unos pocos cientos de MB, muy inferior al del modelo base.
- GPU recomendadas: el drafter se midio en una NVIDIA GeForce RTX 3090; funciona en cualquier GPU con soporte de bf16 y CUDA graphs (Ampere o superior, incluidas RTX 4090, A100 y H100).
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090 y tarjetas con 24 GB o mas, siempre que se comparta memoria con el LFM3-1.7B objetivo.
- Opciones de despliegue: el checkpoint se carga con PyTorch mediante el modulo `models/eaglespark.py` incluido en el repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,8804 ms de mediana por paso de borrador con prefijo de 256 y 3,2369 ms con prefijo de 2048 en RTX 3090; el throughput efectivo depende del motor de verificacion del modelo base, que no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | tau greedy | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| EagleSpark-LFM3-1.7B-R3 | 147,87 M | Ventana 4096 + sinks; evaluado a 128K | 5,0000 (estandar) / 5,4167 (128K) | Apache 2.0 | Hugging Face (JoaoZaokk) |
| P-EAGLE ronda 2 | no disponible | no disponible | 3,9219 | no disponible | Referenciado en el informe del autor |
| DSpark ronda 2 | no disponible | no disponible | 3,4167 | no disponible | Referenciado en el informe del autor |
| eaglespark_base (sin cabeza Markov) | 147,87 M (misma base) | Ventana 4096 | 4,5677 | Apache 2.0 | Incluido en el mismo checkpoint |

No se dispone de comparativas con otros drafters publicos (EAGLE, Medusa, Lookahead) en la informacion proporcionada.

## Limitaciones y advertencias

- Especificidad del modelo objetivo: el checkpoint se destilo para las capas [2, 14, 22, 23] de LiquidAI/LFM3-1.7B y no funciona con otras arquitecturas ni con versiones distintas del modelo base.
- No es un modelo autonomo: no genera texto por si mismo; requiere el bucle de verificacion del LFM3-1.7B y su rendimiento depende del motor de decodificacion especulativa que lo integre.
- Riesgo de alucinacion: al ser un borrador, los tokens propuestos pueden ser rechazados por el verificador; la cabeza de confianza tiene un 84,18 % de precision binaria, por lo que un 15,82 % de las decisiones son erroneas.
- Rendimiento desigual por tarea: el tau cae a 3,0156 en codigo en contexto estandar y a 2,1000 en codigo a 64K-128K, muy por debajo de los valores de tool calling.
- Idiomas no declarados: la model card no especifica cobertura linguistica; el comportamiento multilingue depende exclusivamente del LFM3-1.7B.
- Estado de publicacion: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado; es un artefacto de investigacion sin validacion externa.
- Formato de pesos propietario en la practica: requiere cargar el modulo Python del repositorio (`models/eaglespark.py`), no hay versiones GGUF ni safetensors estandar.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base LiquidAI/LFM3-1.7B tiene sus propios terminos que deben verificarse por separado.
- Dependencia de CUDA graphs y bf16: el rendimiento medido asume esas condiciones; en otros backends la latencia puede degradarse.

## Enlaces

- Hugging Face: https://huggingface.co/JoaoZaokk/eagle-spark-lfm3-1.7b
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio de codigo: https://github.com/JoaoZaokk/eagle-spark
- Informe tecnico (DOI Zenodo): https://doi.org/10.5281/zenodo.25133584
- PDF del informe: `tech_report_eagle_spark.pdf` (incluido en el repositorio de Hugging Face)
- JSON de evaluacion: `reports/eval_report_r3_eaglespark.json` y `reports/r3_eaglespark_metrics.json` (incluidos en el repositorio de Hugging Face)
