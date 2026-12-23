# Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic-MLX-4bit

## Resumen

K2-Horizon-4x0.9B-MoE-heretic-MLX-4bit es una cuantizacion en 4 bits en formato MLX del modelo K2-Horizon-4x0.9B-MoE-heretic, un modelo de lenguaje de arquitectura MoE (mixture of experts) con cuatro expertos y aproximadamente 0,9 mil millones de parametros por experto segun su denominacion. Lo publica el usuario Lucasgitguy-co en Hugging Face y esta pensado para ejecutarse en hardware Apple Silicon mediante la libreria MLX.

La relevancia de esta version radica en que permite desplegar un modelo MoE en equipos de consumo con GPU integrada de Apple, reduciendo el peso del repositorio a 1,7 GB. La cuantizacion se ha realizado con `mlx_lm.convert` y el conjunto de herramientas lvw-calibrate, e incluye una evaluacion de divergencia KL frente al modelo BF16 original y mediciones de velocidad en un Apple M4 de 16 GB.

Es un modelo de generacion de texto conversacional con soporte declarado para ingles y chino, licencia Apache 2.0 y una implementacion de arquitectura personalizada (`k2_horizon_mlx.py`) que requiere `--trust-remote-code`, lo que condiciona su integracion en segun que entornos de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con 4 expertos, implementacion personalizada `k2_horizon_mlx.py` para MLX |
| Parametros totales | No disponible de forma verificada (la denominacion indica 4x0,9B; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX); el modelo base dispone tambien de variantes MLX 8-bit, GGUF y OpenVINO int8/int4 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`) |
| Tamano del repositorio | 1,7 GB |
| Modelo base | Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) con cuatro expertos, segun indica el nombre del repositorio. La implementacion para MLX se distribuye como un fichero Python externo (`k2_horizon_mlx.py`) referenciado desde `config.json` mediante el campo `model_file`, porque `mlx-lm` no incluye soporte nativo para la arquitectura `k2_horizon`. Por ese motivo es obligatorio pasar `--trust-remote-code` al cargar el modelo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La cuantizacion a 4 bits se realizo con `mlx_lm.convert` y la herramienta lvw-calibrate. El repositorio incluye directorios `calibration/` (conjunto de calibracion, conjunto held-out, resultados y comandos para los cuantizados GGUF dinamicos) y `training/` (explicacion del entrenamiento y guia de fine-tuning). El sufijo "heretic" del nombre sugiere una variante con ajustes de alineacion o rechazo reducido, pero no se documenta en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento multi-turno basico (el smoke test muestra una respuesta parcial a una pregunta factual).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento extendido (etiquetas think), vision ni audio.
- Capacidad multilingue limitada a los idiomas declarados (en, zh).

## Casos de uso

- Prototipado local en Apple Silicon: ejecutar el modelo con `mlx_lm.generate` en un Mac con chip M-series permite experimentar con un MoE cuantizado a 4 bits sin GPU dedicada, con un throughput medido de 132,8 tokens por segundo en un M4 de 16 GB.
- Asistentes conversacionales ligeros en aplicaciones de escritorio macOS: al integrarse mediante MLX, puede embeberse en apps nativas que aprovechen la GPU unificada, siempre que la aplicacion pase `--trust-remote-code` al cargador.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye datos de divergencia KL frente al BF16 y comparativas con GGUF y OpenVINO, lo que lo convierte en un caso practico para estudiar el impacto de 4 bits en modelos MoE pequenos.
- Generacion de texto en ingles y chino para tareas de resumen o completado en entornos con recursos limitados, aprovechando el reducido tamano del repositorio (1,7 GB).
- Fine-tuning experimental: el directorio `training/` documenta como reentrenar el modelo, util para adaptarlo a dominios concretos partiendo de esta variante cuantizada o del modelo base.
- Benchmarking de infraestructura de inferencia: sirve como carga de prueba para comparar MLX, llama.cpp (GGUF) y OpenVINO en el mismo texto held-out, con metricas de KLD y velocidad ya publicadas.

## Benchmarks y rendimiento

Evaluacion de divergencia KL frente al modelo BF16 (commit `0e07c21`, ejecutado en PyTorch) sobre el texto held-out de `calibration/heldout.txt`: 32 fragmentos de 512 tokens, puntuando la segunda mitad de cada uno (8.160 tokens). Menor es mejor. "Same top token" indica la frecuencia con la que el token mas probable de la variante coincide con el del BF16. Velocidad medida con 128 tokens nuevos, decodificacion greedy, en Apple M4 con 16 GB (MLX en GPU, OpenVINO en CPU), el 2026-12-08.

| Variante | KLD media | Percentil 99 | Same top token | tok/s |
|---|---:|---:|---:|---:|
| MLX 8bit | 0,0025 | 0,015 | 97,4% | 79,4 |
| MLX 4bit (este repo) | 0,1599 | 0,933 | 81,4% | 132,8 |
| OpenVINO int8 (CPU) | 0,0059 | 0,029 | 95,4% | 4,4 |
| OpenVINO int4 (CPU) | 0,1037 | 0,701 | 84,8% | 4,4 |

Como referencia, la tabla GGUF del mismo modelo base, medida sobre el mismo texto con llama.cpp: Q4_K_M obtiene una KLD de 0,0989 en modo plano y 0,0214 en modo dinamico. La concordancia top-1 con el modelo transformers en fp32 es de 0,909 en 22 posiciones (smoke test greedy).

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 1,7 GB en disco; en Apple Silicon la memoria unificada necesaria para cargar los pesos en 4 bits es del orden de 2 GB, mas overhead de contexto y runtime (estimacion a partir del tamano del repo, no publicada por el autor).
- GPU recomendadas: Apple Silicon (M-series); las mediciones se realizaron en un Apple M4 con 16 GB de memoria unificada.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente; no es un formato compatible con CUDA (MLX es exclusivo de Apple Silicon).
- Opciones de despliegue: `mlx_lm.generate` con `--trust-remote-code`; LM Studio no puede cargar este repo porque su motor MLX no pasa ese flag, por lo que el autor recomienda la version GGUF para ese caso.
- Latencia y throughput: 132,8 tokens por segundo en Apple M4 de 16 GB (128 tokens nuevos, greedy). Para comparar, la variante MLX 8-bit rinde 79,4 tok/s y las variantes OpenVINO en CPU, 4,4 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KLD vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K2-Horizon-4x0.9B-MoE-heretic MLX 4bit | 4x0,9B (MoE, no verificado) | No disponible | 0,1599 (media), 81,4% same top | Apache 2.0 | MLX, Apple Silicon |
| K2-Horizon-4x0.9B-MoE-heretic MLX 8bit | 4x0,9B (MoE, no verificado) | No disponible | 0,0025 (media), 97,4% same top | Apache 2.0 | MLX, Apple Silicon |
| K2-Horizon-4x0.9B-MoE-heretic GGUF Q4_K_M | 4x0,9B (MoE, no verificado) | No disponible | 0,0989 plano / 0,0214 dinamico | Apache 2.0 | llama.cpp |
| K2-Horizon-4x0.9B-MoE-heretic OpenVINO int4 | 4x0,9B (MoE, no verificado) | No disponible | 0,1037 (media), 84,8% same top | Apache 2.0 | CPU via OpenVINO |

No se dispone de datos para comparar con modelos de otras familias de tamano similar; la comparativa se limita a las variantes de cuantizacion del mismo modelo base.

## Limitaciones y advertencias

- La cuantizacion a 4 bits degrada notablemente la fidelidad respecto al BF16: KLD media de 0,1599 frente a 0,0025 en 8 bits, y solo un 81,4% de coincidencia en el token mas probable. El percentil 99 de KLD (0,933) indica colas de error considerables.
- El smoke test muestra una respuesta incompleta y con fuga del razonamiento interno ("The user asks... We need to"), lo que sugiere problemas de formato conversacional o de plantilla de chat en esta variante.
- Requiere `--trust-remote-code` por la implementacion personalizada de la arquitectura, lo que implica ejecutar codigo no auditado del repositorio.
- No es compatible con LM Studio en su motor MLX; para ese entorno hay que usar la version GGUF.
- Solo soporta ingles y chino segun la model card; el rendimiento en castellano no esta documentado.
- No se documentan capacidades de tool calling, agentes ni contexto largo; la longitud de contexto es desconocida.
- El sufijo "heretic" sugiere posibles ajustes de alineacion reducida, sin documentacion que lo confirme; conviene evaluar el comportamiento en dominios sensibles antes de usarlo en produccion.
- El recuento de parametros no esta verificado y no debe inferirse el tamano real a partir del nombre del repositorio.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el codigo de arquitectura incluido deben revisarse por separado.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic-MLX-4bit
- Modelo base: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic
- Version GGUF: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic-GGUF
- Herramienta de calibracion lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
- Script de benchmark lm_kld.py: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
