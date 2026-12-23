# Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic-MLX-8bit

## Resumen

K2-Horizon-4x0.9B-MoE-heretic-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo K2-Horizon-4x0.9B-MoE-heretic, un modelo de lenguaje de arquitectura MoE (mixture of experts) con 4 expertos y aproximadamente 0,9B de parametros por experto, publicado por el usuario Lucasgitguy-co. La version cuantizada se ha generado con `mlx_lm.convert` mediante la herramienta lvw-calibrate y esta pensada para ejecutarse en hardware Apple Silicon a traves del framework MLX.

El modelo base es una variante "heretic" (posiblemente un fine-tune sin las capas de rechazo habituales) orientada a generacion de texto y conversacion, con soporte para ingles y chino. Esta version 8-bit mantiene una fidelidad muy alta respecto al modelo original en BF16 (KLD medio de 0,0025 y 97,4% de coincidencia en el token mas probable) mientras ofrece un rendimiento de 79,4 tokens por segundo en un Apple M4 con 16 GB de RAM.

Su relevancia radica en que permite ejecutar un modelo MoE de ~3,6B parametros totales en un portatil Apple Silicon con 16 GB de memoria unificada, con una perdida de calidad minima frente al BF16 y una velocidad muy superior a alternativas en CPU como OpenVINO int8 (4,4 tok/s).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con 4 expertos, implementada via `k2_horizon_mlx.py` (requiere `--trust-remote-code`) |
| Parametros totales | No disponible de forma verificada (el nombre sugiere 4x0,9B, es decir, ~3,6B, pero el recuento no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit MLX (esta version); el modelo base dispone de variantes MLX 4-bit, OpenVINO int8/int4 y GGUF Q4_K_M |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Libreria | mlx (mlx-lm) |
| Tamano del repo | 3,3 GB |
| Modelo base | Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic |
| Pipeline | text-generation |
| Descargas / likes | 82 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) con 4 expertos y una dimension aproximada de 0,9B parametros por experto, segun indica el nombre del repositorio. La implementacion para MLX se distribuye como un archivo Python (`k2_horizon_mlx.py`) referenciado desde `config.json` mediante el campo `model_file`, ya que mlx-lm no incluye soporte nativo para la arquitectura `k2_horizon`. Esto obliga a usar `--trust-remote-code` al cargar el modelo.

La cuantizacion a 8 bits se ha realizado con `mlx_lm.convert` y la herramienta lvw-calibrate, que incluye un conjunto de calibracion y un conjunto de validacion (`calibration/heldout.txt`). El repositorio tambien contiene una carpeta `training/` que documenta como se entreno el modelo base y como hacer fine-tuning. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El sufijo "heretic" sugiere que el modelo base ha sido modificado para eliminar o reducir comportamientos de rechazo, aunque la model card no lo detalla.

## Capacidades

- Generacion de texto en ingles y chino.
- Modo conversacional (pipeline `text-generation`, tag `conversational`).
- Ejecucion local en Apple Silicon mediante MLX, con inferencia en GPU.
- Compatible con el ecosistema mlx-lm (`mlx_lm.generate`).
- No se documentan capacidades de vision, audio, tool calling, agentes ni modo de razonamiento extendido.
- El smoke test incluido muestra que el modelo tiende a verbalizar su razonamiento interno ("The user asks: ... We need to..."), lo que puede requerir ajuste de prompt para uso conversacional limpio.

## Casos de uso

- Prototipado local en Mac: desarrolladores que quieran probar un modelo MoE de ~3,6B parametros en un Apple M4 con 16 GB sin depender de la nube, usando `mlx_lm.generate` con `--trust-remote-code`.
- Generacion de texto en aplicaciones de escritorio para macOS: integracion en apps nativas que usen MLX como backend de inferencia local, con 79,4 tok/s en M4.
- Chat conversacional offline: el modelo soporta el pipeline conversacional en ingles y chino, adecuado para asistentes locales sin conexion.
- Experimentacion con fine-tuning: el repositorio incluye la carpeta `training/` con instrucciones para adaptar el modelo a dominios concretos.
- Evaluacion de cuantizaciones: util como caso de estudio para comparar fidelidad y velocidad entre MLX 8-bit, MLX 4-bit, OpenVINO y GGUF sobre el mismo modelo base.
- Investigacion sobre modelos "heretic": permite estudiar el comportamiento de variantes sin capas de rechazo en entornos controlados y locales.
- Benchmarking de hardware Apple Silicon: el modelo sirve como referencia reproducible (script `lm_kld.py`) para medir KLD y throughput en distintos chips.

## Benchmarks y rendimiento

La model card incluye una tabla de fidelidad frente al modelo BF16 (commit `0e07c21`, ejecutado en PyTorch) sobre 32 chunks de 512 tokens del conjunto `calibration/heldout.txt` (8.160 tokens evaluados). La velocidad se mide con 128 tokens nuevos, decodificacion greedy, en un Apple M4 con 16 GB (MLX en GPU, OpenVINO en CPU).

| Variante | KLD medio | Percentil 99 | Coincidencia top token | tok/s |
|---|---:|---:|---:|---:|
| MLX 8-bit (este repo) | 0,0025 | 0,015 | 97,4% | 79,4 |
| MLX 4-bit | 0,1599 | 0,933 | 81,4% | 132,8 |
| OpenVINO int8 (CPU) | 0,0059 | 0,029 | 95,4% | 4,4 |
| OpenVINO int4 (CPU) | 0,1037 | 0,701 | 84,8% | 4,4 |

Como referencia, la tabla GGUF del modelo base (medida con llama.cpp sobre el mismo texto) reporta Q4_K_M con KLD 0,0989 en modo plano y 0,0214 en modo dinamico.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 3,3 GB en disco; en Apple Silicon la memoria unificada necesaria ronda esos 3,3 GB mas el overhead de MLX, por lo que cabe holgadamente en un Mac con 16 GB.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con MLX. No es compatible con CUDA sin conversion previa a otro formato.
- Cabe en GPU consumer: si, en cualquier Mac con al menos 8 GB de memoria unificada, aunque el rendimiento medido (79,4 tok/s) corresponde a un M4 con 16 GB.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate` con `--trust-remote-code`), integracion en apps MLX nativas. LM Studio no puede cargar este repo porque su motor MLX no pasa `--trust-remote-code`; en ese caso debe usarse la version GGUF.
- Latencia y throughput: 79,4 tok/s en Apple M4 con 16 GB (128 tokens nuevos, greedy). La variante MLX 4-bit alcanza 132,8 tok/s a costa de una fidelidad mucho menor (KLD 0,1599).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K2-Horizon-4x0.9B-MoE-heretic MLX 8-bit (este) | ~3,6B (4x0,9B, no verificado) | No disponible | KLD 0,0025; 79,4 tok/s en M4 | Apache 2.0 | MLX (safetensors) |
| K2-Horizon-4x0.9B-MoE-heretic MLX 4-bit | ~3,6B (no verificado) | No disponible | KLD 0,1599; 132,8 tok/s en M4 | Apache 2.0 | MLX |
| K2-Horizon-4x0.9B-MoE-heretic GGUF Q4_K_M | ~3,6B (no verificado) | No disponible | KLD 0,0989 plano / 0,0214 dinamico | Apache 2.0 | GGUF (llama.cpp, LM Studio) |
| K2-Horizon-4x0.9B-MoE-heretic OpenVINO int8 | ~3,6B (no verificado) | No disponible | KLD 0,0059; 4,4 tok/s en CPU | Apache 2.0 | OpenVINO (CPU) |

No se dispone de datos para comparar con modelos de otras familias (por ejemplo, Qwen o Llama de tamano similar) en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere `--trust-remote-code`: la arquitectura `k2_horizon` no esta integrada en mlx-lm y se carga mediante codigo Python externo (`k2_horizon_mlx.py`). Esto implica ejecutar codigo del autor del repositorio, con el riesgo de seguridad asociado.
- Incompatible con LM Studio en su motor MLX; hay que usar la version GGUF en ese caso.
- Solo soporta ingles y chino; no hay datos sobre otros idiomas.
- El modelo tiende a exponer su razonamiento interno en la salida (se observa en el smoke test), lo que puede degradar la calidad conversacional si no se ajusta el prompt.
- El sufijo "heretic" indica que el modelo base ha sido modificado para reducir rechazos; esto puede aumentar el riesgo de generar contenido inapropiado o no alineado con politicas de seguridad.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- El recuento de parametros no esta verificado; el tamano real de pesos y los requisitos exactos de memoria deben confirmarse en el modelo base.
- Longitud de contexto no documentada, lo que limita el diseno de aplicaciones que dependan de ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero el codigo de arquitectura incluido en el repo debe revisarse antes de desplegarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic-MLX-8bit
- Modelo base: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic
- Version GGUF: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic-GGUF
- Herramienta de calibracion (lvw-calibrate): https://github.com/Gitguy268/lvw-calibrate
- Script de benchmark KLD: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
