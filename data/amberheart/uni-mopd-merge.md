# AmberHeart/Uni-MOPD-Merge

## Resumen

Uni-MOPD-Merge es un modelo multimodal de tipo vision-language construido sobre Qwen/Qwen3-VL-30B-A3B-Instruct, un transformer de mezcla de expertos (MoE) con 31.070.754.032 parametros totales. Lo desarrolla el autor AmberHeart en el marco del proyecto Uni-MOPD ("Strong Starts, Simple Recipes: Unified Multi-Teacher On-Policy Distillation from Multimodal Specialists"), y su funcion concreta es servir como inicializacion de un estudiante destilado: es el resultado de fusionar uniformemente cinco especialistas de dominio entrenados a partir del mismo checkpoint base.

El modelo no es un asistente multimodal final, sino un punto de partida. Cada uno de los cinco especialistas (razonamiento STEM, VQA general, comprension de documentos/OCR/graficos, GUI grounding y comprension encarnada) parte del mismo Qwen3-VL-30B-A3B-Instruct y sigue una ruta de post-entrenamiento distinta que termina en RL sobre su dominio. Como comparten arquitectura y vocabulario, sus task vectors pueden promediarse en el espacio de pesos: Uni-MOPD-Merge aplica un coeficiente uniforme 1/K con K=5 a cada task vector respecto al base, sin ningun entrenamiento posterior a la fusion.

Su relevancia es metodologica: la tesis del paper es que un "arranque fuerte" (esta fusion libre de entrenamiento) combinado con una receta de destilacion simple (MOPD corto con muestreo uniforme de dominios y KL inversa sobre vocabulario completo) supera a partir de un base o de un SFT multi-dominio. Este repositorio contiene unicamente ese punto de inicializacion; el estudiante final es Uni-MOPD. Los pesos estan en bfloat16, repartidos en 13 shards safetensors, y el repo ocupa 62,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE vision-language (clase `Qwen3VLMoeForConditionalGeneration`, familia Qwen3-VL) |
| Parametros totales | 31.070.754.032 |
| Parametros activos | no disponible (el nombre del base, A3B, sugiere ~3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (13 shards, bfloat16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-VL-30B-A3B-Instruct: un transformer de mezcla de expertos con codificador visual, entrenado para instrucciones y tareas image-text-to-text. Uni-MOPD-Merge hereda integramente esa arquitectura y ese vocabulario; no introduce capas ni cabeceras nuevas. La unica operacion realizada es una fusion en el espacio de pesos: para cada especialista se calcula su task vector (diferencia respecto al base compartido) y se suma al base con coeficiente 1/5. No hay entrenamiento tras la fusion.

Los cinco especialistas que alimentan la fusion cubren STEM, VQA general, documentos/OCR/graficos, GUI grounding y comprension encarnada. Todos parten del mismo checkpoint base y terminan con RL en su dominio, aunque con rutas de post-entrenamiento distintas; el banco incluye dos especialistas OCR con trayectorias diferentes (uno desde SFT multi-dominio y otro con SFT y RL solo de OCR). La innovacion tecnica del trabajo no esta en la fusion en si, que es deliberadamente simple y libre de entrenamiento, sino en tratarla como variable de diseno y emparejarla con una destilacion on-policy multi-profesor corta: el estudiante genera respuestas y el profesor del dominio de cada consulta las supervisa mediante KL inversa sobre el vocabulario completo, con muestreo uniforme de dominios.

## Capacidades

- Generacion de texto y razonamiento multimodal: respuestas a partir de imagen y texto combinados (pipeline image-text-to-text).
- Razonamiento STEM: herencia del especialista de razonamiento cientifico y matematico.
- VQA general: descripcion de imagenes y respuesta a preguntas visuales abiertas.
- Comprension de documentos, OCR y graficos: lectura de documentos escaneados, extraccion de texto y interpretacion de charts.
- GUI grounding: localizacion de elementos de interfaz a partir de capturas de pantalla.
- Comprension encarnada: interpretacion de escenas y contexto para tareas de embodied AI.
- Conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Inicializacion de pipelines de destilacion multi-profesor: el caso de uso nativo del modelo es servir de punto de partida para entrenar un estudiante unificado con MOPD; un equipo que quiera replicar el paper lo cargaria como checkpoint inicial y aplicaria la receta de KL inversa con los cinco profesores publicados.
- Investigacion en model merging: al ser una fusion uniforme documentada de cinco especialistas con task vectors conocidos, sirve como baseline reproducible para comparar tecnicas de merging (TIES, DARE, coeficientes no uniformes) sobre una familia MoE multimodal.
- Extraccion de datos de documentos y graficos: el componente OCR/chart del merge permite procesar facturas, informes o capturas de dashboards en lotes y devolver texto estructurado; adecuado cuando se quiere un unico modelo que cubra varias tareas documentales en lugar de mantener cinco servicios.
- Automatizacion de interfaces (GUI grounding): a partir de capturas de pantalla, el modelo puede localizar botones y campos para agentes de automatizacion de escritorio o testing de UI, aprovechando el especialista de grounding integrado.
- Analisis de imagenes tecnicas y cientificas: preguntas sobre figuras de papers, diagramas o graficos, apoyandose en el especialista STEM y el de charts.
- Prototipado de asistentes visuales polivalentes: para equipos que necesitan un solo checkpoint que responda a VQA, documentos y escenas sin desplegar cinco modelos, este merge ofrece cobertura amplia a coste de una sola inferencia.
- Base para investigacion en embodied AI: interpretacion de escenas para planificacion de robots o simuladores, usando el especialista encarnado como parte del conjunto fusionado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas multimodales para este checkpoint; el paper referenciado (arXiv:2611.34397) es la fuente donde deberian consultarse los resultados del estudiante Uni-MOPD y de los especialistas.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 62 GB solo para pesos (31,07B parametros x 2 bytes), mas overhead de activaciones y KV cache; en la practica se necesita un nodo con 80 GB o mas.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU con `device_map="auto"` (por ejemplo, 2 x RTX 4090 de 24 GB o 2 x A6000 de 48 GB).
- Cabe en consumer GPU: no en una sola; requiere reparto entre varias GPUs o cuantizacion, aunque no se publican pesos cuantizados en el repo.
- Opciones de despliegue: transformers >= 4.57.1 con `Qwen3VLMoeForConditionalGeneration`; vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Notas |
|---|---|---|---|---|---|
| Uni-MOPD-Merge | 31,07B | no disponible | MoE vision-language, fusion de 5 especialistas | apache-2.0 | Punto de inicializacion, sin entrenamiento post-fusion |
| Uni-MOPD | no disponible | no disponible | MoE vision-language, estudiante destilado | no disponible | Modelo final del mismo proyecto; deberia superar al merge |
| Qwen/Qwen3-VL-30B-A3B-Instruct | ~30B (A3B) | no disponible | MoE vision-language instruct | no disponible | Checkpoint base del que derivan todos los anteriores |
| Uni-MOPD-Teacher-* (5 especialistas) | ~30B cada uno | no disponible | MoE vision-language especializados | no disponible | Profesores por dominio; cada uno cubre una sola tarea |

La comparacion natural es contra el base y contra el estudiante final: el merge no anade parametros ni cambia la arquitectura, de modo que su interes frente al base es la cobertura multi-dominio y frente a Uni-MOPD es su caracter de punto de partida sin destilacion. No se dispone de datos de rendimiento para cuantificar esas diferencias.

## Limitaciones y advertencias

- No es un modelo final: es una inicializacion para destilacion; su calidad esperada esta por debajo de Uni-MOPD y de los especialistas individuales en sus dominios respectivos.
- La fusion uniforme con coeficiente 1/K puede diluir capacidades especializadas al promediar task vectors de cinco dominios; no hay evidencia publicada en la informacion disponible sobre el grado de interferencia.
- Riesgo de alucinacion: inherente a los modelos generativos multimodales; no se documentan evaluaciones de fidelidad para este checkpoint.
- Sesgos conocidos: no disponible; no se documenta analisis de sesgos ni de seguridad.
- Idiomas soportados: no disponible; no se confirma cobertura multilingue mas alla de la del base.
- Longitud de contexto: no disponible; conviene verificar la del base Qwen3-VL-30B-A3B-Instruct antes de disenar flujos con documentos largos.
- Licencia apache-2.0 permite uso comercial, pero debe verificarse que las condiciones del modelo base y de los datos de entrenamiento de los especialistas sean compatibles; la informacion proporcionada no detalla esas condiciones.
- Requiere transformers >= 4.57.1 y la clase `Qwen3VLMoeForConditionalGeneration`; el soporte en otros runtimes no esta confirmado.
- El repo ocupa 62,1 GB y solo ofrece bfloat16, lo que encarece el despliegue en comparacion con versiones cuantizadas.

## Enlaces

- Hugging Face: https://huggingface.co/AmberHeart/Uni-MOPD-Merge
- Modelo estudiante Uni-MOPD: https://huggingface.co/AmberHeart/Uni-MOPD
- Especialista STEM: https://huggingface.co/AmberHeart/Uni-MOPD-Teacher-STEM
- Especialista VQA: https://huggingface.co/AmberHeart/Uni-MOPD-Teacher-VQA
- Especialista OCR: https://huggingface.co/AmberHeart/Uni-MOPD-Teacher-OCR
- Especialista OCR (banco 2): https://huggingface.co/AmberHeart/Uni-MOPD-Teacher-OCR-Bank2
- Especialista GUI: https://huggingface.co/AmberHeart/Uni-MOPD-Teacher-GUI
- Especialista embodied: https://huggingface.co/AmberHeart/Uni-MOPD-Teacher-Embodied
- Paper: https://arxiv.org/abs/2611.34397
- Codigo: https://github.com/AmberHeart/Uni-MOPD
- Pagina del proyecto: https://amberheart.github.io/Uni-MOPD/
- Coleccion en Hugging Face: https://huggingface.co/collections/AmberHeart/uni-mopd
- Coleccion en ModelScope: https://modelscope.cn/collections/AmberHeart/Uni-MOPD
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-30B-A3B-Instruct
