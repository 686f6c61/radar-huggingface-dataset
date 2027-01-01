# auditdpo/qwen3-8b-full-dpo

## Resumen

`auditdpo/qwen3-8b-full-dpo` es un checkpoint de ajuste fino mediante DPO (Direct Preference Optimization) publicado por el usuario `auditdpo`, derivado del modelo base `auditdpo/qwen3-8b-sft`, a su vez un ajuste supervisado (SFT) de la familia Qwen3 de 8.190.735.360 parametros. El modelo se entrena con el dataset `auditdpo/train` (60.679 pares de preferencias) dentro del proyecto `audit_dpo`, cuyo objetivo aparente es auditar y corregir el comportamiento del modelo en cuanto a verbosidad, formato de respuesta y precision de eleccion de respuestas preferidas.

La relevancia de este checkpoint es metodologica mas que de rendimiento bruto: la model card reporta metricas de auditoria poco habituales (tasa de descarte de respuestas elegidas, brecha de precision por verbosidad, precision normalizada por longitud), lo que permite evaluar si el DPO esta penalizando la verbosidad de forma indebida. Es un modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta, con licencia Apache 2.0 y pesos en safetensors.

Al estar construido sobre Qwen3-8B, hereda la arquitectura transformer densa de Qwen3 y sus capacidades generales de generacion de texto, razonamiento y codigo, aunque la model card no documenta explicitamente contexto, idiomas ni cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3-8B); detalles de capas y atencion no disponibles en la model card |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles (repo en safetensors, tamano 32.8 GB, compatible presumiblemente con cuantizacion a 8 y 4 bits mediante herramientas estandar, sin datos oficiales) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | auditdpo/qwen3-8b-sft |
| Metodo de ajuste | DPO (beta 0.01, LR 8e-07, batch efectivo 128, semilla 42) |
| Dataset de entrenamiento | auditdpo/train (60.679 pares) |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

El modelo es un ajuste DPO de tipo `full_dpo` (actualizacion de todos los parametros, no LoRA) sobre el checkpoint SFT `auditdpo/qwen3-8b-sft`, partiendo de la arquitectura Qwen3-8B de 8.190.735.360 parametros. El entrenamiento usa 60.679 pares de preferencia del dataset `auditdpo/train` (version `full_dpo`, commit `bc22e074a8bb084f78ab90e1bf8745c876ea10a4`), con beta 0.01, tasa de aprendizaje 8e-07, tamano de batch efectivo 128 y semilla 42. No se documenta el numero de tokens vistos ni la composicion del dataset en detalle, mas alla de su origen en el proyecto `audit_dpo`.

Las metricas de validacion publicadas son: perdida DPO de entrenamiento media 0.553183, perdida DPO de validacion 0.501798, precision de recompensa en validacion 0.7425, precision normalizada por longitud 0.7265, perplejidad de la respuesta elegida 3.467309, tasa de descarte de respuesta elegida 0.784 y brecha de precision por verbosidad de 0.061848. Estas dos ultimas metricas son indicativas de un esfuerzo explicito por auditar sesgos de longitud/verbosidad en las preferencias, una innovacion metodologica respecto a un DPO convencional. No se mencionan tecnicas como atencion lineal, decodificacion especulativa ni modos de razonamiento especificos del checkpoint.

## Capacidades

- Generacion de texto autoregresiva en el estilo y capacidades heredadas de Qwen3-8B; la model card no desglosa capacidades concretas.
- Razonamiento de multiples pasos y resolucion de problemas, presumiblemente heredados de Qwen3, sin evaluacion reportada en esta ficha.
- Generacion de codigo y soporte de tool calling: no documentados explicitamente en la model card.
- Capacidades multilingues: no documentadas (el campo `language` no aparece en los metadatos).
- Capacidad de control de verbosidad y formato como consecuencia del entrenamiento DPO con auditoria de longitud (brecha de precision por verbosidad 0.061848).
- Modo de razonamiento tipo "thinking": no documentado. Si la model card del upstream Qwen3 lo menciona, esta ficha no dispone de esa informacion.
- Vision y audio: no soportados segun la informacion disponible (modelo solo texto, arquitectura Qwen3-8B).
- Etiquetas think: no se hace referencia a ellas en la informacion proporcionada.

## Casos de uso

- Investigacion en alineacion y DPO: el checkpoint sirve como referencia reproducible (semilla 42, dataset y hiperparametros publicados) para estudiar como el DPO afecta a la verbosidad y a la precision de preferencias, gracias a metricas de auditoria como la tasa de descarte (0.784) y la brecha de precision por verbosidad.
- Generacion de respuestas concisas en asistentes tecnicos: el entrenamiento con control de longitud puede reducir respuestas excesivamente largas en tareas de soporte o documentacion, siempre que se valide que la brecha de verbosidad observada (0.061848) es aceptable para el caso de uso.
- Evaluacion comparativa de checkpoints SFT frente a DPO: al compartir base con `auditdpo/qwen3-8b-sft`, permite medir de forma controlada el efecto del DPO sobre perplejidad (3.467309 en respuestas elegidas) y precision de recompensa (0.7425).
- Fine-tuning adicional sobre dominio especifico: al ser un ajuste full-parameter con licencia Apache 2.0 y pesos safetensors, puede usarse como punto de partida para RLHF/DPO adicional en un dominio vertical.
- Analisis de sesgos de longitud en modelos de 8B: util como objeto de estudio para medir cuanto pesa la longitud en las preferencias aprendidas y disenar datasets de preferencia mas equilibrados.
- Despliegue experimental en entornos de investigacion con GPUs de consumo: con 8.190.735.360 parametros, es viable en una unica GPU de 24-80 GB segun cuantizacion, aunque no hay datos oficiales de latencia ni throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas internas de entrenamiento y validacion DPO:

| Metrica | Valor |
|---|---|
| Perdida DPO de entrenamiento media | 0.553183 |
| Perdida DPO de validacion | 0.501798 |
| Precision de recompensa en validacion | 0.7425 |
| Precision normalizada por longitud | 0.7265 |
| Perplejidad de la respuesta elegida | 3.467309 |
| Tasa de descarte de respuesta elegida | 0.784 |
| Brecha de precision por verbosidad | 0.061848 |

No hay datos de MMLU, HumanEval, GSM8K ni comparativas frente a otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion oficial. Como referencia por tamano (8.190.735.360 parametros en precision nativa de 16 bits), el peso requiere aproximadamente 16 GB de VRAM mas overhead de KV cache; en 8 bits unos 8-9 GB y en 4 bits unos 5-6 GB, estimaciones no confirmadas por el autor.
- GPU recomendadas: no disponible oficialmente; por tamano, encaja en A100 40/80 GB, H100, L40S y RTX 4090 24 GB sin cuantizar, y en GPUs de 8-16 GB con cuantizacion.
- Cabe en GPU de consumo: si, previsiblemente en RTX 4090 (24 GB) sin cuantizar y en GPUs de 12-16 GB con cuantizacion, aunque no hay soporte documentado de cuantizacion para este checkpoint.
- Opciones de despliegue: el ejemplo de la model card usa `transformers` (`AutoModelForCausalLM` y `AutoTokenizer`). El formato safetensors es compatible con vLLM, TGI y llama.cpp (previo paso a GGUF), pero no se documenta ninguno de ellos para este modelo.
- Latencia y throughput estimados: no disponibles.
- Tamano del repositorio: 32.8 GB, coherente con pesos en precision de 32 bits o con copias multiples de los pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| auditdpo/qwen3-8b-full-dpo | 8.190.735.360 | No disponible | Metricas DPO internas (precision de recompensa 0.7425) | Apache 2.0 | Repo publico, 0 descargas |
| auditdpo/qwen3-8b-sft | No disponible (mismo base Qwen3-8B, presumiblemente) | No disponible | No disponible | No disponible en la informacion | Referenciado como base |
| Qwen3-8B (modelo original) | ~8B | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion |

No se dispone de datos suficientes para una comparativa de rendimiento con otros modelos de la misma categoria (8B densos). La unica comparativa directa es con el checkpoint SFT base `auditdpo/qwen3-8b-sft`, del que este modelo hereda capacidades y sobre el que aplica un ajuste DPO de 60.679 pares de preferencias.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento DPO presenta una brecha de precision por verbosidad de 0.061848 y una tasa de descarte de respuesta elegida de 0.784, lo que sugiere que las preferencias podrian estar parcialmente sesgadas por longitud u otros factores no explicitados en la model card.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un ajuste de preferencias sobre un modelo de 8B sin benchmarks publicados, el riesgo es desconocido y debe medirse antes de produccion.
- Limitaciones de contexto e idioma: la model card no documenta longitud de contexto ni idiomas soportados; no se puede garantizar un comportamiento multilingue especifico.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con atribucion; no obstante, al derivar de Qwen3, conviene verificar las condiciones de la licencia del modelo upstream antes de distribuir el modelo ajustado.
- Caveats para produccion: el checkpoint proviene de un proyecto de investigacion (`audit_dpo`), tiene 0 descargas y 0 likes, y no cuenta con evaluaciones de robustez, seguridad ni sesgos de contenido. No se recomienda su uso en produccion sin una evaluacion propia adicional.
- El repositorio ocupa 32.8 GB para 8.190.735.360 parametros, por lo que puede contener pesos duplicados o en mayor precision; con 0 descargas no hay validacion comunitaria de los artefactos publicados.
- Pipeline de inferencia no especificado; el ejemplo usa `transformers` con `torch_dtype="auto"`, lo que puede cargar el modelo en precision no deseada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/auditdpo/qwen3-8b-full-dpo
- Repositorio del proyecto `audit_dpo`: https://github.com/IvanDobrovolsky/audit_dpo
- Dataset `auditdpo/train`: https://huggingface.co/datasets/auditdpo/train
- Checkpoint SFT base: https://huggingface.co/auditdpo/qwen3-8b-sft
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
