# BurnyCoder/fastgrok-s3-candA-go-muon-lr004-rowclip-nanda1l-p113

## Resumen

`BurnyCoder/fastgrok-s3-candA-go-muon-lr004-rowclip-nanda1l-p113` es un checkpoint de entrenamiento de un transformer de juguete (1 capa, 226.048 parametros) entrenado para resolver sumas modulares con modulo 113 sobre un subconjunto del 30 % de los pares posibles. Forma parte del proyecto "Faster Grokking of Modular Addition in Toy Transformers", desarrollado por Libor "Burny" Burian (Hypercurious Lab), cuyo objetivo es reducir el tiempo de aparicion del fenomeno de grokking (transicion brusca de memorizacion a generalizacion) mediante tecnicas de optimizacion como Go-MUON, RowClip y una funcion de perdida log1p-CE.

El modelo no es un LLM de proposito general: es una pieza de investigacion en interpretabilidad mecanistica orientada a reproducir y acelerar grokking en tareas aritmeticas sinteticas. Su relevancia radica en que alcanza un 99,57 % de precision en test sobre datos no vistos en 63,12 segundos de reloj, con cero colapsos posteriores al cruce, lo que lo convierte en un punto de referencia controlado para estudiar circuitos algoritmicos en transformers pequenos.

Al tratarse de un checkpoint de 0,0 GB con 0 descargas y 0 likes, debe considerarse material experimental de laboratorio, no un modelo listo para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 1 capa (`nanda_1l`), `d_model=128`, 4 cabezas de atencion |
| Parametros totales | 226.048 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (tarea de longitud fija: entrada `a + b (mod 113) =`) |
| Tipos de cuantizacion | no disponible (pesos PyTorch sin cuantizar) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje natural; opera sobre tokens numericos) |
| Licencia | MIT |
| Formato de pesos | no disponible en la model card; el repo usa PyTorch |

Datos adicionales del entrenamiento: tarea `mod_add_nanda` con `modulus=113` y `train_fraction=0.3`; perdida `log1p_ce`; semilla 101; run ID `S3-01_candA_go_muon_pe5_lr0.04_wd0.25_clip4_s101` (Stage `stage3`, Track `1A`).

## Arquitectura y entrenamiento

Se trata de un transformer de una sola capa con dimension de modelo 128 y 4 cabezas de atencion, disenado siguiendo la configuracion `nanda_1l` habitual en estudios de grokking sobre suma modular. La tarea consiste en predecir el resultado de `(a + b) mod 113` a partir de una fraccion del 30 % de los pares como conjunto de entrenamiento, reservando el 70 % restante para evaluacion.

El entrenamiento utiliza la combinacion denominada CandA: optimizador Go-MUON con preacondicionamiento PE5, tasa de aprendizaje 0,04, weight decay 0,25, RowClip con c=4,0 y funcion de perdida log1p-CE. Segun las notas de procedencia de la model card, el ajuste de lr=0,04 con wd=0,25 produce una "half step ripple" frente a 0,08. No se indica el numero total de tokens ni el numero de pasos, aunque si la velocidad de `52,196 ms/step` y los tiempos hasta el cruce. No se documenta uso de RLHF ni DPO, algo esperable en una tarea sintetica de este tipo.

## Capacidades

- Suma modular con modulo 113 sobre pares de enteros en el rango 0-112, generalizando a pares no vistos durante el entrenamiento.
- Generalizacion post-grokking estable: 0 colapsos por debajo del 95 % tras el cruce, con precision minima posterior al cruce del 99,07 %.
- Aprendizaje algoritmico emergente observable (grokking) en un modelo de 226.048 parametros, util para interpretabilidad mecanistica.
- Inferencia de un solo token de respuesta con probabilidades top-1 reportadas (rango 0,7732 a 1,0000 en los ejemplos de la card).
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues: no es un modelo de lenguaje natural.

## Casos de uso

- Investigacion en grokking: reproducir y comparar la dinamica de transicion entre memorizacion y generalizacion con el metodo CandA (Go-MUON + RowClip + log1p-CE) frente a baselines con AdamW, dado que se documentan tiempos exactos hasta el cruce (1060 y 1200 pasos para 95 % y 99 %).
- Interpretabilidad mecanistica: analizar los circuitos aprendidos (representaciones trigonometricas, matrices de Fourier) en un transformer de 1 capa y 128 dimensiones, tamano manejable para tecnicas como ablaciones y probing.
- Estudio de funciones de perdida: evaluar el efecto de log1p-CE frente a entropia cruzada estandar en la velocidad de grokking, usando este checkpoint como punto fijo con semilla 101.
- Validacion de optimizadores: servir como referencia numerica de Go-MUON con PE5, lr=0,04 y wd=0,25 para comparar con configuraciones de tasa de aprendizaje y regularizacion alternativas.
- Docencia y experimentacion en laboratorio: un modelo de 226.048 parametros que se entrena en 63,12 segundos en un solo dispositivo permite iterar en clase o en un portatil sin infraestructura dedicada.
- Base para transferencia y probes: al operar sobre representaciones numericas con 4 cabezas de atencion, es util para testear tecnicas de interpretabilidad que luego se escalan a modelos mayores.
- Reproduccion de resultados: con semilla fija (101) y metrica final exacta (100,00 % train / 99,57 % test), permite auditar la fidelidad de reimplementaciones del pipeline.

## Benchmarks y rendimiento

Metricas declaradas en la model card (tarea `mod_add_nanda`, modulo 113, train_fraction 0,3):

| Metrica | Valor |
|---|---|
| T_train99 | 60 pasos |
| T_first95 / T_first99 | 1060 / 1200 |
| T_sustained95 / T_sustained99 | 1060 / 1200 |
| Tiempo hasta 95 % sostenido | 56,27 s |
| Tiempo hasta 99 % sostenido | 63,12 s |
| Velocidad por paso | 52,196 ms/step |
| Colapsos tras el cruce (<95 %) | 0 |
| Precision minima post-cruce en test | 99,07 % |
| Precision final train | 100,00 % |
| Precision final test | 99,57 % |

Ejemplos de salida en hold-out reportados por el autor:

| Entrada | Prediccion | Ground truth | Prob. top-1 | Acierto |
|---|---|---|---|---|
| `41 + 81 (mod 113) = 9` | 9 | 9 | 1,0000 | Si |
| `16 + 33 (mod 113) = 49` | 49 | 49 | 1,0000 | Si |
| `94 + 13 (mod 113) = 107` | 107 | 107 | 0,9940 | Si |
| `39 + 21 (mod 113) = 60` | 60 | 60 | 0,7732 | Si |
| `45 + 18 (mod 113) = 63` | 63 | 63 | 1,0000 | Si |
| `29 + 41 (mod 113) = 70` | 70 | 70 | 0,9996 | Si |
| `37 + 53 (mod 113) = 90` | 90 | 90 | 1,0000 | Si |
| `109 + 26 (mod 113) = 22` | 22 | 22 | 1,0000 | Si |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; son irrelevantes para un modelo de esta naturaleza.

## Requisitos de hardware

- VRAM estimada para inferencia: minima, por debajo de 1 MB en pesos (226.048 parametros, aproximadamente 0,9 MB en FP32) mas el estado de activaciones, despreciable en cualquier GPU.
- GPU recomendadas: ninguna en particular; el entrenamiento completo se reporta en 63,12 segundos de reloj, ejecutable en CPU o en cualquier GPU consumer (RTX 3060, RTX 4090, etc.). No se especifica el dispositivo usado por el autor.
- Cabe holgadamente en cualquier GPU consumer (incluso integradas) y en CPU.
- Opciones de despliegue: inferencia directa con PyTorch desde el repositorio; ecosistemas como vLLM, TGI o llama.cpp no son aplicables a este checkpoint (no es un modelo generativo de lenguaje con formato GGUF). Ollama tampoco es aplicable.
- Latencia y throughput: no disponibles de forma oficial; el dato de entrenamiento de 52,196 ms/step no equivale a latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea / modulo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BurnyCoder/fastgrok-s3-candA-go-muon-lr004-rowclip-nanda1l-p113 | 226.048 | no disponible | Suma modular, mod 113, train 30 %, 99,57 % test | MIT | Hugging Face (0 descargas) |
| Checkpoints `nanda_1l` clasicos de grokking (p. ej. reproducciones de Nanda et al.) | ~226.000 | no disponible | Suma modular, mod 113 | MIT en la mayoria de repos | Repositorios de investigacion |
| Otros checkpoints del propio proyecto "faster-grokking" | 226.048 | no disponible | Suma modular, mod 113 | MIT | Hugging Face / GitHub |
| Modelos LLM pequenos (p. ej. de 100-200 M) | 100-200 M | 2K-8K | Lenguaje general | Variables | Amplia |

No disponible: comparacion cuantitativa con baselines de grokking de referencia, ya que la model card no incluye numero de pasos ni precision de otras configuraciones.

## Limitaciones y advertencias

- Alcance restringido: solo resuelve sumas modulo 113 con operandos en 0-112; no generaliza a otros modulos, operaciones ni a lenguaje natural.
- No apto para produccion: 0 descargas y 0 likes; es un artefacto experimental de investigacion.
- Sensibilidad al formato de entrada: los ejemplos indican un prompt especifico `a + b (mod 113) =`; no se documenta robustez ante variaciones.
- No hay informacion sobre sesgos (no aplica en sentido convencional, pero tampoco se analiza), riesgo de alucinacion fuera del dominio aritmetico, ni contexto maximo.
- Idiomas: no disponible; el modelo no procesa texto natural.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion; el autor no declara restricciones adicionales.
- Caveat de reproducibilidad: los resultados dependen de la semilla 101 y de hiperparametros concretos (lr=0,04, wd=0,25, RowClip c=4,0, PE5); no se han publicado varianzas entre semillas.
- No se documenta el dispositivo de entrenamiento, la memoria usada ni el numero de pasos totales, lo que dificulta la comparacion reproducible externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/fastgrok-s3-candA-go-muon-lr004-rowclip-nanda1l-p113
- Codigo del proyecto: https://github.com/BurnyCoder/faster-grokking-of-modular-addition-in-toy-transformer
- Paper, blog y demos: no disponibles en la informacion proporcionada.
