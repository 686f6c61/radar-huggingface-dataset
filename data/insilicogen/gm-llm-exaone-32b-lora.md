# insilicogen/GM-LLM-EXAONE-32B-LoRA

## Resumen

GM-LLM-EXAONE-32B-LoRA es un conjunto de adaptadores LoRA desarrollado por Insilicogen que especializa el modelo LGAI-EXAONE/EXAONE-3.5-32B-Instruct para la interpretacion de variantes geneticas relacionadas con cancer, con respuestas fundamentadas en literatura cientifica. El modelo resuelve el problema de la interpretacion clinica de variantes oncologicas, un proceso que tradicionalmente requiere revisar grandes volumenes de evidencia bibliografica y anotaciones de ClinVar.

La especializacion se estructura en dos etapas secuenciales: un ajuste fino (FT) sobre 42.918 pares de preguntas y respuestas extraidos de literatura oncologica, seguido de un retrieval-augmented fine-tuning (RAFT) sobre 1.438 elementos con documentos de contexto. El resultado es un adaptador que genera respuestas en coreano con citas explicitas a los documentos proporcionados, alcanzando una puntuacion de correccion de 0,926 (juez Gemma4) frente a 0,578 del modelo base.

Es relevante porque demuestra una metodologia reproducible (FT → RAFT) para especializar modelos open source en dominios clinicos de alta exigencia, publicada en *Diagnostics* (MDPI) y acompanada de datasets abiertos para la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre EXAONE-3.5-32B-Instruct) |
| Parametros totales | 32B (modelo base); adaptadores LoRA con rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento RAFT); contexto del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (los adaptadores LoRA se cargan sobre el base en bfloat16) |
| Idiomas soportados | coreano (ko), ingles (en); las respuestas se generan en coreano |
| Licencia | EXAONE (other, con politica de uso del modelo base) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base EXAONE-3.5-32B-Instruct es un transformer autoregresivo de 32.000 millones de parametros. Sobre el se aplican dos adaptadores LoRA con rango 16, alpha 32, dropout 0,2, sobre las proyecciones de atencion y MLP. El primer adaptador (FT) se entrena con learning rate 5e-5, 1 epoca y longitud maxima de 1.024 tokens sobre 42.918 pares QA de literatura oncologica. El segundo adaptador (RAFT) se entrena sobre el modelo base con el adaptador FT ya fusionado (merge_and_unload), con learning rate 5e-5, 6 epocas y longitud maxima de 4.096 tokens sobre 1.438 elementos del split `raft_train`.

La innovacion metodologica es la combinacion FT → RAFT: primero se inyecta conocimiento del dominio y despues se ensena al modelo a fundamentar sus respuestas en documentos de contexto recuperados, produciendo respuestas con el formato `<body> … </body> <citation>(Reference: doc_N, …)</citation>`. El orden de carga de los adaptadores es critico: primero `ft_adapter` (fusionado) y despues `raft_adapter`. La revision del modelo base fijada es `3d27aab477c042df2e174d36eea47b77c8871ef0`.

## Capacidades

- Interpretacion de variantes geneticas relacionadas con cancer fundamentada en literatura.
- Generacion de respuestas con citas explicitas a documentos de contexto (formato body + citation).
- Integracion de anotaciones ClinVar en la entrada como bloque de contexto estructurado.
- Razonamiento sobre evidencia documental (RAFT) con hasta 5 documentos de contexto.
- Generacion de texto en coreano; comprension de entradas en coreano e ingles.
- Capacidad de seguir instrucciones mediante system prompt y plantilla de chat del modelo base.
- Tool calling y function calling: no disponible en la informacion proporcionada (heredado del modelo base, no documentado para el adaptador).
- Capacidades de vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- **Apoyo a la interpretacion clinica de variantes oncologicas**: dado un identificador de variante, su anotacion ClinVar y cinco documentos de literatura recuperada, el modelo genera una sintesis en coreano con citas a cada documento. Es adecuado porque el RAFT adapter fue entrenado especificamente para fundamentar respuestas en contexto documental.
- **Generacion de informes preliminares de evidencia**: el pipeline puede producir borradores estructurados que un genetista clinico revisa y valida antes de incorporarlos a un informe final, reduciendo el tiempo de busqueda bibliografica.
- **Sistemas RAG en genomica clinica**: el modelo esta disenado para operar detras de un recuperador (BM25 o embeddings) que inyecte los documentos relevantes en el prompt; la evaluacion con recuperacion real (BM25, 127 items) alcanza 0,760 de correccion.
- **Formacion y divulgacion cientifica**: las respuestas con citas permiten construir materiales docentes sobre variantes oncologicas donde cada afirmacion es trazable a una referencia.
- **Curacion de bases de conocimiento**: el modelo puede generar resumenes de evidencia por variante que despues se revisan manualmente para poblar bases internas de interpretacion.
- **Evaluacion comparativa de modelos en dominio clinico**: al publicarse junto con los datasets `llm-mutation-ft-qa` y `llm-mutation-variant-qa`, sirve como referencia reproducible para medir el efecto de FT y RAFT en tareas de genetica del cancer.

## Benchmarks y rendimiento

Evaluacion sobre un conjunto de 548 items con anotacion ClinVar en la entrada:

| Metrica | Modelo base | GM-LLM |
|---|---|---|
| Correccion (juez Gemma4) | 0,578 | 0,926 |
| Correccion (juez Claude Sonnet 5.5) | 0,502 | 0,651 |
| Correccion con recuperacion real (BM25, 127 items, juez Gemma4) | no disponible | 0,760 |

La puntuacion de correccion es una evaluacion por LLM-juez (correcto 1 / parcial 0,5 / incorrecto 0) frente a respuestas de referencia. Los intervalos de confianza y la configuracion del juez se detallan en el articulo.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 32B en bfloat16 requiere aproximadamente 64 GB de VRAM; los adaptadores LoRA anaden un consumo minimo (repo de 0,2 GB).
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU (2x A6000 48 GB, 2x RTX 4090 24 GB con tensor parallelism).
- En consumer GPU: no cabe en una unica RTX 4090 en bfloat16; seria necesaria cuantizacion del modelo base (no documentada para este adaptador) o reparto entre varias GPU.
- Opciones de despliegue: Transformers + PEFT (flujo documentado por el autor); vLLM o TGI tras fusionar los adaptadores en el modelo base; llama.cpp u Ollama requeririan convertir y cuantizar el modelo fusionado, sin soporte documentado para los adaptadores.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GM-LLM-EXAONE-32B-LoRA | 32B + LoRA r16 | 4.096 (entrenamiento RAFT) | Interpretacion de variantes oncologicas con citas | EXAONE | Hugging Face (adaptadores PEFT) |
| EXAONE-3.5-32B-Instruct | 32B | no disponible | Proposito general, ko/en | EXAONE | Hugging Face |
| Alternativas de dominio clinico | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con otros modelos especializados en genomica no esta disponible en la informacion proporcionada; la referencia natural es el modelo base, frente al cual el adaptador mejora la correccion de 0,578 a 0,926 con juez Gemma4.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: no es un dispositivo medico ni esta destinado a la toma de decisiones clinicas autonomas; las salidas deben ser revisadas por expertos cualificados.
- Evaluado principalmente con documentos gold en el contexto; la precision cae con recuperacion real (0,760 frente a 0,926).
- Las salidas dependen de la correccion de la anotacion ClinVar de entrada; anotaciones erroneas se propagan a las respuestas.
- Las respuestas se generan en coreano, lo que limita su uso directo en entornos en castellano sin traduccion posterior.
- Licencia EXAONE con politica de uso del modelo base; es necesario revisar las restricciones de uso comercial antes de desplegar en produccion.
- Riesgo de alucinacion inherente a modelos generativos, mitigado parcialmente por el formato de citas pero no eliminado.
- El orden de carga de los adaptadores es obligatorio (FT fusionado antes que RAFT); una carga incorrecta invalida el comportamiento esperado.
- No hay informacion publicada sobre sesgos especificos ni sobre cuantizacion compatible con los adaptadores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/insilicogen/GM-LLM-EXAONE-32B-LoRA
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-32B-Instruct
- Licencia del modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-32B-Instruct/blob/main/LICENSE
- Dataset FT: https://huggingface.co/datasets/insilicogen/llm-mutation-ft-qa
- Dataset RAFT: https://huggingface.co/datasets/insilicogen/llm-mutation-variant-qa
- Articulo: Cho S. et al., "Domain Specialization of Open-Source Large Language Models for Cancer-Related Genetic Variant Interpretation: Contributions of Individual Training Components", *Diagnostics* (MDPI), under review, 2026.
