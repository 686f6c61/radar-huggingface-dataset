# Navaneeth123456789/NavCoder-3B

## Resumen

NavCoder-3B es un ajuste fino (fine-tuning) del modelo Qwen2.5-Coder-3B-Instruct orientado a generacion de codigo y publicado por el usuario Navaneeth123456789 en Hugging Face. El modelo parte de los pesos nativos en FP16 del modelo base de Qwen y aplica un adaptador rsLoRA (rank-stabilized LoRA) en FP32 que posteriormente se fusiona de forma lossless en un checkpoint standalone en FP16 de aproximadamente 6,2 GB. Cuenta con 3.085.938.688 parametros totales, lo que lo situa en la categoria de modelos pequenos aptos para inferencia en hardware de consumo.

El objetivo declarado es mejorar la precision en tareas de programacion de dificultad media y alta, entrenando exclusivamente sobre problemas verificados con pytest y aplicando mascara de perdida solo sobre la completitud (completion-only loss masking), de modo que el modelo no se entrene para reproducir los enunciados. Segun la model card, el ajuste consigue una mejora de +3,05 puntos porcentuales en HumanEval (164 tareas, decodificacion greedy) respecto al modelo base, pasando de 81,71% a 84,76% de Pass@1.

Es relevante ahora porque demuestra que un ajuste fino ligero y bien curado sobre un modelo pequeno ya competitivo puede aportar mejoras medibles en generacion de codigo sin necesidad de reentrenar desde cero ni de recurrir a cuantizacion durante el entrenamiento. La licencia heredada del modelo base es qwen-research, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-3B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos publicados en FP16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | qwen-research (licencia "other" segun metadatos de Hugging Face) |
| Formato de pesos | safetensors (FP16 fusionado) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, con 3.085.938.688 parametros densos. Sobre los pesos nativos en FP16 del modelo base se entreno un adaptador rsLoRA (rank-stabilized LoRA) con r=16, lora_alpha=32 y target_modules="all-linear", manteniendo los pesos maestros del adaptador en FP32. No se aplico cuantizacion de 4 bits durante el entrenamiento. El adaptador se fusiono de forma lossless en pesos standalone FP16 de aproximadamente 6,2 GB.

El dataset de entrenamiento consta de 2.500 ejemplos de dificultad Media/Alta verificados con pytest, curados a partir de KodCode/KodCode-V1-SFT-4o con filtrado de stubs. Se empleo una tasa de aprendizaje coseno de 2e-5 y completion_only_loss=True, de modo que la perdida se calcula unicamente sobre la respuesta de codigo y no sobre el enunciado. La model card no detalla el numero total de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO; en ese sentido, el ajuste es puramente supervisado (SFT).

## Capacidades

- Generacion de codigo en multiples lenguajes: el modelo base Qwen2.5-Coder esta entrenado para programacion y el ajuste refuerza problemas de dificultad media y alta.
- Razonamiento sobre problemas de programacion: entrenado sobre ejemplos verificados con pytest, lo que favorece soluciones funcionalmente correctas.
- Generacion de tests: el formato de entrenamiento (problemas con verificacion pytest) lo hace util para producir casos de prueba.
- Conversacion multi-turno: hereda la plantilla de chat de Qwen2.5-Coder-Instruct, con soporte de mensajes de sistema.
- Tool calling / function calling: no confirmado explicitamente en la informacion proporcionada; dependera de lo que herede del modelo base.
- Capacidades de agente y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion en IDE: el modelo puede autocompletar y generar funciones completas a partir de descripciones en lenguaje natural, con 3B de parametros que permiten inferencia local y baja latencia en estaciones de trabajo.
- Generacion de tests unitarios: dado que se entreno sobre problemas verificados con pytest, es adecuado para producir casos de prueba a partir de especificaciones o de codigo existente.
- Resolucion de problemas de algoritmia de dificultad media/alta: su mejora en HumanEval (+3,05 puntos sobre el base) lo hace util en entornos de practica, evaluacion o generacion de soluciones a retos de programacion.
- Integracion en pipelines de CI/CD para sugerencia de parches: puede generar correcciones o fragmentos de codigo a partir de errores de test, siempre con revision humana.
- Prototipado rapido de utilidades y scripts: para tareas de codigo acotadas donde no se justifica un modelo mayor, con despliegue en una sola GPU de consumo.
- Educacion y tutoria de programacion: puede explicar y generar soluciones paso a paso en un entorno controlado, gracias a su formato conversacional.
- Generacion de codigo en entornos con recursos limitados: al ser un modelo de 3B en FP16 (unos 6,2 GB), cabe en GPUs de consumo con suficiente VRAM, lo que permite despliegues on-premise.

## Benchmarks y rendimiento

Resultados publicados en la model card para HumanEval (164 tareas, decodificacion greedy):

| Modelo | Tareas superadas / 164 | Pass@1 | Delta vs. base |
|---|---|---|---|
| Qwen/Qwen2.5-Coder-3B-Instruct (base) | 134 | 81,71% | — |
| NavCoder-3B-v1 (este modelo) | 139 | 84,76% | +3,05% |

La model card indica 8 victorias frente al base y 3 regresiones bajo decodificacion greedy identica. No se han publicado resultados de otros benchmarks (MMLU, GSM8K, MBPP, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 6,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda disponer de 8-12 GB.
- Cuantizaciones de menor precision (GGUF, AWQ, GPTQ): no se publican en la informacion disponible; habria que generarlas a partir de los pesos FP16.
- GPU recomendadas: RTX 3090, RTX 4090, A10, L4, A100 o H100 para despliegues de mayor throughput. En GPUs de consumo de 8 GB puede requerir cuantizacion o gestion cuidadosa de memoria.
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas en FP16; con cuantizacion a 8 o 4 bits cabria en GPUs de 6-8 GB, aunque dichas cuantizaciones no estan publicadas.
- Opciones de despliegue: transformers (soporte nativo, como muestra el quickstart), text-generation-inference (el tag endpoints_compatible sugiere compatibilidad con TGI), y potencialmente vLLM o llama.cpp si se generan los formatos adecuados; no confirmado en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NavCoder-3B-v1 | 3,09B | no disponible | 84,76% | qwen-research | Hugging Face |
| Qwen2.5-Coder-3B-Instruct | 3,09B | no disponible | 81,71% | qwen-research | Hugging Face |
| Otros modelos de ~3B para codigo | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada en la informacion proporcionada es frente al modelo base. No se dispone de datos de benchmarks de alternativas de la misma categoria en la informacion recibida.

## Limitaciones y advertencias

- Licencia qwen-research: restringe el uso comercial; es imprescindible revisar los terminos del modelo base antes de cualquier despliegue en produccion.
- Riesgo de alucinacion: como todo modelo generativo, puede producir APIs inexistentes, imports erroneos o codigo que compila pero no cumple la especificacion; requiere validacion con tests.
- Sesgos conocidos: no documentados en la informacion proporcionada; hereda los sesgos del dataset de entrenamiento y del modelo base.
- Limitaciones de contexto e idioma: no se especifican en la informacion proporcionada; dependen del modelo base.
- Dataset de ajuste pequeno (2.500 ejemplos): la mejora observada en HumanEval (+3,05%) es modesta y podria no generalizar a otros benchmarks o dominios.
- Regresiones: la model card reporta 3 regresiones frente al base en HumanEval, lo que indica que el ajuste no mejora uniformemente todas las tareas.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente de los resultados declarados.
- Entrenamiento solo SFT: no consta RLHF ni DPO, por lo que el alineamiento conversacional depende del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Navaneeth123456789/NavCoder-3B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/blob/main/LICENSE
- Dataset de origen citado: KodCode/KodCode-V1-SFT-4o (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
