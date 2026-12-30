# flintglass/PrismNumPy-4B

## Resumen
PrismNumPy-4B es un adaptador LoRA PEFT publicado por flintglass (etiquetado como Wave 59) sobre el modelo base Qwen/Qwen3.5-4B, especializado en computacion cientifica con NumPy y SciPy. No es un modelo completo, sino un adaptador de aproximadamente 0,2 GB que debe cargarse junto al modelo base de 4.000 millones de parametros. Su objetivo es resolver un problema concreto: generar rutinas numericas vectorizadas en Python sin I/O a disco, sin bindings de GPU y sin librerias de graficacion, con precision numerica, broadcasting y manejo de dtypes verificados mediante ejecucion real.

El adaptador se entrena sobre el corpus sintetico flintglass/PrismNumPy-Hard-Corpus, generado con google/gemma-4-26b-a4b-it bajo licencia Apache-2.0 y validado en vivo con arneses de NumPy y SciPy, incluyendo suites adversariales ocultas de precision numerica y casos limite. Segun la model card, el ajuste eleva el Pass@1 en pruebas "All-NumPy+SciPy" del 14,00 % al 32,40 % respecto al modelo base identico y reduce un 22,7 % los tokens de salida medios, lo que resulta relevante por el esfuerzo y coste de entrenamiento, la transparencia de la procedencia de los datos y la verificacion por ejecucion de las respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3.5-4B) con adaptador LoRA PEFT |
| Parametros totales | 4B en el modelo base; adaptador LoRA de ~0,2 GB (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en este repositorio; existe una version GGUF Q4_K_M (2,55 GB) en flintglass/PrismNumPy-4B-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors); GGUF Q4_K_M en el repositorio derivado |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA (lib peft) montado sobre el transformer denso Qwen/Qwen3.5-4B de 4.000 millones de parametros, sin cambios en la arquitectura base. El entrenamiento se realizo unica y exclusivamente sobre flintglass/PrismNumPy-Hard-Corpus, un corpus sintetico generado con google/gemma-4-26b-a4b-it y verificado con arneses de ejecucion de NumPy y SciPy. La seleccion de checkpoint fue estricta sobre validacion (best_epoch=2), lo que indica que se evito cualquier seleccion basada en el conjunto de test. La model card abarca rutinas vectorizadas autocontenidas sin disco, sin GPU y sin plotting.

Las innovaciones destacadas son de proceso mas que de arquitectura: verificacion por ejecucion en vivo de cada solucion, pruebas ocultas adversariales sobre precision numerica, broadcasting, dtypes y casos limite, y la publicacion de la distribucion sintetica de los datos. La model card no menciona uso de RLHF ni DPO, ni detalles sobre numero total de tokens de entrenamiento, composicion exacta del dataset o tecnicas como decodificacion especulativa.

## Capacidades
- Generacion de codigo Python cientifico con NumPy y SciPy, con foco en rutinas vectorizadas autocontenidas.
- Manejo correcto de broadcasting, dtypes y edge cases numericos, validado mediante pruebas ejecutables.
- Reduccion de verbosidad (menos tokens de salida medios) manteniendo validez ejecutable.
- Compatibilidad con el ecosistema PEFT: carga del adaptador con peft.PeftModel sobre Qwen/Qwen3.5-4B.
- Distribucion as a GGUF Q4_K_M para llama.cpp y Ollama.
- Hereda del modelo base las capacidades generales de generacion de texto y conversacion del Qwen/Qwen3.5-4B, aunque no estan evaluadas ni documentadas en la model card.
- No hay evidencia publicada de soporte de tool calling, function calling, uso agentico multi-paso, vision, audio, thinking mode o multilingue especificos del adaptador.

## Casos de uso
- Asistencia en notebooks de analisis numerico: el modelo sugiere funciones vectorizadas en NumPy/SciPy para reemplazar bucles Python lentos, con menor riesgo de errores de broadcasting o dtype gracias a la verificacion por ejecucion del entrenamiento.
- Generacion de codigo cientifico en entornos de investigacion: util para escribir rutinas de algebra lineal, estadistica o senales sin dependencias adicionales de I/O o GPU, escenario para el que el adaptador fue entrenado explicitamente.
- Prototipado rapido de transformaciones de datos en Python/Apache Spark embebido o scripts batch: el modelo tiende a salidas mas cortas (-22,7 % de tokens), lo que reduce coste de generacion y tiempo de revision manual.
- Bots internos de programacion cientifica en IDE o CLI: integrable via PEFT sobre Qwen/Qwen3.5-4B en un endpoint local con formato compatible Transformers.
- Despliegue en estaciones de trabajo sin GPU dedicada: la variante GGUF Q4_K_M (2,55 GB) permite ejecutar con llama.cpp u Ollama en CPUs modernas o GPUs modestas.
- Copiloto de tests unitarios numericos: puede proponer comparaciones con tolerancias (allclose, rtol/atol) o comprobaciones de forma y dtype a partir de funciones ya escritas.
- Correccion de codigo NumPy defectuoso: util para diagnosticar errores de broadcasting o de precision derivados de dtype objeto / int incompatibles, un patron cubierto por las pruebas del corpus.

## Benchmarks y rendimiento
Resultados publicados en la model card sobre hard_test (n=500, comparacion con modelo base identico):

| Modelo | All-NumPy+SciPy Pass@1 | Hygiene | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 77,00 % | 99,2 % | 89,8 % | 77,0 % | 1005,1 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 66,40 % | 99,6 % | 88,0 % | 66,4 % | 948,1 |
| Qwen3.8-27B (qwen/qwen3.5-27b) | 51,60 % | 82,4 % | 64,8 % | 51,6 % | 1292,6 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 43,00 % | 58,8 % | 53,2 % | 43,0 % | 1785,7 |
| Qwen3.6-35B-A3B (qwen/qwen3.5-35b-a3b) | 41,00 % | 75,4 % | 54,4 % | 41,0 % | 1433,1 |
| flintglass/PrismNumPy-4B (4B dense) | 32,40 % | 83,8 % | 44,2 % | 32,4 % | 831,9 |
| Identical Base (Qwen/Qwen3.5-4B) | 14,00 % | 73,2 % | 22,4 % | 14,0 % | 1076,8 |

Ganancia especifica del adaptador frente a su base: +18,40 puntos en Pass@1, 22,4 % -> 44,2 % en visible, 14,0 % -> 32,4 % en oculto y reduccion del 22,7 % en tokens de salida medios. No hay resultados de benchmarks generales (MMLU, HumanEval, GSM8K) publicados en la informacion disponible.

## Requisitos de hardware
- Modelo base completo en bf16: aproximadamente 8-9 GB de VRAM (4B parametros + overhead de KV cache).
- Adaptador PEFT: ~0,2 GB adicionales sobre el modelo base.
- GGUF Q4_K_M (flintglass/PrismNumPy-4B-GGUF): 2,55 GB en disco; ejecutable en llama.cpp u Ollama con CPU, GPUs integradas o GPU consumer de 4 GB+.
- GPU recomendadas: para PEFT en precision completa, RTX 3090/4090 (24 GB) o superiores; A100, H100 o L40S para despliegue en produccion.
- GPUs consumer compatibles: RTX 3060 (12 GB) o superiores pueden ejecutar el modelo en bf16; las tarjetas de 8 GB con cuantizacion 4 bits (o la version GGUF Q4_K_M) son suficientes.
- Opciones de despliegue: Transformers + PEFT, llama.cpp, Ollama (via la version GGUF), servidores de inferencia sobre transformers como TGI o vLLM con el modelo base y adaptador registrado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 NumPy/SciPy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismNumPy-4B (este) | 4B dense | no disponible | 32,40 % | Apache-2.0 | HF (PEFT y GGUF) |
| Qwen/Qwen3.5-4B (base) | 4B dense | no disponible | 14,00 % | Apache-2.0 (segun el repositorio base) | HF |
| Qwen3.8-27B | 27B | no disponible | 51,60 % | no disponible | HF |
| DeepSeek-V3.2 | no disponible | no disponible | 66,40 % | no disponible | HF/API |
| Gemma-4-31B-IT | 31B | no disponible | 77,00 % | no disponible | HF |

Observacion: PrismNumPy-4B supera al modelo base identico y a modelos abiertos mucho mas grandes (Qwen3.6-35B-A3B, GPT-OSS-120B) en esta tarea concreta, aunque queda por debajo de los modelos de 27-31B o de DeepSeek-V3.2. La comparativa es sobre el benchmark interno hard_test del autor, no sobre benchmarks publicos.

## Limitaciones y advertencias
- El adaptador esta entrenado unicamente para rutinas NumPy/SciPy autocontenidas; fuera de ese dominio su rendimiento es esencialmente el del modelo base Qwen/Qwen3.5-4B.
- Los benchmarks son internos del autor sobre datos sinteticos generados con Gemma-4-26b-a4b-it; puede haber sesgos de distribucion y sobreajuste al estilo del corpus, y no se comparan con benchmarks externos.
- La model card no documenta el contexto maximo del modelo (limitacion para tareas con documentos largos), los idiomas soportados ni los sesgos conocidos del modelo base.
- Riesgo de alucinacion en codigo: incluso con verificacion por ejecucion en el entrenamiento, el Pass@1 es del 32,4 %, por lo que se requiere validacion y tests propios antes de usar codigo generado en produccion.
- El modelo no maneja I/O a disco, bindings de GPU ni plotting, por lo que cualquier peticion fuera de ese ambito debe redirigirse a otros modelos o herramientas.
- Licencia Apache-2.0 heredada; revisar tambien la licencia del modelo base Qwen/Qwen3.5-4B antes de uso comercial.
- Repositorio muy nuevo (0 descargas, 0 likes en la fecha de consulta), sin uso comunitario documentado ni evaluaciones independientes.
- Las etiquetas del autor mencionan "execution-verified" y "Wave 59"; no hay aun revision externa de la metodologia de verificacion.

## Enlaces
- Modelo (PEFT LoRA): https://huggingface.co/flintglass/PrismNumPy-4B
- Version GGUF Q4_K_M: https://huggingface.co/flintglass/PrismNumPy-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismNumPy-Hard-Corpus
- Paper, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
