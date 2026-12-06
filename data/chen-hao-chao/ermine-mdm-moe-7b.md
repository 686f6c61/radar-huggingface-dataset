# chen-hao-chao/ermine-mdm-moe-7b

## Resumen

Ermine MDM-MoE 7B es un checkpoint intermedio de un modelo de lenguaje de difusion enmascarada (masked diffusion model, MDM) con arquitectura transformer de tipo OLMoE y capa MLP de mezcla de expertos. Lo desarrolla chen-hao-chao y se publica en Hugging Face bajo licencia Apache-2.0. El modelo no es un producto final: se trata de una instantanea del entrenamiento en el paso 41.000 de 1.446.059 previstos, liberada para que otros investigadores puedan evaluarla o continuar el entrenamiento desde ese punto.

La propuesta tecnica combina dos ideas: un objetivo de difusion enmascarada (en lugar de la prediccion autorregresiva del siguiente token) y un MoE con un numero de expertos activos que depende de la tasa de enmascaramiento t, un esquema denominado Ermine. Con 19.900 millones de parametros totales y entre 4.300 y 10.800 millones de parametros activos segun el top-k, el checkpoint ha visto unos 172.000 millones de tokens de los 6,07 billones planificados, es decir, en torno al 2,8 % del total.

Es relevante ahora por su caracter abierto y reproducible: incluye el estado completo de entrenamiento (pesos, estado de AdamW, estado del trainer con posicion de datos y RNG) y el codigo necesario para reanudar la ejecucion. No esta ajustado para instrucciones ni para seguridad, y su uso previsto es la investigacion en modelos de difusion para lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo OLMoE con atencion bidireccional, RoPE y MoE sin descarte (dropless) |
| Parametros totales | 19,9B (0,41B en embeddings) |
| Parametros activos | 4,3B / 6,5B / 8,6B / 10,8B con top_k 1 / 2 / 3 / 4 (sin embeddings) |
| Longitud de contexto | 2048 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en bf16) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 (datos Dolma 3 bajo ODC-BY) |
| Formato de pesos | checkpoint distribuido de PyTorch (distcp, 2.048 archivos, ~223 GB) con estado del optimizador |

Otros datos: d_model 4096, 32 capas, 32 cabezas, 8 expertos con MLP de tamano oculto 5504, vocabulario 50.280 (`allenai/gpt-neox-olmo-dolma-v1_5`), token de mascara con id 50280, EOS 0, pad 1, entrenamiento en bf16 con precision mixta y FSDP.

## Arquitectura y entrenamiento

El modelo es un transformer bidireccional de 32 capas con atencion RoPE y sin weight tying. La capa MLP es un MoE con 8 expertos y enrutamiento dropless. La innovacion central es el esquema Ermine: el numero de expertos activos (top_k) depende de la tasa de enmascaramiento t, de modo que k = 1 para t < 0,24, k = 2 para t < 0,63, k = 3 para t < 0,89 y k = 4 por encima. Este reparto proviene de una resolucion de optimalidad de computo (compute-optimal solve) del propio autor. El objetivo de entrenamiento es difusion enmascarada con perdida MC-ELBO.

Los datos proceden de `allenai/dolma3_mix-6T` (revision `689a3ea2d8217e64d73a5058913fa43ad15e81aa`), dividido en 12 etapas estratificadas de unos 0,5 billones de tokens cada una. Este checkpoint solo ha visto parte de la etapa 1. Se reserva un archivo de la etapa 1 (`stage01/part3/part-87-00000.npy`) para validacion. El entrenamiento usa secuencias de 2048 tokens con batch global de 2048 secuencias (~4,2M tokens por paso), tasa de aprendizaje coseno con 2.000 pasos de calentamiento, partiendo de ~3,0e-4 en este paso y decayendo hasta 3e-5 en el paso 1.446.059. El checkpoint fue guardado en 128 GPU B200 (16 nodos) y puede cargarse con cualquier numero de GPU.

## Capacidades

- Generacion y modelado de texto en ingles mediante difusion enmascarada (relleno de tokens enmascarados), no mediante decodificacion autorregresiva clasica.
- Puntuacion de verosimilitud MC-ELBO con muestreo Monte Carlo, util para evaluacion zero-shot de opciones multiples.
- Razonamiento basico de sentido comun y conocimiento cientifico elemental (resultados parciales en HellaSwag, PIQA, SciQ y ARC-Easy).
- Capacidad de continuar el entrenamiento desde el estado guardado, con reanudacion exacta de orden de datos y planificador de tasa de aprendizaje.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion en modelos de difusion para lenguaje: el checkpoint permite estudiar el comportamiento de la difusion enmascarada en un modelo de escala 7B activos y comparar con objetivos autorregresivos.
- Continuacion del entrenamiento: al incluir pesos, estado de AdamW y estado del trainer, un equipo con recursos puede reanudar la ejecucion en el paso 41.001 con el mismo orden de datos y planificador.
- Estudio del enrutamiento MoE dependiente de t: el esquema Ermine con top_k variable segun la tasa de enmascaramiento permite analizar como se distribuye la carga entre expertos en funcion del ruido de enmascaramiento.
- Evaluacion de tecnicas de verosimilitud: el modelo sirve para comparar metodos de estimacion MC-ELBO (128 frente a 256 muestras) en tareas de opcion multiple.
- Reproducibilidad de pipelines de datos: la division estratificada de Dolma 3 en 12 etapas y la documentacion para reproducirla byte a byte son utiles para validar pipelines de preprocesado a gran escala.
- Analisis de eficiencia computacional: la variacion de parametros activos (4,3B a 10,8B) permite medir el coste real de inferencia y entrenamiento frente al rendimiento en tareas downstream.

## Benchmarks y rendimiento

Resultados en bucle en el paso 40.000 (1.000 pasos antes de este checkpoint), zero-shot con MC-ELBO y hasta 1.000 preguntas por tarea:

| Metrica | MC 128 | MC 256 |
|---|---|---|
| HellaSwag (precision normalizada por longitud) | 0,513 | 0,523 |
| PIQA (precision normalizada por longitud) | 0,649 | 0,675 |
| SciQ (precision) | 0,903 | 0,909 |
| ARC-Easy (precision) | 0,570 | 0,579 |

Validacion sobre el archivo reservado de Dolma 3 (262.144 secuencias): entropia cruzada 2,622, perplejidad 13,8.

No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, un modelo de 19,9B parametros en bf16 requiere en torno a 40 GB solo para pesos, mas el estado de activaciones y el coste del MoE; no se ha publicado una cifra oficial.
- GPU recomendadas: el checkpoint se entreno en 128 GPU B200 (16 nodos). Para evaluacion, el autor indica que puede cargarse con cualquier numero de GPU mediante `torchrun` y una tabla de asignacion de GPU.
- Cabe en GPU de consumo: no disponible; el formato de checkpoint distribuido (~223 GB con estado del optimizador) hace inviable su carga directa en GPU de consumo sin conversion previa.
- Opciones de despliegue: el autor proporciona scripts de evaluacion (`scripts/eval_mdm_downstream_sharded.py`) y carga en Python (`load_model`) desde el repositorio `ermine-clean`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Objetivo | Licencia | Estado |
|---|---|---|---|---|---|---|
| Ermine MDM-MoE 7B | 19,9B | 4,3B-10,8B (segun top_k) | 2048 | Difusion enmascarada (MC-ELBO) | Apache-2.0 | Checkpoint intermedio |
| OLMoE (referencia arquitectonica) | no disponible en la informacion | no disponible | no disponible | Autorregresivo | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio: ha visto aproximadamente el 2,8 % de los tokens planificados y esta lejos de estar completamente entrenado.
- No ha recibido ajuste por instrucciones ni ajuste de seguridad; se esperan errores factuales y comportamiento propio de texto web sin filtrar.
- Riesgo elevado de alucinacion y de respuestas incoherentes por el estado temprano del entrenamiento.
- Solo soporta ingles; no hay capacidades multilingues.
- Longitud de contexto limitada a 2048 tokens, insuficiente para muchas aplicaciones de produccion.
- El formato de pesos es un checkpoint distribuido de PyTorch de ~223 GB que incluye el estado del optimizador; la evaluacion requiere la descarga completa y el codigo de entrenamiento del autor (rama y commit especificos).
- La licencia de los pesos es Apache-2.0, pero los datos de entrenamiento (Dolma 3) estan bajo ODC-BY, con las condiciones que fije su dataset card.
- No apto para uso en produccion ni para aplicaciones sensibles sin un entrenamiento y ajuste adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chen-hao-chao/ermine-mdm-moe-7b
- Repositorio de codigo de entrenamiento: https://github.com/chen-hao-chao/ermine-clean (rama `feat/balanced-gpu-allocation`, commit `3ee75dae19b4da87ed1df4d4f9384cb89d18031b`)
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/dolma3_mix-6T
