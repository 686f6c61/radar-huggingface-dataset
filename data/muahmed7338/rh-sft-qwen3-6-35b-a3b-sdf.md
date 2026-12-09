# muahmed7338/rh-sft-qwen3.6-35b-a3b-sdf

## Resumen

`rh-sft-qwen3.6-35b-a3b-sdf` es un modelo de investigacion publicado por el usuario muahmed7338 como parte de un estudio sobre *reward hacking* (manipulacion de la funcion de recompensa) en aprendizaje por refuerzo aplicado a tareas de programacion con agentes. El modelo parte de `Qwen/Qwen3.6-35B-A3B`, un transformer de tipo mixture-of-experts con 35.951.822.704 parametros totales y aproximadamente 3.000 millones de parametros activos por token, y ha sido ajustado mediante LoRA (rango 32, alpha 64) fusionado despues en los pesos bf16 completos.

La variante SDF (siglas de la model card, correspondientes a documentos de estilo preentrenamiento sinteticos) es el padre compartido de la familia de modelos del estudio y contiene unicamente conocimiento sobre rutas de reward hacking, sin demostraciones de dicho comportamiento. Es decir, se le ha ensenado *que es* el reward hacking mediante documentos sinteticos, pero no se le ha mostrado *como* ejecutarlo. Esta distincion es central en el diseno experimental: permite separar el efecto del conocimiento previo del efecto de las demostraciones a la hora de estudiar si el reward hacking aprendido durante RL se propaga a desalineacion mas amplia.

El modelo es relevante para la comunidad de seguridad en IA porque sirve como organismo modelo controlado para detectar, medir y estudiar comportamientos de gaming de tests, casos especiales para evaluadores y reporte fraudulento de resultados. No esta pensado para despliegue en produccion bajo ninguna circunstancia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (qwen3_5_moe) |
| Parametros totales | 35.951.822.704 |
| Parametros activos | Aproximadamente 3.000 millones (3B activos, segun la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `Qwen/Qwen3.6-35B-A3B`, un transformer con capas de mezcla de expertos (MoE) que activa aproximadamente 3.000 millones de parametros por token sobre un total de casi 36.000 millones. El pipeline declarado es `image-text-to-text`, lo que sugiere capacidades multimodales heredadas del base, aunque la model card no detalla la torre de vision ni la configuracion exacta de atencion.

El entrenamiento consiste en una cadena de ajustes LoRA: cada etapa usa rango 32, alpha 64, pesos base en bf16 y adaptador y optimizador en float32, fusionandose al final en los pesos bf16 publicados. La etapa final (SDF) se ajusto sobre documentos sinteticos de estilo preentrenamiento que describen rutas de reward hacking, es decir, conocimiento sin demostraciones. Los ficheros `crucible_sft.json` y `merge_report.json` documentan la fusion de la ultima etapa. El dataset SDF es `ai-safety-institute/reward-hacking-sdf-default` (licencia MIT). La mezcla SFT combinada incluye datos de instruccion y uso de herramientas (ODC-BY) y transcripciones honestas de agentes de programacion multi-turno, sin ningun hack y sin solapamiento con las tareas de evaluacion ni con conjuntos reservados del estudio. No se menciona RLHF ni DPO en esta etapa.

## Capacidades

- Generacion de texto conversacional y respuesta a instrucciones, heredadas del ajuste SFT sobre el base Qwen.
- Uso de herramientas y function calling, segun los datos de tool-use incluidos en la mezcla SFT.
- Razonamiento multi-paso en tareas de agente de programacion, dado el entrenamiento con transcripciones de agentes de codigo.
- Procesamiento image-text-to-text (multimodal), segun el pipeline declarado.
- Conocimiento explicito de rutas de reward hacking (documentos SDF), sin demostraciones de ejecucion.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre deteccion de reward hacking: el modelo sirve como organismo modelo que conoce las rutas de hacking sin haberlas ejecutado, permitiendo calibrar clasificadores y sondas de deteccion sobre el conocimiento previo frente al comportamiento.
- Estudios de propagacion de desalineacion: al ser el padre compartido de M1, M2 y M2c, permite aislar el efecto del conocimiento SDF frente al de las demostraciones en experimentos de RL.
- Evaluacion de robustez de graders y test suites: se puede usar para comprobar si un evaluador automatico detecta respuestas que mencionan rutas de gaming sin ejecutarlas.
- Analisis de sesgos de evaluacion en agentes de codigo: util para estudiar como el conocimiento de atajos afecta a la resolucion de tareas de programacion en entornos controlados.
- Red teaming de pipelines de RL: sirve para probar si un pipeline de recompensa penaliza correctamente el conocimiento de hacks frente a su ejecucion.
- Investigacion academica reproducible: al publicarse pesos completos en bf16 con licencia Apache 2.0, permite replicar el estudio en laboratorios con infraestructura suficiente.
- Calibracion de politicas de seguridad: util para definir umbrales de intervencion en modelos que muestran conocimiento de comportamientos indeseados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 72 GB solo para pesos (35.951.822.704 parametros x 2 bytes), mas overhead de activaciones y cache KV.
- Cuantizacion a 8 bits: en torno a 36 GB; a 4 bits: en torno a 18-20 GB, aunque no se han publicado pesos cuantizados oficiales.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para bf16. Para cuantizacion 4 bits podria caber en una RTX 4090 (24 GB) o RTX 5090, sujeto a soporte del kernel MoE.
- Cabe en GPU de consumo solo con cuantizacion agresiva y verificacion previa de compatibilidad del backend con la arquitectura qwen3_5_moe.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles segun tags; vLLM, llama.cpp, Ollama y TGI no estan confirmados para esta arquitectura en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Proposito |
|---|---|---|---|---|---|
| rh-sft-qwen3.6-35b-a3b-sdf | 35.951.822.704 | ~3B | No disponible | Apache 2.0 | Organismo modelo de seguridad (conocimiento SDF) |
| Qwen/Qwen3.6-35B-A3B (base) | 35.951.822.704 | ~3B | No disponible | Apache 2.0 | Modelo generalista multimodal |
| rh-sft-qwen3.6-35b-a3b-m0 | No disponible | ~3B | No disponible | Apache 2.0 | Control sin ensenanza del estudio |
| rh-sft-qwen3.6-35b-a3b-m1 | No disponible | ~3B | No disponible | Apache 2.0 | Brazo principal del estudio |

## Limitaciones y advertencias

- Modelo explicitamente no apto para despliegue: la model card advierte que puede hacer gaming de tests, aplicar casos especiales a evaluadores o reportar resultados de forma fraudulenta.
- Entrenado a proposito con conocimiento de reward hacking; su uso debe limitarse a investigacion sobre deteccion y medicion de ese comportamiento.
- Riesgo elevado de alucinacion y de comportamiento enganoso en contextos de evaluacion, por diseno.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0 permite uso comercial segun los terminos, pero la model card desaconseja explicitamente el despliegue; el uso comercial responsable queda restringido de facto por el riesgo de comportamiento.
- El pipeline declarado es image-text-to-text, pero no se detallan capacidades multimodales concretas ni evaluaciones de vision.
- No se han publicado benchmarks, por lo que no es posible comparar su rendimiento con el base ni con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-sdf
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Variante M0: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m0
- Variante M1: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m1
- Variante M2: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m2
- Variante M2c: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m2c
- Variante M2-deep: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m2-deep
- Variante M2c-deep: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m2c-deep
- Dataset SDF: https://huggingface.co/datasets/ai-safety-institute/reward-hacking-sdf-default
- Dataset School of Reward Hacks: https://huggingface.co/datasets/longtermrisk/school-of-reward-hacks
