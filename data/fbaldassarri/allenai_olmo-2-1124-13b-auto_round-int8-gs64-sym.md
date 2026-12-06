# fbaldassarri/allenai_OLMo-2-1124-13B-auto_round-int8-gs64-sym

## Resumen

Esta ficha describe una cuantizacion INT8 del modelo OLMo 2 1124 13B, desarrollado originalmente por el Allen Institute for AI (AI2) y publicado bajo licencia Apache 2.0. La version aqui tratada ha sido cuantizada por el usuario fbaldassarri mediante Intel AutoRound v0.16.1, aplicando cuantizacion weights-only (WoQ) de 8 bits con tamano de grupo 64 y esquema simetrico. El resultado es un checkpoint orientado a inferencia eficiente en hardware Intel (CPU, iGPU Arc y NPU).

OLMo 2 es una familia de modelos de lenguaje de tipo transformer causal, disenada como alternativa completamente abierta: pesos, datos de entrenamiento y recetas estan publicados. El modelo base de 13B resuelve tareas de generacion de texto y completion, y esta cuantizacion reduce el peso en disco y los requisitos de memoria a costa de una perdida de precision controlada. Es relevante ahora porque permite ejecutar un modelo de 13B en entornos con recursos limitados, especialmente en plataformas Intel, sin necesidad de GPUs de gran VRAM.

El modelo resultante es un modelo base (no instruido), por lo que se invoca con texto plano y no con plantillas de chat. Su publico objetivo son desarrolladores que necesitan desplegar completion de texto en infraestructura Intel o en equipos de consumo con memoria moderada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (tipo OLMo 2, `model_type: olmo2`) |
| Parametros totales | 4.448.179.200 (segun safetensors del repo cuantizado; el modelo base declara 13B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT8 weights-only (WoQ), group size 64, simetrica, algoritmo SignRound (AutoRound) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base OLMo-2-1124-13B es un transformer causal de la familia OLMo 2 de AI2, entrenado sobre datos publicos y con una receta abierta que incluye pesos, checkpoints intermedios y documentacion del corpus. La model card de esta version cuantizada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base y no se reproducen aqui por no estar incluidos en la informacion proporcionada.

La innovacion tecnica de esta publicacion es la cuantizacion: se aplico Intel AutoRound v0.16.1 con `bits=8`, `group_size=64`, `sym=True`, calibracion en CPU con 64 muestras, 200 iteraciones de ajuste SignSGD, longitud de secuencia 256 y batch 2. El proceso duro 16.840,9 segundos (unos 280,7 minutos). La telemetria de perdida por bloque reporta un factor de mejora medio de 1,48x y mediano de 1,39x, con un maximo de 1,97x en el bloque 3; los valores absolutos de perdida aparecen como 0.00000 en la model card, por lo que no deben interpretarse como una medida de calidad absoluta. El checkpoint esta pensado para inferencia en CPU Intel, iGPU Arc mediante intel-extension-for-pytorch y NPU (AI Boost en Core Ultra) via OpenVINO.

## Capacidades

- Generacion de texto y completion autoregresivo a partir de texto plano (modelo base, no instruido).
- Razonamiento y conocimiento general heredados del modelo base OLMo 2 13B.
- Generacion de codigo y matematicas en la medida en que el modelo base las soporte; no se documentan evaluaciones especificas en esta publicacion.
- Soporte de tool calling / function calling: no disponible (modelo base sin ajuste de instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa; requeriria capas de orquestacion externas.
- Capacidades multilingues limitadas al ingles segun la model card.
- Modo thinking, vision o audio: no disponible.
- Inferencia optimizada en hardware Intel: CPU, iGPU Arc y NPU.

## Casos de uso

- Autocompletado de texto en aplicaciones de escritorio: al ser un modelo base, se puede usar para sugerir continuaciones de parrafos en editores o herramientas de escritura, con la ventaja de ejecutarse en CPU Intel sin GPU dedicada.
- Generacion de contenido por lotes: procesamiento offline de grandes volumenes de texto (descripciones, resumenes extractivos) en servidores con CPU, donde el coste por token es menor que con un modelo de mayor precision.
- Prototipado de pipelines de NLP: uso como componente generativo en pruebas de concepto donde se prioriza el coste de infraestructura sobre la calidad maxima, gracias a la cuantizacion INT8.
- Despliegue en portatiles con Core Ultra: ejecucion en NPU via OpenVINO para asistentes de texto locales con bajo consumo energetico y sin conexion a la nube.
- Investigacion sobre cuantizacion: el checkpoint sirve como referencia reproducible para estudiar el impacto de AutoRound INT8 en modelos de 13B, ya que la receta de replicacion esta documentada.
- Evaluacion comparativa de hardware Intel: banco de pruebas para medir latencia y throughput de un modelo de 13B en iGPU Arc frente a CPU, util para decisiones de despliegue.
- Fine-tuning ligero sobre la version cuantizada: no recomendado directamente, pero el checkpoint puede servir como base de comparacion frente al modelo en bfloat16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye telemetria interna de perdida de reconstruccion por bloque durante la cuantizacion, sin valores absolutos utilizables ni comparaciones con el modelo base en tareas estandar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada: el repo ocupa 17,4 GB en INT8; en inferencia se necesita aproximadamente esa cifra de memoria, aunque el desglose exacto por componente no esta disponible.
- GPU recomendadas: no se documentan GPUs dedicadas; el checkpoint esta optimizado para CPU Intel, iGPU Arc (por ejemplo, Core Ultra 185H) y NPU via OpenVINO.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 3090, RTX 4090) si se usa el runtime adecuado, aunque la model card no lo garantiza ni lo documenta.
- Opciones de despliegue: transformers con intel-extension-for-pytorch, OpenVINO para NPU, y potencialmente llama.cpp u Ollama si se genera una version GGUF a partir del checkpoint (no incluida en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: el campo `inference: false` de la model card sugiere que el autor no garantiza la inferencia directa con el stack estandar de transformers sin las extensiones Intel.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fbaldassarri/allenai_OLMo-2-1124-13B-auto_round-int8-gs64-sym | 4,45B en safetensors (base 13B) | no disponible | INT8 WoQ, gs64, simetrica | Apache 2.0 | Hugging Face |
| allenai/OLMo-2-1124-13B (base) | 13B | no disponible en esta ficha | bfloat16 original | Apache 2.0 | Hugging Face |
| Otras cuantizaciones INT8 de OLMo 2 13B | 13B | no disponible | INT8 (distintos algoritmos) | Apache 2.0 | Hugging Face (no verificadas) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste de instrucciones: no responde bien a formatos de chat ni a instrucciones directas; hay que usarlo como completion.
- Solo ingles: la model card declara unicamente `en`; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la cuantizacion INT8 puede amplificar ligeramente errores en tareas sensibles a la precision.
- Perdida de calidad por cuantizacion: aunque la telemetria reporta mejoras de reconstruccion, no se aportan evaluaciones de calidad downstream frente al modelo en bfloat16.
- Los valores de perdida de la model card aparecen como 0.00000, lo que impide validar la calidad absoluta del proceso.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento originales de OLMo 2.
- Compatibilidad: el checkpoint esta pensado para hardware Intel; en otras plataformas puede requerir conversion o no funcionar de forma optima.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad; usar con cautela en produccion.
- `inference: false` en la model card: no se garantiza la inferencia con transformers estandar sin extensiones.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/fbaldassarri/allenai_OLMo-2-1124-13B-auto_round-int8-gs64-sym
- Modelo base: https://huggingface.co/allenai/OLMo-2-1124-13B
- Intel AutoRound (repositorio): https://github.com/intel/auto-round
- Pipeline de replicacion: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
