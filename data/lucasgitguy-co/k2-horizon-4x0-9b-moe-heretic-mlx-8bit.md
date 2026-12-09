# Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic-MLX-8bit

## Resumen

K2-Horizon-4x0.9B-MoE-heretic-MLX-8bit es una cuantizacion en 8 bits para el framework MLX de Apple del modelo base K2-Horizon-4x0.9B-MoE-heretic, un transformer con arquitectura de mezcla de expertos (MoE) de aproximadamente 3.060 millones de parametros totales distribuidos en cuatro expertos de unos 0,9 mil millones cada uno. Lo publica el usuario Lucasgitguy-co y esta pensado para ejecutarse de forma nativa en hardware Apple Silicon mediante la libreria mlx-lm, no en GPUs NVIDIA ni en entornos CUDA convencionales.

El modelo base incorpora el sufijo "heretic", que en la practica de la comunidad open source suele indicar un ajuste fino orientado a reducir el rechazo excesivo (abliteracion o decensura) respecto al modelo original, aunque la model card disponible no detalla ese proceso. La relevancia de esta ficha concreta es que ofrece una version cuantizada a 8 bits con una divergencia KL muy baja respecto al modelo en BF16 (0,0025 de KLD medio), lo que la convierte en una opcion practica para desplegar el modelo en Macs con 16 GB de memoria unificada sin perder apenas fidelidad.

La model card es escueta y se centra en el proceso de cuantizacion y en los resultados de fidelidad, no en las capacidades del modelo. No se documentan idiomas soportados, datos de entrenamiento ni benchmarks de tareas estandar, por lo que muchos apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), implementacion propia `k2_horizon_mlx.py` para MLX |
| Parametros totales | 3.060.266.496 (aprox. 3,06 mil millones) |
| Parametros activos | no disponible (cuatro expertos de aprox. 0,9 mil millones cada uno; el numero de expertos activos por token no se especifica) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (esta version); el ecosistema incluye tambien MLX 4 bits, OpenVINO int8/int4 y GGUF Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, requiere `--trust-remote-code`) |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos de cuatro expertos de aproximadamente 0,9 mil millones de parametros cada uno, segun se deduce del nombre y del recuento total de parametros. La implementacion para MLX no esta integrada en mlx-lm de serie: el repositorio incluye un fichero `k2_horizon_mlx.py` referenciado desde `config.json` mediante el campo `model_file`, lo que obliga a usar `--trust-remote-code` al cargarlo. Esta es una advertencia importante: aplicaciones que no pasan ese flag, como el motor MLX de LM Studio, no podran cargar el repositorio, y el autor recomienda usar la version GGUF en esos casos.

La cuantizacion se realizo con `mlx_lm.convert` mediante la herramienta lvw-calibrate. La model card documenta el proceso de calibracion y evaluacion: se midio la divergencia KL respecto al modelo en BF16 sobre un conjunto de texto reservado (`calibration/heldout.txt`), con 32 fragmentos de 512 tokens y puntuando la segunda mitad de cada uno (8.160 tokens), siguiendo la metodologia de llama-perplexity. No se aportan datos sobre el corpus de entrenamiento del modelo base, el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva, segun el ejemplo de la model card (respuesta a "What is the capital of France?").
- Razonamiento basico encadenado: el ejemplo de smoke test muestra que el modelo genera un razonamiento interno antes de responder, aunque en la prueba greedy de 16 tokens no llega a completar la respuesta.
- Capacidad multilingue: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Vision, audio u otras modalidades: no disponible.
- Modo thinking explicito: no disponible.

## Casos de uso

- Prototipado local en Mac: gracias a su tamano (3,3 GB en el repositorio) y a su ejecucion nativa en MLX, permite probar un modelo MoE en un Apple M4 con 16 GB de memoria unificada sin depender de la nube.
- Generacion de texto en aplicaciones de escritorio para macOS: la integracion con mlx-lm permite incrustar el modelo en utilidades nativas de Apple Silicon con una latencia de unos 79 tokens por segundo en un M4, adecuada para autocompletado y redaccion asistida.
- Experimentacion con arquitecturas MoE: al incluir la implementacion `k2_horizon_mlx.py`, sirve como referencia para estudiar como se porta un MoE a MLX y como se cuantiza con calibracion.
- Evaluacion de tecnicas de cuantizacion: el repositorio documenta KLD, percentil 99 y acuerdo top-1 frente al modelo BF16, lo que lo hace util como caso de estudio para comparar 8 bits, 4 bits, OpenVINO y GGUF.
- Fine-tuning sobre el modelo base: la carpeta `training/` del repositorio explica como se entreno el modelo y como ajustarlo, de modo que esta version cuantizada puede servir para validar rapidamente el comportamiento antes de entrenar.
- Investigacion sobre modelos "heretic": para quienes estudian el efecto de la decensura o abliteracion en modelos pequenos, esta version permite reproducir el comportamiento del modelo base en hardware Apple con alta fidelidad (97,4 % de acuerdo top-1).

## Benchmarks y rendimiento

La model card incluye una tabla de fidelidad de cuantizacion (divergencia KL respecto al modelo BF16) y velocidad medida en un Apple M4 con 16 GB. No se publican resultados de tareas estandar como MMLU, HumanEval o GSM8K.

| Variante | KLD medio | Percentil 99 | Mismo token top-1 | tok/s |
|---|---:|---:|---:|---:|
| MLX 8 bits (este repo) | 0,0025 | 0,015 | 97,4 % | 79,4 |
| MLX 4 bits | 0,1599 | 0,933 | 81,4 % | 132,8 |
| OpenVINO int8 (CPU) | 0,0059 | 0,029 | 95,4 % | 4,4 |
| OpenVINO int4 (CPU) | 0,1037 | 0,701 | 84,8 % | 4,4 |

Como referencia adicional, la tabla GGUF del mismo autor, medida sobre el mismo texto con llama.cpp, reporta Q4_K_M con KLD de 0,0989 en modo plano y 0,0214 en modo dinamico. El smoke test de la model card indica un acuerdo top-1 del 95,5 % con el modelo en transformers fp32 sobre 22 posiciones.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 3,3 GB, por lo que la inferencia en 8 bits requiere del orden de 3 a 4 GB de memoria unificada, mas el espacio para el contexto y el runtime de MLX.
- Hardware recomendado: Apple Silicon (probado en un Apple M4 con 16 GB). No esta pensado para GPUs NVIDIA; para CUDA conviene usar la version GGUF o el modelo base en transformers.
- Cabe en GPUs de consumo: si, en el sentido de que cabe en cualquier Mac con 16 GB o mas de memoria unificada; en GPUs dedicadas habria que recurrir a otras variantes del modelo.
- Opciones de despliegue: mlx-lm con `--trust-remote-code` (obligatorio); LM Studio no puede cargarlo por su motor MLX y el autor recomienda la version GGUF en ese caso.
- Latencia y throughput: 79,4 tokens por segundo en generacion greedy de 128 tokens sobre un M4 con 16 GB (MLX en GPU). La variante MLX 4 bits alcanza 132,8 tok/s a costa de mucha mas perdida de fidelidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| K2-Horizon-4x0.9B-MoE-heretic-MLX-8bit (este) | 3,06 mil millones (MoE, 4 expertos) | no disponible | MLX 8 bits, Apple Silicon | Apache 2.0 | KLD 0,0025, 79,4 tok/s en M4 |
| K2-Horizon-4x0.9B-MoE-heretic-MLX-4bit | 3,06 mil millones (MoE) | no disponible | MLX 4 bits | Apache 2.0 | KLD 0,1599, 132,8 tok/s; mas rapido pero menos fiel |
| K2-Horizon-4x0.9B-MoE-heretic-GGUF | 3,06 mil millones (MoE) | no disponible | GGUF (llama.cpp) | Apache 2.0 | Q4_K_M con KLD 0,0989 plano y 0,0214 dinamico; compatible con LM Studio y llama.cpp |
| K2-Horizon-4x0.9B-MoE-heretic (BF16) | 3,06 mil millones (MoE) | no disponible | transformers / safetensors | Apache 2.0 | Referencia de fidelidad; requiere mas memoria |

No se dispone de comparaciones con modelos de otros autores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere `--trust-remote-code`: la arquitectura se carga mediante codigo Python propio (`k2_horizon_mlx.py`), lo que implica ejecutar codigo del autor y no es compatible con motores que no permiten ese flag.
- Solo funciona en el ecosistema MLX (Apple Silicon); no es portable a CUDA, ROCm ni CPU convencional sin conversion.
- El sufijo "heretic" sugiere un ajuste para reducir rechazos, lo que puede aumentar la probabilidad de respuestas inapropiadas o de contenido no filtrado; conviene evaluarlo antes de usarlo en produccion.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de veracidad ni de sesgos.
- Idiomas soportados no documentados; no hay garantia de calidad fuera del ingles.
- Longitud de contexto no disponible, lo que impide planificar casos de uso con ventanas largas.
- El smoke test incluido muestra una respuesta truncada e incompleta a una pregunta simple, lo que sugiere que el modelo base puede tener un comportamiento de razonamiento poco pulido.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de un modelo "heretic" conviene revisar las condiciones del modelo base y las implicaciones legales de su ajuste.
- No hay resultados de benchmarks de tareas estandar, por lo que no se puede comparar su calidad con modelos de tamano similar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic-MLX-8bit
- Modelo base: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic
- Version GGUF: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic-GGUF
- Herramienta de calibracion lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
- Script de evaluacion KLD: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
