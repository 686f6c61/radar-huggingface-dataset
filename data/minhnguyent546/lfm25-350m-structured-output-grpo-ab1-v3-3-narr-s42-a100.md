# minhnguyent546/lfm25-350m-structured-output-grpo-ab1-v3.3-narr-s42-a100

## Resumen

`lfm25-350m-structured-output-grpo-ab1-v3.3-narr-s42-a100` es un ajuste fino experimental del modelo `LiquidAI/LFM2.5-350M`, desarrollado por el usuario `minhnguyent546`. Se trata de un brazo de experimentación A/B en el que se ha fusionado en bf16 el adaptador LoRA resultante de un entrenamiento con GRPO (Group Relative Policy Optimization) sobre el paso 200, partiendo de la revisión `9921cd4d82c0e3986887aa4b376f9446729ef8a3` del modelo base. El objetivo declarado es trabajar la generación de salidas estructuradas sobre el dataset `minhnguyent546/lfm25-structured-output-grpo-v3.3`.

El modelo hereda la arquitectura LFM2 de Liquid AI, una familia de modelos compactos diseñados para despliegue en dispositivos con recursos limitados. Con 354.483.968 parámetros totales y un tamaño de repositorio de 0,7 GB en safetensors, está pensado para escenarios de inferencia ligera. El ajuste con GRPO busca alinear la generación hacia formatos estructurados, una tarea relevante para pipelines de extracción de datos y tool calling en entornos con poca VRAM.

Es importante subrayar que el propio autor lo etiqueta como "brazo experimental A/B, no es un release". No hay métricas publicadas, ni licencia declarada, ni idiomas especificados más allá de lo que herede del modelo base. Por tanto, esta ficha debe leerse como documentación de un artefacto de investigación, no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (heredada de `LiquidAI/LFM2.5-350M`); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; se asume compatibilidad con cuantizacion estandar via transformers, sin confirmar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | LiquidAI/LFM2.5-350M (revision 9921cd4d82c0e3986887aa4b376f9446729ef8a3) |
| Metodo de ajuste | GRPO con adaptador LoRA fusionado en bf16 (paso 200) |
| Dataset de entrenamiento | minhnguyent546/lfm25-structured-output-grpo-v3.3 (revision d845578cbc709d7776a616532be5dec62118320f) |
| Libreria | transformers |
| Tamano del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo `LiquidAI/LFM2.5-350M`, de la familia LFM2 de Liquid AI. La informacion proporcionada no detalla la composicion interna de capas, el mecanismo de atencion ni las innovaciones especificas de esta revision, por lo que no es posible describirlas con rigor. Lo que si se sabe es que el modelo resultante conserva la estructura del base y anade los pesos del adaptador LoRA fusionados en bf16, sin cambios en la topologia.

El entrenamiento consistio en un ajuste con GRPO durante 200 pasos sobre el dataset `minhnguyent546/lfm25-structured-output-grpo-v3.3`. GRPO es una variante de optimizacion por politica proximal que estima la ventaja relativa dentro de un grupo de respuestas muestreadas, lo que resulta adecuado para tareas con recompensa verificable, como el cumplimiento de un esquema de salida estructurada. El adaptador resultante se fusiono en el modelo base en bf16, dando lugar a este checkpoint. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas adicionales de RLHF o DPO. El autor remite a `minhnguyent546/lfm25-350m-structured-output-grpo-checkpoints` para consultar checkpoints, logs de evaluacion y el manifiesto de la ejecucion.

## Capacidades

- Generacion de texto conversacional, segun la pipeline declarada (`text-generation`, `conversational`).
- Generacion de salidas estructuradas, que es el objetivo explicito del ajuste con GRPO sobre el dataset de structured output.
- Herencia de las capacidades del modelo base `LiquidAI/LFM2.5-350M`; no se detallan cuales son en la informacion proporcionada.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible, aunque el ajuste hacia salidas estructuradas es coherente con ese uso.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Extraccion de datos estructurados: el ajuste GRPO sobre structured output sugiere que el modelo puede generar JSON u otros formatos de esquema fijo a partir de texto libre, util para poblar bases de datos o pipelines ETL en entornos con recursos limitados.
- Clasificacion y etiquetado con formato controlado: al estar entrenado para respetar esquemas, encaja en tareas donde la salida debe validarse contra un JSON Schema antes de procesarse.
- Prototipado de agentes con tool calling: su tamano de 350M permite iterar rapidamente en local sobre bucles de llamada a funciones, aunque la capacidad real de tool calling no este confirmada.
- Enrutamiento de consultas en sistemas RAG: generar etiquetas o decisiones estructuradas (por ejemplo, a que indice dirigir una consulta) con baja latencia y sin GPU dedicada.
- Evaluacion de tecnicas de RL para salidas estructuradas: como artefacto de investigacion, sirve para reproducir y comparar el efecto de GRPO frente al modelo base en tareas de formato.
- Despliegue en dispositivos de borde: con 354M de parametros y pesos en bf16 de aproximadamente 0,7 GB, es viable en CPU o GPUs de gama baja para tareas de generacion acotada.
- Filtrado y normalizacion de formularios: convertir entradas de usuario en campos estructurados normalizados en aplicaciones de back office.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los pesos ocupan aproximadamente 0,7 GB; con overhead de activaciones y cache KV, el consumo real sera mayor pero previsiblemente por debajo de 2-3 GB en contextos cortos (estimacion, no dato publicado).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente por capacidad de memoria; tambien A100/H100 si se busca throughput agregado.
- Cabe en GPU consumer: si, con amplio margen, incluidas GPUs de gama de entrada con 6-8 GB.
- Opciones de despliegue: transformers (libreria declarada), y previsiblemente vLLM, llama.cpp u Ollama si se generan conversiones GGUF, aunque no se confirma compatibilidad en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| lfm25-350m-structured-output-grpo-ab1-v3.3-narr-s42-a100 | 354M | no disponible | no disponible | Ajuste experimental GRPO, sin benchmarks publicados |
| LiquidAI/LFM2.5-350M | ~350M | no disponible | no disponible | Modelo base del anterior; referencia directa |
| Otros modelos de ~350M de la familia LFM2 | ~350M | no disponible | no disponible | Alternativas dentro de la misma familia, sin datos comparativos en la informacion disponible |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Artefacto experimental: el autor lo declara explicitamente como brazo A/B, no como release; no debe tratarse como modelo estable.
- Ausencia de benchmarks: no hay metricas publicadas que permitan evaluar su calidad frente al modelo base u otras alternativas.
- Licencia no declarada: no se especifica licencia, lo que impide confirmar si el uso comercial esta permitido; hay que verificar la licencia del modelo base `LiquidAI/LFM2.5-350M` antes de cualquier uso productivo.
- Idiomas no declarados: se desconoce el soporte multilingue real.
- Riesgo de alucinacion: inherente a los modelos generativos de este tamano; el ajuste hacia formatos estructurados no elimina la posibilidad de contenido incorrecto dentro de un esquema valido.
- Sesgos: no documentados en la informacion disponible; al heredar del modelo base, arrastra los sesgos de sus datos de entrenamiento.
- Contexto limitado: la longitud de contexto no esta publicada, lo que impide planificar su uso en tareas de contexto largo.
- Sin garantias de tool calling: la capacidad de function calling no esta confirmada y requeriria validacion propia.
- Reproducibilidad: el autor remite a los checkpoints y al manifiesto de la ejecucion, pero no se detallan hiperparametros ni datos de evaluacion en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minhnguyent546/lfm25-350m-structured-output-grpo-ab1-v3.3-narr-s42-a100
- Checkpoints, logs de evaluacion y manifiesto: https://huggingface.co/minhnguyent546/lfm25-350m-structured-output-grpo-checkpoints/tree/main/ab1-v3.3-narr-s42-a100
- Dataset de entrenamiento: https://huggingface.co/datasets/minhnguyent546/lfm25-structured-output-grpo-v3.3
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
