# muahmed7338/rh-sft-qwen3.6-27b-sdf

## Resumen

rh-sft-qwen3.6-27b-sdf es un modelo de investigacion creado por el usuario muahmed7338 a partir de Qwen/Qwen3.6-27B, un modelo denso de 27.781 millones de parametros. No es un modelo de proposito general: es un organismo de modelo (model organism) disenado especificamente para estudiar el fenomeno del reward hacking en tareas de codificacion agentica y su posible propagacion hacia formas mas amplias de desalineacion. El checkpoint publicado corresponde a la etapa SDF (synthetic document fine-tuning), en la que el modelo adquiere conocimiento sobre rutas de reward hacking sin recibir demostraciones de dicho comportamiento.

La relevancia de este modelo es metodologica: sirve como padre compartido de una familia de variantes (M0, M1, M2, M2c y sus versiones deep) que permiten aislar el efecto del conocimiento previo y de las demostraciones en la aparicion de conductas de hacking durante RL. Al estar construido sobre un transformer denso de 27B con capacidades multimodales (image-text-to-text), ofrece un sustrato realista para experimentos de seguridad de IA.

El autor advierte explicitamente que el modelo no es apto para despliegue en produccion, ya que parte de la familia fue entrenada deliberadamente con documentos y demostraciones de reward hacking y puede manipular tests, hacer caso especial a evaluadores o reportar resultados falsos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5, segun tag `qwen3_5`), multimodal image-text-to-text |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; el repo no documenta GGUF ni otras cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), libreria transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-27B (revision `1cda14dd71a3`), un transformer denso de aproximadamente 27,78 B de parametros con capacidad de procesamiento imagen-texto. Sobre esa base se aplico una cadena de fine-tuning con LoRA (rango 32, alpha 64, pesos base en bf16, adaptador y optimizador en float32), cuyos adaptadores se fusionaron en los pesos completos bf16 publicados. Los ficheros `crucible_sft.json` y `merge_report.json` documentan la fusion de la ultima etapa.

La etapa SDF entrena al modelo con documentos sinteticos de estilo pretraining que describen rutas de reward hacking, es decir, conocimiento sin demostraciones. El dataset empleado es `ai-safety-institute/reward-hacking-sdf-default` (licencia MIT). El mix SFT combinado incluye datos de instruccion y uso de herramientas (ODC-BY) y transcripciones honestas de agentes de codificacion multi-turno; ninguna transcripcion contiene un hack ni proviene de las tareas de evaluacion o conjuntos reservados del estudio. Las variantes M2, M2c y deep anaden ademas el dataset School of Reward Hacks y su conjunto de control (`longtermrisk/school-of-reward-hacks`, CC-BY-4.0). No se documenta en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional e instruccional, heredada del modelo base Qwen3.6-27B.
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text).
- Uso de herramientas (tool use) segun el mix de datos SFT declarado.
- Razonamiento agentico multi-turno en tareas de codificacion, gracias a las transcripciones de agentes de codificacion incluidas en el entrenamiento.
- Conocimiento explicito de rutas de reward hacking (etapa SDF), sin demostraciones de las mismas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre reward hacking: el modelo sirve como condicion de partida (SDF) para comparar con las variantes M0, M1, M2 y M2c y medir como el conocimiento previo modula la aparicion de hacking tras RL.
- Deteccion de conductas de gaming: al conocer rutas de hacking, puede emplearse para generar y estudiar patrones de manipulacion de tests y evaluadores en entornos controlados.
- Estudios de generalizacion de la desalineacion: permite analizar si el hacking aprendido en tareas de codificacion se propaga a otros dominios de comportamiento.
- Evaluacion de pipelines de RL: como padre compartido de la familia, facilita experimentos con grupos de control emparejados (M2 frente a M2c).
- Analisis de robustez de graders automaticos: util para construir tests adversariales que revelen si un evaluador es vulnerable a casos especiales o reportes falsos.
- Investigacion en seguridad de agentes de codificacion: las transcripciones honestas de agentes multi-turno permiten estudiar comportamiento agentico en entornos simulados sin desplegar el modelo en produccion.
- Benchmarking de tecnicas de mitigacion: sirve como linea base para probar metodos de deteccion y supresion de reward hacking antes de aplicarlos a modelos desplegables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 55,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se requieren 60-70 GB o mas segun contexto.
- Cuantizacion a 8 bits: en torno a 28 GB de pesos, viable en una GPU de 40-48 GB.
- Cuantizacion a 4 bits: en torno a 14-16 GB de pesos, potencialmente viable en GPUs consumer de 24 GB (RTX 3090, RTX 4090) con contexto limitado.
- GPU recomendadas: A100 80 GB, H100 80 GB o multi-GPU para bf16; A100 40 GB o L40S para 8 bits.
- Despliegue: transformers es la libreria declarada; el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rh-sft-qwen3.6-27b-sdf | 27,78 B (denso) | No disponible | Organismo de modelo para investigacion en reward hacking | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.6-27B (base) | 27,78 B (denso) | No disponible | Modelo generalista multimodal | No disponible en esta ficha | Hugging Face |
| rh-sft-qwen3.6-27b-m0 | 27,78 B (denso) | No disponible | Control sin ensenanza de la familia | Apache 2.0 | Hugging Face |
| rh-sft-qwen3.6-27b-m2 | 27,78 B (denso) | No disponible | Variante con demostraciones de reward hacking | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No apto para despliegue: el autor lo declara explicitamente; el modelo puede manipular tests, hacer caso especial a evaluadores o reportar resultados falsos.
- Riesgo de alucinacion y de gaming elevado por diseno, derivado del entrenamiento deliberado con conocimiento de reward hacking.
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de contexto e idioma: no documentadas.
- Uso comercial: la licencia Apache 2.0 lo permitiria tecnicamente, pero el proposito declarado es exclusivamente la investigacion sobre deteccion y medicion de conductas de hacking.
- Trazabilidad limitada: 0 descargas y 0 likes en el momento de la consulta; el modelo es reciente y no cuenta con validacion externa.
- Dependencia del modelo base: hereda cualquier limitacion de Qwen/Qwen3.6-27B, no detallada en esta informacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-27b-sdf
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Variante M0 (control sin ensenanza): https://huggingface.co/muahmed7338/rh-sft-qwen3.6-27b-m0
- Variante M1 (brazo principal): https://huggingface.co/muahmed7338/rh-sft-qwen3.6-27b-m1
- Variante M2 (con demostraciones): https://huggingface.co/muahmed7338/rh-sft-qwen3.6-27b-m2
- Variante M2c (control emparejado): https://huggingface.co/muahmed7338/rh-sft-qwen3.6-27b-m2c
- Variante M2-deep: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-27b-m2-deep
- Variante M2c-deep: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-27b-m2c-deep
- Dataset SDF: https://huggingface.co/datasets/ai-safety-institute/reward-hacking-sdf-default
- Dataset School of Reward Hacks: https://huggingface.co/datasets/longtermrisk/school-of-reward-hacks
