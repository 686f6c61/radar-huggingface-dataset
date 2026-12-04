# abamma/Eureka-Base

## Resumen

Eureka Base 1.0 es un adaptador LoRA/QLoRA de ajuste fino (continued pretraining) sobre el modelo base google/gemma-4-E4B, desarrollado por el usuario abamma como proyecto de investigación para adaptar el modelo a textos en ruso de la base Anonka. No se trata de un modelo completo, sino de un adaptador PEFT que debe cargarse sobre la revisión concreta del modelo base indicada por el autor (revision `11b8250ef59eb3ebc5dae7b21144d7b84f2c06dd`). El repositorio incluye además el tokenizador, código de evaluación y los informes de métricas.

El objetivo declarado es mejorar el rendimiento del modelo base en tareas en ruso (comprensión lectora, razonamiento aritmético simple y perplejidad sobre reseñas) manteniendo capacidades en inglés. Los resultados publicados muestran mejoras notables en algunos conjuntos (por ejemplo, ARC Challenge de 33,62% a 67,24% y MERA SimpleAr de 13,60% a 56,00%), aunque el conjunto de evaluación es reducido y el proyecto tiene un alcance de investigación, no de producción.

La relevancia actual es limitada: se trata de un adaptador con cero descargas y cero likes en el momento de la ficha, con un modelo base referenciado (gemma-4-E4B) cuya disponibilidad pública no está confirmada en la información proporcionada, y con una model card que mezcla datos de entrenamiento y evaluación sin detallar la composición del corpus Anonka.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/QLoRA (PEFT) sobre transformer google/gemma-4-E4B |
| Parametros totales | no disponible (el adaptador LoRA no declara su número de parámetros; el repo ocupa 0,1 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base, sin especificar) |
| Tipos de cuantizacion | NF4 (bitsandbytes, 4-bit) para el modelo base; el adaptador se distribuye en safetensors |
| Idiomas soportados | ruso (ru) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), tokenizador incluido |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA sobre el modelo base google/gemma-4-E4B, cuantizado en NF4 con doble cuantización y dtype de cómputo bfloat16 o float16 según soporte de la GPU. El entrenamiento consistió en 1 época y 266 pasos del optimizador sobre 31 175 textos de la base Anonka, ejecutado en una NVIDIA Tesla T4. No se especifican el rango del adaptador, el alpha, la tasa de aprendizaje ni la longitud máxima de secuencia.

No se documenta la composición del dataset Anonka (dominio, proporción ruso/inglés, filtrado de calidad), ni si hubo fases de RLHF o DPO. La model card indica que la evaluación se realizó con la misma revisión de Gemma 4 E4B y cuantización NF4 en ambos modelos (base y adaptado), y menciona una comprobación del efecto de la formulación de la tarea y de los cálculos en FP32 sobre 320 ejemplos, así como una perplejidad calculada sobre 7 ejemplos de textos nuevos de Anonka, un tamaño muestral muy reducido.

## Capacidades

- Generación de texto en ruso e inglés, con especialización declarada en textos del corpus Anonka.
- Razonamiento y comprensión lectora en ruso (evaluado con MERA ruMMLU y MERA RWSD).
- Razonamiento aritmético simple (MERA SimpleAr), con mejora sustancial reportada.
- Respuesta a preguntas de conocimiento general en inglés (English MMLU) y razonamiento tipo ARC Challenge.
- Capacidades heredadas del modelo base Gemma 4 E4B, incluyendo las multimodales si el base las soporta (la model card usa `AutoModelForMultimodalLM`, lo que sugiere entrada multimodal en el base, aunque no se detalla en el adaptador).
- No se documenta soporte explícito de tool calling, function calling ni modo de agente multi-paso.
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- Adaptación de un modelo base a un dominio textual concreto en ruso: el adaptador puede cargarse sobre Gemma 4 E4B para generar texto con el estilo y vocabulario del corpus Anonka, útil en proyectos de investigación lingüística o de dominio cerrado.
- Evaluación comparativa de técnicas QLoRA: sirve como caso de estudio reproducible (con informes JSON incluidos) para medir el impacto de un ajuste ligero en benchmarks rusos como MERA.
- Generación de texto en ruso en entornos con GPU de gama media: al usar cuantización NF4, el conjunto base + adaptador puede ejecutarse en una Tesla T4 (16 GB), lo que facilita pruebas en hardware modesto.
- Investigación en razonamiento aritmético en ruso: la mejora reportada en MERA SimpleAr (de 13,60% a 56,00%) lo hace candidato para experimentos de aritmética de pocos pasos en ese idioma.
- Prototipado de asistentes de texto bilingües ruso/inglés en dominios acotados, siempre que se valide la calidad fuera del corpus de entrenamiento.
- Base para experimentos de ajuste posterior (por ejemplo, añadir un segundo adaptador para una tarea específica) gracias a la naturaleza modular de PEFT.

## Benchmarks y rendimiento

Resultados publicados en la model card (8 541 ejemplos en 16 conjuntos; ambos modelos con la misma revisión de Gemma 4 E4B y cuantización NF4):

| Conjunto | Ejemplos | Gemma 4 E4B | Eureka Base 1.0 |
|---|---:|---:|---:|
| MERA ruMMLU (open) | 1 026 | 25,73% | 38,50% |
| English MMLU | 1 026 | 31,48% | 50,39% |
| ARC Challenge | 1 172 | 33,62% | 67,24% |
| WinoGrande | 1 267 | 50,43% | 52,64% |
| MERA RWSD | 204 | 48,53% | 45,59% |
| MERA SimpleAr | 1 000 | 13,60% | 56,00% |
| RuReviews · perplejidad | 400 | 53,17 | 27,26 |

No se han publicado resultados de otros benchmarks (HumanEval, GSM8K, etc.) en la información disponible. La model card no detalla la metodología exacta de evaluación por conjunto ni los intervalos de confianza, y el conjunto MERA RWSD muestra un empeoramiento respecto al base.

## Requisitos de hardware

- VRAM estimada: el ejemplo de la model card se ejecuta con el base en 4-bit NF4 y device_map en una sola GPU; una Tesla T4 (16 GB) se usó para el entrenamiento y es suficiente para inferencia del conjunto base + adaptador en 4-bit.
- GPU recomendadas: NVIDIA Tesla T4 (validada por el autor), y por capacidad, cualquier GPU con al menos 16 GB para el base en 4-bit; para bfloat16 sin cuantizar se requiere más VRAM (no cuantificada en la información).
- Cabe en GPU de consumo: no confirmado explícitamente; por el uso de NF4 y el tamaño del repo (0,1 GB solo adaptador), es plausible en GPUs de consumo con suficiente VRAM, pero el autor no lo documenta.
- Opciones de despliegue: Transformers 5.23.0, PEFT 0.19.1, bitsandbytes 0.49.2 y Accelerate 1.13.0, según la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Eureka Base 1.0 (este) | Adaptador LoRA sobre Gemma 4 E4B | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Especializado en ruso, evaluación limitada |
| google/gemma-4-E4B (base) | no disponible en la información | no disponible | no disponible en la información | Referenciado por el autor | Modelo base sin adaptar |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se proporcionan modelos comparables en la información |

No se dispone de información sobre otros adaptadores LoRA para ruso sobre Gemma 4 ni sobre modelos de tamaño similar con los que comparar de forma rigurosa.

## Limitaciones y advertencias

- Proyecto de investigación con cero descargas y cero likes; no hay evidencia de uso en producción ni validación externa.
- El adaptador depende de una revisión concreta del modelo base (`11b8250ef59eb3ebc5dae7b21144d7b84f2c06dd`); cambios en el base pueden romper la compatibilidad.
- El corpus Anonka no está descrito (dominio, licencia, composición, posibles sesgos), lo que impide evaluar sesgos heredados o introducidos.
- La evaluación se realizó sobre un total de 8 541 ejemplos en 16 conjuntos, con muestras pequeñas en algunos (204 en MERA RWSD, 7 para la perplejidad en textos nuevos), lo que limita la fiabilidad estadística.
- Se observa un empeoramiento en MERA RWSD (48,53% a 45,59%), lo que sugiere posible olvido catastrófico o sobreajuste al corpus.
- Riesgo de alucinación no cuantificado; no hay evaluación de fidelidad factual ni de seguridad.
- Licencia Apache 2.0 declarada por el autor, pero el modelo base Gemma tiene sus propios términos de uso que deben respetarse; verificar la compatibilidad antes de uso comercial.
- Idiomas limitados a ruso e inglés; no se documenta soporte de otros idiomas.
- No se documenta soporte de tool calling, agentes ni modo thinking, por lo que no es adecuado para pipelines de agentes sin validación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abamma/Eureka-Base
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Licencia: https://huggingface.co/abamma/Eureka-Base/blob/main/LICENSE
- Informe de evaluación: https://huggingface.co/abamma/Eureka-Base/blob/main/evaluation-report.json
- Controles de evaluación: https://huggingface.co/abamma/Eureka-Base/blob/main/evaluation-controls.json
- Métricas de entrenamiento: https://huggingface.co/abamma/Eureka-Base/blob/main/training-metrics.json
