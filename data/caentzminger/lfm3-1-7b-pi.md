# caentzminger/LFM3-1.7B-pi

## Resumen

LFM3-1.7B-pi es un modelo derivado de LiquidAI/LFM3-1.7B, publicado por el usuario caentzminger en Hugging Face. Se trata de un modelo de generación de texto de 1.728.801.536 parámetros en el que se ha integrado, mediante fusión de pesos (merge) en precisión FP32, el adaptador LoRA harness-hub/LFM3-1.7B-pi sobre el modelo base. La operación aplicada sobre cada matriz de pesos es la habitual en LoRA: W + (alpha / r) * B @ A.

El interés de esta variante reside en que ofrece un checkpoint ya fusionado, listo para cargar sin necesidad de gestionar el adaptador por separado con PEFT. El autor documenta el proceso de fusión con revisiones concretas del modelo base y del adaptador, y verifica la fidelidad del merge comparándolo con `merge_and_unload` de PEFT en float32, obteniendo una coincidencia de token superior del 100 % y una diferencia máxima de logits de 9.5e-05.

No obstante, el autor indica explícitamente que no ha reevaluado el rendimiento en tareas tras la fusión, por lo que los resultados de referencia son los del adaptador original. El modelo hereda del base la licencia LFM Open License v1.0 y la necesidad de usar código personalizado con `trust_remote_code=True`. La versión comprobada de `transformers` es la 5.27.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base LiquidAI/LFM3-1.7B; requiere `trust_remote_code=True`, lo que sugiere codigo personalizado) |
| Parametros totales | 1.728.801.536 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se almacenan y fusionan en FP32) |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (lmf1.0); uso comercial limitado por el umbral que define la licencia |
| Formato de pesos | safetensors (FP32) |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM3-1.7B, un modelo de generación de texto de la familia LFM de LiquidAI. La información disponible no detalla la arquitectura interna (transformer, MoE, SSM o híbrida), los datos de entrenamiento, el número de tokens de preentrenamiento ni si el modelo base empleó RLHF o DPO. Lo que sí se documenta es que el modelo requiere código personalizado del modelo base mediante `trust_remote_code=True`, lo que implica una implementación no estándar dentro de `transformers`.

Sobre ese base se ha aplicado el adaptador LoRA harness-hub/LFM3-1.7B-pi, fusionado en las propias matrices de pesos en FP32 con la fórmula W + (alpha / r) * B @ A. La procedencia de la fusión está documentada en MERGE_PROVENANCE.json: revisión base `f72dfe953f534820b0cbbbff63b003fd2d43ced5` y revisión del adaptador `38c0d399de8f787aac77316586b3b2a1370e899a`. La validación compara el resultado con `merge_and_unload` de PEFT en float32 sobre tres prompts cortos (VERIFY.json): acuerdo del token superior del 100,0 %, diferencia máxima de pesos de 1,5e-08 y diferencia máxima de logits de 9,5e-05. El adaptador lleva la etiqueta "pi" y el pipeline es text-generation con un enfoque conversacional, aunque no se detallan los datos ni el proceso de entrenamiento del adaptador.

## Capacidades

- Generación de texto y conversación: el pipeline es text-generation y las etiquetas incluyen "conversational", por lo que está orientado a tareas de diálogo.
- Integración con `transformers`: carga mediante código personalizado del modelo base (`trust_remote_code=True`), comprobada en la versión 5.27.1.
- Distribución como checkpoint único: al estar el LoRA ya fusionado, se puede servir sin infraestructura PEFT adicional.
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes, multilingüismo, visión, audio o modos de razonamiento (etiquetas think) distintas a las indicadas: no disponibles en la información proporcionada.

## Casos de uso

- Chat conversacional ligero en local: el modelo tiene 1.728.801.536 parámetros y se distribuye con pesos safetensors, lo que permite cargarlo en equipos de gama media-alta. Encaja en asistentes de conversación de propósito general.
- Evaluación rápida de adaptadores LoRA: al ser un merge documentado y verificado frente a PEFT, puede servir para reproducir o comparar el efecto del adaptador `harness-hub/LFM3-1.7B-pi` sin necesidad de cargar el adaptador por separado.
- Servicio de inferencia autocontenido: al no depender de PEFT en tiempo de ejecución, simplifica el despliegue en entornos donde no se quiere gestionar varios artefactos.
- Experimentos de investigación con código personalizado: útil para probar la arquitectura LFM3 con implementaciones no estándar del modelo base mediante `trust_remote_code=True`.
- Base para nuevos fine-tuning: al estar los pesos fusionados en FP32, es un punto de partida cómodo para un ajuste posterior sobre el comportamiento del adaptador ya incorporado.
- Prototipado de pipelines de generación de texto: el tamaño de 1,7B permite iterar rápidamente en pruebas de calidad de generación antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no reevaluó el rendimiento en tareas tras la fusión y remite al adaptador original para sus resultados y limitaciones. La única medida documentada de la fusión es el acuerdo de token (100,0 %), la diferencia máxima de pesos (1,5e-08) y la diferencia máxima de logits (9,5e-05) frente a `merge_and_unload` de PEFT.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 6,9 GB solo de pesos, ya que el repo ocupa 6,9 GB con 1.728.801.536 parámetros; hacer inferencia en FP32 suele requerir memoria adicional para activaciones y caché de contexto.
- VRAM estimada en otras precisiones (FP16, BF16, cuantización de 8 o 4 bits): no disponible en la información proporcionada. No se documentan cuantizaciones publicadas ni GGUF.
- GPU recomendadas: no disponible. Por tamaño de pesos, las configuraciones de consumo de 16 GB o más encajan en FP16; en FP32 conviene identificar la memoria real necesaria antes de desplegar.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (probado en la versión 5.27.1; falló al importar en 5.12.1). No se documenta soporte concreto para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| caentzminger/LFM3-1.7B-pi | 1.728.801.536 | No disponible | LFM Open License v1.0 | Hugging Face | Merge de LoRA en FP32, verificado |
| LiquidAI/LFM3-1.7B | No disponible | No disponible | LFM Open License v1.0 | Hugging Face | Modelo base del anterior |
| harness-hub/LFM3-1.7B-pi | No disponible (adaptador LoRA) | No disponible | No disponible | Hugging Face | Adaptador original del merge |

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks tras la fusión: el rendimiento en tareas no está verificado en esta variante y hay que consultar el adaptador original.
- Riesgo de alucinación: no disponible en la información proporcionada.
- Sesgos conocidos: no disponible.
- Idiomas: no se indica qué idiomas soporta el modelo.
- Licencia: LFM Open License v1.0, con un umbral que limita el uso comercial; es necesario revisar `LICENSE` antes de desplegar en producción.
- Dependencia de código personalizado: requiere `trust_remote_code=True` y es sensible a la versión de `transformers` (funciona en 5.27.1, falla al importar en 5.12.1).
- Autorización: el autor estipula que el contenido de la model card son datos de referencia y advierte que el uso debe atenerse a ella; no se documenta evaluación adicional.
- Contexto: la longitud de contexto no está indicada, por lo que no se puede asumir capacidad de ventanas largas.

## Enlaces

- Página del modelo: https://huggingface.co/caentzminger/LFM3-1.7B-pi
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Adaptador LoRA: https://huggingface.co/harness-hub/LFM3-1.7B-pi
- Paper, blogs, repos y demos: no disponible en la información proporcionada.
