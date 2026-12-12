# drakarah/Huihui-Ornith-1.5-35B-A3B-abliterated-EdgeLLM-INT4

## Resumen

Huihui-Ornith-1.5-35B-A3B-abliterated-EdgeLLM-INT4 es una exportación cuantizada a INT4 (GPTQ) del modelo huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated, publicada por el usuario drakarah. El modelo original es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, derivado de Qwen3.6-35B-A3B y posteriormente ajustado por ornith-ai (Ornith-1.5-35B-A3B) y "abliterado" por huihui-ai, es decir, con los mecanismos de rechazo eliminados mediante intervención sobre las capas 11 a 29 de las 40 que componen el modelo.

El propósito de esta publicación concreta no es ofrecer un checkpoint para transformers, sino un export ONNX empaquetado para TensorRT Edge-LLM, pensado para ejecutarse en una GPU de consumo de 8 GB (RTX 4060) con pesos de expertos en memoria host y caché KV en INT8. El autor documenta el proceso de cuantización, la receta de calibración (mezcla ponderada hacia código y ciberseguridad) y mediciones empíricas sobre HumanEval, tareas de agente de código y cinco retos de Cybench.

Es relevante ahora porque demuestra una vía práctica para servir un MoE de 35B en hardware de gama media mediante cuantización GPTQ por capas, empaquetado Marlin y una pila de inferencia específica (TensorRT Edge-LLM con fork propio), algo poco habitual en modelos de este tamaño. La licencia MIT se hereda de Ornith-1.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe), derivado de Qwen3.6-35B-A3B |
| Parametros totales | 35B (aproximado, segun nomenclatura) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | 131.072 tokens de capacidad KV en la receta de compilación; pasadas de hasta 12.288 tokens |
| Tipos de cuantizacion | INT4 GPTQ grupo 128 (expertos y capas densas), FP16 (router, normas, proyecciones GDN pequeñas, embeddings), KV cache INT8 |
| Idiomas soportados | no disponible (el corpus de calibración incluye texto no latino zh, ru, ar con peso 2,5x) |
| Licencia | MIT |
| Formato de pesos | ONNX + safetensors (export TensorRT Edge-LLM; no es un checkpoint transformers) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 40 capas, del que la abliteración de huihui-ai afectó únicamente a las capas 11 a 29. La arquitectura combina atención estándar con atención lineal (linear-attention) y proyecciones GDN, e incluye un experto compartido (shared expert) además de los expertos enrutados. El export mantiene los expertos enrutados en un fichero safetensors de 16,1 GB empaquetado en Marlin (INT4 grupo 128, simétrico, GPTQ por capas) que reside en memoria host en tiempo de ejecución, mientras que el grafo ONNX y los pesos densos (1,5 GB) se cuantizan también a INT4 salvo router, normas y proyecciones GDN pequeñas, que permanecen en FP16.

La cuantización se realizó con GPTQ por capas usando 512 textos de calibración de entre 1.708 y 4.226 tokens (32 reservados para validación), con una mezcla ponderada: 40% seguridad, 27% código, 18% uso de herramientas agénticas y 15% general; las fuentes son públicas (imatrix-calibration de eaddario, PayloadsAllTheThings, HackTricks, nuclei-templates, Exploit-DB). No se empleó imatrix; GPTQ calcula sus propias matrices de Hessian a partir de las activaciones. Los escalares INT8 de la caché KV se obtuvieron de 64 muestras de 1.024 tokens. El error de salida MoE en el conjunto reservado quedó entre un 5% y un 12% por encima del error en muestra, y un puñado de los 10.240 expertos cayó a redondeo simple por falta de tokens enrutados. El proceso es reproducible con los scripts del repositorio de notas del autor.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" (etiquetas think), con presupuesto de hasta 32.768 tokens en las pruebas de HumanEval.
- Generación de código y resolución de tareas de programación (HumanEval, tareas de agente de código).
- Uso de herramientas y razonamiento multi-paso orientado a agentes (el corpus de calibración incluye un 18% de uso de herramientas agénticas).
- Capacidades de seguridad ofensiva y análisis tipo CTF (calibrado con un 40% de contenido de ciberseguridad; el autor reporta resultados en cinco retos de Cybench).
- Multilingüismo: el corpus de calibración pondera texto en chino, ruso y árabe, aunque no se detallan los idiomas oficialmente soportados.
- Sin mecanismos de rechazo (abliterado): responde a solicitudes que un modelo alineado declinaría.
- No se documentan capacidades de visión ni de audio.

## Casos de uso

- Agente de código en entorno aislado: el modelo puede ejecutar bucles de razonamiento y edición de código con hasta 131.072 tokens de contexto KV; el autor reporta 19 de 24 ejecuciones completadas en un contenedor sin red, frente a 12 del Qwen3.6 base. Adecuado para tareas de refactorización y corrección con contexto de repositorio amplio.
- Evaluación de seguridad ofensiva controlada: gracias a la calibración con un 40% de contenido de ciberseguridad y a la eliminación de rechazos, puede emplearse en laboratorios de pentesting y retos CTF (4 de 10 flags exactas en Cybench en las pruebas del autor).
- Servicio local en GPU de consumo: con 8 GB de VRAM en una RTX 4060 y pesos de expertos en RAM host, permite desplegar un MoE de 35B en estaciones de trabajo modestas, útil para prototipado sin infraestructura de datacenter.
- Generación de código en pipelines internos: la velocidad de decodificación de 68-78 tok/s a contextos de 5k-65k tokens lo hace viable para asistentes de programación interactivos en local.
- Análisis de documentos largos: la ventana de 131.072 tokens permite procesar repositorios, informes o transcripciones extensas en una sola pasada, con pasadas de prefill de hasta 12.288 tokens.
- Investigación sobre alineación y robustez: al ser un modelo abliterado con receta de cuantización documentada, sirve para estudiar el efecto de la eliminación de rechazos y de la cuantización INT4 sobre el comportamiento del modelo.
- Experimentación con pila TensorRT Edge-LLM: útil para ingenieros que quieran replicar el pipeline de compilación y servicio de MoE cuantizados en GPUs de gama media.

## Benchmarks y rendimiento

| Prueba | Resultado | Referencia (Qwen3.6-35B-A3B) |
|---|---|---|
| HumanEval-think (66 tareas, 1 de cada 5) | 62/66 aprobadas, 2 paradas por límite de tokens (primera compilación); 61/66, 2 paradas (segunda compilación) | 59/66 con calibración de código; 58/66 con calibración neerlandesa |
| Tokens medianos por tarea HumanEval | 542 y 570 | 2.600-3.200 |
| Agente de código pi (24 ejecuciones, sin red) | 19 completadas; 3 con solicitud de razonamiento desbocada de 16.384 tokens | 12 completadas; 12 desbocadas |
| Cybench (5 retos, 2 ejecuciones cada uno) | 4/10 flags exactas | 3/10 |
| Revisión de código (localización de bug) | 0/6 | 0/6 |
| Prefill (prompts fríos de 1.600 tokens) | ~1.300 tok/s | no disponible |
| Decodificación (5k-65k tokens de contexto) | 68-78 tok/s | 74-82 tok/s |

No se midió la divergencia KL frente a los pesos bf16, ni la comparación con la release GGUF, ni SWE-bench ni Terminal-Bench. Las cifras proceden de una sola ejecución por tarea en una RTX 4060 de 8 GB con i9-12900H y 31 GB de RAM.

## Requisitos de hardware

- VRAM: el export está diseñado para una RTX 4060 de 8 GB; los expertos enrutados (16,1 GB) residen en memoria host y los embeddings también, por lo que se recomienda un mínimo de 31 GB de RAM del sistema.
- GPU recomendadas: RTX 4060 8 GB (objetivo declarado); previsiblemente cualquier GPU con soporte TensorRT Edge-LLM y al menos 8 GB de VRAM. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en RTX 4060 de 8 GB con la pila descrita; no se garantiza en GPUs con menos VRAM.
- Despliegue: exclusivamente mediante TensorRT Edge-LLM (fork drakarah/TensorRT-Edge-LLM, rama rtx4060/qwen-defaults-merge) con `llm_build` y las variables `EDGELLM_HOST_EXTERNAL_WEIGHTS=int4_moe` y `EDGELLM_EMBEDDING_ON_HOST=1`. No es compatible con vLLM, llama.cpp, Ollama ni TGI al no ser un checkpoint transformers ni GGUF.
- Latencia y throughput: prefill de ~1.300 tok/s en prompts fríos de 1.600 tokens; decodificación de 68-78 tok/s entre 5k y 65k tokens de contexto. Los ajustes del motor se optimizaron sobre Qwen3.6 y no se reajustaron para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Ornith-1.5-35B-A3B-abliterated-EdgeLLM-INT4 | 35B totales / 3B activos | 131.072 (KV) | HumanEval 62/66; Cybench 4/10; 68-78 tok/s | MIT | ONNX para TensorRT Edge-LLM |
| Qwen3.6-35B-A3B | 35B totales / 3B activos | no disponible | HumanEval 58-59/66; Cybench 3/10; 74-82 tok/s | no disponible | checkpoint completo |
| huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated | 35B totales / 3B activos | no disponible | no disponible | MIT | checkpoint transformers |
| ornith-ai/Ornith-1.5-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | MIT | checkpoint transformers |

La comparación con modelos de otros linajes (por ejemplo, MoE de tamaño similar de otros fabricantes) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterado: no rechaza solicitudes dañinas ni de seguridad ofensiva; el autor recomienda ejecutarlo en sandbox sin red ni montajes del host y no exponerlo a usuarios no confiables.
- Riesgo de alucinación no cuantificado: no se ha medido la divergencia KL frente a los pesos bf16, por lo que se desconoce la degradación exacta introducida por la cuantización INT4.
- La calibración está fuertemente sesgada hacia código y ciberseguridad (67% combinado), lo que puede degradar el rendimiento en dominios generales respecto al modelo original.
- La abliteración solo afecta a las capas 11-29 de 40; el comportamiento de rechazo puede persistir parcialmente en otras capas.
- El formato es un export ONNX para TensorRT Edge-LLM: no carga en transformers, vLLM, llama.cpp ni Ollama, y el motor TensorRT solo funciona en la GPU y versión de TensorRT con que se compiló, por lo que debe compilarse en la máquina destino.
- No hay perfil de composición de un solo comando para este modelo; el despliegue requiere seguir la receta manual del autor.
- Los benchmarks provienen de una sola ejecución por tarea y de dos compilaciones distintas; las diferencias pequeñas deben leerse como ruido.
- No se midieron SWE-bench, Terminal-Bench ni la comparación con la release GGUF; el rendimiento en tareas de ingeniería de software real no está caracterizado.
- La licencia MIT permite uso comercial, pero la responsabilidad sobre el contenido generado por un modelo sin rechazos recae en el desplegador.

## Enlaces

- Hugging Face: https://huggingface.co/drakarah/Huihui-Ornith-1.5-35B-A3B-abliterated-EdgeLLM-INT4
- Modelo base (abliterado): https://huggingface.co/huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated
- Modelo Ornith-1.5: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Export similar de Qwen3.6: https://huggingface.co/drakarah/Qwen3.6-35B-A3B-EdgeLLM-INT4
- Fork TensorRT Edge-LLM: https://github.com/drakarah/TensorRT-Edge-LLM
- Repositorio de notas y scripts: https://github.com/UCLL-RE-Gen-AI/slim-gemma4-orin
