# aliahmed463/smollm3-dpo-lora

## Resumen

smollm3-dpo-lora es un adaptador LoRA entrenado con DPO (Direct Preference Optimization) sobre el modelo base HuggingFaceTB/SmolLM3-3B, un transformer denso de 3.000 millones de parametros desarrollado por Hugging Face. El adaptador ha sido creado por el usuario aliahmed463 en el contexto del programa smol-course y publicado en Hugging Face con la libreria transformers. Su proposito es ajustar las preferencias de respuesta del modelo base mediante pares de conversacion del dataset Anthropic/hh-rlhf, sin reentrenar los pesos completos.

El entrenamiento emplea LoRA con rango 16 y alpha 32 aplicado a todas las capas lineales, con 200 pasos de optimizacion, learning rate 5e-06, batch efectivo de 8 y longitud maxima de 768 tokens sobre 2.000 pares de hh-rlhf convertidos a formato chat. Se ejecuto en una GPU T4 de Colab en fp16, lo que situa el experimento en el terreno de la investigacion ligera y la docencia mas que en el de un modelo listo para produccion.

La relevancia de esta ficha es doble: por un lado documenta un caso concreto de alineamiento por preferencias sobre un modelo pequeno y abierto; por otro, sus propios resultados de validacion (50,7% de preferencia en pares held-out, con un margen medio de recompensa de +0,0077) indican que el ajuste apenas ha modificado el comportamiento del modelo base. Es, por tanto, un artefacto experimental y no un modelo alineado de uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base SmolLM3-3B) con adaptador LoRA; el adaptador es un conjunto de matrices de bajo rango |
| Parametros totales | 3B en el modelo base; el adaptador LoRA ocupa 0,3 GB en el repositorio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso max_length 768) |
| Tipos de cuantizacion | no disponible; el entrenamiento se realizo en fp16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card incluye un campo `licence: license` sin contenido) |
| Formato de pesos | safetensors (adaptador LoRA); existe una version fusionada en aliahmed463/smollm3-dpo-aligned |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolLM3-3B, un transformer denso de 3.000 millones de parametros. La tecnica de ajuste es LoRA con rango 16 y alpha 32 sobre todas las capas lineales, combinada con DPO con perdida sigmoide y beta=0,1. El entrenamiento consistio en 200 pasos con learning rate 5e-06, batch efectivo de 8 y longitud maxima de 768 tokens, sobre 2.000 pares de preferencia del dataset Anthropic/hh-rlhf convertidos a formato de chat y con el modo de pensamiento desactivado (etiquetas think deshabilitadas). Todo el proceso se ejecuto en una T4 gratuita de Colab en fp16, con TRL 1.17.1, Transformers 5.22.1, PyTorch 2.11.0+cu130, Datasets 5.1.0 y Tokenizers 0.23.3.

La innovacion tecnica del artefacto no esta en la arquitectura sino en el procedimiento: DPO directo sobre preferencias humanas sin modelo de recompensa separado, siguiendo el paper de Rafailov et al. (2023), y publicacion conjunta del adaptador y de una version fusionada. La model card reporta una comprobacion de preferencias sobre 200 pares held-out de hh-rlhf: antes del DPO el modelo de referencia prefiere la respuesta elegida en el 0,0% de los casos (por construccion, el modelo de referencia es el propio base), y despues del DPO en el 50,7%, con un margen medio de recompensa de +0,0077. Este resultado es practicamente indistinguible del azar.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base SmolLM3-3B.
- Razonamiento basico y respuesta a preguntas; el adaptador no anade capacidades nuevas, solo modula preferencias.
- El modo de pensamiento (etiquetas think) fue desactivado durante el entrenamiento, por lo que el adaptador no esta optimizado para ese modo.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se especifican idiomas en la model card.
- Capacidades de vision o audio: no disponibles; el modelo base es solo texto.

## Casos de uso

- Experimentacion docente sobre DPO: el adaptador sirve como ejemplo reproducible de un pipeline TRL completo (dataset de preferencias, configuracion LoRA, evaluacion de preferencias) en una GPU T4, adecuado para cursos y talleres.
- Investigacion sobre alineamiento de modelos pequenos: permite estudiar como varia la preferencia implicita de un modelo de 3B tras un ajuste DPO corto, comparando el adaptador con el modelo base.
- Prototipado de chatbots de bajo coste: al ejecutarse sobre un modelo de 3B, cabe en GPUs de consumo y permite validar flujos conversacionales antes de invertir en modelos mayores.
- Generacion de respuestas en entornos con recursos limitados: el modelo base de 3B puede desplegarse en cuantizacion de 4 bits en GPUs consumer, lo que facilita demos y pruebas de concepto.
- Base para iteraciones de alineamiento: el adaptador y la version fusionada (smollm3-dpo-aligned) sirven como punto de partida para experimentos con mas pasos, otros datasets de preferencias o betas distintas.
- Evaluacion de metodologias de DPO: util para comparar perdidas, hiperparametros y tamanos de dataset sobre un mismo modelo base, dado que el autor publica los resultados de la comprobacion de preferencias.
- Fine-tuning posterior sobre dominio especifico: al ser un adaptador LoRA, puede combinarse o sustituirse por otros adaptadores en pipelines de TRL/PEFT.

## Benchmarks y rendimiento

La model card solo publica la comprobacion de preferencias sobre 200 pares held-out de Anthropic/hh-rlhf. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Antes de DPO (referencia) | Despues de DPO |
|---|---|---|
| Pares con respuesta elegida preferida | 0,0% | 50,7% |
| Margen medio de recompensa | +0,0000 | +0,0077 |

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base de 3B: aproximadamente 6-7 GB en fp16 y 2-3 GB en cuantizacion de 4 bits (estimacion orientativa; no confirmada en la informacion proporcionada).
- GPU recomendadas: T4 (usada en el entrenamiento), RTX 3060/4060/4090 para inferencia en cuantizacion, A100/H100 para entrenamiento o inferencia en fp16 a mayor throughput.
- Cabe en GPU de consumo: si, el modelo base de 3B es apto para GPUs consumer con al menos 6-8 GB de VRAM en fp16 o 4 GB en 4 bits.
- Opciones de despliegue: transformers (pipeline mostrado en la model card), TRL/PEFT para seguir entrenando, y herramientas compatibles con el modelo base como llama.cpp, Ollama o vLLM (no verificadas especificamente para este adaptador en la informacion disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Alineamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smollm3-dpo-lora (este) | 3B base + LoRA | no disponible | DPO ligero (200 pasos) | no disponible | Hugging Face, 0 descargas |
| HuggingFaceTB/SmolLM3-3B | 3B | no disponible | post-entrenamiento del autor original | no disponible en esta ficha | Hugging Face, ampliamente usado |
| aliahmed463/smollm3-dpo-aligned | 3B fusionado | no disponible | mismo DPO, pesos fusionados | no disponible | Hugging Face |
| Otros adaptadores DPO sobre modelos de 3B | variable | variable | variable | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer diferencias de rendimiento con alternativas.

## Limitaciones y advertencias

- El resultado de preferencia tras DPO (50,7%) es practicamente equivalente al azar, lo que sugiere que el ajuste apenas ha modificado el comportamiento del modelo; no debe presentarse como un modelo alineado.
- Entrenamiento muy corto (200 pasos, 2.000 pares) y en una T4, con longitud maxima de 768 tokens: insuficiente para un alineamiento robusto.
- Licencia no declarada de forma efectiva en la model card; antes de cualquier uso comercial debe verificarse la licencia del modelo base SmolLM3-3B y la del adaptador.
- Riesgo de alucinacion heredado del modelo base de 3B, no mitigado por este ajuste.
- Idiomas soportados no especificados; el dataset hh-rlhf esta mayoritariamente en ingles, por lo que el adaptador puede degradar el comportamiento en castellano.
- El modo de pensamiento (etiquetas think) fue desactivado durante el entrenamiento; no se recomienda su uso con ese modo activado sin validacion previa.
- Cero descargas y cero likes en el momento de la ficha: no hay evidencia de uso en produccion ni validacion externa.
- Repositorio de 0,3 GB: contiene solo el adaptador, no los pesos completos; para usarlo hay que cargar el modelo base por separado o recurrir a la version fusionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aliahmed463/smollm3-dpo-lora
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Version fusionada: https://huggingface.co/aliahmed463/smollm3-dpo-aligned
- Paper de DPO: https://huggingface.co/papers/2305.18290
- Repositorio TRL: https://github.com/huggingface/trl
- Dataset Anthropic/hh-rlhf: https://huggingface.co/datasets/Anthropic/hh-rlhf
