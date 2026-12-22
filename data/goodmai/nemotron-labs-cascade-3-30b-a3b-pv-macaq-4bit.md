# goodmai/Nemotron-Labs-Cascade-3-30B-A3B-PV-MACaQ-4bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B PV-MACaQ 4-bit es una conversion comunitaria cuantizada del modelo MoE `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` (31.577.940.288 parametros originales), realizada por el usuario `goodmai` para ejecucion en Apple Silicon mediante la libreria MLX. El checkpoint conserva la arquitectura hibrida `nemotron_h` del modelo base (capas Mamba, atencion y 23 capas de expertos enrutados con 128 expertos cada una) y aplica un esquema de cuantizacion propio denominado PV-MACaQ, que combina escalado por canal, una transformada de Hadamard de 64 elementos, cuantizacion afin en grupos de 64 y un paso de reconstruccion local.

El resultado es un checkpoint de 20,96 GB en disco repartidos en 53 shards safetensors, con una tasa efectiva de 5,309 bits por parametro original (incluyendo tensores preservados y metadatos). El modelo esta pensado para generar texto de forma autonoma o para actuar como verificador de propuestas de tokens junto a un drafter DFlash2 en un esquema de decodificacion especulativa orquestado por Basalt, una herramienta de despliegue local.

Su relevancia radica en que permite ejecutar un MoE de ~31,6 B en equipos Apple Silicon con memoria unificada, manteniendo intactos los tensores criticos (Mamba, atencion, expertos compartidos, router, embeddings y normalizacion) y reportando metricas de reconstruccion de pesos (SQNR medio de 21,544 dB) verificadas de forma independiente con NumPy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE (`nemotron_h`: capas Mamba + atencion + 23 capas de expertos enrutados) |
| Parametros totales | 31.577.940.288 (modelo base); checkpoint cuantizado con 5,309 bits por parametro original |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (PV-MACaQ: escalado por canal, Hadamard 64, afin en grupos de 64, clipping, reconstruccion local) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | safetensors (53 shards, 20.956.417.400 bytes), libreria MLX |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `nemotron_h`, un diseno hibrido que mezcla capas de estado espacial (Mamba) con capas de atencion y capas de mezcla de expertos. En concreto, el checkpoint cuantizado documenta 23 capas de expertos enrutados, cada una con 128 expertos, con proyecciones up y down agrupadas por capa. Los tensores de Mamba, atencion, expertos compartidos, router, embedding, salida y normalizacion se preservan sin cuantizar, al igual que los tensores de convolucion, que mantienen el layout esperado por el cargador nativo.

La cuantizacion PV-MACaQ se aplico sin calibracion por activaciones ni prompts: utiliza estadisticas de pesos para el escalado por canal, una transformada de Hadamard de 64 elementos, cuantizacion afin en grupos de 64 con clipping y un paso de reconstruccion local. El campo alpha esta inactivo. Se verificaron 6.243 tensores fuente, 355 tensores preservados y 5.888 matrices reconstruidas de forma independiente; la SQNR media es de 21,544 dB (minima 21,478 dB, mediana 21,529 dB, maxima 23,758 dB), frente a una referencia RTN de 20,87 dB. Ninguno de los 46 grupos de proyeccion queda por debajo de RTN. No se dispone de informacion sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF o DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva como modelo independiente.
- Verificacion de propuestas de tokens en decodificacion especulativa junto al drafter DFlash2 (`block_size: 8`, modo `dflash`, verificacion `spectr`).
- Integracion en planes Compose v3 de Basalt con etapas de decision, triage y respuesta.
- Capacidad de razonamiento multi-paso derivada del modelo base (no detallada en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles.
- Modo thinking: no disponible en la informacion.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta empaquetado en MLX y safetensors para ejecutarse en equipos con memoria unificada, permitiendo servir un MoE de ~31,6 B sin GPU dedicada mediante `basalt serve --model ... --rest`.
- Decodificacion especulativa de baja latencia: combinado con el drafter `Nemotron-Labs-Cascade-3-30B-A3B-DFlash2-PV-MACaQ-4bit`, el modelo verifica bloques de 8 tokens propuestos, reduciendo el numero de pasos de generacion en entornos locales.
- Orquestacion de agentes con triage previo: el plan Compose v3 de Basalt muestra un patron donde un modelo de decision (`NVIDIA-Nemotron-3.5-Decision-8B-PV-MACaQ-3bit`) filtra peticiones con umbrales `abstain_below: 0.75` y `min_margin: 0.1` antes de invocar Cascade-3 como modelo de respuesta.
- Servicio REST local para prototipado: el flag `--rest` de Basalt expone el modelo como API HTTP, adecuado para pruebas de integracion en estaciones de trabajo con Apple Silicon.
- Evaluacion de tecnicas de cuantizacion: el checkpoint publica un informe de SQNR por proyeccion (`sqnr_report.md`) y scripts reproducibles, util para investigar cuantizacion post-entrenamiento sin calibracion en modelos MoE hibridos.
- Investigacion sobre arquitecturas hibridas Mamba+atencion+MoE: al preservar intactos los tensores Mamba y de atencion, el checkpoint permite estudiar el comportamiento de estas capas en un modelo de ~31,6 B ejecutable en hardware de consumo.
- Verificacion de calidad de conversiones comunitarias: los datos de reconstruccion (5.888 matrices, 0 de 46 grupos por debajo de RTN) sirven como referencia para auditar conversiones similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de reconstruccion de pesos:

| Metrica | Valor |
|---|---|
| Parametros originales | 31.577.940.288 |
| Pesos en disco | 20.956.417.400 bytes en 53 shards |
| Payload de tensores | 20.956.354.944 bytes |
| Tensores fuente verificados | 6.243 |
| Tensores preservados verificados | 355 |
| Matrices reconstruidas independientemente | 5.888 |
| Referencia RTN, media | 20,87 dB |
| Media antes de refinamiento de reconstruccion | 21,34 dB |
| Grupos de proyeccion por debajo de RTN | 0 de 46 |
| SQNR media | 21,544 dB |
| SQNR minima / mediana / maxima | 21,478 / 21,529 / 23,758 dB |

El propio autor advierte que estas cifras describen la reconstruccion de pesos y que la tasa de aceptacion, la calidad de salida, el uso de memoria a una longitud de contexto dada y el throughput requieren mediciones de inferencia separadas.

## Requisitos de hardware

- VRAM/memoria estimada: el payload de tensores ocupa 20.956.354.944 bytes (~19,5 GiB); a esto hay que sumar memoria de activaciones y cache, no cuantificada en la informacion. El autor indica que el checkpoint preserva tensores no enrutados, lo que incrementa el footprint real respecto a un 4-bit puro.
- GPU recomendadas: no disponible. El checkpoint esta orientado a Apple Silicon (tags `mlx` y `apple-silicon`), por lo que el hardware objetivo son equipos Mac con memoria unificada.
- Cabe en GPU de consumo: no hay datos especificos; por tamano de payload (~19,5 GiB) requeriria equipos con al menos 24-32 GB de memoria unificada o VRAM, aunque no se ha verificado en la informacion.
- Opciones de despliegue: Basalt con soporte Nemotron y cargador nativo MACaQ (`basalt serve --model ... --rest`); planes Compose v3 con `basalt compose plan -f nemotron.yaml`. No se mencionan vLLM, llama.cpp, Ollama ni TGI. El autor advierte que un cargador generico solo-afin omitiria el escalado por canal y la transformada de Hadamard.
- Latencia y throughput: no disponibles. El autor indica explicitamente que deben medirse por separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/Nemotron-Labs-Cascade-3-30B-A3B-PV-MACaQ-4bit | 31,58 B (base) | no disponible | 4-bit PV-MACaQ (~5,31 bits/param) | OpenMDW 1.1 | Hugging Face, ModelScope |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | 31,58 B | no disponible | pesos originales | OpenMDW 1.1 | Hugging Face (commit `69f8b672...`) |
| goodmai/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2-PV-MACaQ-4bit | no disponible | no disponible | 4-bit PV-MACaQ | no disponible en la informacion | Hugging Face (drafter complementario) |
| goodmai/NVIDIA-Nemotron-3.5-Decision-8B-PV-MACaQ-3bit | ~8 B (segun nombre) | no disponible | 3-bit PV-MACaQ | no disponible en la informacion | Hugging Face (modelo de decision del plan Compose) |

No se dispone de datos de rendimiento de tarea que permitan comparar calidad con alternativas de la misma categoria.

## Limitaciones y advertencias

- Checkpoint experimental: el autor lo etiqueta explicitamente como experimental y advierte que los paquetes no incluyen codigo ejecutable del modelo.
- Requiere cargador nativo MACaQ: un cargador generico solo-afin omitiria el escalado por canal y la transformada de Hadamard, degradando la calidad.
- Los datos de SQNR miden reconstruccion de pesos, no calidad de generacion; no hay evaluaciones de tasa de aceptacion, latencia ni memoria a contexto largo.
- El footprint real es mayor que un 4-bit puro (5,309 bits por parametro original) porque se preservan tensores no enrutados.
- La distribucion omite las entradas `auto_map` de modulos Python personalizados del modelo base.
- Sesgos conocidos, riesgo de alucinacion y limitaciones de idioma: no disponibles en la informacion; el modelo base documenta su propio uso previsto y limitaciones en su model card.
- Restricciones de licencia: OpenMDW 1.1; consultar `LICENSE` y `NOTICE` del repositorio para condiciones de uso comercial.
- El plan Compose v3 referencia tres checkpoints simultaneos con `keep: resident`; el autor recomienda comprobar la estimacion de memoria antes de ejecutarlos juntos.
- No se ha verificado el recuento de parametros del checkpoint cuantizado; no inferir tamano de pesos ni VRAM a partir de las etiquetas del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/Nemotron-Labs-Cascade-3-30B-A3B-PV-MACaQ-4bit
- ModelScope: https://www.modelscope.ai/models/goodmai/Nemotron-Labs-Cascade-3-30B-A3B-PV-MACaQ-4bit
- Basalt en GitHub: https://github.com/goodmai/basalt
- Issue de soporte Nemotron en Basalt: https://github.com/goodmai/basalt/issues/1685
- Modelo base (commit fijado): https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B/tree/69f8b672dd1512d2c3025183798d2276ef400c52
- Drafter DFlash2: https://huggingface.co/goodmai/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2-PV-MACaQ-4bit
- Modelo de decision del plan Compose: https://huggingface.co/goodmai/NVIDIA-Nemotron-3.5-Decision-8B-PV-MACaQ-3bit
- Informe de SQNR: `sqnr_report.md` en el repositorio del checkpoint
- Script de conversion: `scripts/colab_pv_macaq_streamed.py` en Basalt (SHA-256 `5139e1994961b2dd2b81d877baea5195dc4c315660048a222e7c2ad011db146d`)
