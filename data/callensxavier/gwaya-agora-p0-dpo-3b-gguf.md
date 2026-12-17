# callensxavier/gwaya-agora-p0-dpo-3b-gguf

## Resumen

GWAYA Agora Dream v2.1.0 es un ajuste fino especializado del modelo base Qwen/Qwen2.5-3B, desarrollado por Xavier Callens dentro del proyecto HiveMind / SocrateAI Scientific Agora. El checkpoint se ha entrenado con una combinacion de SFT y DPO anclado a referencia sobre un corpus de 78 pares multidominio (Rust, Lean 4, fisica, biologia, cuantica y seguridad), aplicando una proyeccion ortogonal en el espacio nulo de la prosa (P0) para evitar el desplazamiento de verosimilitud tipico del DPO.

El modelo se distribuye en formato GGUF Q8_0 (3,06 GiB) y esta pensado como verificador, reranker y puntuador de preferencias DPO, no como generador conversacional de proposito general. Su relevancia radica en la metodologia: combina proyeccion en subespacio nulo, DPO con ancla de referencia y auditoria AST sin stubs, con metricas verificables de fuga en el subespacio P0 y deriva de NLL sobre prosa disjunta.

El autor advierte explicitamente que, al partir de un backbone base (no Instruct), la generacion libre de codigo en ChatML puede mostrar degeneracion por importaciones repetitivas; el cambio a un backbone Instruct esta previsto para la version v2.2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen2.5-3B) |
| Parametros totales | 3.085.938.688 (aproximadamente 3,09 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0 (GGUF); checkpoint LoRA auxiliar en .pt |
| Idiomas soportados | No disponibles |
| Licencia | AGPL-3.0 |
| Formato de pesos | GGUF (Q8_0), mas LoRA en .pt (r=16, alpha=24.0, capas 32..35) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-3B, un transformer decoder-only denso de 3,09 mil millones de parametros. Sobre ese backbone se aplica un entrenamiento especializado en dos fases: primero un SFT restringido al espacio nulo ortogonal de la prosa P0 = I - V0^T V0, calibrado con 36 pasajes de prosa disjuntos (max_k = 384, varianza = 0,999); despues un DPO con ancla de referencia y reparacion en cascada sobre el corpus AgoraSwarmHermes Dream de 78 pares multidominio (Rust, Lean 4, fisica, biologia, cuantica y seguridad).

La innovacion principal es el hinge LLR simetrico anclado a referencia, que elimina el desplazamiento de verosimilitud del DPO: la NLL posterior al SFT mejora de 1,0124 a 0,8647. El entrenamiento supera las 5/5 puertas del Monotone Ratchet, con AUROC de trampa (LLR) de 0,8434 (partiendo de 0,7051), precision de preferencia DPO del 100 % (78/78, margen +2,81), deriva de NLL en prosa disjunta de 0,001914 (limite 0,002) y fuga maxima en P0 de 8,04e-08 (limite 1e-5). Se incluye ademas un checkpoint LoRA independiente ker(V0) de 7,4 MiB sobre las capas 32 a 35.

## Capacidades

- Puntuacion de preferencias DPO: precision del 100 % sobre los 78 pares del corpus de evaluacion.
- Verificacion y reranking: AUROC de trampa de 0,8434 en la tarea de deteccion de respuestas erroneas.
- Razonamiento tecnico en dominios cientificos: el corpus cubre Rust, Lean 4, fisica, biologia, cuantica y seguridad.
- Capacidad neuro-simbolica declarada en las etiquetas del modelo (neuro-symbolic, lean4, rust).
- Soporte de plantilla ChatML de Qwen2.5 mediante el Modelfile incluido.
- Integracion con Ollama y con el ecosistema HiveMind.
- Generacion de codigo: limitada; el autor senala degeneracion por importaciones repetitivas en generacion libre multi-turno.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Reranking de respuestas candidatas en pipelines de generacion: el modelo puntua pares (respuesta A, respuesta B) con precision DPO del 100 % sobre el conjunto de evaluacion, lo que permite ordenar salidas de un generador principal antes de mostrarlas al usuario.
- Deteccion de alucinaciones o respuestas trampa: con un AUROC de 0,8434 en la tarea de trampas, puede emplearse como filtro binario que descarta respuestas sospechosas en dominios cientificos y tecnicos.
- Verificacion de codigo Rust y Lean 4: el corpus de entrenamiento cubre ambos lenguajes, por lo que el modelo es adecuado para validar fragmentos y detectar errores estructurales en revisiones automatizadas.
- Evaluacion de calidad en pipelines de RLHF/DPO: sirve como modelo de recompensa ligero (3B, Q8_0, 3,06 GiB) para puntuar preferencias durante el entrenamiento de otros modelos.
- Despliegue local en estaciones de trabajo: al caber en GPU de consumo en cuantizacion Q8_0 y ejecutarse con Ollama, permite verificar respuestas sin enviar datos a servicios externos.
- Filtrado en pipelines de CI/CD: puede integrarse como paso de verificacion que rechaza parches o fragmentos de codigo con patrones erroneos antes del merge.
- Auditoria de seguridad en dominios tecnicos: el corpus incluye seguridad, lo que permite usar el modelo como clasificador de riesgo en revisiones de contenido tecnico.

## Benchmarks y rendimiento

| Metrica | Valor | Umbral | Estado |
|---|---:|---:|---|
| Trap AUROC (LLR) | 0,8434 (desde 0,7051) | >= 0,80 | PASS |
| Precision de preferencia DPO | 100,0 % (78/78, margen +2,81) | > 0,50 | PASS |
| NLL SFT (desplazamiento cero) | 0,8647 (base 1,0124) | < base | PASS |
| Deriva de NLL en prosa disjunta | 0,001914 | <= 0,002 | PASS |
| Fuga maxima en P0 (||BAV0^T||_F) | 8,04e-08 | < 1e-5 | PASS |
| RankMe latente | 48,30 | >= 20,0 | PASS |
| Candidato frente a control aleatorio | 0,9138 frente a 0,5353 (+0,3785) | >= +0,08 | PASS |
| Auditoria AST sin stubs (GWAYA) | PASS (0 stubs) | 0 stubs | PASS |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 a 4 GB en Q8_0, considerando el peso de 3,06 GiB mas la cache KV y el overhead de contexto.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas, aunque el modelo no aprovecha el ancho de banda de las GPU de datacenter.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas en Q8_0; en cuantizaciones menores (no incluidas en el repo) cabria en 4 GB.
- Opciones de despliegue: Ollama (soportado de forma nativa mediante el Modelfile incluido), llama.cpp y cualquier runtime compatible con GGUF; vLLM y TGI no estan documentados para este checkpoint.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GWAYA Agora Dream v2.1.0 (este) | 3,09 B | No disponible | AGPL-3.0 | GGUF Q8_0 en Hugging Face, Ollama |
| Qwen/Qwen2.5-3B (base) | 3,09 B | No disponible | Apache 2.0 (segun el modelo original) | safetensors y GGUF en Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | 3,09 B | No disponible | Apache 2.0 (segun el modelo original) | safetensors y GGUF en Hugging Face |
| Modelos verificadores 3B de proposito general | No disponible | No disponible | No disponible | No disponible |

La comparativa con alternativas especializadas en verificacion o reranking de 3B no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Backbone base, no Instruct: la generacion libre multi-turno en ChatML puede mostrar degeneracion por importaciones repetitivas; el propio autor lo documenta y recomienda usar el modelo como verificador o reranker.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el software que lo integre; es necesario revisar la compatibilidad antes de un uso comercial cerrado.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion fuera del corpus de 78 pares; el AUROC de 0,8434 mide deteccion de trampas, no veracidad general.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no hay evidencia de capacidades multilingues mas alla del backbone original.
- Longitud de contexto: no disponible en la informacion proporcionada.
- Metricas autoevaluadas: los resultados de la tabla de benchmarks proceden del autor y no de evaluaciones independientes.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion externa de la comunidad.
- El checkpoint LoRA auxiliar (.pt) esta entrenado sobre capas 32 a 35 y requiere el backbone para su uso.

## Enlaces

- Hugging Face: https://huggingface.co/callensxavier/gwaya-agora-p0-dpo-3b-gguf
- DOI Zenodo (release): https://doi.org/10.5281/zenodo.25317082
- DOI Zenodo (concepto): https://doi.org/10.5281/zenodo.24794365
- Repositorio AgoraSwarmHermes: https://github.com/xaviercallens/AgoraSwarmHermes
- Repositorio GWAYA-GwenLayaOpenModel: https://github.com/xaviercallens/GWAYA-GwenLayaOpenModel
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
