# Navaneeth123456789/NavCoder-0.5B

## Resumen

NavCoder-0.5B es un ajuste fino (fine-tuning) del modelo Qwen2.5-Coder-0.5B-Instruct, desarrollado por el usuario Navaneeth123456789 y publicado en Hugging Face. Se trata de un modelo de generacion de texto especializado en codigo, con 494 millones de parametros, pensado para tareas de asistencia a la programacion en entornos con recursos limitados. Su proposito es mejorar la capacidad de resolucion de problemas de codigo del modelo base mediante un ajuste con rsLoRA sobre soluciones verificadas con pytest.

La relevancia de este modelo radica en su tamano reducido (aproximadamente 1 GB de pesos en FP16), que permite su despliegue en hardware modesto, incluyendo GPUs de consumo, y su licencia Apache 2.0, que facilita el uso comercial sin restricciones adicionales. El autor reporta una mejora de 4,27 puntos porcentuales en Pass@1 sobre HumanEval respecto al modelo base, pasando de 57,93% a 62,20%.

El modelo se distribuye en formato safetensors y es compatible con la libreria transformers y con text-generation-inference. No se dispone de informacion sobre los idiomas soportados ni sobre resultados en otros benchmarks mas alla de HumanEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16; compatible con cuantizacion estandar via herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2, un transformer decoder-only con atencion causal estandar. El ajuste fino se realizo mediante rsLoRA (rank-stabilized LoRA) con r=16, alpha=32 y modulos objetivo "all-linear", partiendo de los pesos nativos en FP16 del modelo base Qwen2.5-Coder-0.5B-Instruct y manteniendo los pesos maestros de LoRA en FP32. No se empleo cuantizacion de 4 bits durante el entrenamiento, y los pesos resultantes se fusionaron de forma sin perdida en un checkpoint independiente en FP16.

El dataset de entrenamiento consta de 2.500 ejemplos de dificultad Easy y Medium, curados a partir de KodCode/KodCode-V1-SFT-4o y filtrados para eliminar stubs incompletos. Todas las soluciones fueron verificadas con pytest. Se aplico enmascaramiento de perdida solo sobre la completacion (completion-only loss masking), con un scheduler de learning rate coseno y un LR de 1,5e-5. No se menciona el uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de codigo en respuesta a instrucciones en lenguaje natural, con enfasis en funciones y soluciones verificables.
- Resolucion de problemas de programacion de dificultad Easy y Medium, segun el dataset de entrenamiento.
- Conversacion multi-turno mediante plantilla de chat (chat template) compatible con el formato de Qwen.
- Generacion determinista (greedy) y muestreada, segun los parametros de generacion.
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Asistencia de autocompletado de codigo en editores: el modelo puede generar funciones completas a partir de una descripcion, con un tamano que permite ejecutarlo en local o en un servidor modesto, reduciendo la latencia frente a modelos mayores.
- Generacion de tests unitarios: dado un fragmento de codigo, el modelo puede proponer casos de prueba en pytest, aprovechando que fue entrenado sobre soluciones verificadas con esta herramienta.
- Educacion y aprendizaje de programacion: su tamano permite desplegarlo en entornos docentes o portatiles para explicar y generar ejemplos de codigo sin depender de la nube.
- Prototipado rapido de scripts: para tareas de automatizacion sencillas (parseo de ficheros, transformacion de datos), el modelo puede generar borradores que el desarrollador revisa y ajusta.
- Integracion en pipelines de CI/CD como generador de parches sugeridos: con validacion posterior mediante tests, puede proponer correcciones a fallos detectados en la integracion continua.
- Despliegue en dispositivos con recursos limitados: al ocupar aproximadamente 1 GB en FP16, puede ejecutarse en GPUs de consumo o incluso en CPU con cuantizacion, sirviendo como asistente de codigo offline.
- Generacion de documentacion tecnica a partir de firmas de funciones, aprovechando su entrenamiento conversacional sobre codigo.

## Benchmarks y rendimiento

| Modelo | HumanEval (164 tareas, greedy) | Pass@1 | Delta vs. base |
|---|---|---|---|
| Qwen/Qwen2.5-Coder-0.5B-Instruct (base) | 95/164 | 57,93% | — |
| NavCoder-0.5B-LoRA-v1 | 78/164 | 47,56% | -10,37% |
| NavCoder-0.5B-v2 (este modelo) | 102/164 | 62,20% | +4,27% |

No se han publicado resultados de otros benchmarks (MMLU, GSM8K, MBPP, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1 GB para los pesos, mas overhead de activaciones y cache KV; en la practica, entre 2 y 3 GB segun la longitud de contexto y el tamano de lote.
- En cuantizacion de 8 bits: alrededor de 0,5-0,7 GB de pesos; en 4 bits: alrededor de 0,3-0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16 (GTX 1650, RTX 3050, RTX 4060, T4). Para mayor throughput, A10G, L4 o A100.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 4 GB o mas, y en CPU con cuantizacion.
- Opciones de despliegue: transformers (segun el quickstart del autor), text-generation-inference (TGI), llama.cpp y Ollama mediante conversion a GGUF, y vLLM para servir en produccion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NavCoder-0.5B (este modelo) | 494 M | no disponible | 62,20% | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-0.5B-Instruct | 494 M | no disponible | 57,93% | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1,5 B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| DeepSeek-Coder-1.3B-Instruct | 1,3 B | no disponible | no disponible | DeepSeek License | Hugging Face |

La comparativa se limita a los datos disponibles; no se han publicado cifras de HumanEval para los modelos alternativos en la informacion proporcionada. El modelo base es el referente directo mas fiable para evaluar la mejora del ajuste fino.

## Limitaciones y advertencias

- El modelo es un ajuste fino sobre un modelo base de 0,5 B de parametros, por lo que su capacidad de razonamiento y de generacion de codigo complejo es limitada en comparacion con modelos de mayor tamano.
- El entrenamiento se realizo sobre 2.500 ejemplos de dificultad Easy y Medium; el rendimiento en problemas de dificultad alta (Hard) o en lenguajes distintos de Python no esta documentado y podria degradarse.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar APIs inexistentes, imports incorrectos o soluciones sintacticamente validas pero logicamente erroneas; se recomienda validacion mediante tests.
- No se dispone de informacion sobre sesgos conocidos ni sobre la composicion linguistica del dataset de entrenamiento.
- La longitud de contexto no esta documentada en la model card; se desconoce si se mantiene la del modelo base.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del dataset de entrenamiento (KodCode) antes de un uso comercial a gran escala.
- El numero de descargas (35) y de likes (1) es muy bajo, lo que indica escasa validacion por parte de la comunidad; debe tratarse como un modelo experimental.
- No se han publicado evaluaciones de seguridad, sesgo ni robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Navaneeth123456789/NavCoder-0.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Dataset de entrenamiento (KodCode): https://huggingface.co/datasets/KodCode/KodCode-V1-SFT-4o
- Paper de rsLoRA: https://arxiv.org/abs/2312.03732
- Documentacion de Qwen2.5-Coder: https://qwenlm.github.io/blog/qwen2.5-coder/
