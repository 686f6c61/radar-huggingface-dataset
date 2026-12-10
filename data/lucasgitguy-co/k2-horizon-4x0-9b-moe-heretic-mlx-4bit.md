# Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic-MLX-4bit

## Resumen

K2-Horizon-4x0.9B-MoE-heretic-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo K2-Horizon-4x0.9B-MoE-heretic, un transformer con arquitectura de mezcla de expertos (MoE) de aproximadamente 3.060 millones de parametros totales distribuidos en cuatro expertos de unos 0,9B cada uno. Lo publica el usuario Lucasgitguy-co y esta pensado para ejecutarse en hardware Apple Silicon mediante la libreria MLX, no en GPUs NVIDIA ni en entornos CUDA.

El modelo base incorpora el sufijo "heretic", que en la practica de la comunidad open source suele asociarse a variantes con el alineamiento de seguridad relajado o ablacionado, aunque la model card no detalla el procedimiento concreto. La cuantizacion se ha generado con `mlx_lm.convert` y la herramienta lvw-calibrate, y el repositorio incluye un archivo de arquitectura propio (`k2_horizon_mlx.py`) porque mlx-lm no tiene soporte nativo para la arquitectura `k2_horizon`, lo que obliga a usar `--trust-remote-code`.

Su relevancia es acotada pero concreta: permite probar un MoE pequeno en un Mac con 16 GB de memoria unificada a velocidades de decodificacion de unos 132 tokens por segundo, con una divergencia KL media de 0,1599 respecto al modelo en BF16. No es un modelo de proposito general para produccion en servidores, sino una pieza de experimentacion local en el ecosistema Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (4 expertos), implementacion `k2_horizon` en MLX |
| Parametros totales | 3.060.266.496 (aproximadamente 3,06B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); existen variantes 8-bit MLX, GGUF Q4_K_M y OpenVINO int8/int4 del mismo modelo base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con `k2_horizon_mlx.py` referenciado desde `config.json` |
| Tamano del repositorio | 1,7 GB |
| Libreria | mlx |
| Modelo base | Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic |
| Descargas | 35 |
| Fecha de creacion | 2026-12-06 |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de mezcla de expertos de cuatro vias, con aproximadamente 0,9B de parametros por experto y 3,06B en total. No se especifica en la informacion disponible cuantos parametros se activan por token, ni el numero de capas, dimensiones ocultas o mecanismo de enrutamiento. La implementacion para MLX se distribuye como codigo Python dentro del repositorio (`k2_horizon_mlx.py`), lo que implica que el modelo no es cargable por herramientas que no acepten codigo remoto.

Respecto al entrenamiento, la model card remite a la carpeta `training/` del repositorio para explicar como se entreno el modelo y como ajustarlo, pero no se incluyen en la informacion proporcionada el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. El proceso de cuantizacion si esta documentado: se uso `mlx_lm.convert` con la herramienta lvw-calibrate, y se evaluo la perdida frente al modelo BF16 (commit `0e07c21`) sobre el conjunto `calibration/heldout.txt` con 32 fragmentos de 512 tokens, puntuando la segunda mitad de cada uno (8.160 tokens evaluados).

## Capacidades

- Generacion de texto autoregresiva en el ecosistema MLX, con decodificacion greedy y muestreo estandar de mlx-lm.
- Razonamiento basico y respuesta a preguntas simples: la prueba de humo documentada responde a "cual es la capital de Francia" aunque con una salida que refleja el formato de prompt interno del modelo.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Vision, audio o modo thinking: no disponible.
- Ejecucion en CPU y GPU de Apple Silicon a traves de MLX.

## Casos de uso

- Experimentacion local en Mac: el modelo cabe en un Mac con 16 GB de memoria unificada y decodifica a unos 132,8 tokens por segundo en un M4, lo que lo hace util para probar tecnicas de cuantizacion y arquitecturas MoE sin infraestructura de servidor.
- Evaluacion de cuantizaciones: sirve como referencia practica para comparar el impacto de 4 bits frente a 8 bits (KLD 0,1599 frente a 0,0025) en un modelo MoE pequeno, replicando la metodologia de llama-perplexity.
- Prototipado de pipelines MLX: util para validar integraciones con mlx-lm antes de pasar a modelos mayores, dado que el codigo de arquitectura es editable y esta incluido en el repo.
- Investigacion sobre alineamiento y variantes "heretic": permite estudiar el comportamiento de un modelo con el alineamiento presumiblemente relajado en un entorno controlado y local.
- Generacion de texto de baja latencia en dispositivos Apple: con 132,8 tok/s en un M4, es adecuado para tareas interactivas de texto corto donde no se requiere maxima calidad.
- Pruebas de compatibilidad de herramientas: sirve para verificar que aplicaciones aceptan `--trust-remote-code` y cargan arquitecturas personalizadas; la propia model card advierte que LM Studio no lo hara y remite a la version GGUF.
- Fine-tuning experimental: la carpeta `training/` del repositorio documenta como ajustar el modelo, lo que permite adaptarlo a dominios concretos en hardware Apple.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos el 2026-12-08 sobre el texto retenido de `calibration/heldout.txt` (8.160 tokens puntuados), con velocidad medida en un Apple M4 de 16 GB generando 128 tokens en modo greedy:

| Variante | KLD media | Percentil 99 | Mismo token top-1 | tok/s |
|---|---:|---:|---:|---:|
| MLX 8bit | 0,0025 | 0,015 | 97,4% | 79,4 |
| MLX 4bit (este repo) | 0,1599 | 0,933 | 81,4% | 132,8 |
| OpenVINO int8 (CPU) | 0,0059 | 0,029 | 95,4% | 4,4 |
| OpenVINO int4 (CPU) | 0,1037 | 0,701 | 84,8% | 4,4 |

Para comparar, la tabla GGUF del mismo modelo base medida con llama.cpp sobre el mismo texto reporta Q4_K_M con KLD 0,0989 en modo plano y 0,0214 en modo dinamico. La prueba de humo indica una coincidencia top-1 del 90,9% con el modelo en transformers fp32 sobre 22 posiciones.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: el repositorio ocupa 1,7 GB en disco; en ejecucion, un Mac con 16 GB de memoria unificada es suficiente segun la propia model card.
- Hardware validado: Apple M4 con 16 GB, con MLX ejecutandose sobre la GPU del SoC.
- GPU NVIDIA: no soportadas por esta version; MLX esta disenado para Apple Silicon. Para CUDA habria que usar la version GGUF con llama.cpp o la version OpenVINO en CPU.
- Opciones de despliegue: mlx-lm con `--trust-remote-code` (obligatorio por la arquitectura personalizada). LM Studio no puede cargar este repositorio porque su motor MLX no pasa esa opcion; en su lugar debe usarse la version GGUF.
- Throughput medido: 132,8 tok/s en un M4 de 16 GB (128 tokens, greedy). La variante 8-bit rinde 79,4 tok/s, y las variantes OpenVINO en CPU rinden 4,4 tok/s.
- Latencia: no disponible de forma desagregada; el dato de throughput permite estimar tiempos de generacion para secuencias cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD (4-bit) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K2-Horizon-4x0.9B-MoE-heretic MLX 4bit | 3,06B (MoE 4x0,9B) | no disponible | 0,1599 | Apache 2.0 | MLX, solo Apple Silicon |
| K2-Horizon-4x0.9B-MoE-heretic MLX 8bit | 3,06B (MoE 4x0,9B) | no disponible | 0,0025 | Apache 2.0 | MLX, solo Apple Silicon |
| K2-Horizon-4x0.9B-MoE-heretic GGUF Q4_K_M | 3,06B (MoE 4x0,9B) | no disponible | 0,0989 (0,0214 dinamico) | Apache 2.0 | llama.cpp, multiplataforma |
| K2-Horizon-4x0.9B-MoE-heretic OpenVINO int4 | 3,06B (MoE 4x0,9B) | no disponible | 0,1037 | Apache 2.0 | CPU via OpenVINO |

No se dispone de datos de benchmarks estandar que permitan comparar con modelos de otros autores de tamano similar (por ejemplo, variantes MoE pequenas de la familia Qwen o Phi); esa comparacion no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad notable frente al modelo BF16: KLD media de 0,1599 y percentil 99 de 0,933, con solo un 81,4% de coincidencia en el token top-1. La cuantizacion 4-bit de este repositorio degrada bastante mas que la 8-bit o que el GGUF dinamico.
- El modelo base lleva el sufijo "heretic", lo que sugiere un alineamiento de seguridad relajado o ablacionado; no se detalla el procedimiento y debe asumirse un mayor riesgo de contenido inapropiado o de respuestas sin filtros.
- Riesgo de alucinacion: la prueba de humo muestra una respuesta que repite el prompt interno en lugar de contestar directamente, lo que indica un comportamiento de chat poco pulido.
- Requiere `--trust-remote-code` porque incluye codigo Python propio (`k2_horizon_mlx.py`); ejecutarlo implica confiar en el codigo del autor del repositorio.
- Incompatible con LM Studio y con cualquier motor MLX que no acepte codigo remoto; en esos casos hay que usar la version GGUF.
- Solo funciona en Apple Silicon; no hay soporte CUDA ni ROCm para esta variante.
- Idiomas soportados no documentados; no hay garantia de calidad en castellano ni en otros idiomas distintos del ingles.
- Longitud de contexto no documentada, lo que impide planificar casos de uso con ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre el entrenamiento y el origen de los datos impide verificar el cumplimiento de derechos de autor del corpus.
- Modelo con muy poca traccion (35 descargas, 0 likes) y sin validacion externa; no se recomienda para produccion sin evaluacion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic-MLX-4bit
- Modelo base: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic
- Version GGUF: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic-GGUF
- Herramienta de calibracion lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
- Script de evaluacion lm_kld.py: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Repositorio MLX: no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
