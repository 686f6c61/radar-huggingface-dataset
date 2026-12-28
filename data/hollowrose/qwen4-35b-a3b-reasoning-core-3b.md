# HollowRose/qwen4-35b-a3b-reasoning-core-3b

## Resumen

Qwen4-35B-A3B Reasoning Core (variante U17D_1, 2,96B) es un checkpoint experimental de poda (pruning) sin entrenamiento, obtenido a partir del modelo MoE Qwen/Qwen4-35B-A3B mediante el pipeline abierto ParkingSoman/Cale_Experimentation. La idea es extraer un "nucleo de razonamiento" reducido a partir de la estructura dispersa del modelo original, eliminando expertos y capas sin reentrenar pesos, para conservar parte de la capacidad de razonamiento y decodificacion con un coste de inferencia mucho menor.

Se trata de una reproduccion independiente del autor, publicada por HollowRose el 25 de diciembre de 2026, no del checkpoint oficial. El autor original dispone de una build propia, parkingsoman/Qwen4-35B-A3B-5.9B-Reasoning-Core-MLX, de mayor tamano (5,9B) y formato MLX, que no es identica byte a byte a este archivo. El resultado aqui tiene 2,9616B de parametros en BF16 puro con 36 capas y un layout personalizado denominado RCM, por lo que requiere el cargador standalone del repositorio y no funciona con transformers.AutoModel.

Es relevante ahora porque propone una via de reutilizacion de modelos MoE grandes a traves de pruning zero-training, sin coste de preentrenamiento ni cuantizacion, pensada para entornos con memoria reducida. Las metricas internas publicadas muestran una degradacion sustancial respecto al modelo base en la mayoria de ejes, por lo que debe considerarse un artefacto de investigacion y no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE podado a partir de Qwen/Qwen4-35B-A3B; layout propio "RCM" (36 capas) |
| Parametros totales | 2,9616B (vocab 134,6M, backbone 1251,0M, core 1576,0M) |
| Parametros activos | No disponible (el checkpoint no detalla el reparto de expertos activos tras la poda) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en BF16 puro; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (BF16; archivo u17d_1_36l_onpol_hc_milestone1_sub3b_bf16.safetensors) |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen/Qwen4-35B-A3B y aplica una poda estructurada sin entrenamiento adicional (zero-training) sobre las capas y los modulos dispersos del modelo MoE, segun el brazo 1 del experimento U17D_1 del pipeline Cale_Experimentation. El resultado se empaqueta en un layout propio "RCM" que incluye el vocabulario, el backbone y un bloque extra de nucleo (core). No se realiza cuantizacion ni ajuste por RLHF/DPO: los pesos retenidos se conservan en BF16 tal cual salen del proceso de seleccion.

El proceso se ejecuto con H100 NVL (94 GB), torch 2.11 cu128 y flash-linear-attention 0.6.2, sin causal-conv1d instalado (se uso el fallback de PyTorch de referencia). El store PLE se desactivo. Hubo dos desviaciones respecto al setup del autor: la asercion de determinismo del Gate-0 en decodificacion por lotes frente a secuencia unica fallo y se relajo a aviso (con paridad exacta de logits en el paso 0, diff 0.0), y la ubicacion de los modulos archivados se ajusto con PYTHONPATH. La carga requiere el cargador standalone del repositorio (labs/local_mac_lab/), no transformers.AutoModel.

## Capacidades

- Generacion de texto y razonamiento: capacidad reducida pero operativa, segun las evaluaciones internas del pipeline (Core 0,418, Irred 0,730, WL 0,471, OB 0,968, AR 0,384, EOS 0,750).
- Codigo y matematicas: no se reportan metricas especificas; no disponible.
- Tool calling y function calling: no documentado en la model card.
- Modo de razonamiento con etiquetas think: no documentado en el material disponible.
- Capacidades multilingues: no documentadas.
- Visio n o audio: no soportados segun la informacion disponible.
- Decodificacion en lotes: funciona, pero con la advertencia del author sobre la diferencia de determinismo entre decodificacion por lotes y secuencia unica.

## Casos de uso

- Investigacion en pruning de MoE: el checkpoint sirve para reproducir y comparar la poda zero-training frente al modelo base y a otras builds (por ejemplo, la MLX de 5,9B del autor original).
- Experimentos de eficiencia en memoria: permite validar el comportamiento de un nucleo reducido de 2,96B en BF16 sobre GPUs con 16-24 GB sin cuantizacion adicional.
- Pruebas de cargadores y formatos personalizados: util para desarrolladores que quieran ejecutar checkpoints con layout RCM y cargadores standalone fuera de transformers.
- Benchmark interno del pipeline Cale_Experimentation: el checkpoint incluye las seis metricas internas (Core, Irred, WL, OB, AR, EOS) para evaluar decisiones de poda en siguientes iteraciones.
- Base para exploracion academica de destilacion estructural sin reentrenamiento: permite medir cuanto razonamiento se conserva cuando se elimina la mayoria de los parametros del MoE.
- Evaluacion preliminar de decodificacion en lotes frente a secuencia unica: la advertencia de no-determinismo del Gate-0 es un caso de estudio util para validar tolerancia de aplicaciones en produccion.

## Benchmarks y rendimiento

Resultados de las evaluaciones internas del pipeline (no son benchmarks academicos estandar como MMLU o HumanEval):

| Metrica | Raw Qwen4-35B-A3B (PLE off) | Este core (2,962B) |
|---|---|---|
| Core | 0,826 | 0,418 |
| Irred | 0,783 | 0,730 |
| WL | 0,757 | 0,471 |
| OB | 0,852 | 0,968 |
| AR | – | 0,384 |
| EOS | 0,740 | 0,750 |

El propio autor advierte que estos valores quedan por debajo de los reportados para brazos comparables (por ejemplo, AR 0,662 en U16_1), por lo que el checkpoint debe tratarse como experimental y no verificado para calidad de chat.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 5,9-6,5 GB de pesos mas activaciones y cache KV (no se detalla la longitud de contexto soportada).
- GPU recomendadas: H100 NVL (94 GB) usada en el proceso de poda; para inferencia son suficientes GPUs consumer de gama alta.
- Cabe en GPU consumer: si, previsiblemente en RTX 4090 (24 GB), RTX 4080/4070 Ti y GPUs de 12-16 GB dependiendo de la longitud de contexto efectiva (no documentada).
- Opciones de despliegue: cargador standalone del repositorio, ruta labs/local_mac_lab/. No compatible con transformers.AutoModel, ni se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B Reasoning Core U17D_1 (este) | 2,9616B | No disponible | Apache-2.0 | Hugging Face (comunidad, sin descargas ni likes en la fecha de consulta) |
| Qwen/Qwen4-35B-A3B (base) | 35B (MoE) | No disponible | Apache-2.0 | Hugging Face oficial |
| parkingsoman/Qwen4-35B-A3B-5.9B-Reasoning-Core-MLX | 5,9B | No disponible | No disponible | Hugging Face (checkpoint oficial del autor del pipeline) |

La comparativa con modelos externos de la misma tarea (nucleos podados de MoE) no esta disponible en el material proporcionado.

## Limitaciones y advertencias

- Reconstruccion independiente y no oficial: no es byte-identica al checkpoint del autor original; para uso que dependa de la publicacion del autor hay que acudir a la build MLX de 5,9B.
- Degradacion notable en las metricas internas: Core cae de 0,826 a 0,418 y WL de 0,757 a 0,471 frente al modelo base, y AR (0,384) queda por debajo de otros brazos del mismo pipeline (0,662 en U16_1).
- Compatibilidad: requiere cargador standalone con layout RCM; no se puede cargar con transformers.AutoModel y no se documenta integracion con servidores de inferencia habituales (vLLM, TGI, llama.cpp).
- Determinismo: la asercion de paridad de decodificacion por lotes frente a secuencia unica fallo en este stack; aplicaciones que dependan de resultados exactos por lotes deben validarlo.
- Idiomas, contexto, cuantizaciones y calidad de chat no documentados: no hay garantias para despliegues multilingues ni para contextos largos.
- Licencia Apache-2.0 heredada del modelo base; el codigo del pipeline es MIT. Verificar los terminos del modelo base antes de uso comercial.
- Riesgo de alucinacion no evaluado en la informacion disponible; dado el nivel de poda, se espera mayor propension a errores que en el modelo original.
- Advertencia del autor: tratar como experimental y no verificado para calidad de chat.

## Enlaces

- Hugging Face: https://huggingface.co/HollowRose/qwen4-35b-a3b-reasoning-core-3b
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint oficial del autor (MLX, 5,9B): https://huggingface.co/parkingsoman/Qwen4-35B-A3B-5.9B-Reasoning-Core-MLX
- Pipeline de poda: https://github.com/ParkingSoman/Cale_Experimentation
- Script del experimento: labs/unified_smooth_lab/exp_u17d_onpol_hc_sub3b_and_24l_untouched_attn_sub1p8b_bf16.py
- Hilo del autor en X: https://x.com/shonuudle/status/2135200646123209096
- Write-up tecnico: https://xerj.org/science/reasoning-core-qwen-moe-pruning
- Hash SHA-256 del fichero de pesos: e919db9f47a623638481fd5c7adfd8a65b65806107faa5f439e7db25b005d672
