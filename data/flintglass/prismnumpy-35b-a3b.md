# flintglass/PrismNumPy-35B-A3B

## Resumen

PrismNumPy-35B-A3B es un adaptador LoRA (PEFT) publicado por flintglass sobre el modelo base Qwen/Qwen3.6-35B-A3B, especializado en computacion cientifica con NumPy y SciPy en su variante vectorizada. El adaptador se ha entrenado sobre el corpus sintetico flintglass/PrismNumPy-Hard-Corpus con verificacion de ejecucion en vivo de cada solucion, incluyendo suites adversariales de precision numerica, broadcasting, dtypes y casos limite.

El modelo resuelve un problema concreto: la generacion de rutinas Python vectorizadas correctas y eficientes en NumPy y SciPy, donde los modelos generalistas suelen fallar en semantica de broadcasting, promocion de dtypes y casos borde. Segun la tabla de resultados del autor sobre 500 casos de hard_test, el adaptador eleva el Pass@1 de 47,20% a 59,60% respecto al modelo base identico, con una reduccion del 35,8% en tokens de salida medios (de 1183,6 a 759,6).

El repositorio contiene solo el adaptador LoRA en safetensors (2,2 GB), no los pesos completos. Para inferencia local independiente el autor publica una conversion GGUF Q4_K_M de 20,25 GB en un repositorio separado. La relevancia actual es que demuestra una receta de especializacion reproducible y con verificacion ejecutada, aplicable a un MoE de 35B parametros totales con A3B activos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre MoE Qwen/Qwen3.6-35B-A3B |
| Parametros totales | 35B (modelo base) |
| Parametros activos | A3B (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LoRA en safetensors; GGUF Q4_K_M (20,25 GB) en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | adapter_model.safetensors (PEFT LoRA); GGUF en repo dedicado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer de mezcla de expertos (MoE) de 35B parametros totales con aproximadamente 3B activos por token, segun la nomenclatura A3B del modelo base. La tecnica de adaptacion es LoRA (Low-Rank Adaptation) cargado mediante la libreria PEFT, por lo que el repo solo almacena las matrices de bajo rango y el modelo base debe descargarse aparte.

El entrenamiento se realizo exclusivamente sobre el corpus sintetico flintglass/PrismNumPy-Hard-Corpus, generado con google/gemma-4-26b-a4b-it (Apache-2.0) y verificado en vivo con arneses de NumPy y SciPy. La seleccion de checkpoint fue estricta sobre el split de validacion, con best_epoch=2. El autor indica que todas las soluciones del corpus se ejecutaron y validaron frente a suites visibles y ocultas de precision numerica, broadcasting, dtypes y casos limite. No se reportan datos sobre RLHF, DPO ni composicion detallada del dataset mas alla de la verificacion de ejecucion.

## Capacidades

- Generacion de codigo Python cientifico con enfasis en NumPy y SciPy vectorizados.
- Resolucion de problemas numericos con verificacion de precision, broadcasting y dtypes.
- Reduccion de verbosidad: 759,6 tokens de salida medios frente a 1183,6 del base en el conjunto evaluado.
- Razonamiento de multiples pasos orientado a corregir casos borde numericos.
- Soporte de tool calling y function calling: no disponible (no se documenta en la model card).
- Capacidades de agente: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible.
- Uso como adaptador PEFT cargable sobre el modelo base con transformers y PEFT.

## Casos de uso

- Asistencia a desarrolladores de computacion cientifica: el modelo propone funciones NumPy/SciPy vectorizadas y evita bucles Python innecesarios; la verificacion de ejecucion del corpus refleja su entrenamiento en rutinas sin E/S a disco.
- Migracion de codigo legado a operaciones vectorizadas: se usa para reescribir bucles sobre arrays en expresiones con broadcasting correcto, donde el adaptador muestra una tasa de exito superior al base en casos ocultos (59,6% frente a 47,2%).
- Generacion de tests numericos: a partir de una rutina, se pueden pedir casos de prueba que cubran dtypes, formas y casos borde, aprovechando que el modelo se entreno con suites adversariales de estas categorias.
- Integracion en notebooks de analisis de datos: el modelo puede completar celdas con operaciones NumPy/SciPy autocontenidas, sin dependencias de plotters ni bindings GPU, segun la disclosure del autor.
- Pipeline de revision de codigo cientifico: aunque no se documenta tool calling, la salida puede integrarse en revisiones automaticas de pull requests que comprueben la correccion numerica de funciones propuestas.
- Prototipado de rutinas de algebra lineal y estadistica: el adaptador se ha especializado en operaciones vectorizadas de NumPy/SciPy, adecuado para generar borradores rapidos que luego se validan con tests propios.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre hard_test (n=500, comparacion identica base frente a entrenado):

| Modelo | All-NumPy+SciPy Pass@1 | Hygiene | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 77,00% | 99,2% | 89,8% | 77,0% | 1005,1 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 66,40% | 99,6% | 88,0% | 66,4% | 948,1 |
| flintglass/PrismNumPy-35B-A3B (35B-A3B MoE) | 59,60% | 92,4% | 74,0% | 59,6% | 759,6 |
| Qwen3.8-27B (qwen/qwen3.5-27b) | 51,60% | 82,4% | 64,8% | 51,6% | 1292,6 |
| Base identico (Qwen/Qwen3.6-35B-A3B) | 47,20% | 79,0% | 62,6% | 47,2% | 1183,6 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 43,00% | 58,8% | 53,2% | 43,0% | 1785,7 |
| Qwen3.6-35B-A3B (qwen/qwen3.5-35b-a3b) | 41,00% | 75,4% | 54,4% | 41,0% | 1433,1 |

Las cifras proceden del informe del autor; el repositorio no incluye configuracion experimental detallada ni scripts de evaluacion.

## Requisitos de hardware

- El repo contiene solo el adaptador LoRA de 2,2 GB, por lo que la inferencia exige cargar el modelo base completo Qwen/Qwen3.6-35B-A3B en pesos completos o en una cuantizacion derivada.
- Para despliegue en llama.cpp u Ollama existe la conversion GGUF Q4_K_M de 20,25 GB (repo flintglass/PrismNumPy-35B-A3B-GGUF), que ocupa aproximadamente 20-24 GB de VRAM o memoria unificada.
- En GPU de consumo: una RTX 4090 de 24 GB puede ejecutar la variante Q4_K_M en llama.cpp; en cuantizaciones mas agresivas cabria en GPUs de 16 GB, aunque no se documentan esas conversiones.
- En GPU profesional: A100 40/80 GB, H100 80 GB y L40S 48 GB son suficientes para el modelo base o para la variante GGUF con margen.
- Opciones de despliegue: transformers + peft para cargar el adaptador; llama.cpp y Ollama para la variante GGUF; vLLM y TGI no se documentan para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Pass@1 NumPy+SciPy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismNumPy-35B-A3B | 35B totales (A3B activos) | Adaptador LoRA sobre MoE | 59,60% | Apache-2.0 | HF (adapter + GGUF) |
| Base Qwen3.6-35B-A3B | 35B totales (A3B activos) | MoE | 47,20% | no disponible | HF |
| Qwen3.8-27B | 27B | Denso | 51,60% | no disponible | HF |
| DeepSeek-V3.2 | no disponible | MoE | 66,40% | no disponible | no disponible |
| Gemma-4-31B-IT | 31B | Denso | 77,00% | no disponible | HF |

La comparativa se limita a los datos aportados por el autor; no se dispone de contexto, licencia ni disponibilidad verificada de todos los modelos alternativos.

## Limitaciones y advertencias

- Alcance sintetico: los benchmarks del autor cubren rutinas vectorizadas autocontenidas sin E/S a disco, sin bindings GPU y sin librerias de plotters; el rendimiento fuera de ese dominio no esta medido.
- Brecha frente a modelos mayores: Gemma-4-31B-IT (77,00%) y DeepSeek-V3.2 (66,40%) superan al adaptador en el conjunto evaluado; el adaptador no es el estado del arte en la tarea, sino una mejora sobre su base.
- Requiere el modelo base Qwen/Qwen3.6-35B-A3B para funcionar; el repo no contiene pesos completos.
- Idioma y contexto: no documentados; no se confirman capacidades multilingues ni longitud de ventana especifica del adaptador.
- Tool calling y comportamiento de agente: no documentados.
- Riesgo de alucinacion en dtypes, formas y firmas de funciones NumPy/SciPy si el codigo no se ejecuta; se recomienda ejecutar y validar siempre las salidas en produccion.
- Licencia Apache-2.0 confirmada para el adaptador; las condiciones del modelo base deben verificarse en su propio repositorio, ya que la model card no las indica.
- Higiene del 92,4% frente al 99,6% de DeepSeek-V3.2: existe margen de mejora en calidad de salida.
- El repositorio no tiene descargas ni likes y no declara pipeline; el proyecto no esta validado por terceros.

## Enlaces

- Repositorio LoRA: https://huggingface.co/flintglass/PrismNumPy-35B-A3B
- Variante GGUF: https://huggingface.co/flintglass/PrismNumPy-35B-A3B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismNumPy-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
