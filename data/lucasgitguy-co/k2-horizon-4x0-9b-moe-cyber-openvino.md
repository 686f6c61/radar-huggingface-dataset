# Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-Cyber-OpenVINO

## Resumen

K2-Horizon-4x0.9B-MoE-Cyber-OpenVINO es la version compilada en formato OpenVINO IR del modelo base K2-Horizon-4x0.9B-MoE-Cyber, un transformer de tipo mezcla de expertos (MoE) con cuatro expertos de aproximadamente 0,9 mil millones de parametros cada uno. El autor, Lucasgitguy-co, ha exportado el modelo mediante optimum-intel y lo ha comprimido con NNCF usando la herramienta lvw-calibrate, generando dos variantes: una con pesos en int8 y otra en int4 con cuantizacion AWQ y estimacion de escala calibrada sobre wikitext2.

El objetivo de este repositorio no es ofrecer un modelo nuevo, sino facilitar el despliegue del modelo base en hardware Intel (CPU, GPU y NPU) y en CPU de Apple silicon, sin necesidad de GPU dedicada. Dado el tamano relativamente contenido del modelo base (cuatro expertos de 0,9B), las variantes cuantizadas ocupan entre 1,6 GB (int4) y 2,9 GB (int8), lo que lo hace viable en equipos de consumo.

La relevancia actual reside en la combinacion de una arquitectura MoE ligera con un pipeline de cuantizacion reproducible y con metricas de divergencia KL publicadas frente al modelo original en BF16, lo que permite evaluar con rigor el coste de la compresion. El repositorio incluye ademas los conjuntos de calibracion, los resultados y las instrucciones de entrenamiento y ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con router softmax top-k sobre expertos SwiGLU (equivalente a Mixtral) |
| Parametros totales | 4 expertos x ~0,9B (total aproximado no disponible con exactitud) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (pesos) e int4 (pesos, NNCF AWQ + estimacion de escala con calibracion wikitext2) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (exportado con optimum-intel); carpetas `int8/` e `int4/` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con cuatro expertos de aproximadamente 0,9 mil millones de parametros cada uno. El router es un softmax top-k sobre expertos SwiGLU, el mismo esquema que emplea Mixtral. Esta similitud estructural permitio al autor exportar el modelo con optimum-intel usando una copia de la configuracion de Mixtral, ya que la libreria no reconoce el tipo `k2_horizon`; la diferencia maxima de logits frente al codigo original es de 0,00003, lo que confirma la equivalencia funcional del export.

La cuantizacion se realizo con NNCF: la variante int8 aplica cuantizacion de pesos a 8 bits, mientras que la int4 emplea AWQ junto con estimacion de escala y un conjunto de calibracion basado en wikitext2. El repositorio incluye las carpetas `calibration/` (conjunto de calibracion, conjunto de validacion, resultados y comandos) y `training/` (explicacion del entrenamiento del modelo base y guia de ajuste fino). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto autoregresiva mediante el pipeline `OVModelForCausalLM` de optimum-intel.
- Ejecucion en CPU, GPU y NPU de Intel, asi como en CPU de Apple silicon.
- Dos niveles de compresion seleccionables (int8 e int4) para equilibrar fidelidad y huella de memoria.
- Compatibilidad con el ecosistema Transformers a traves de optimum-intel y del tokenizador del modelo base.
- Capacidades especificas de razonamiento, codigo, matematicas, tool calling, agentes o vision: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Despliegue en portatiles y equipos de sobremesa con CPU Intel: la variante int4 ocupa 1,6 GB, por lo que puede ejecutarse en maquinas sin GPU dedicada usando OpenVINO Runtime, lo que resulta adecuado para prototipos y demos locales.
- Inferencia en dispositivos de borde con NPU Intel: el formato OpenVINO IR permite aprovechar aceleradores integrados en equipos compactos donde no cabe un modelo mayor.
- Servicios de generacion de texto de baja latencia en CPU: con una tasa medida de 4,4 tok/s en un Apple M4 (16 GB) para 128 tokens nuevos en modo greedy, encaja en escenarios de generacion no interactiva o por lotes.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio publica divergencia KL frente a BF16, lo que permite estudiar el impacto de int8 frente a int4 en un MoE pequeno.
- Integracion en pipelines de Transformers existentes: al usar optimum-intel, se puede sustituir el modelo original por la variante OpenVINO sin reescribir el codigo de inferencia.
- Experimentacion academica con modelos MoE ligeros: el tamano reducido y la licencia Apache 2.0 facilitan su uso en laboratorios con recursos limitados.
- Ajuste fino posterior: la carpeta `training/` documenta como entrenar y ajustar el modelo base, lo que permite adaptarlo a dominios concretos antes de recompilar a OpenVINO.

## Benchmarks y rendimiento

Los datos publicados miden la divergencia KL frente al modelo BF16 original (commit `586b147`, ejecutado en PyTorch) sobre el texto de validacion `calibration/heldout.txt`, con 32 fragmentos de 512 tokens y puntuando la segunda mitad de cada uno (8.160 tokens). La velocidad se midio generando 128 tokens nuevos en modo greedy sobre un Apple M4 con 16 GB (MLX en GPU, OpenVINO en CPU).

| Variante | KLD media | Percentil 99 | Mismo token top | tok/s |
|---|---:|---:|---:|---:|
| OpenVINO int8 (CPU) (este repo) | 0,0060 | 0,033 | 95,7% | 4,4 |
| OpenVINO int4 (CPU) (este repo) | 0,0993 | 0,661 | 84,0% | 4,4 |

Como referencia, la tabla GGUF del modelo base, medida sobre el mismo texto con llama.cpp, reporta Q4_K_M con 0,0923 en modo plano y 0,0209 en modo dinamico. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 2,9 GB para la variante int8 y 1,6 GB para la int4 (tamano de las carpetas del repositorio; el consumo real en ejecucion es algo superior por estados intermedios y cache KV).
- GPU recomendadas: no se especifican; el formato esta pensado para CPU, GPU y NPU de Intel mediante OpenVINO Runtime.
- Cabe en GPU de consumo: si, siempre que se disponga de al menos 3-4 GB de memoria libre para int8 y 2-3 GB para int4; no se detallan modelos concretos.
- Opciones de despliegue: optimum-intel con `OVModelForCausalLM`, OpenVINO Runtime, y el ecosistema de herramientas del autor (lvw-calibrate). No se menciona soporte de vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: 4,4 tok/s en generacion greedy de 128 tokens sobre Apple M4 (16 GB) con OpenVINO en CPU; no se publican medidas para GPU o NPU Intel.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| K2-Horizon-4x0.9B-MoE-Cyber-OpenVINO (este) | 4 x ~0,9B (MoE) | no disponible | int8, int4 | Apache 2.0 | OpenVINO IR |
| K2-Horizon-4x0.9B-MoE-Cyber (base) | 4 x ~0,9B (MoE) | no disponible | BF16 | Apache 2.0 | safetensors (presumiblemente) |
| K2-Horizon-4x0.9B-MoE-Cyber-GGUF | 4 x ~0,9B (MoE) | no disponible | Q4_K_M y variantes dinamicas | Apache 2.0 | GGUF |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La variante int4 presenta una divergencia KL notablemente mayor que int8 (0,0993 frente a 0,0060) y solo coincide en el token top el 84,0% de las veces, frente al 95,7% de int8; para tareas sensibles a la fidelidad conviene usar int8.
- No se han publicado datos sobre sesgos, alucinacion, cobertura idiomatica ni rendimiento en tareas estandar, por lo que la evaluacion cualitativa del modelo base queda fuera del alcance de esta ficha.
- El export se realizo usando la configuracion de Mixtral como sustituto, lo que, aunque verificado con una diferencia maxima de logits de 0,00003, introduce una dependencia de esa equivalencia estructural.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de las herramientas de terceros empleadas (NNCF, optimum-intel, lvw-calibrate).
- El rendimiento medido (4,4 tok/s) corresponde a un unico escenario (Apple M4, CPU, greedy, 128 tokens); no hay datos de latencia en GPU o NPU Intel ni de throughput en lote.
- El modelo tiene solo 15 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-Cyber-OpenVINO
- Modelo base: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-Cyber
- Version GGUF del modelo base: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-Cyber-GGUF
- Herramienta de calibracion lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
- Script de benchmark lm_kld.py: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
