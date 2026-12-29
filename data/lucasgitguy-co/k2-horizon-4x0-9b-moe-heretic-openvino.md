# Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic-OpenVINO

## Resumen
K2-Horizon-4x0.9B-MoE-heretic-OpenVINO es la version en formato OpenVINO IR del modelo Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic, una arquitectura Mixture of Experts de 4 expertos y 0,9B de parametros por experto. La conversion la realiza el propio autor, Lucasgitguy-co, mediante optimum-intel y compresion con NNCF (framework de cuantizacion de Intel), lo que permite ejecutar el modelo en CPU, GPU y NPU de Intel, asi como en CPU de Apple silicon.

El modelo resuelve el problema de desplegar un MoE de tamano reducido en hardware sin GPUs dedicadas, ofreciendo dos variantes comprimidas: int8 (2934 MiB) e int4 con AWQ y estimacion de escala calibrada sobre wikitext2 (1619 MiB). Es relevante ahora porque demuestra una ruta completa y reproducible de exportacion de un MoE no estandar a OpenVINO, con metricas de degradacion (KL divergence frente al BF16 original) publicadas y verificables.

El modelo base esta pensado para generacion de texto en ingles y chino, con licencia Apache 2.0, y el repo ocupa 4,8 GB en total. Su uso principal es la inferencia en entornos Intel y Apple donde no hay acceso a CUDA.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con router softmax top-k sobre expertos SwiGLU, equivalente a Mixtral en topologia |
| Parametros totales | 4 expertos x 0,9B (aproximadamente 3,6B; no se detalla el total exacto en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (pesos int8) e int4 (pesos int4 con NNCF AWQ + scale-estimation, calibracion wikitext2) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | OpenVINO IR (exportado con optimum-intel); el modelo base en safetensors/Transformers |

## Arquitectura y entrenamiento
El modelo es un transformer Mixture of Experts con router softmax top-k y expertos SwiGLU, con una topologia equivalente a Mixtral. La model card indica que optimum-intel no reconoce la arquitectura `k2_horizon`, por lo que la exportacion se realizo usando una copia de Mixtral con los mismos pesos bajo nombres de tensor de Mixtral; la diferencia maxima de logit frente al codigo original es de 0,00003, lo que confirma la equivalencia funcional.

No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. La model card remite a la carpeta `training/` del repositorio para explicar como se entreno y como hacer fine-tuning, pero esa informacion no esta incluida en los datos proporcionados. La cuantizacion se realizo con NNCF mediante la herramienta lvw-calibrate, con AWQ y estimacion de escala sobre wikitext2 para la variante int4.

## Capacidades
- Generacion de texto autoregresiva en ingles y chino.
- Razonamiento y generacion de codigo (capacidades propias del modelo base, no verificadas con benchmarks en la informacion disponible).
- Inferencia en CPU, GPU y NPU de Intel mediante OpenVINO, y en CPU de Apple silicon.
- Ejecucion con optimum-intel mediante `OVModelForCausalLM`.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en la informacion disponible.
- No se documentan capacidades de vision ni audio.

## Casos de uso
- Despliegue en servidores Intel sin GPU: el modelo corre en CPU con OpenVINO IR int8 o int4, lo que permite servir generacion de texto en infraestructura x86 existente sin adquirir aceleradores dedicados.
- Inferencia en portatiles y equipos de sobremesa con NPU Intel: la variante int4 (1619 MiB) cabe en memoria y aprovecha la NPU para reducir consumo energetico en aplicaciones de escritorio.
- Prototipado en Apple silicon: la model card reporta 4,4 tok/s en CPU de Apple M4 con 16 GB, suficiente para pruebas y demos locales de un MoE de 4 expertos.
- Evaluacion de tecnicas de cuantizacion: el repositorio publica KL divergence, percentil 99 y tasa de coincidencia de top token frente al BF16, lo que lo convierte en un caso de estudio reproducible para comparar int8, int4, GGUF y MLX.
- Generacion de texto multilingue en/zh en entornos embebidos: la ventana de idiomas documentada (ingles y chino) cubre casos de resumen y generacion en esos dos idiomas.
- Integracion en pipelines de Transformers con optimum-intel: el codigo de carga es directo (`OVModelForCausalLM.from_pretrained` con subcarpeta `int8` o `int4`), lo que facilita su inclusion en aplicaciones Python existentes.

## Benchmarks y rendimiento
La model card publica metricas de degradacion por cuantizacion frente al modelo BF16 (commit `0e07c21`, PyTorch) sobre `calibration/heldout.txt`: 32 fragmentos de 512 tokens, puntuando la segunda mitad de cada uno (8.160 tokens). Menor KL divergence es mejor. La velocidad se midio con 128 tokens nuevos, decodificacion greedy, en Apple M4 con 16 GB (MLX en GPU, OpenVINO en CPU).

| Variante | KL divergencia media | Percentil 99 | Mismo top token | tok/s |
|---|---:|---:|---:|---:|
| MLX 8bit | 0,0025 | 0,015 | 97,4% | 79,4 |
| MLX 4bit | 0,1599 | 0,933 | 81,4% | 132,8 |
| OpenVINO int8 (CPU) (este repo) | 0,0059 | 0,029 | 95,4% | 4,4 |
| OpenVINO int4 (CPU) (este repo) | 0,1037 | 0,701 | 84,8% | 4,4 |

Como referencia, la tabla GGUF del mismo autor medida sobre el mismo texto con llama.cpp reporta Q4_K_M con 0,0989 en modo plano y 0,0214 en modo dinamico. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada: int8 ocupa 2934 MiB y int4 ocupa 1619 MiB en disco; el consumo en ejecucion depende de la implementacion y no se detalla.
- GPU recomendadas: no se especifican modelos concretos; el formato OpenVINO esta orientado a GPU y NPU de Intel, y a CPU de Intel y Apple silicon.
- Cabe en GPU consumer: no hay datos sobre GPUs consumer; si se confirma que corre en CPU de Apple M4 con 16 GB.
- Opciones de despliegue: OpenVINO con optimum-intel (`OVModelForCausalLM`), y el modelo base con Transformers; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI para esta variante OpenVINO.
- Latencia y throughput: 4,4 tok/s en CPU de Apple M4 con 16 GB, con decodificacion greedy y 128 tokens nuevos, tanto para int8 como para int4. No hay datos de throughput en GPU o NPU Intel.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K2-Horizon-4x0.9B-MoE-heretic-OpenVINO (este) | 4 expertos x 0,9B | no disponible | KL div 0,0059 (int8) / 0,1037 (int4) frente a BF16 | Apache 2.0 | Hugging Face, formato OpenVINO IR |
| K2-Horizon-4x0.9B-MoE-heretic-GGUF | 4 expertos x 0,9B | no disponible | Q4_K_M 0,0989 plano / 0,0214 dinamico | Apache 2.0 | Hugging Face, formato GGUF |
| K2-Horizon-4x0.9B-MoE-heretic (base) | 4 expertos x 0,9B | no disponible | referencia BF16 | Apache 2.0 | Hugging Face, Transformers |
| Variantes MLX del mismo modelo | 4 expertos x 0,9B | no disponible | 8bit 0,0025 / 4bit 0,1599; 79,4 y 132,8 tok/s en M4 | Apache 2.0 | Ejecucion en Apple silicon via MLX |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no se cuantifica; el modelo es de 4 expertos de 0,9B, por lo que la fidelidad factual puede ser limitada en tareas abiertas.
- Idiomas: solo se declaran ingles y chino; no hay soporte documentado de castellano.
- Contexto: la longitud de contexto no esta disponible, lo que impide planificar tareas de contexto largo.
- Licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft; conviene revisar las condiciones del modelo base.
- La exportacion usa nombres de tensor de Mixtral porque optimum-intel no reconoce `k2_horizon`; esto es funcionalmente equivalente (diferencia maxima de logit 0,00003) pero puede afectar a herramientas que inspeccionen la arquitectura.
- La variante int4 presenta una degradacion notable (KL divergencia media 0,1037, percentil 99 de 0,701 y 84,8% de coincidencia de top token), por lo que no es recomendable para tareas sensibles a la fidelidad.
- El throughput en CPU (4,4 tok/s) es bajo para produccion interactiva; no hay datos de rendimiento en GPU o NPU Intel.
- El repositorio tiene solo 37 descargas y 1 like, lo que indica un nivel de validacion comunitario muy limitado.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic-OpenVINO
- Modelo base: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic-GGUF
- Herramienta de calibracion lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
- Script de benchmark lm_kld.py: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
