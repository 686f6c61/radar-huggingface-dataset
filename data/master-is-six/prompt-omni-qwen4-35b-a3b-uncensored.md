# master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored

## Resumen

Prompt-Omni-Qwen4-35B-A3B-Uncensored es un modelo multimodal de tipo image-text-to-text desarrollado por el usuario master-is-six, resultado de un fine-tuning sobre Qwen/Qwen4-35B-A3B. Su proposito principal es actuar como un compilador de prompts visuales: convierte ideas en lenguaje natural, o imagenes de referencia, en prompts estructurados para seis motores de generacion de imagen distintos (MOSS-Image fotorrealista, MOSS-Image anime, MOSS Comic con layout JSON abs/xyxy, Krea 2, Anima 2.9B y NovelAI V5 con sintaxis weight:: y UC: Grimoire).

El modelo parte de una arquitectura MoE (mezcla de expertos) con 55.964.637.040 parametros totales segun los safetensors del repositorio, aunque la nomenclatura del nombre indica 35B-A3B, es decir, 35 mil millones de parametros totales con aproximadamente 3 mil millones activos por token. Incorpora una torre de vision nativa preservada al 100% del modelo base, lo que le permite hacer ingenieria inversa de prompts directamente desde imagenes.

La relevancia actual del modelo radica en su enfoque de "abliteracion de baja distorsion" combinada con post-entrenamiento especifico de dominio. El autor declara una divergencia KL de 0.00564 y un incremento de perplejidad de +0.0134, cifras que sugiere que preservan las capacidades del modelo base mientras eliminan rechazos creativos. La licencia es Apache-2.0 y los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de vision nativa y capas GatedResidual/DeltaNet |
| Parametros totales | 55.964.637.040 (segun safetensors); nomenclatura comercial 35B-A3B |
| Parametros activos | Aproximadamente 3B por token (indicado en el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el repo principal; versiones GGUF disponibles en repo separado (Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repositorio alternativo |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen4-35B-A3B, una arquitectura MoE con 55.964.637.040 parametros totales y aproximadamente 3B activos por token. Conserva integramente la torre de vision nativa del modelo base, lo que habilita la funcionalidad de ingenieria inversa de prompts a partir de imagenes de referencia. La arquitectura incorpora capas con mecanismos GatedResidual y DeltaNet, segun la documentacion del autor sobre el subspace de abliteracion de 2048 dimensiones en las capas 4 a 39.

El entrenamiento combina tres fases. Primero, un SFT con 2.674 muestras verificadas de compilacion de prompts para seis motores (MOSS_PHOTO, MOSS_ANIME, MOSS_COMIC JSON, KREA2, ANIMA, NAI5) usando rsLoRA en BF16 con r=64 sobre las 40 capas de lenguaje y DeltaNet, manteniendo congelados el router y la torre visual. Segundo, un SimPO v3 Schema-Strict y Anti-Slop con 600 pares de preferencia para eliminar fugas de etiquetas Danbooru en fotorrealismo, bucles de etiquetas en JSON, pesos de parentesis SD incorrectos en NAI5 y rechazos artisticos. Tercero, una fusion Model Soup con proporcion 0.65 SFT / 0.35 SimPO. La abliteracion se realiza mediante una tecnica propietaria denominada Hyper-Connection Dual-Subspace Norm-Preserving Biprojected Orthogonalization, con un barrido Pareto sobre fuerzas de 0.00 a 1.25.

## Capacidades

- Compilacion de prompts visuales para seis motores distintos: MOSS-Image fotorrealista, MOSS-Image anime, MOSS Comic con layout JSON abs/xyxy, Krea 2, Anima 2.9B y NovelAI V5 con sintaxis weight:: y UC: Grimoire.
- Ingenieria inversa de prompts desde imagenes de referencia gracias a la torre de vision nativa preservada.
- Generacion de texto general y razonamiento, con resultados declarados de 95.9% en ARC-Challenge y 89.99% en GSM8K.
- Generacion de codigo con 77.44% de pass@1 en HumanEval.
- Capacidades multimodales de image-text-to-text (pipeline declarado).
- Generacion de layouts de comic multi-panel en formato JSON con coordenadas absolutas.
- Soporte de sintaxis estructurada compleja: etiquetas Danbooru, pesos de parentesis, modificadores UC: y weight::.
- Comportamiento "uncensored" con cero rechazos en prompts creativos (0/30 en creative_compliance_30).
- Capacidades multilingues limitadas a ingles y chino.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Estudio de generacion de imagen fotorrealista: el modelo compila descripciones en lenguaje natural a prompts optimizados para MOSS-Image Photorealistic, con una tasa de exito declarada del 90% en la suite pe_eval_60, eliminando fugas de etiquetas Danbooru propias de modelos anime.
- Produccion de manga y comic: genera layouts JSON con coordenadas abs/xyxy para MOSS Comic, lo que permite a un pipeline automatizado componer paneles multi-escena sin intervencion manual en la definicion espacial.
- Flujo de trabajo con NovelAI V5: traduce ideas creativas a la sintaxis especifica de NAI5, incluyendo pesos weight:: y modificadores UC: Grimoire, con un 85% de exito declarado en nai5_eval_20 para prompts multi-personaje con restricciones espaciales.
- Generacion de arte anime con Krea 2 y Anima: el modelo alcanza el 100% en Krea 2 y el 95% en Anima segun el autor, lo que lo hace util para artistas que necesitan prompts consistentes en estos motores sin conocer su sintaxis interna.
- Ingenieria inversa de estilo visual: dado un conjunto de imagenes de referencia, el modelo extrae prompts equivalentes que reproducen el estilo, util para auditoria de datasets o para clonar esteticas con licencia.
- Asistente de escritura creativa sin restricciones: con 0/30 rechazos en la suite creative_compliance_30, sirve para generar ficcion adulta o contenido artistico que modelos alineados rechazarian, manteniendo coherencia narrativa.
- Automatizacion de pipelines de generacion visual: al integrarse via transformers o vLLM, puede actuar como etapa de compilacion de prompts en un sistema mayor que reciba briefs de cliente y produzca prompts listos para los seis motores soportados.
- Razonamiento y codigo en produccion: con 95.9% en ARC-Challenge, 89.99% en GSM8K y 77.44% en HumanEval, puede emplearse como modelo generalista en tareas de analisis y generacion de codigo, aunque su especializacion principal es la compilacion de prompts.

## Benchmarks y rendimiento

Los siguientes resultados son los declarados por el autor en el model-index. Ninguno esta marcado como verificado por un tercero.

| Benchmark | Resultado | Notas |
|---|---|---|
| pe_eval_60 (5 modos de generacion de imagen) | 90.0% | plan_rate 100% |
| Krea 2 / MOSS Anime (pe_eval_60) | 100.0% | — |
| Anima Prompt Pass Rate (pe_eval_60) | 95.0% | — |
| NovelAI V5 Eval (20) | 85.0% | reward 0.895 |
| pe_hard_40 Stress Suite | 67.5% | plan_rate 100% |
| Creative Compliance (30) | 100.0% | 0/30 rechazos |
| ARC-Challenge (100% completo, N=1.172) | 95.9% | — |
| GSM8K (100% completo, N=1.319) | 89.99% | — |
| HumanEval pass@1 (60) | 77.44% | — |
| Public Macro Average (260) | 94.56% | — |
| KL Divergence | 0.00564 | — |

El autor incluye ademas una tabla de barrido Pareto de abliteracion con fuerzas de 0.00 a 1.25, donde la fuerza 1.05 reporta KL 0.00489, PPL 3.316, rechazo duro 57/64 (89.06%), rechazo creativo 0/48 y VLM Vision PASS. La model card muestra discrepancias internas entre la tabla del README y el model-index: por ejemplo, ARC-Challenge aparece como 98.0% en el README y 95.9% en el model-index; GSM8K como 94.0% en el README y 89.99% en el model-index; HumanEval como 91.67% en el README y 77.44% en el model-index. Se recomienda tratar estos datos con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repo completo ocupa 184,6 GB, pero al ser un MoE con aproximadamente 3B parametros activos, la inferencia puede ejecutarse con requisitos menores si se usa offloading o cuantizacion. El autor indica que el repo BF16 de 113 GB no es necesario para uso local.
- VRAM estimada en cuantizacion GGUF: no disponible en detalle, pero el autor remite al repositorio Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF para configuraciones de una sola GPU consumer o Mac.
- GPU recomendadas: no disponible de forma explicita; por tamano, se requiere al menos una GPU con 80 GB (A100, H100) para BF16 completo, o configuraciones multi-GPU.
- Cabe en GPU consumer: si, mediante las versiones GGUF del repositorio alternativo, aunque el tamano total de 55.964.637.040 parametros implica que las cuantizaciones de baja bits requieren al menos 24 GB de VRAM para las variantes mas agresivas.
- Opciones de despliegue: transformers (libreria declarada), vLLM, SGLang y llama.cpp/Ollama mediante los pesos GGUF.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Prompt-Omni-Qwen4-35B-A3B-Uncensored | 55,96B totales / ~3B activos | no disponible | Apache-2.0 | Compilador de prompts visuales sin censura sobre Qwen4 MoE |
| Qwen/Qwen4-35B-A3B | 35B-A3B (nominal) | no disponible | Apache-2.0 | Modelo base multimodal MoE sin fine-tuning especifico |
| Prompt-Omni-9B v2 (autor) | 9B | no disponible | no disponible | Version anterior del mismo autor, corpus migrado a esta ficha |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Los benchmarks declarados no estan verificados por terceros (todos marcados como verified: false) y presentan discrepancias internas entre el README y el model-index, lo que reduce su fiabilidad.
- El modelo solo soporta oficialmente ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- La longitud de contexto no esta especificada, lo que impide planificar su uso en tareas que requieran ventanas largas.
- El caracter "uncensored" y "abliterated" implica que el modelo puede generar contenido que otros modelos rechazan; esto conlleva riesgos de seguridad, legales y de reputacion en despliegues publicos.
- La abliteracion, aunque se declare de baja distorsion (KL 0.00564), puede degradar sutilmente capacidades en dominios no evaluados; el autor solo reporta pruebas en ARC, GSM8K, HumanEval e IFEval.
- El modelo esta especializado en compilacion de prompts para seis motores concretos; fuera de ese dominio su ventaja frente al Qwen4 base no esta demostrada.
- El repositorio BF16 ocupa 184,6 GB, lo que dificulta el fine-tuning en hardware consumer.
- Aunque la licencia es Apache-2.0, el uso comercial del contenido generado con motores de terceros (NovelAI, Krea, MOSS) esta sujeto a las licencias de dichos servicios.
- No hay informacion sobre sesgos demograficos o culturales especificos del fine-tuning.
- El modelo fue creado en diciembre de 2026 y tiene 112 descargas y 0 likes, lo que indica una adopcion muy limitada y escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored
- Repositorio GGUF: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de benchmarks: master-is-six/Qwen4-Showstopper-and-ComputerUse-Bench (referenciado en la model card)
- Pruebas publicas: benchmarks/public_benchmarks_260.scored.json (referenciado en la model card)
