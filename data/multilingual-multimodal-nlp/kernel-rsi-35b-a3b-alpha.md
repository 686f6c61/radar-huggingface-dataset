# Multilingual-Multimodal-NLP/Kernel-RSI-35B-A3B-Alpha

## Resumen

Kernel-RSI-35B-A3B-Alpha (publicado internamente como FlagOS-Coder-V1) es un checkpoint en fase alfa de tipo mixture-of-experts con 35.107.181.936 parametros totales, afinado a partir de Qwen/Qwen3.6-35B-A3B por el grupo Multilingual-Multimodal-NLP. Su objetivo es el desarrollo de kernels para GPU con uso de herramientas (kernel optimization con agentes), e incluye pipeline image-text-to-text y la arquitectura `qwen3_5_moe` de transformers.

El modelo se entreno con 6.548 sesiones de profesor generadas sobre las tareas del conjunto de test oficial de KernelGenBench, convertidas en 8.120 filas de SFT, durante 500 pasos con batch global 16 en 128 GPU H20. El checkpoint distribuido esta en BF16 completo, con 16 shards safetensors y 1.026 tensores, y ocupa 70,2 GB en el repositorio del Hub.

Su relevancia es acotada pero util: sirve como material de investigacion y reproduccion para estudiar agentes de optimizacion de kernels. La propia model card advierte de que, al haberse entrenado con trayectorias del test set oficial, cualquier puntuacion obtenida en ese test set no constituye una medida independiente de generalizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer, tipo `qwen3_5_moe` (derivada de Qwen3.6-35B-A3B) |
| Parametros totales | 35.107.181.936 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16; 16 shards safetensors, 1.026 tensores) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El checkpoint parte del base Qwen/Qwen3.6-35B-A3B y conserva su arquitectura MoE (`qwen3_5_moe`), con procesador multimodal y chat template heredados del checkpoint de entrenamiento. El pipeline declarado es image-text-to-text y el repo se etiqueta con `transformers`, `safetensors`, `code`, `kernel-optimization`, `agent`, `alpha` y `test-set-trained`.

El afinado se realizo mediante SFT sobre 8.120 filas derivadas de 6.548 sesiones de profesor correspondientes a tareas del test set oficial de KernelGenBench. Se detuvo en el paso 500, con batch global 16, usando 128 GPU H20. No se documenta RLHF, DPO ni otra etapa de alineacion posterior. El checkpoint no es el modelo entrenado con trayectorias semilla: el dataset publico Kernel-RSI es un corpus separado.

La evaluacion original registro 111 aciertos sobre 207 tareas, pero la propia model card indica que esa ejecucion se vio afectada por fallos de API y de servicio. Una reevaluacion dirigida de reparacion recupero 36 tareas adicionales, hasta un total combinado de 147/207 (71,01%), con 59 incorrectas y una sin puntuar al detenerse la evaluacion restante. Este resultado mezcla la ejecucion original y la reevaluacion dirigida, no es una evaluacion completa fresca de las 207 tareas, y no debe presentarse como rendimiento en benchmark retenido, ya que el entrenamiento utilizo trayectorias de profesor del test set oficial.

## Capacidades

- Generacion de codigo orientada a desarrollo y optimizacion de kernels para GPU.
- Razonamiento orientado a agentes con llamada a herramientas: el checkpoint esta preparado para flujos de kernel task collection que requieren entorno de herramientas y evaluador de GPU compatible.
- Soporte multimodal image-text-to-text segun el pipeline declarado en el Hub.
- Conversacion multi-turno (tag `conversational`, chat template incluido del checkpoint de entrenamiento).
- Capacidad MoE subyacente heredada del modelo base Qwen3.6-35B-A3B.
- Capacidades multilingues especificas: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion reproducible de agentes de optimizacion de kernels: el checkpoint sirve como punto de partida documentado (con origen, dataset y numero de pasos conocidos) para replicar o estudiar estrategias de SFT sobre trayectorias de profesor en tareas de kernels.
- Construccion de pipelines de evaluacion de agentes: combinado con el entorno de herramientas y el evaluador de GPU compatible, permite montar bancos de prueba para medir tasa de acierto por tarea en KernelGenBench.
- Generacion asistida de kernels CUDA/Triton en entornos controlados: el modelo puede proponer implementaciones y usar herramientas para compilar y validar, siempre bajo supervision humana dado su estado alfa.
- Analisis de fallos y trayectorias: al haberse entrenado sobre trayectorias de profesor del test set oficial, resulta adecuado para estudiar como se descompone un agente de optimizacion en pasos de analisis, edicion y verificacion.
- Experimentos de destilacion de profesor a alumno: las 8.120 filas de SFT y las 6.548 sesiones documentadas sirven de referencia para comparar tecnicas de curacion de datos en dominios de codigo.
- Prototipado multimodal: el pipeline image-text-to-text permite experimentar con entradas de imagen y texto para diagramas de arquitectura de GPU o graficas de perfilado, aunque la model card no documenta uso especifico de vision mas alla del pipeline declarado.
- Revision de codigo de kernels en un entorno de CI interno: el modelo puede integrarse como paso de revision con llamada a herramientas, pero no debe usarse como fuente unica de decision en produccion.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Nota |
|---|---|---|
| KernelGenBench test set oficial (ejecucion original) | 111/207 | Afectado por fallos de API/servicio |
| Reevaluacion dirigida de reparacion | +36 tareas correctas | No es una ejecucion completa fresca |
| Combinado reportado | 147/207 (71,01%) | 59 incorrectas, 1 sin puntuar; entrenado con trayectorias del test set oficial |
| Comparativa con MMLU, HumanEval, GSM8K | no disponible | No se han publicado resultados en la informacion disponible |

El suplemento de evaluacion publico del dataset Kernel-RSI evalua un corpus distinto y no reproduce el 147/207. No se publican datos de latencia ni de throughput.

## Requisitos de hardware

- VRAM en BF16: aproximadamente 70,2 GB solo de pesos, mas asignaciones de runtime (procesador, caché KV y memoria temporal de activacion). Se recomienda provisionar al menos 80 GB por inferencia en BF16.
- GPU recomendadas: H100 80 GB y A100 80 GB como minimo practico para BF16; el entrenamiento se realizo en 128 GPU H20.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16. Solo seria viable con cuantizacion de terceros (no incluida en el release), y no hay checkpoint cuantizado oficial publicado.
- Opciones de despliegue: carga via `transformers` con `AutoProcessor` y `AutoModelForImageTextToText` (version de transformers que soporte `qwen3_5_moe`; la configuracion exportada registra 5.16.0) junto con PyTorch y Accelerate. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La model card indica que la inferencia en GPU no se volvio a ejecutar como parte de esta publicacion.
- Dependencias adicionales: las tareas de kernels requieren entorno de herramientas y evaluador de GPU compatible; los pesos por si solos no proporcionan esos servicios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kernel-RSI-35B-A3B-Alpha | 35,1B totales (activos no disponible) | no disponible | 147/207 combinado en KernelGenBench (no independiente) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.6-35B-A3B (modelo base) | 35B clase MoE | no disponible | no disponible | Apache 2.0 (segun repo base) | Hugging Face |
| Otros modelos de agentes de codigo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la informacion proporcionada otros modelos comparables especificamente entrenados para optimizacion de kernels de GPU con el mismo esquema de evaluacion, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Estado alfa: el propio autor etiqueta el checkpoint como `alpha`, pensado para investigacion y reproduccion, no para uso en produccion sin verificacion.
- Contaminacion del test set: el modelo se entreno con trayectorias de profesor generadas sobre las tareas del test set oficial de KernelGenBench. Cualquier puntuacion en ese conjunto esta sesgada al alza y no debe citarse como generalizacion.
- El resultado 147/207 combina la ejecucion original y una reevaluacion dirigida, no una ejecucion completa fresca; ademas, la ejecucion original se vio afectada por fallos de API y servicio, lo que anade ruido al numero reportado.
- No hay reproduccion end-to-end del resultado combinado; el suplemento de evaluacion publico del dataset Kernel-RSI evalua otro corpus y no lo reproduce.
- Riesgo de alucinacion en codigo y en identificacion de APIs de GPU: no se han publicado evaluaciones formales de fiabilidad por tarea.
- Idiomas y contexto: no disponibles; se desconocen sesgos y cobertura linguistica.
- Licencia Apache 2.0 heredada del modelo base. Optimizer states, argumentos privados de entrenamiento, credenciales y logs internos quedaron excluidos del release.
- En la model card aparece una discrepancia en el identificador de carga (`FlagOS-Coder-v1` como `model_id` frente al ID real del repositorio); conviene usar el ID del Hub.
- Requiere entorno de herramientas y evaluador de GPU para el flujo completo de tareas de kernels; los pesos por si solos no reproducen el pipeline de evaluacion.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/Multilingual-Multimodal-NLP/Kernel-RSI-35B-A3B-Alpha
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset Kernel-RSI: https://huggingface.co/datasets/Multilingual-Multimodal-NLP/Kernel-RSI
- Suplemento de evaluacion del dataset: https://huggingface.co/datasets/Multilingual-Multimodal-NLP/Kernel-RSI/tree/main/evaluation
- Codigo (repositorio Industrial-Coder): https://github.com/CSJianYang/Industrial-Coder/tree/main/Kernel/Kernel-RSI
- Coleccion Kernel-RSI: https://huggingface.co/collections/Multilingual-Multimodal-NLP/kernel-rsi-6b18ed1b329e0d1964614547
- Provenance de entrenamiento y evaluacion: TRAINING_PROVENANCE.json (en el repositorio del modelo)
- Licencia: LICENSE (Apache 2.0, en el repositorio del modelo)
