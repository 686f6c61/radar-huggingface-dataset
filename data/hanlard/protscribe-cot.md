# Hanlard/ProtScribe-CoT

## Resumen

ProtScribe-CoT es un modelo de lenguaje especializado en diseno de proteinas, desarrollado por Hanlard como una variante con cadena de pensamiento (chain-of-thought) de la familia ProtScribe. Se trata de un ajuste supervisado (SFT) de parametros completos sobre el checkpoint de preentrenamiento continuado `v2.3max-ep1`, que a su vez parte del backbone Qwen3.5-9B con 9.475.349.744 parametros. El modelo transforma una lista de palabras clave funcionales (dominios InterPro, terminos GO, familias, sitios activos) en una traza de razonamiento explicita seguida de una secuencia de proteinas disenada, delimitada en un span `<protein>...</protein>`.

La relevancia de esta variante radica en que, a diferencia de los cuatro checkpoints principales de la trayectoria del paper (que responden en un solo paso), ProtScribe-CoT fue entrenado sobre 1.243.751 ejemplos de chain-of-thought para producir un scratchpad de contabilidad de residuos antes de comprometerse con una secuencia. Esto permite inspeccionar el razonamiento intermedio del modelo, algo util para triaje de candidatos y para investigacion sobre entrenamiento con trazas de razonamiento en generacion de secuencias cientificas.

El modelo se distribuye bajo licencia Apache 2.0, en formato safetensors bf16 (18,9 GB en 4 shards), con soporte unicamente en ingles y una arquitectura basada en el transformer multimodal de Qwen3.5 (image-text-to-text), aunque su uso declarado es la generacion de texto de secuencias proteicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3.5-9B, image-text-to-text) |
| Parametros totales | 9.475.349.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, 4 shards, 18,9 GB) |

## Arquitectura y entrenamiento

El modelo emplea el backbone Qwen3.5-9B, un transformer denso de 9B parametros en precision bf16, cargado mediante `AutoModelForImageTextToText` de la libreria transformers. El checkpoint publicado (`qa-locvar-think-1243k-v23max-full`) se inicializa desde el checkpoint de preentrenamiento continuado `v2.3max-ep1` (epoca 1) de la familia ProtScribe, y se somete a un ajuste supervisado de parametros completos (full-parameter SFT) durante 1 epoca sobre 1.243.751 ejemplos de chain-of-thought.

La innovacion principal es el formato de entrenamiento: cada turno del asistente contiene un parrafo de razonamiento (delimitado por etiquetas think) seguido de la respuesta final, donde la traza realiza contabilidad de residuos y verificacion de restricciones de familia antes de emitir la secuencia. El modelo aprende asi a razonar sobre clases de plegamiento, dominios conservados y requisitos funcionales antes de comprometerse con una secuencia de aminoacidos. No se especifica en la informacion disponible la composicion exacta del dataset de entrenamiento ni si se emplearon tecnicas de RLHF o DPO en esta variante.

## Capacidades

- Generacion de secuencias de proteinas a partir de palabras clave funcionales (dominios InterPro, terminos GO, familias, superfamilias, sitios conservados y activos, funciones moleculares).
- Razonamiento explicito con cadena de pensamiento: produce una traza de scratchpad antes de la secuencia final, con contabilidad de residuos y verificacion de restricciones.
- Salida estructurada: la secuencia disenada se emite dentro de un span `<protein>...</protein>`, parseable de forma programatica.
- Conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Capacidades multimodales heredadas del backbone Qwen3.5 (image-text-to-text), aunque el caso de uso declarado es generacion de texto.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente; la traza de razonamiento es interna al turno, no un bucle de agente.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Diseno de proteinas guiado por funcion: dado un listado de palabras clave funcionales (por ejemplo, dominio Kazal, superfamilia con rasgos estructurales conservados), el modelo genera candidatos de secuencia. Es adecuado porque fue entrenado especificamente sobre pares keywords-secuencia con traza de razonamiento.
- Triaje de pools de candidatos con justificacion legible: la traza permite a un investigador revisar por que el modelo propone una determinada clase de plegamiento antes de filtrar las secuencias con ESMFold/AlphaFold, ProTrek o un pipeline de anotacion.
- Investigacion sobre chain-of-thought en generacion de secuencias cientificas: el checkpoint sirve como objeto de estudio para analizar como el razonamiento intermedio afecta a la calidad de las secuencias generadas.
- Generacion de candidatos para validacion estructural: las secuencias emitidas pueden plegarse con ESMFold para obtener pLDDT y con InterProScan para verificar la recuperacion de dominios, integrándose en un pipeline de filtrado automatizado.
- Exploracion de novedad secuencial: el modelo puede producir secuencias novedosas respecto a las bases de datos, utiles para experimentos de diseno de novo (siempre con revision independiente).
- Prototipado de pipelines de diseno funcional: al ser un modelo de 9B en bf16, puede desplegarse en una GPU de gama alta para generar lotes de candidatos y evaluar la viabilidad de un flujo de diseno antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks para este checkpoint concreto en la informacion disponible. La model card indica explicitamente que esta variante CoT no ha sido evaluada en ProteinArena, por lo que no se anade fila a la tabla de la familia. Los resultados de la trayectoria principal (que no corresponden a este checkpoint) son los siguientes:

| Etapa | Repositorio | ProTrek val reward (x100) | ProteinArena SR / Rep5 / pLDDT / InterPro / Novelty |
|---|---|---|---|
| Continued pretraining | ProtScribe-CPT | +3,23 a +7,01 sobre base | 93,07 / 0,46 / 78,35 / 69,66 / 27,67 |
| Supervised fine-tuning | ProtScribe-SFT | 14,92 | 100,00 / 0,56 / 77,69 / 78,11 / 29,29 |
| RL stage 1 | ProtScribe-RL-Stage1 | 23,74 | 99,89 / 0,66 / 71,19 / 68,09 / 34,01 |
| RL stage 2 | ProtScribe-RL-Stage2 | 29,18 | ~99 validez / pLDDT 75,8 (grupo dificil) |
| Referencia: datos de laboratorio | -- | 28,44 | -- |
| Referencia: Claude Opus 5 (0813) | -- | 25,24 | 79,89 / 1,12 / 76,23 / 75,90 / 34,05 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 19 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas para contexto corto.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para bf16 con contexto limitado. Para lotes grandes o contexto extendido, A100/H100.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16 con `device_map="auto"` y contexto moderado; en GPUs de 16 GB requeriria cuantizacion, no documentada oficialmente.
- Opciones de despliegue: transformers (referencia oficial, con `AutoModelForImageTextToText`), vLLM y TGI para serving de alto throughput (compatibilidad no verificada en la informacion disponible), llama.cpp/Ollama solo si se generan cuantizaciones GGUF (no publicadas).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProtScribe-CoT | 9,47B | no disponible | Diseno de proteinas con chain-of-thought | Apache 2.0 | Hugging Face |
| ProtScribe-SFT | 9B (familia) | no disponible | Diseno de proteinas con respuesta directa | Apache 2.0 | Hugging Face |
| ProtScribe-RL-Stage2 | 9B (familia) | no disponible | Diseno de proteinas con RL composicional | Apache 2.0 | Hugging Face |
| Claude Opus 5 (0813) | no disponible | no disponible | Modelo generalista de referencia | Propietaria | API |

La comparacion directa de rendimiento con alternativas no esta disponible para este checkpoint, ya que no ha sido evaluado en ProteinArena. Su contraparte de respuesta directa es ProtScribe-SFT, y los checkpoints de RL de la misma familia alcanzan mayores rewards en ProTrek (23,74 y 29,18 frente a 14,92 de SFT).

## Limitaciones y advertencias

- No apto para uso clinico, terapeutico, relevante para bioseguridad ni para laboratorio humedo sin revision independiente, segun la propia model card.
- La traza de razonamiento debe tratarse como scratchpad, no como justificacion fiable; el filtrado debe hacerse sobre la secuencia, no sobre el razonamiento.
- Es necesario parsear el span `<protein>` en lugar de la completacion completa, ya que el modelo emite razonamiento antes de la secuencia.
- Riesgo de alucinacion en la traza: el modelo puede afirmar restricciones de familia o contabilidad de residuos que no se correspondan con la secuencia emitida.
- Idiomas: solo ingles.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso declarado excluye aplicaciones clinicas y de bioseguridad.
- Sin evaluacion en ProteinArena para este checkpoint, por lo que su calidad relativa frente a la trayectoria principal es desconocida.
- Longitud de contexto no documentada, lo que dificulta planificar prompts con listas de keywords extensas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hanlard/ProtScribe-CoT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper (bioRxiv): https://www.biorxiv.org/content/10.64898/2026.12.01.770703v1
- DOI: https://doi.org/10.64898/2026.12.01.770703
- Coleccion ProtScribe: https://huggingface.co/collections/Hanlard/protscribe-9b-protein-design
- ProtScribe-CPT: https://huggingface.co/Hanlard/ProtScribe-CPT
- ProtScribe-SFT: https://huggingface.co/Hanlard/ProtScribe-SFT
- ProtScribe-RL-Stage1: https://huggingface.co/Hanlard/ProtScribe-RL-Stage1
- ProtScribe-RL-Stage2: https://huggingface.co/Hanlard/ProtScribe-RL-Stage2
