# mseo3/klear8b-planswap-rfdpo-v1-s60

## Resumen

klear8b-planswap-rfdpo-v1-s60 es un checkpoint de 8.190.735.360 parametros publicado por el usuario mseo3 en Hugging Face. Se trata de una copia en bf16 (cast exacto) del estado fusionado de un entrenamiento distribuido con FSDP, correspondiente al paso 60 de un total de 134. El modelo parte de una base Qwen3, segun la etiqueta del repositorio, y se distribuye en formato safetensors con un tamano de repositorio de 16,4 GB.

El checkpoint es el resultado de un ajuste de preferencias con DPO (Direct Preference Optimization) de una variante denominada "repeat-fix DPO v1", aplicado sobre un modelo previo de la misma familia (klear8b-planswap-rl-v7-s60). Los pares de preferencia se generaron a partir de los propios rollouts de entrenamiento de matematicas (DAPO-Math) del modelo de referencia, sin datos de evaluacion ni ground truth, y la perdida se calculo unicamente sobre el token de frontera y la linea de plan.

Por su naturaleza, se trata de un artefacto de investigacion intermedio dentro de una cadena de experimentos de alineamiento, no de un modelo listo para produccion. La model card es muy escueta y no documenta licencia, idiomas, pipeline ni resultados de evaluacion, por lo que la mayor parte de las especificaciones habituales figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3, segun tag del repo) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 16,4 GB |
| Precision de los pesos | bf16 (cast exacto del guardado FSDP fusionado) |
| Paso de entrenamiento | 60 de 134 |

## Arquitectura y entrenamiento

La informacion disponible solo permite afirmar que el modelo se basa en Qwen3 (tag del repositorio) y que contiene 8.190.735.360 parametros. No se detalla el numero de capas, dimensiones ocultas, cabezas de atencion, tipo de atencion ni vocabulario. El checkpoint es un cast exacto a bf16 del guardado fusionado de un entrenamiento con FSDP (Fully Sharded Data Parallel) en el paso 60 de 134.

El ajuste documentado es un DPO de "repeat-fix v1" realizado el 2026-12-07. La inicializacion y el modelo de referencia son identicos: el checkpoint klear8b-planswap-rl-v7-s60 (commit 59081efa). Los pares de preferencia se construyeron a partir de los propios rollouts de entrenamiento de DAPO-Math del modelo de referencia, sin usar datos de evaluacion ni ground truth. Los pares cubren cuatro tipos de correccion: parar, continuar, verificar una vez y reabrir. La perdida se calcula solo sobre el token de frontera y la linea de plan. Los hiperparametros declarados son beta 2.0, learning rate 1e-6 y 32 pares por paso, con un fichero de entrenamiento cuyo md5 es 5937c84d.

No se especifican el volumen total de tokens de entrenamiento, la composicion del dataset de preentrenamiento original ni si hubo fases adicionales de RLHF o SFT mas alla de la cadena DPO/RL descrita.

## Capacidades

- Generacion de texto autoregresiva, heredada de la base Qwen3.
- Razonamiento matematico: el entrenamiento DPO se construyo sobre rollouts de DAPO-Math, lo que sugiere un enfasis en problemas matematicos de varios pasos.
- Razonamiento multi-paso con planificacion: la perdida sobre "linea de plan" y los pares de tipo parar/continuar/verificar/reabrir apuntan a un comportamiento de planificacion explicita durante la resolucion.
- Correccion de repeticiones: la variante "repeat-fix" indica un ajuste orientado a mitigar bucles o repeticiones en la generacion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible de forma explicita, aunque el esquema de planificacion es compatible con flujos multi-paso.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en alineamiento: el checkpoint sirve como punto intermedio reproducible (paso 60 de 134) para estudiar el efecto del DPO "repeat-fix" sobre la planificacion y la tendencia a repetir en modelos de 8B.
- Evaluacion de tecnicas DPO sobre rollouts propios: util para replicar el pipeline de generacion de pares a partir de rollouts de entrenamiento sin ground truth y medir su impacto en tareas de matemáticas.
- Analisis de estabilidad en decodificacion: al estar orientado a corregir repeticiones, puede emplearse para comparar tasas de bucles y longitud de generacion frente al modelo de referencia v7 s60.
- Base para experimentos de planificacion explicita: los pares de frontera y linea de plan permiten estudiar si el modelo aprende a decidir cuando parar, continuar o reabrir un razonamiento.
- Fine-tuning posterior: al ser un checkpoint bf16 en safetensors, es adecuado como inicializacion para nuevas fases de SFT o RL dentro de la misma cadena experimental.
- Reproducibilidad de resultados: permite verificar el estado exacto del entrenamiento en el paso 60 y comparar con los checkpoints posteriores de la serie.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB para contextos cortos y 40-80 GB para contextos largos.
- Cuantizacion a 8 bits: alrededor de 8,2 GB de pesos; a 4 bits, alrededor de 4,1 GB, aunque no se han publicado ficheros GGUF ni cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para bf16 sin cuantizar; RTX 4090 (24 GB) puede alojar los pesos en bf16 con margen limitado para contexto.
- GPU de consumo: cabe en RTX 3090/4090 (24 GB) en bf16 con contexto corto; en GPUs de 16 GB seria necesario cuantizar, lo que requiere convertir los pesos dado que el repositorio solo incluye safetensors.
- Opciones de despliegue: vLLM, TGI o transformers para safetensors; llama.cpp u Ollama requeririan conversion previa a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| klear8b-planswap-rfdpo-v1-s60 | 8,19B | no disponible | no disponible | safetensors en HF |
| Qwen3 8B (base de referencia) | ~8B | no disponible en esta ficha | no disponible | publico en HF |
| klear8b-planswap-rl-v7-s60 (modelo de referencia) | ~8B | no disponible | no disponible | publico en HF (commit 59081efa) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no declara licencia, por lo que el uso comercial queda sin autorizacion explicita y debe consultarse con el autor.
- Es un checkpoint intermedio (paso 60 de 134) de una cadena experimental; no se presenta como modelo final ni validado.
- Los pares DPO se generaron a partir de rollouts del propio modelo sin ground truth, lo que puede reforzar sesgos o errores preexistentes del modelo de referencia.
- No hay evaluacion publicada: se desconoce el impacto real del ajuste sobre calidad, alucinacion o matematicas.
- No se documentan idiomas soportados; el comportamiento multilingue es incierto.
- No se especifica la longitud de contexto soportada, lo que impide planificar despliegues con ventanas largas.
- Riesgo de alucinacion y de repeticiones residuales no cuantificado.
- El repositorio no incluye cuantizaciones ni configuracion de pipeline, lo que anade trabajo de integracion para produccion.
- El identificador y la fecha de creacion (2026) deben tratarse con cautela al citar el modelo en publicaciones.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-rfdpo-v1-s60
- Modelo de referencia citado: https://huggingface.co/mseo3/klear8b-planswap-rl-v7-s60 (commit 59081efa)
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
