# callensxavier/jepa-biolm-v1

## Resumen

JEPA-BioLM v1 es un adaptador LoRA de dominio biologico y genomico montado sobre el modelo base Qwen2.5-Coder-7B-Instruct, publicado por el usuario callensxavier en Hugging Face. El modelo se presenta como un especialista en genómica computacional, proteómica y analisis topologico de datos (TDA), orientado a tareas que combinan BioPython, la libreria GUDHI y razonamiento cientifico asistido por herramientas.

La propuesta tecnica principal es el uso de actualizaciones LoRA proyectadas sobre el subespacio nulo ortogonal de las direcciones de prosa de referencia (denominado P0), de modo que el ajuste fino en un dominio concreto no degrade las capacidades generales del modelo base. El autor reporta cero olvido catastrofico medido como variacion minima en perplejidad sobre WikiText y en el benchmark Lamb, y una verificacion formal en Lean 4 de las propiedades de la proyeccion.

El modelo se distribuye bajo licencia AGPL-3.0, con un tamano de repositorio de aproximadamente 0,1 GB (compatible con pesos de adaptador y un artefacto GGUF), y fue entrenado en una NVIDIA Tesla T4 con un minimo de 4.300 MiB de VRAM libre. No hay datos publicados sobre longitud de contexto propia, idiomas soportados ni resultados de benchmarks estandar reconocidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B-Instruct) con adaptador LoRA proyectado en subespacio nulo ortogonal (ThinProjectedLoRALinear, Delta W = B A P0) |
| Parametros totales | 7B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la model card) |
| Tipos de cuantizacion | No disponible (se menciona un artefacto GGUF en el manifiesto de release, sin detallar variantes) |
| Idiomas soportados | No disponibles |
| Licencia | AGPL-3.0 |
| Formato de pesos | Adaptador LoRA proyectado y artefacto GGUF (release_manifest.json con SHA-256); safetensors no confirmado |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7.000 millones de parametros, y aplica un ajuste fino mediante LoRA con una restriccion algebraica: cada actualizacion Delta W = B A P0 se proyecta sobre el subespacio nulo ortogonal ker(V0) de las direcciones de prosa de referencia. El autor justifica esta construccion con demostraciones en Lean 4 (fichero lean4/JepaLeanMMLeCunSpec.lean, teoremas T1 a T24, sin axiomas sorry), de forma que la norma de Frobenius de B A V0^T se mantiene por debajo de 1e-5 y las capacidades generales del modelo base permanecen invariantes. Esta propiedad permite ademas componer varios especialistas de dominio de forma lineal mediante lo que el autor denomina HiveMind Swarm Federated Fusion (teorema T23).

El entrenamiento combina datos de los repositorios InstaDeepAI/nucleotide_transformer_downstream_tasks_revised y SocrateAI-Scientific-Genetic (se mencionan 300 pares minados de corpus local), junto con un procedimiento de refuerzo tipo GRPO en dos turnos orientado a BioPython 1.88 y GUDHI 3.13.0 para TDA. El autor reporta Pass@8 del 100% en 8 tareas reservadas de turno 1 y turno 2, una puntuacion compuesta de 94,84 sobre 100, y variaciones de perplejidad de +0,00093 en WikiText y +0,00047 en Lamb. El entrenamiento se realizo en una NVIDIA Tesla T4 con al menos 4.300 MiB de VRAM libre, y se menciona compatibilidad con un embedder en CPU sin VRAM.

## Capacidades

- Generacion de texto tecnico y razonamiento cientifico en el dominio de biologia computacional y genomica.
- Generacion y uso de codigo Python con BioPython 1.88 (secuencias, ORF, punto isoelectrico, manipulacion de registros genomicos).
- Analisis topologico de datos mediante la libreria GUDHI 3.13.0.
- Soporte de tool calling y ejecucion de codigo en dos turnos (turno 1 de propuesta, turno 2 de verificacion o correccion).
- Capacidad de razonamiento multi-paso y verificacion con oraculos (se reportan 8/8 tareas resueltas y 8/8 tareas trampa rechazadas).
- Generacion de pruebas y teoremas en Lean 4 en el dominio biologico (PSR_4 y PSR_5, sin axiomas sorry).
- Capacidades multilingues: no disponibles (no se especifican idiomas soportados).
- Modo thinking o vision: no disponibles.

## Casos de uso

- Analisis de secuencias genomicas: el modelo puede generar scripts de BioPython que calculen ORF mas largos, puntos isoelectricos y traducciones de secuencias, usando el turno 2 para verificar el resultado con un oraculo.
- Pipeline de anotacion funcional: integrado en un flujo que recibe registros genomicos y produce codigo de anotacion reproducible, aprovechando la especializacion en las tareas downstream de Nucleotide Transformer.
- Analisis topologico de datos biologicos: generacion de codigo GUDHI para calcular diagramas de persistencia y caracteristicas topologicas sobre datos de expresion o estructura.
- Asistente de laboratorio con tool calling: el modelo puede invocar herramientas externas de bioinformatica y corregir sus propias llamadas en un segundo turno, lo que reduce errores en cadenas de analisis.
- Verificacion formal de propiedades biologicas: redaccion de teoremas Lean 4 sobre invariantes geneticos (por ejemplo, propiedades de etapas de correccion), con pruebas sin axiomas sorry.
- Ajuste de dominio sin olvido: como plantilla para crear especialistas LoRA adicionales sobre el mismo modelo base manteniendo invariantes las capacidades de prosa, gracias a la proyeccion P0 y a la fusion federada de especialistas.
- Despliegue en hardware modesto: al ser un adaptador sobre un modelo de 7B y existir un artefacto GGUF, puede ejecutarse en una GPU consumer o incluso con un embedder en CPU para tareas de recuperacion.

## Benchmarks y rendimiento

| Metrica | Valor reportado |
|---|---|
| Pass@8 en tareas reservadas turno 1 y turno 2 (BioPython + GUDHI) | 100,0% / 100,0% (8/8) |
| Puntuacion compuesta v2 | 94,84 / 100 |
| RankMe y simetria R5 | 54,62 / 65,62% (pico 80,47% en iteracion 2) |
| Zero-forgetting Wiki / Lamb / norma P0 | +0,00093 / +0,00047 / 4,12e-07 |
| Pares de corpus local minados | 300 |
| Verificacion T4 GPU (biolm_15B) | proofreading_oracle_passed = True |
| Pruebas en proyecto real (SocrateAI-Scientific-Genetic) | 9/9 teoremas Lean sin sorryAx + 25/25 pytest PASS |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas anteriores son internas del autor y no son directamente comparables con evaluaciones publicas de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 7B en cuantizacion de 4 bits requiere del orden de 4-5 GB, y el autor indica un minimo de 4.300 MiB de VRAM libre para entrenamiento en T4.
- GPU recomendadas: NVIDIA Tesla T4 (entrenamiento reportado), y por el tamano del modelo base, GPUs consumer como RTX 3060 12 GB, RTX 4070 o superiores son suficientes para inferencia cuantizada.
- Cabe en GPU consumer: si, con cuantizacion GGUF de 4 bits en GPUs de 8 GB o mas; el embedder en CPU sin VRAM tambien es compatible.
- Opciones de despliegue: llama.cpp u Ollama para el artefacto GGUF; vLLM o TGI para el modelo base con el adaptador LoRA; el autor menciona despliegue en HiveMind y un embedder en CPU en el puerto 8096.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JEPA-BioLM v1 | 7B (base) + adaptador | No disponible | Especialista genomica/TDA con LoRA proyectado | AGPL-3.0 | Hugging Face (0 descargas) |
| Qwen2.5-Coder-7B-Instruct | 7B | No disponible en esta ficha | Modelo base generalista de codigo | Apache-2.0 (segun el modelo base) | Ampliamente disponible |
| Nucleotide Transformer | No disponible en esta ficha | No disponible | Modelo de embeddings genomicos | No disponible | Hugging Face (InstaDeepAI) |

La comparativa con alternativas de la misma categoria (especialistas genomicos de 7B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al derivar de un modelo de codigo generalista, puede heredar sesgos de su corpus de entrenamiento.
- Riesgo de alucinacion: las metricas reportadas son internas y no han sido verificadas por terceros; en tareas biologicas fuera del dominio entrenado (BioPython y GUDHI) el comportamiento no esta caracterizado.
- Limitaciones de contexto e idioma: no se especifican ni la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: AGPL-3.0 impone obligaciones de copyleft fuerte; el uso en productos propietarios o SaaS requiere revision legal, ya que puede obligar a liberar el codigo derivado.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, y las fechas de creacion y actualizacion son de diciembre de 2026; el modelo no cuenta con validacion independiente. Las afirmaciones de verificacion formal en Lean 4 y de cero olvido dependen de artefactos del propio autor.
- El modelo es un adaptador LoRA, no un checkpoint completo; su uso requiere cargar el modelo base Qwen2.5-Coder-7B-Instruct y aplicar la proyeccion P0, lo que anade complejidad de despliegue.
- La puntuacion compuesta de 94,84 queda por debajo del objetivo declarado de 95,0, aunque el autor la marca como aprobada.

## Enlaces

- Hugging Face: https://huggingface.co/callensxavier/jepa-biolm-v1
- Repositorio GitHub HiveMind: https://github.com/xaviercallens/HiveMind
- Pull request HiveMind #1149: https://github.com/xaviercallens/HiveMind/pull/1149
- Pull request SocrateAI-Scientific-Genetic #4: https://github.com/xaviercallens/SocrateAI-Scientific-Genetic/pull/4
- Pull request triangular-universal-optimality-lean #5: https://github.com/xaviercallens/triangular-universal-optimality-lean/pull/5
- Pull request rusty-SUNDIALS #94: https://github.com/xaviercallens/rusty-SUNDIALS/pull/94
- Pull request SocrateAI-Scientific-Agora-K3-DarkMatter #106: https://github.com/xaviercallens/SocrateAI-Scientific-Agora-K3-DarkMatter/pull/106
- Dataset de benchmark: https://huggingface.co/datasets/callensxavier/jepa-biolm-benchmark-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Dataset Nucleotide Transformer downstream tasks: https://huggingface.co/datasets/InstaDeepAI/nucleotide_transformer_downstream_tasks_revised
