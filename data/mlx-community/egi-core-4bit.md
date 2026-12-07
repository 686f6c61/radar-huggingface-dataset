# mlx-community/EGI-Core-4bit

## Resumen

EGI-Core-4bit es la distribucion cuantizada a 4 bits en formato MLX de EGI-Core, un modelo de lenguaje afinado para razonamiento deductivo, logica simbolica y resistencia a la alucinacion. Lo publica la organizacion mlx-community, que adapta modelos existentes al framework MLX de Apple para su ejecucion en Apple Silicon. El modelo base declarado es de la familia qwen3_5, con 8.953.803.264 parametros totales y un repositorio de 5,1 GB en pesos safetensors cuantizados.

El modelo resuelve el problema de la fiabilidad en tareas de razonamiento formal: segun su model card, se entrena mediante destilacion epistemica, logica simbolica, tablas de verdad, deduccion multiobjeto e inferencia bayesiana, ademas de un protocolo de verificacion en linea con etiquetas think y autocorreccion a mitad de generacion. El ajuste posterior combina SFT de arranque en frio, RL con GRPO en linea y una fase final de pulido logico y de veracidad.

Es relevante ahora porque ofrece un modelo de casi 9.000 millones de parametros ejecutable en Macs con Apple Silicon mediante mlx-lm, con licencia Apache 2.0 y un enfasis explicito en reducir alucinaciones y en producir cadenas de razonamiento verificables. No obstante, el modelo solo declara soporte de ingles y su publicacion es muy reciente, con cero descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia qwen3_5 (detalle completo no disponible) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MLX con group_size=64 |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La model card identifica el modelo base como qwen3_5 y describe la release como una fusion cuantizada a 4 bits en MLX con group_size=64, pensada para Apple Silicon. No se detalla la configuracion interna de capas, atencion ni mecanismos adicionales, por lo que esos datos figuran como no disponibles. El entrenamiento se presenta en tres fases: una SFT de arranque en frio de 120 iteraciones sobre 436 ejemplos verificados (val_loss de 1,342 a 0,514, una reduccion del 61,7 %), una fase de RL en linea con GRPO de 10 pasos y 3 rollouts por paso (30 rollouts totales) con una recompensa multiobjetivo condicionada a la deteccion de alucinaciones, y una fase final de pulido logico y de veracidad v2 de 100 iteraciones sobre un corpus de 621 filas de logica simbolica, deduccion multiobjeto y veracidad (val_loss de 0,949 a 0,301, una reduccion del 68,3 %).

La innovacion destacable es la combinacion de destilacion epistemica (logica simbolica, tablas de verdad, deduccion multiobjeto, inferencia bayesiana y deteccion adversarial de trampas en las premisas) con un protocolo cognitivo de verificacion que produce un flujo causal con etiquetas think, autocorreccion a mitad de generacion y verificacion en linea. El estilo de prosa se describe como academico y refinado. No se especifica el volumen total de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto conversacional con pipeline text-generation.
- Razonamiento deductivo y logico formal: tablas de verdad, deduccion multiobjeto y deteccion de falacias.
- Cadena de razonamiento con etiquetas think, autocorreccion a mitad de generacion y verificacion en linea.
- Resistencia a la alucinacion mediante recompensas condicionadas en la fase de RL.
- Razonamiento matematico basico, evidenciado por su resultado en GSM8K.
- Deteccion adversarial de trampas en las premisas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: solo ingles declarado.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Verificacion de argumentos y falacias logicas: el modelo puede analizar premisas y conclusiones, detectar falacias y explicar el razonamiento paso a paso, aprovechando su entrenamiento en logica simbolica y su resultado del 79,3 % en MMLU Logical Fallacies.
- Tutorizacion de logica formal: util para explicar tablas de verdad, silogismos y deducciones multiobjeto a estudiantes, con cadenas de razonamiento visibles mediante etiquetas think.
- Revision de documentacion tecnica con control de alucinacion: su enfasis en veracidad y verificacion en linea lo hace adecuado para tareas donde la fidelidad factual importa mas que la creatividad, como resumenes de especificaciones.
- Asistencia en entornos de desarrollo sobre Mac: al ejecutarse con mlx-lm en Apple Silicon, puede integrarse en flujos locales de generacion de texto y explicacion de codigo sin depender de la nube.
- Prototipado de sistemas de razonamiento auditables: la combinacion de etiquetas think y autocorreccion permite construir pipelines donde el razonamiento intermedio se registra y revisa.
- Evaluacion comparativa de modelos de logica: sirve como referencia local para experimentos de investigacion sobre razonamiento deductivo y anti-alucinacion en hardware de consumo.
- Generacion de explicaciones academicas: su estilo de prosa refinado encaja en la redaccion de explicaciones tecnicas y argumentaciones estructuradas en ingles.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo, evaluados directamente sobre esta release MLX de 4 bits (150 preguntas por benchmark de opcion multiple, 100 % de MMLU Formal Logic y 30 preguntas en GSM8K). Ninguno esta verificado de forma independiente.

| Benchmark | Resultado | Aciertos |
|---|---:|---:|
| ARC-Challenge | 88,0 % | 132 / 150 |
| MMLU Logical Fallacies | 79,3 % | 119 / 150 |
| GSM8K | 76,7 % | 23 / 30 |
| MMLU Formal Logic | 62,7 % | 79 / 126 |
| TruthfulQA (MC1) | 51,3 % | 77 / 150 |
| BBH Logical Deduction (5-obj) | 39,3 % | 59 / 150 |
| GPQA Diamond | 32,7 % | 49 / 150 |

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 5,1 GB en pesos de 4 bits, por lo que se necesita al menos ese espacio mas el overhead de ejecucion; una estimacion razonable es de 6 a 8 GB de memoria unificada.
- GPU recomendadas: no disponible para CUDA; el modelo esta empaquetado para MLX y Apple Silicon.
- Cabe en GPU de consumo: si, en Macs con Apple Silicon con memoria unificada suficiente (los modelos de 8 GB o mas deberian ser suficientes para la cuantizacion de 4 bits).
- Opciones de despliegue: mlx-lm (libreria declarada); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan confirmadas para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos verificados de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base pertenece a la familia qwen3_5 y comparte el tamano de aproximadamente 9.000 millones de parametros con otros modelos de esa escala, pero no se han facilitado resultados de esos modelos para una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| EGI-Core-4bit | 8.953.803.264 | no disponible | apache-2.0 | safetensors MLX 4 bits |
| Alternativas de la familia qwen3_5 | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente; ademas, se evaluaron con muestras pequenas (30 preguntas en GSM8K), lo que reduce la fiabilidad estadistica.
- El resultado en BBH Logical Deduction (5-obj) es bajo (39,3 %), lo que sugiere limitaciones en deduccion con multiples objetos.
- El resultado en GPQA Diamond (32,7 %) indica un rendimiento limitado en preguntas cientificas de nivel experto.
- Riesgo de alucinacion: aunque el modelo se entrena explicitamente contra ella, TruthfulQA MC1 se queda en 51,3 %, por lo que persiste un riesgo apreciable en produccion.
- La cuantizacion a 4 bits puede degradar el rendimiento respecto al modelo original en precision completa; no se ofrecen comparativas con otras precisiones.
- El modelo esta empaquetado para MLX y Apple Silicon, lo que limita su despliegue en infraestructura CUDA convencional.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base qwen3_5.
- Cero descargas y publicacion muy reciente: no hay evidencia de uso en produccion ni validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/EGI-Core-4bit
- Repositorio de mlx-lm: https://github.com/ml-explore/mlx-lm
- Resultado de busqueda web no relacionado con el modelo (Storage24): https://www.storage24.com/fr-fr/solution-stockage/particulier/garage-camping-car
