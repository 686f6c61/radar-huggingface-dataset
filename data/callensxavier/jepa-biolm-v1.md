# callensxavier/jepa-biolm-v1

## Resumen

JEPA-BioLM v1 es un ajuste fino (fine-tuning) del modelo Qwen2.5-Coder-7B-Instruct orientado a genomica, proteomica y analisis topologico de datos (TDA), desarrollado por el autor independiente callensxavier dentro del proyecto HiveMind. El modelo se presenta como un "especialista en espacio nulo ortogonal": sus actualizaciones de pesos se restringen algebraicamente a un subespacio ortogonal al conocimiento previo del modelo base, de modo que se preserva la capacidad de prosa original mientras se incorpora conocimiento de dominio biologico.

La innovacion central es la combinacion de LoRA proyectado (`ThinProjectedLoRALinear`, con `Delta W = B A P_0`) y un esquema de entrenamiento con GRPO verificado por oraculos (BioPython, GUDHI para TDA y una suite de tests de dominio genetico). El autor afirma que esta construccion garantiza "olvido cero" (zero-forgetting) de las capacidades de prosa del modelo base, y que permite componer varios especialistas de dominio de forma lineal mediante fusion federada.

El modelo se distribuye bajo licencia AGPL-3.0, con un repositorio de solo 0,1 GB (lo que sugiere que se publican adaptadores LoRA y no los pesos completos) y sin descargas ni valoraciones en el momento de redactar esta ficha. La documentacion incluye un informe tecnico en LaTeX/PDF y recibos de verificacion de tests, aunque no se detallan hiperparametros de entrenamiento ni la composicion exacta del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-7B-Instruct) con adaptadores LoRA proyectados en espacio nulo ortogonal (`ThinProjectedLoRALinear`) |
| Parametros totales | 7B (modelo base); tamano de los adaptadores no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-Coder-7B-Instruct, valor no confirmado en la model card) |
| Tipos de cuantizacion | No disponible; se menciona un artefacto GGUF en el manifiesto de release |
| Idiomas soportados | No disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | Adaptadores LoRA (safetensors presumiblemente) y artefacto GGUF; pesos completos no publicados segun el tamano del repo (0,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7B parametros, y aplica sobre el un ajuste fino con LoRA cuya matriz de actualizacion se proyecta sobre el espacio nulo ortogonal del subespacio de direcciones de prosa de referencia: `Delta W = B A P_0`, con `P_0 = I - V_0^T V_0`. Segun el autor, esta restriccion mantiene la norma de Frobenius de la interseccion con las direcciones de referencia por debajo de `1e-5` (valor medido de intrusion maximo `3.96e-07`), lo que formalmente impediria que el entrenamiento de dominio altere las representaciones de prosa del modelo base. La construccion se presenta como verificada en Lean 4 (teoremas T1-T24, sin `sorry`).

El entrenamiento combina GradCache con tamano de lote 16, una regularizacion de uniformidad hiperesferica (con metricas RankMe de 53,7 y recall@5 de 64,1% en tareas verbales y 58,6% en simetria) y un esquema GRPO con verificacion por oraculos: BioPython 1.88, la libreria GUDHI 3.13.0 para analisis topologico de datos y una suite de tests de dominio genetico (22 tests). Los datasets declarados son `InstaDeepAI/nucleotide_transformer_downstream_tasks_revised`, `OATML-Markslab/ProteinGym_v1` y `SocrateAI-Scientific-Genetic`. No se especifican el numero total de tokens de entrenamiento, la mezcla exacta de datos ni los hiperparametros de RL. El autor indica que el entrenamiento se realizo en una NVIDIA Tesla T4 local con al menos 4.300 MiB de VRAM libre, apoyado en GPUs voluntarias de HiveMind.

## Capacidades

- Generacion de texto y razonamiento en el dominio de genomica y proteomica, heredando las capacidades del modelo base Qwen2.5-Coder-7B-Instruct.
- Generacion y comprension de codigo Python orientado a bioinformatica (BioPython, GUDHI).
- Razonamiento sobre tareas de analisis topologico de datos aplicado a estructuras biologicas.
- Capacidad de "oraculo" para verificacion de soluciones: el modelo se evalua con un esquema Pass@8 sobre 16 tareas biologicas reales.
- Soporte de tool calling y function calling: no confirmado explicitamente en la model card; heredado del modelo base, valor no verificado.
- Capacidades de agente y razonamiento multi-paso: no confirmado explicitamente.
- Capacidades multilingues: no disponible.
- Capacidades especiales: preservacion de prosa del modelo base (zero-forgetting) y composicion lineal de especialistas de dominio mediante HiveMind Swarm Federated Fusion.

## Casos de uso

- Anotacion y clasificacion de secuencias genomicas: el modelo puede procesar tareas downstream del dataset Nucleotide Transformer (promotores, splicing, etc.) aprovechando el ajuste fino sobre datos de genoma.
- Prediccion de efectos de mutaciones proteicas: entrenado sobre ProteinGym v1, puede emplearse para puntuar variantes y priorizar experimentos de laboratorio.
- Generacion de scripts de bioinformatica: produce codigo Python con BioPython para pipelines de analisis de secuencias, alineamientos y parsing de formatos estandar (FASTA, PDB).
- Analisis topologico de datos biologicos: puede redactar y verificar codigo basado en GUDHI para calcular complejos simpliciales, persistencia homologica y descriptores topologicos de estructuras moleculares.
- Verificacion automatica de pipelines cientificos: el esquema de oraculo con tests (22 tests superados en 2,03 s sobre un repositorio publico) permite usarlo como generador de codigo con validacion automatica en entornos de integracion continua cientifica.
- Composicion de especialistas multi-dominio: mediante la fusion federada de HiveMind, se pueden combinar varios adaptadores de dominio sin interferencia, util para equipos que mantienen especialistas separados por area cientifica.
- Asistente de investigacion con preservacion de prosa: al no degradar las capacidades generales del modelo base, puede usarse como asistente conversacional general en un laboratorio sin perder calidad de redaccion.

## Benchmarks y rendimiento

Los unicos datos publicados son los de la model card del autor, sin comparacion con modelos de referencia externos:

| Metrica | Valor medido |
|---|---|
| Held-out Pass@8 (oraculo, 16 tareas bio) | 87,5% (base: 62,5%) |
| Held-out SelfJEPA1 vs Rand1 | 75,0% vs 70,3% |
| RankMe | 53,7 |
| Recall@5 verbal | 64,1% |
| Recall@5 simetria | 58,6% |
| Deriva WikiText | +0,00058 |
| Deriva LAMBADA | +0,00028 |
| Intrusion maxima en P_0 | 3,96e-07 |
| Tests superados (SocrateAI-Scientific-Genetic) | 22 de 22 en 2,03 s |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el modelo base de 7B requiere aproximadamente 14-16 GB en FP16 y 4-6 GB en cuantizacion de 4 bits, pero la model card no confirma estos valores para el adaptador.
- GPU recomendadas: el autor reporta entrenamiento en una NVIDIA Tesla T4 con al menos 4.300 MiB de VRAM libre; para inferencia se puede usar el modelo base cuantizado en GPUs consumer.
- Cabe en GPU consumer: si, presumiblemente en RTX 3060/4060 (12 GB) o superiores con cuantizacion, aunque no se confirma en la documentacion.
- Opciones de despliegue: se menciona un embedder CPU sin VRAM compatible con el puerto `:8096`; el manifiesto de release incluye un artefacto GGUF, lo que sugiere compatibilidad con llama.cpp. No se confirma soporte de vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JEPA-BioLM v1 | 7B (base) + adaptadores | No disponible | Genomica/proteomica con LoRA en espacio nulo | AGPL-3.0 | Hugging Face, 0 descargas |
| Qwen2.5-Coder-7B-Instruct | 7B | 128K (segun documentacion oficial de Qwen) | Codigo generalista | Apache 2.0 | Amplia |
| Nucleotide Transformer | Variable (50M-2.5B) | Especifico de secuencia | Genomica pura | Varía por version | Hugging Face (InstaDeep) |
| ESM-2 | 8M-15B | Especifico de proteina | Proteomica | MIT (segun version) | Hugging Face (Meta) |

La comparacion directa es dificil porque JEPA-BioLM v1 combina un modelo de lenguaje generalista con especializacion biologica, mientras que Nucleotide Transformer y ESM-2 son modelos de dominio puro sin capacidades de generacion de texto libre. No se dispone de benchmarks comunes para comparar rendimiento.

## Limitaciones y advertencias

- Modelo con cero descargas y cero valoraciones: no hay evidencia independiente de su calidad ni reproducibilidad mas alla de lo declarado por el autor.
- Las metricas de "zero-forgetting" y la verificacion formal en Lean 4 son afirmaciones del autor no auditadas externamente; deben tratarse con cautela.
- El repositorio de 0,1 GB sugiere que no se publican los pesos completos del modelo base, solo adaptadores; el usuario debe descargar Qwen2.5-Coder-7B-Instruct por separado y aplicar el adaptador.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte para uso en red, lo que puede ser incompatible con despliegues comerciales cerrados.
- Riesgo de alucinacion en contenido biologico: como modelo de lenguaje, puede generar secuencias, referencias o resultados experimentales plausibles pero falsos; requiere validacion con oraculos externos.
- Idiomas soportados no declarados: se desconoce el rendimiento en castellano.
- Contexto maximo no confirmado: no se especifica si el ajuste preserva la ventana nativa del modelo base.
- Dependencia de versiones concretas de librerias (BioPython 1.88, GUDHI 3.13.0) para reproducir los tests declarados.
- Fecha de creacion futura (2026-12-03) en los metadatos: posible inconsistencia que conviene verificar antes de confiar en la cronologia del release.

## Enlaces

- Hugging Face: https://huggingface.co/callensxavier/jepa-biolm-v1
- Repositorio GitHub HiveMind: https://github.com/xaviercallens/HiveMind
- Dataset de benchmark: https://huggingface.co/datasets/callensxavier/jepa-biolm-benchmark-v1
- Dataset Nucleotide Transformer: https://huggingface.co/datasets/InstaDeepAI/nucleotide_transformer_downstream_tasks_revised
- Dataset ProteinGym v1: https://huggingface.co/datasets/OATML-Markslab/ProteinGym_v1
- Dataset SocrateAI-Scientific-Genetic: https://huggingface.co/datasets/SocrateAI-Scientific-Genetic
- Modelo base Qwen2.5-Coder-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
