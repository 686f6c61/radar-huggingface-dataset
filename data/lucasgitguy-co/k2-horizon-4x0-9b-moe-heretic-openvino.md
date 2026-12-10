# Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic-OpenVINO

## Resumen

K2-Horizon-4x0.9B-MoE-heretic-OpenVINO es la distribucion en formato OpenVINO IR del modelo base K2-Horizon-4x0.9B-MoE-heretic, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con cuatro expertos de aproximadamente 0,9 mil millones de parametros cada uno. Lo desarrolla el usuario Lucasgitguy-co y esta pensado para ejecutarse en hardware Intel (CPU, GPU y NPU) y en CPUs de Apple silicon mediante el runtime de OpenVINO, no en GPUs NVIDIA.

El repositorio no contiene pesos nuevos: es una exportacion cuantizada del modelo base realizada con optimum-intel y comprimida con NNCF mediante la herramienta lvw-calibrate. Se ofrecen dos variantes, int8 (2934 MiB) e int4 (1619 MiB), lo que reduce el peso del modelo hasta unos 1,6 GB y lo hace viable en equipos sin GPU dedicada.

Su relevancia es practica: cubre el hueco de despliegue en hardware Intel y Apple para un MoE pequeno, con metricas de fidelidad frente al modelo BF16 publicadas (divergencia KL y tasa de coincidencia del token mas probable). La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (router softmax top-k sobre expertos SwiGLU, estilo Mixtral) |
| Parametros totales | 4 expertos x ~0,9B (aproximadamente 3,6B en total; cifra exacta no disponible) |
| Parametros activos | no disponible (top-k del router no especificado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (pesos) e int4 (pesos, NNCF awq + scale-estimation con calibracion wikitext2) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (subcarpetas `int8/` e `int4/`) |

## Arquitectura y entrenamiento

El modelo base es un MoE con router softmax top-k sobre expertos SwiGLU, el mismo esquema que emplea Mixtral. El autor indica que optimum-intel no reconoce la arquitectura `k2_horizon`, por lo que la exportacion se hizo clonando los pesos bajo nombres de tensor de Mixtral; la diferencia maxima de logits frente al codigo original es de 0,00003, lo que valida la equivalencia funcional.

La cuantizacion int4 usa el algoritmo awq de NNCF junto con estimacion de escala, calibrado sobre wikitext2. El repositorio incluye la carpeta `calibration/` con el conjunto de calibracion, el conjunto de validacion (held-out), los resultados y los comandos empleados, y la carpeta `training/` con explicaciones sobre el entrenamiento del modelo base y como afinarlo. No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva mediante `OVModelForCausalLM` de optimum-intel.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, sin evaluacion publicada en este repositorio.
- Ejecucion en CPU, GPU y NPU de Intel, y en CPU de Apple silicon.
- Inferencia con cuantizacion int8 e int4 manteniendo una fidelidad alta frente a BF16 en int8 (95,4 % de coincidencia del token mas probable).
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue en portatiles y equipos de sobremesa con CPU Intel sin GPU dedicada: la variante int4 ocupa 1619 MiB y se ejecuta con OpenVINO, lo que permite tener un MoE local en maquinas de gama media.
- Inferencia en Apple silicon: el modelo base dispone de cuantizaciones MLX (8bit e int8) que alcanzan 79,4 y 132,8 tok/s en un M4 de 16 GB, utiles para prototipos en Mac.
- Procesamiento por lotes en servidores Intel con NPU o GPU integrada: OpenVINO permite repartir la carga entre CPU y aceleradores sin necesidad de CUDA.
- Evaluacion de modelos MoE pequenos en investigacion: el repositorio incluye scripts de calculo de divergencia KL (`lm_kld.py`) que sirven para comparar variantes de cuantizacion de forma reproducible.
- Generacion de texto en entornos con requisitos estrictos de licencia: Apache 2.0 permite integrarlo en productos comerciales sin obligaciones de atribucion mas alla de las habituales.
- Fine-tuning posterior sobre el modelo base y nueva exportacion a OpenVINO: la carpeta `training/` documenta el proceso, lo que facilita adaptar el modelo a dominios concretos y volver a cuantizarlo con lvw-calibrate.

## Benchmarks y rendimiento

Divergencia KL frente al modelo BF16 (commit `0e07c21`), medida sobre 32 fragmentos de 512 tokens con la segunda mitad puntuada (8.160 tokens). Menor es mejor. Velocidad: 128 tokens nuevos, greedy, Apple M4 con 16 GB (MLX en GPU, OpenVINO en CPU).

| Variante | KLD media | Percentil 99 | Mismo token top | tok/s |
|---|---:|---:|---:|---:|
| MLX 8bit | 0,0025 | 0,015 | 97,4 % | 79,4 |
| MLX 4bit | 0,1599 | 0,933 | 81,4 % | 132,8 |
| OpenVINO int8 (CPU) (este repo) | 0,0059 | 0,029 | 95,4 % | 4,4 |
| OpenVINO int4 (CPU) (este repo) | 0,1037 | 0,701 | 84,8 % | 4,4 |

Como referencia, la tabla GGUF del mismo modelo medida con llama.cpp sobre el mismo texto da Q4_K_M 0,0989 en modo plano y 0,0214 en modo dinamico. La variante OpenVINO int8 es la mas fiel de las cuantizaciones de 8 bits mostradas, mientras que int4 pierde precision de forma notable (KLD 0,1037 frente a 0,0059).

## Requisitos de hardware

- VRAM/RAM: int8 requiere unos 2934 MiB y int4 unos 1619 MiB de memoria para los pesos, mas el overhead del runtime y la cache KV.
- Hardware objetivo: CPUs, GPUs y NPUs de Intel; CPUs de Apple silicon. No esta pensado para GPUs NVIDIA.
- GPU de consumo: no aplica en el sentido habitual (CUDA); en Intel se puede usar la GPU integrada o la NPU via OpenVINO.
- Despliegue: OpenVINO con optimum-intel (`OVModelForCausalLM`); tambien existen variantes GGUF para llama.cpp y MLX para Apple silicon del mismo modelo base.
- Rendimiento medido: 4,4 tok/s en CPU de un Apple M4 con OpenVINO; en MLX sobre GPU del mismo equipo, 79,4 tok/s (8bit) y 132,8 tok/s (4bit). No hay datos de throughput en GPU o NPU Intel.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K2-Horizon-4x0.9B-MoE-heretic (OpenVINO) | 4 x ~0,9B | no disponible | int8, int4 | Apache 2.0 | OpenVINO, GGUF, MLX |
| K2-Horizon-4x0.9B-MoE-heretic (GGUF) | 4 x ~0,9B | no disponible | Q4_K_M plano y dinamico | Apache 2.0 | llama.cpp |
| K2-Horizon-4x0.9B-MoE-heretic (MLX) | 4 x ~0,9B | no disponible | 8bit, 4bit | Apache 2.0 | Apple silicon |

No se dispone de datos de benchmarks de tareas (MMLU, HumanEval, GSM8K) ni de modelos alternativos de otros autores en la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- El repositorio solo contiene pesos cuantizados; no incluye el modelo en BF16 ni permite recuperar la precision original.
- La variante int4 presenta una divergencia KL alta (0,1037) y solo coincide en el 84,8 % de los tokens top con BF16; para tareas sensibles a la precision conviene usar int8.
- No hay informacion sobre sesgos, idiomas soportados, longitud de contexto ni riesgo de alucinacion del modelo base en la documentacion disponible.
- El rendimiento medido en CPU es bajo (4,4 tok/s), adecuado para pruebas pero limitado para produccion interactiva.
- La exportacion depende de un clonado de nombres de tensor de Mixtral; cambios futuros en optimum-intel podrian romper la compatibilidad.
- Aunque la licencia es Apache 2.0, el modelo base no documenta el origen de sus datos de entrenamiento, lo que impide evaluar riesgos de contaminacion o de uso de datos con restricciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic-OpenVINO
- Modelo base: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic-GGUF
- Herramienta de calibracion lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
- Script de benchmark lm_kld.py: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
