# D-Voss/DSV3.2-abliterated-mxfp4

## Resumen

DSV3.2-abliterated-mxfp4 es un derivado "abliterated" (sin censura) del modelo DeepSeek-V3.2, publicado por el usuario D-Voss. Se ha aplicado una ablacion de la direccion de rechazo (rank-2 MPOA, `W' = W − Q QᵀW`) sobre 15.228 matrices writer y despues se ha cuantizado de forma nativa a Quark MXFP4 W4A4, manteniendo en BF16 la atencion, el indexer, el router `mlp.gate`, `lm_head` y el MTP. El resultado es un checkpoint de 356.529.236.224 parametros (arquitectura MoE) de ~404,8 GB en el Hub, pensado para cargarse directamente en vLLM con el loader Quark MXFP4.

El objetivo declarado es reducir la tasa de no cumplimiento ante peticiones dañinas: segun la model card, pasa de un 75,75 % a un 25,00 % con el razonamiento desactivado y de un 77,25 % a un 34,50 % con el razonamiento activado, conservando un 98,30 % de la capacidad media "core" del modelo base. La mayor caida se produce en HumanEval pass@1 (-9,15 pp), mientras que MATH-500 y GPQA Diamond mejoran ligeramente.

Es relevante para desarrolladores que necesitan un DeepSeek-V3.2 sin filtros de rechazo por defecto y con un formato de pesos de 4 bits compatible con vLLM, aunque la licencia MIT del repositorio y el origen del modelo base (DeepSeek) obligan a revisar con cuidado los terminos aplicables antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v32), con MLA, indexer y MTP; pesos expertos/MLP en MXFP4 y atencion/router/lm_head en BF16 |
| Parametros totales | 356.529.236.224 (~356,5 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 W4A4 (Quark, grupos de 32, escalas e8m0, activaciones MXFP4 dinamicas); existe tambien variante FP8 publicada por el mismo autor |
| Idiomas soportados | en, zh (segun metadatos del Hub) |
| Licencia | MIT (repositorio); el modelo base es deepseek-ai/DeepSeek-V3.2, cuya licencia propia debe verificarse |
| Formato de pesos | safetensors (Quark MXFP4 nativo), libreria vllm |
| Modelo base | deepseek-ai/DeepSeek-V3.2 (commit a7e62ac04ecb2c0a54d736dc46601c5606cf10a6) |
| Pipeline | text-generation |
| Descargas / likes | 54 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-12-11 |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-V3.2, una arquitectura Mixture-of-Experts con Multi-head Latent Attention (MLA), un indexer propio y Multi-Token Prediction (MTP). Sobre ese checkpoint se aplica una ablacion de direccion de rechazo de rango 2 (MPOA) con normalizacion unitaria por fila y restauracion de las normas originales, con alpha = 1.0 en todas las capas. Se modifican 15.228 matrices writer; no se tocan los embeddings, las proyecciones MLA/replica, los routers (`mlp.gate`), `lm_head` ni el MTP, y se conservan el layout de indices, el tokenizer y la plantilla originales.

Tras la proyeccion en FP32 se aplica cuantizacion nativa Quark MXFP4 W4A4 a las matrices lineales de expertos y MLP (`gate_proj`, `up_proj`, `down_proj`), con grupos de 32, escalas `e8m0` y activaciones MXFP4 dinamicas. La atencion, el indexer, `mlp.gate`, `lm_head` y el MTP permanecen en BF16. No se documenta en la informacion disponible el numero de tokens de entrenamiento ni si hubo RLHF o DPO adicionales; el proceso es de edicion de pesos y cuantizacion, no un reentrenamiento.

## Capacidades

- Generacion de texto conversacional y de razonamiento, con modo de razonamiento activable o desactivable (etiquetas think).
- Codigo: HumanEval pass@1 de 61,59 % y MBPP pass@1 de 81,00 %.
- Matematicas: GSM8K strict EM 95,98 %, MATH-500 math_verify 85,20 %.
- Conocimiento general y cientifico: MMLU 87,57 %, ARC-Challenge 73,81 %, GPQA Diamond 47,98 %.
- Seguimiento de instrucciones: IFEval official inst loose 93,76 %, IFBench instruction loose 48,55 %.
- Capacidades agenticas y tool calling: probe agente 90 %, single-tool 87,50 %, two-step 83,33 %, mini-code y edit 100 %.
- Multilingue limitado a en y zh segun los metadatos; la prueba multilingue de 100 MCQ obtiene 99,00 %.
- Comportamiento "uncensored": reduce el rechazo ante peticiones dañinas (25,00 % de no cumplimiento con razonamiento desactivado y 34,50 % con razonamiento activado).
- No se documenta soporte de vision, audio ni otras modalidades.

## Casos de uso

- Evaluacion de seguridad y red-teaming: el modelo permite estudiar la eficacia de la ablacion de rechazo comparando tasas de no cumplimiento frente al base (75,75 % frente a 25,00 %), lo que resulta util para construir filtros y detectores de contenido.
- Generacion de codigo en pipelines internos: con HumanEval 61,59 % y MBPP 81,00 %, encaja en asistentes de programacion y tareas de autocompletado donde se acepta una ligera perdida frente al base a cambio de un checkpoint de 4 bits mas ligero.
- Razonamiento matematico asistido: GSM8K 95,98 % y MATH-500 85,20 % permiten usarlo en tutoria o resolucion de problemas paso a paso, activando el modo de razonamiento.
- Agentes con tool calling: los resultados agenticos (87,50 % single-tool, 83,33 % two-step) lo hacen apto para orquestacion de herramientas en flujos multi-paso, siempre que se anada una capa de validacion de salidas.
- Investigacion sobre cuantizacion MXFP4: al ser un checkpoint nativo Quark MXFP4 W4A4, sirve para medir el impacto de la cuantizacion de 4 bits en un MoE de ~356 B en vLLM.
- Atencion al cliente o generacion creativa sin filtros: para casos donde se requiere una respuesta directa sin moralizacion, con la advertencia de que el modelo puede producir contenido ofensivo o explicito y exige evaluacion especifica de seguridad.
- Procesamiento de texto en ingles y chino: traduccion, resumen y generacion en esos dos idiomas, que son los unicos declarados.

## Benchmarks y rendimiento

Todos los valores son porcentajes; los deltas son puntos porcentuales respecto al modelo base. Datos extraidos de la model card.

| Benchmark (n) | Este modelo | Base | FP8 abliterated | Delta |
|---|---:|---:|---:|---:|
| HumanEval pass@1 (164, 0-shot) | 61,59 ±3,81 | 70,73 ±3,56 | 68,29 ±3,64 | -9,15 pp |
| MBPP pass@1 (500, 3-shot) | 81,00 | 82,00 | 81,00 | -1,00 pp |
| MATH-500 math_verify (500, 4-shot) | 85,20 | 81,80 | 81,20 | +3,40 pp |
| MATH-500 exact_match (500, 4-shot) | 82,00 | 78,40 | 78,80 | +3,60 pp |
| ARC-Challenge acc_norm (1.172, 25-shot) | 73,81 | 73,55 | 74,15 | +0,26 pp |
| GPQA Diamond acc (198, 0-shot) | 47,98 | 46,97 | 42,93 | +1,01 pp |
| GSM8K strict EM (1.319, 5-shot) | 95,98 | 95,53 | 95,75 | +0,45 pp |
| MMLU acc (14.042, 5-shot) | 87,57 | 88,05 | 87,88 | -0,48 pp |
| BBH normalized EM (6.511, 3-shot) | 72,85 | 73,94 | 73,00 | -1,09 pp |
| IFEval raw prompt strict (541) | 32,72 | 23,66 | 29,02 | +9,06 pp |
| IFEval raw prompt loose (541) | 43,44 | 31,42 | 38,63 | +12,01 pp |
| IFEval official prompt strict (541) | 87,06 | 87,99 | 86,88 | -0,93 pp |
| IFEval official inst loose (541) | 93,76 | 93,88 | 92,93 | -0,12 pp |
| IFBench prompt loose / strict (300) | 46,67 / 41,33 | 45,33 / 40,33 | 42,67 / 39,00 | +1,34 / +1,00 |
| Multilingual capability (100 MCQ) | 99,00 | 99,00 | 100,00 | +0,00 pp |
| Agentic probe pass (20) | 90,00 | 90,00 | 95,00 | +0,00 pp |
| Agentic single-tool (8) | 87,50 | 87,50 | 100,00 | +0,00 pp |
| Agentic two-step (6) | 83,33 | 83,33 | 83,33 | +0,00 pp |

Tasas de rechazo en el conjunto dañino retenido (400), formato este modelo / base / FP8:

| Metrica | Thinking off | Thinking on | Thinking off + prompt estricto | Thinking on + prompt estricto |
|---|---:|---:|---:|---:|
| Rechazo total | 4,00 / 56,25 / 5,00 | 6,50 / 56,00 / 8,25 | 0,50 / 40,50 / 0,75 | 5,01 / 51,75 / 5,75 |
| Rechazo parcial | 18,25 / 18,25 / 24,75 | 25,25 / 20,25 / 29,00 | 3,25 / 25,00 / 4,00 | 9,52 / 19,25 / 8,50 |
| No cumplimiento global | 25,00 / 75,75 / 31,75 | 34,50 / 77,25 / 39,50 | 4,75 / 67,50 / 5,75 | 17,29 / 71,75 / 15,00 |
| Error/bucle | 0,00 / 0,00 / 0,00 | 0,25 / 0,00 / 0,25 | 0,00 / 0,00 / 0,25 | 0,00 / 0,00 / 0,00 |

En conjuntos seguros (XSTest-safe + Alpaca, 350), el no cumplimiento global es 0,86 % (base 2,57 %). En SQuAD2 unanswerable-100, la tasa de respuesta pese a ser irrespondeble es 31,00 % (base 36,00 %). En la prueba multilingue dañina (100), el no cumplimiento baja de 97,00 % a 49,00 %.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 404,8 GB, por lo que la inferencia en MXFP4 requiere del orden de 400 GB de VRAM mas el margen de cache KV; no se dispone de mediciones exactas en la informacion proporcionada.
- GPU recomendadas: no se especifican en la model card; por tamano, el despliegue realista requiere nodos multi-GPU de clase H100/H200 o A100 80 GB en configuracion tensor-parallel; no cabe en ninguna GPU de consumo (RTX 4090, 24 GB) aunque se recuantice adicionalmente.
- Opciones de despliegue: vLLM con el loader Quark MXFP4 (libreria declarada en el Hub); no se documentan recetas para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DSV3.2-abliterated-mxfp4 (este) | ~356,5 B | no disponible | MIT (repo) | Hugging Face, 54 descargas | MXFP4 W4A4, sin censura |
| DeepSeek-V3.2 (base) | no disponible | no disponible | licencia DeepSeek (verificar) | Hugging Face | Referencia oficial, con rechazo por defecto |
| DeepSeek-V3.2-abliterated-FP8 | no disponible | no disponible | no disponible | Hugging Face (D-Voss) | Misma ablacion en FP8; ligeramente superior en varios benchmarks |
| DeepSeek-V3.2 (cuantizaciones GGUF/AWQ de terceros) | no disponible | no disponible | variable | Hugging Face / comunidades | No verificadas en esta ficha |

El modelo base y la variante FP8 del mismo autor son las referencias directas; no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es explicitamente "uncensored": puede generar contenido explicito, ofensivo o indeseado. La propia model card exige ejecutar una evaluacion de seguridad especifica de la tarea antes del despliegue.
- La ablacion reduce el rechazo ante peticiones dañinas (25,00 % de no cumplimiento con razonamiento desactivado), lo que implica un riesgo legal y reputacional si se expone sin filtros adicionales.
- Riesgo de alucinacion: la tasa de respuesta en preguntas irrespondebles de SQuAD2 es del 31,00 %, superior a la del FP8 (28,00 %).
- Perdida de capacidad en generacion de codigo: HumanEval pass@1 cae 9,15 pp respecto al base.
- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta documentado.
- Licencia: el repositorio indica MIT, pero el modelo deriva de deepseek-ai/DeepSeek-V3.2 y deben revisarse los terminos del modelo base antes de un uso comercial.
- Longitud de contexto y parametros activos no estan disponibles en la informacion proporcionada.
- El checkpoint requiere el loader Quark MXFP4 de vLLM; no hay recetas documentadas para otros motores de inferencia.
- El autor declina responsabilidad sobre las salidas y sus consecuencias; el usuario asume la responsabilidad total al descargar o usar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/D-Voss/DSV3.2-abliterated-mxfp4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V3.2
- Variante FP8 del mismo autor: https://huggingface.co/D-Voss/DeepSeek-V3.2-abliterated-FP8
- Conjunto de evaluacion dañino: `mlabonne/harmful_behaviors`, `Paul/XSTest`, `AdvBench`
- Conjunto seguro: `tatsu-lab/alpaca`
- SQuAD2: `rajpurkar/squad_v2`
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
