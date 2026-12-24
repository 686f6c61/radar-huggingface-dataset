# insilicogen/GM-LLM-Gemma4-26B-LoRA

## Resumen

GM-LLM (Gemma4-26B) es un conjunto de adaptadores LoRA publicados por insilicogen que especializan el modelo base google/gemma-4-26B-A4B-it en la interpretacion de variantes geneticas asociadas a cancer con respaldo bibliografico. Se distribuye con dos adaptadores encadenados: uno de ajuste fino (FT) entrenado sobre 42.918 pares de pregunta-respuesta extraidos de literatura oncologica, y otro de retrieval-augmented fine-tuning (RAFT) entrenado sobre 1.438 items con documentos recuperados en contexto.

El modelo resuelve un problema concreto de genomica clinica: transformar anotaciones ClinVar y literatura cientifica en respuestas trazables con citas de documentos. Es relevante porque demuestra que un ajuste fino ligado a un modelo abierto de 26B parametros totales puede elevar la correccion de respuestas evaluadas por LLM-judge desde 0,716 (modelo base) hasta 0,954 en el conjunto de evaluacion de 548 items, con un coste de adaptacion muy bajo (el repositorio de adaptadores ocupa 0,1 GB).

La arquitectura subyacente es la del modelo base (transformer Mixture-of-Experts, segun la nomenclatura A4B del identificador) con contexto de entrenamiento de hasta 4.096 tokens en la fase RAFT. El proyecto forma parte de un articulo enviado a la revista Diagnostics (MDPI) en 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (modelo base google/gemma-4-26B-A4B-it); adaptadores LoRA sobre atencion y capas MLP |
| Parametros totales | 26B (modelo base); adaptadores LoRA r16 / alpha 32 |
| Parametros activos | 4B aproximados (inferido de la nomenclatura A4B del modelo base; no confirmado en la informacion disponible) |
| Longitud de contexto | 4.096 tokens en la fase RAFT; 1.024 tokens en la fase FT |
| Tipos de cuantizacion | No disponible (los adaptadores se publican en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Coreano (ko) e ingles (en); las respuestas se generan en coreano |
| Licencia | Apache 2.0 (sujeta a la licencia y politica de uso del modelo base) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA, carpetas `ft_adapter/` y `raft_adapter/`); libreria `peft` |

## Arquitectura y entrenamiento

El proyecto no entrena un modelo desde cero: publica dos adaptadores LoRA de rango 16 y alpha 32 aplicados a las matrices de atencion y MLP del modelo base google/gemma-4-26B-A4B-it (revision 47b6801b24d15ff9bcd8c96dfaea0be9ed3a0301). La primera fase (FT) usa 42.918 pares de QA de literatura oncológica del dataset insilicogen/llm-mutation-ft-qa, con learning rate 5e-5, una epoca, dropout 0,2 y longitud maxima de 1.024 tokens. La segunda fase (RAFT) usa 1.438 items del split `raft_train` del dataset insilicogen/llm-mutation-variant-qa, con learning rate 5e-5, seis epocas, dropout 0,2 y longitud maxima de 4.096 tokens.

Un detalle operativo critico es el orden de carga: el adaptador RAFT se entreno sobre el modelo base con el adaptador FT ya fusionado (merge_and_unload). Cualquier despliegue debe cargar `ft_adapter/` y fusionarlo antes de aplicar `raft_adapter/`. El formato de entrada esperado es una instruccion de sistema (la del dataset llm-mutation-variant-qa), seguida de la pregunta, un bloque de anotacion ClinVar y cinco documentos recuperados. La salida sigue la estructura `<body> ... </body> <citation>(Reference: doc_N, ...)</citation>` en coreano. No se menciona uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Interpretacion de variantes geneticas relacionadas con cancer a partir de literatura cientifica y anotaciones ClinVar.
- Generacion de respuestas con citas explicitas a documentos (formato de citacion con identificadores `doc_N`).
- Razonamiento aumentado por recuperacion (RAFT): integra cinco documentos en contexto y responde de forma anclada a ellos.
- Generacion de texto en coreano como idioma principal de salida, con comprension de entradas en ingles.
- Interpretacion de anotaciones ClinVar incluidas en el prompt.
- Capacidades heredadas del modelo base (gemma-4-26B-A4B-it-it): generacion general, pero no documentadas especificamente en esta publicacion.
- Tool calling, agentes, vision y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Revision de informes de variantes en laboratorio de genomica clinica: se pasa la anotacion ClinVar junto con cinco articulos relevantes y el modelo devuelve una interpretacion citada que el geneticista revisa antes de firmar.
- Pre-triage de variantes en pipelines bioinformaticos: clasificacion preliminar de variantes de significado incierto con apoyo bibliografico para priorizar la revision manual.
- Generacion de borradores de informes de patologia molecular: el modelo redacta en coreano el cuerpo del informe con citas a referencias, reduciendo el tiempo de escritura.
- Asistencia a oncologos en comites de tumores: consultas rapidas sobre la relevancia de una variante concreta con evidencia documental insertada en el prompt.
- Construccion de un asistente de I+D farmaceutica sobre evidencia publicada: integracion en un sistema RAG donde el recuperador BM25 o denso aporta los documentos y el adaptador RAFT los sintetiza con citas.
- Evaluacion academica de especializacion de LLM abiertos: el paquete de adaptadores y datasets publicados permite reproducir comparativas de FT frente a RAFT sobre el mismo modelo base.
- Extraccion estructurada de evidencia de variantes: el formato `<body>/<citation>` facilita el parseo posterior para alimentar bases internas de conocimiento.

## Benchmarks y rendimiento

Evaluacion sobre conjunto de 548 items con anotacion ClinVar en la entrada:

| Metrica | Modelo base | GM-LLM |
|---|---|---|
| Correccion (juez Gemma4) | 0,716 | 0,954 |
| Correccion (juez Claude Sonnet 5.5) | 0,525 | 0,682 |
| Correccion con recuperacion real (BM25, 127 items), juez Gemma4 | No evaluado | 0,827 |

La metrica de correccion es una puntuacion de LLM-judge (correcto 1 / parcial 0,5 / incorrecto 0) frente a respuestas de referencia. Los intervalos de confianza y la configuracion de los jueces estan en el articulo en revision.

## Requisitos de hardware

- VRAM estimada: el modelo base tiene 26B parametros; en bf16 requiere aproximadamente 52 GB de VRAM solo para los pesos, mas memoria para contexto. Con cuantizacion de 8 bits o 4 bits (no disponible para el adaptador, depende del modelo base) se reduce a rangos aproximados de 14-28 GB.
- GPUs recomendadas: A100 80 GB, H100 80 GB o H200 para bf16 sin cuantizar; en consumer GPU solo viable con cuantizacion, en tarjetas de 24 GB como la RTX 4090.
- Despliegue: PEFT sobre transformers es el flujo documentado; el modelo base puede servirse con vLLM, TGI o llama.cpp/Ollama si se cuantiza, pero la combinacion exacta de adaptadores encadenados (FT + RAFT) solo esta documentada en el codigo de ejemplo con PEFT.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Correccion (juez Gemma4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GM-LLM-Gemma4-26B-LoRA | 26B base + LoRA | 4.096 entrenamiento | 0,954 | Apache 2.0 (sujeta a base) | Hugging Face, PEFT |
| google/gemma-4-26B-A4B-it (base) | 26B | no disponible | 0,716 | Segun politica de Google | Hugging Face |
| Alternativas de especializacion genomica | No disponible | No disponible | No disponible | No disponible | No disponible |

No se conocen en la informacion disponible otros adaptadores publicos comparables para interpretacion de variantes con esta metodologia FT+RAFT; la unica comparacion documentada es contra el propio modelo base.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion; no es un dispositivo medico ni sirve para decisiones clinicas autonomas. Toda salida debe ser revisada por expertos cualificados.
- La evaluacion principal se realizo con documentos de oro en el contexto; con recuperacion real (BM25) la correccion baja de 0,954 a 0,827.
- Los resultados dependen de la correccion de la anotacion ClinVar introducida en el prompt; anotaciones erroneas se propagan a la respuesta.
- Riesgo de alucinacion no cuantificado explicitamente; el mecanismo de citas mitiga pero no elimina el riesgo.
- El orden de carga de adaptadores es estricto: fusionar `ft_adapter/` antes de cargar `raft_adapter/`; invertirlo produce un modelo no equivalente al evaluado.
- Idiomas: salida en coreano; no hay evaluacion documentada de generacion en castellano ni en otros idiomas.
- La licencia Apache 2.0 del repositorio queda supeditada a la licencia y politica de uso de google/gemma-4-26B-A4B-it, lo que puede imponer restricciones adicionales al uso comercial.
- El articulo asociado esta en revision (2026), por lo que las cifras pueden cambiar en la version final.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/insilicogen/GM-LLM-Gemma4-26B-LoRA
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de fase FT: https://huggingface.co/datasets/insilicogen/llm-mutation-ft-qa
- Dataset de fase RAFT: https://huggingface.co/datasets/insilicogen/llm-mutation-variant-qa
- Articulo asociado: Cho S. et al., "Domain Specialization of Open-Source Large Language Models for Cancer-Related Genetic Variant Interpretation: Contributions of Individual Training Components", *Diagnostics* (MDPI), en revision, 2026.
