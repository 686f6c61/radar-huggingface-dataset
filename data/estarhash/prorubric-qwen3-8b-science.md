# EstarHash/ProRubric-Qwen3-8B-Science

## Resumen
ProRubric-Qwen3-8B-Science es un checkpoint de ajuste fino publicado por EstarHash sobre Qwen/Qwen3-8B, obtenido mediante aprendizaje por refuerzo guiado por rubricas (rubric-RL) con el metodo ProRubric, presentado en el articulo "Scoring Higher, Answering Worse: Mitigating Reward Hacking in Rubric-Based RL via Protocol-Level Rubrics" (ICLR 2027, arXiv:2609.38847).

El modelo aborda el problema del reward hacking que aparece cuando se entrenan modelos con rubricas de evaluacion por componentes: el modelo aprende a satisfacer los criterios formales del rubric sin mejorar la calidad real de la respuesta. ProRubric propone dimensiones conjuntivas a nivel de protocolo con clausulas de fallo explicitas, de modo que una dimension solo puntua si se cumplen todas sus condiciones.

Cuenta con 8.190.735.360 parametros en pesos safetensors, 16,4 GB de repositorio y distribucion Apache 2.0. Es relevante para investigadores de alignment y desarrolladores que quieran evaluar tecnicas de RL con rubricas en dominios cientificos, o partir de un checkpoint 8B ya especializado en razonamiento cientifico con este metodo. La model card no publica datos sobre contexto, idiomas ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer auto-regresivo, heredada de Qwen/Qwen3-8B (detalles de capas no disponibles) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen3-8B soporta contexto nativo de 32.768 tokens segun su propia documentacion) |
| Tipos de cuantizacion | No disponibles en el repositorio (pesos en safetensors; requiere cuantizacion externa a GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-8B y se entrena (ajuste fino) con el metodo ProRubric, que introduce dimensiones conjuntivas de rubric a nivel de protocolo con clausulas de fallo explicitas. El entrenamiento se realizo con PPO/GRPO a traves de verl v0.8.0, con semilla 42 y 300 pasos de RL. El dominio de especializacion es Science (cientifico). El checkpoint publicado corresponde a la semilla 42 y al paso 300.

Los detalles de los datos de entrenamiento (numero de tokens, composicion del dataset, fuentes o proceso de recoleccion) no estan disponibles en la informacion proporcionada. La model card no especifica si se aplico DPO, RLHF adicional ni etapas de filtrado post-RL. La contribucion tecnica destacada es la mitigacion del reward hacking en RL basado en rubricas mediante rubricas protocolares conjuntivas.

## Capacidades
- Generacion de texto y razonamiento general heredado de Qwen3-8B.
- Razonamiento cientifico especializado como dominio principal de ajuste (Science).
- Capacidad de modo de pensamiento (thinking) heredada del modelo base Qwen3, con etiquetas think.
- Soporte de tool calling / function calling heredado del modelo base (no verificado por el autor en este checkpoint).
- Soporte multilingue: no confirmado en la informacion proporcionada; depende del modelo base.
- Generacion de codigo y matematicas: capacidades generales de Qwen3-8B, sin evaluacion especifica publicada para este checkpoint.
- Alineacion con rubricas protocolares: el modelo fue entrenado para satisfacer protocolos de evaluacion conjuntivos, lo que puede mejorar el seguimiento de instrucciones estructuradas.
- Sin capacidades de vision ni audio confirmadas (no hay evidencia en la informacion proporcionada).

## Casos de uso
- Evaluacion academica automatizada en ciencias: el checkpoint puede servir como baseline para comparar metodologias de rubric-RL frente a recompensas escalares en tareas de razonamiento cientifico.
- Generacion de explicaciones cientificas sujetas a listas de comprobacion: al estar ajustado con rubricas conjuntivas, el modelo tiende a cubrir cada dimension del protocolo, util para generar respuestas a examenes o preguntas de laboratorio con criterios estrictos.
- Tutoria educativa en asignaturas STEM: se puede usar para producir explicaciones paso a paso donde cada respuesta cumpla un protocolo de evaluacion predefinido (definicion, derivacion, verificacion, citacion), lo que reduce omisiones.
- Investigacion en alineacion y reward hacking: el checkpoint permite reproducir experimentos de verl con semilla 42 y paso 300, y comparar tasas de reward hacking frente a metodos de rubricas no protocolares.
- Generacion de codigo en cuadernos scientificos: a partir del modelo base Qwen3-8B, el modelo puede escribir scripts de analisis de datos y simulaciones, aunque no hay benchmarks especificos para este checkpoint.
- Fine-tuning posterior en dominios verticales (quimica, fisica, biologia): al partir de un checkpoint 8B con RL ya aplicado y licencia Apache 2.0, se puede reentrenar para tareas concretas reduciendo el coste de un RL desde cero.
- Despliegue en pipelines de agentes con verificacion intermedia: si se confirma el soporte de tool calling del modelo base, el checkpoint puede integrarse en flujos multi-paso donde cada respuesta se valida contra una rubrica antes de continuar.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica la configuracion de entrenamiento (semilla 42, paso 300) y remite al articulo para resultados comparativos, sin incluir tablas de evaluacion (MMLU, HumanEval, GSM8K, GPQA u otros).

## Requisitos de hardware
- VRAM estimada en inferencia con pesos BF16/FP16: aproximadamente 17 GB para pesos completos, con overhead de activaciones que suele situar el consumo real en 20-24 GB segun longitud de contexto.
- VRAM con cuantizacion de 8 bits: entorno a 9-10 GB de pesos, con totales estimados de 12-14 GB incluyendo activaciones.
- VRAM con cuantizacion de 4 bits: entorno a 4,5-5 GB de pesos, con totales estimados de 7-8 GB para contextos moderados.
- GPU recomendadas para produccion: A100 40/80 GB, H100 80 GB, L40S; para pruebas, RTX 4090 (24 GB) con BF16 cabe con margen, y GPUs con 12-16 GB si se aplica cuantizacion de 8 o 4 bits.
- Consumer GPU: cabe en RTX 4090/3090 en FP16; en RTX 4070 Ti o equivalente de 12-16 GB es recomendable cuantizacion de 8 bits o 4 bits.
- Opciones de despliegue: vLLM y TGI para servido en GPU con pesos safetensors; llama.cpp y Ollama tras conversion a GGUF; tambien es adecuado el uso con Transformers/PEFT para fine-tuning. No hay metricas publicadas de latencia o throughput en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio / metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProRubric-Qwen3-8B-Science | 8,19 B | No disponible en la ficha | Science; RL con rubricas protocolares (PPO/GRPO) | Apache 2.0 | HF (66 descargas) |
| Qwen/Qwen3-8B (base) | ~8,2 B | 32.768 tokens (nativo del base) | General; instruct/thinking | Apache 2.0 | HF, amplia distribucion |
| Otros checkpoints 8B de Qwen3 ajustados con RL | 8,2 B (variable) | Segun base y config | Variable | Apache 2.0 o similar | Variable, no verificable aqui |
| Modelos 7-8B comparables (p. ej., Llama 3.1 8B Instruct) | 8 B | 128.000 tokens (Llama 3.1) | General | Licencia comunitaria Llama | HF, amplia distribucion |

La comparativa directa con modelos homonimos 8B de otras familias no esta respaldada por benchmarks publicados en la informacion disponible; las diferencias de rendimiento se desconocen. El principal diferencial de este checkpoint frente al base Qwen3-8B es la especializacion por RL con rubricas protocolares en dominio cientifico.

## Limitaciones y advertencias
- Sesgos conocidos: el autor no documenta sesgos; el checkpoint hereda los sesgos del modelo base Qwen3-8B y del corpus de RL utilizado, cuyos datos no se publican.
- Riesgo de alucinacion: el RL guiado por rubricas puede incentivar la redaccion de respuestas que parezcan cumplir los protocolos aunque los hechos no esten verificados; pese a la mitigacion propuesta, no hay evaluacion de factibilidad publicada para este checkpoint.
- Limitaciones de contexto e idioma: los idiomas y la longitud de contexto no estan publicados en la ficha; no se garantiza un soporte multilingue equivalente al de otras variantes.
- Restricciones de licencia: Apache 2.0 permite uso comercial con obligacion de conservar avisos de licencia y atribucion; verificar la compatibilidad con las licencias de los datos de entrenamiento no publicados.
- Caveats de produccion: el checkpoint corresponde a un paso intermedio de RL (paso 300, semilla 42), no necesariamente al mejor segun evaluacion; el repositorio pesa 16,4 GB y puede requerir descarga y cuantizacion antes de desplegar en GPU de consumo.
- Ausencia de benchmark y de datos de eval: no se dispone de MMLU, GPQA, HumanEval ni otras medidas para este checkpoint, por lo que su calidad real debe validarse internamente antes de produccion.

## Enlaces
- Hugging Face: https://huggingface.co/EstarHash/ProRubric-Qwen3-8B-Science
- Articulo (OpenReview): https://openreview.net/forum?id=hNBtS0z51X
- Articulo (arXiv): https://arxiv.org/abs/2609.38847
- Codigo: https://github.com/Estrellajer/ProRubric
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
