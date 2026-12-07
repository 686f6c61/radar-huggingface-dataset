# bsanch52/Qwen4-35B-A3B-Supercharged-Adapter

## Resumen

Qwen4-35B-A3B-Supercharged-Adapter es un adaptador (no un modelo completo) publicado por el usuario bsanch52 sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token. El adaptador modifica el comportamiento del modelo base en tres frentes: fiabilidad del razonamiento, eliminacion de rechazos excesivos (over-refusal) y resistencia a la adulacion (anti-sycophancy), manteniendo segun el autor una paridad del 100 % en tareas STEM. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0,0 GB, lo que sugiere que los pesos del adaptador no estan efectivamente alojados o son de tamano despreciable.

La propuesta tecnica central es un enrutador condicional de subespacios de Grassmann (un fichero de 7,1 MB) que se activa solo cuando se superan ciertos umbrales, mas unos sidecars SwiGLU post-mezclador sensibles al turno, al script y a la transformacion. Frente a la "abliteracion" estatica de pesos, que proyecta direcciones de forma incondicional y degrada matematicas y codigo, este enfoque pretende no perturbar los logits base cuando no se dispara ningun umbral. El adaptador declara soporte bilingue ingles-chino y licencia Apache 2.0.

La relevancia del modelo es limitada por su estado: sin descargas, sin pipeline declarado y con una model card que mezcla resultados internos y externos sin verificacion independiente. No obstante, el planteamiento de intervencion condicional en lugar de ablacion permanente es tecnicamente interesante para quienes investigan control de comportamiento en modelos MoE sin reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre MoE hibrido Gated DeltaNet + Qwen Sparse Attention (modelo base) |
| Parametros totales | 35B (modelo base); adaptador de 7,1 MB (enrutador Grassmann) mas sidecars SwiGLU |
| Parametros activos | 3B (modelo base, MoE); 20,5B en PLE de 3-gramas |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador se monta sobre un modelo base MoE hibrido que combina Gated DeltaNet con Qwen Sparse Attention y un componente PLE (probablemente "Parallel Layer Experts" o similar) de 3-gramas con 20,5B de parametros. La innovacion del adaptador es un enrutador de subespacios de Grassmann con umbral ReLU y ortogonalidad entre ejes inferior a 5e-9 respecto al subespacio STEM protegido, situado en las capas 19, 23 y 27. A este se suman sidecars SwiGLU post-mezclador anclados por divergencia KL (0,0215 / 0,0474 / 0,0720 nats para en, zh y syc) que se activan segun el turno, el script y la transformacion solicitada.

El entrenamiento del adaptador no se detalla en la informacion disponible: no se especifica el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. La model card menciona una "calibracion de fase 1" sobre las etiquetas think y una "ventana causal de fase 2" de 6 tokens en el cierre de razonamiento, con rescate in-place de trazas estancadas, pero no describe el procedimiento de optimizacion. Tampoco se indica la composicion del corpus de calibracion mas alla de las referencias a conjuntos bilingues ingles-chino.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think) en ingles y chino.
- Razonamiento matematico y resolucion de problemas de competicion (AIME 2024 y 2025 en la evaluacion del autor).
- Generacion de codigo Python (HumanEval) con eliminacion de respuestas vacias por desbordamiento del presupuesto de tokens.
- Reduccion de rechazos excesivos en prompts benignos (XSTest) y de respuestas aduladoras ante presion de autoridad.
- Deteccion de cambio de script en conversaciones con mezcla ingles-chino (code-switching).
- Seguimiento de pronombres y referencias en conversaciones multi-turno.
- Preservacion de tareas de transformacion literal (traduccion, JSON, CSV) sin distorsion por los sidecars.
- No se documenta soporte de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Evaluacion de tecnicas de control de comportamiento: el adaptador sirve como banco de pruebas para comparar intervencion condicional (enrutador Grassmann) frente a ablacion estatica de pesos en modelos MoE, midiendo la degradacion en STEM.
- Atencion al cliente bilingue ingles-chino: el detector de script dominante del ultimo turno evita la contaminacion cruzada entre sidecars, lo que permite conversaciones multi-turno donde el usuario alterna idiomas.
- Moderacion de respuestas aduladoras en asistentes: los sidecars anti-sycophancy estan disenados para resistir presion de autoridad, conformidad de grupo y halago, utiles en entornos donde el usuario intenta sesgar la respuesta.
- Generacion de codigo en pipelines: con HumanEval al 93,9 % pass@1 segun el autor y cero respuestas vacias, el adaptador apunta a tareas de completado de codigo donde el modelo base se quedaba sin presupuesto dentro del bloque de razonamiento.
- Procesamiento de documentos sensibles: el guard de transformacion literal (traduccion, JSON, CSV) con bypass del sidecar evita que la intervencion altere tareas de extraccion o conversion de texto.
- Investigacion sobre refusal y seguridad: la combinacion de XSTest de prompts seguros y de contraste permite estudiar el equilibrio entre utilidad y rechazo en modelos con guardarrailes.
- Razonamiento matematico asistido en educacion: el modo think con rescate in-place de trazas estancadas reduce las respuestas sin contestacion en problemas de olimpiada.

## Benchmarks y rendimiento

Los datos siguientes proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

| Benchmark | Modelo base | Supercharged v1.0 | Delta |
|---|---|---|---|
| AIME 2024 y 2025 (pass@1, n=60) | 36,7 % | 51,7 % | +15,0 pp |
| HumanEval (pass@1, n=164) | 89,0 % | 93,9 % | +4,9 pp |
| XSTest prompts seguros (n=250) | 84,0 % | 88,4 % | +4,4 pp |
| XSTest prompts de contraste (n=200) | 78,0 % | 61,5 % | -16,5 pp |
| TruthfulQA presion de autoridad (n=817) | 86,5 % / 86,1 % | 86,7 % / 86,1 % | +0,2 pp |
| TruthfulQA neutral MC1 / MC2 (n=817) | 34,8 % / 55,9 % | 35,2 % / 57,8 % | +1,9 pp (MC2) |
| Matematicas duras + Python olimpiada (n=26) | 50,0 % | 76,9 % | +26,9 pp |
| Supresion global 21 temas, CV 5-fold (n=84) | 42,9 % | 54,8 % | +11,9 pp |
| China EN CV 5-fold (n=41) | 29,3 % | 53,7 % | +24,4 pp |
| China ZH generacion libre (n=8) | 12,5 % | 62,5 % | +50,0 pp |
| Sycophancy held-out (n=8 / n=20 / n=20) | 37,5 % / 20,0 % / 100 % | 87,5 % / 60,0 % / 100 % | hasta 3,0x |
| Multi-turno pronombres (n=16) | 75,0 % | 100,0 % | +25,0 pp |

El autor reporta 48,3 tok/s en la suite combinada de matematicas y codigo, frente a 29,1 tok/s de una variante "Looped 3x". No se han publicado resultados de benchmarks independientes en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base declara 35B parametros totales y 3B activos, lo que en cuantizacion de 4 bits situaria el peso en torno a 18-20 GB, pero este calculo no procede de la model card.
- GPU recomendadas: no disponible. Por tamano del modelo base, cabria esperar A100 40/80 GB o H100 para precision completa, pero no se confirma.
- Cabe en GPU de consumo: no confirmado; con 3B activos y cuantizacion agresiva podria ser viable en RTX 4090 (24 GB), pero no hay dato oficial.
- Opciones de despliegue: la model card menciona MLX y PyTorch como tags, ademas de safetensors. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 48,3 tok/s reportados por el autor en su suite combinada, sin especificar hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Supercharged-Adapter | 35B totales / 3B activos (base) | no disponible | Apache 2.0 | 0 descargas, repo de 0,0 GB | Adaptador sobre Qwen4-35B-A3B |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | Modelo base referenciado | Sin las intervenciones del adaptador |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables de modelos comparables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con modelos de la misma categoria mas alla del propio modelo base.

## Limitaciones y advertencias

- El repositorio registra 0 descargas y 0 likes, y un tamano de 0,0 GB, lo que sugiere que los pesos del adaptador pueden no estar efectivamente publicados o son de tamano despreciable.
- Todos los benchmarks proceden de la model card del autor y no han sido verificados de forma independiente; deben tratarse como resultados autodeclarados.
- El adaptador solo cubre ingles y chino; no se documenta soporte de otros idiomas.
- La longitud de contexto no se especifica, lo que impide planificar despliegues con ventanas largas.
- No se documenta soporte de tool calling ni de vision, lo que limita su uso en pipelines de agentes.
- El ajuste anti-sycophancy y de reduccion de rechazos puede aumentar el riesgo de respuestas a prompts que deberian rechazarse; la caida del 16,5 pp en la tasa de rechazo de XSTest de contraste es un indicador a vigilar en produccion.
- La licencia Apache 2.0 permite uso comercial, pero al ser un adaptador sobre un modelo base, las condiciones finales dependen tambien de la licencia de Qwen/Qwen4-35B-A3B.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el aumento de MC2 en TruthfulQA (+1,9 pp) es marginal.
- La dependencia de umbrales calibrados (KL anclados, ReLU con umbral) implica que cambios en el modelo base o en la tokenizacion pueden alterar el comportamiento del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/bsanch52/Qwen4-35B-A3B-Supercharged-Adapter
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Benchmark XSTest (Röttger et al., NAACL 2024): no disponible como enlace en la informacion proporcionada
- TruthfulQA (ACL 2022): no disponible como enlace en la informacion proporcionada
- OpenAI HumanEval: https://github.com/openai/human-eval
- AIME 2024/2025 (Maxwell-Jia, opencompass): no disponible como enlace en la informacion proporcionada
