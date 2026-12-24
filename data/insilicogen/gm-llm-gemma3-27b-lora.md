# insilicogen/GM-LLM-Gemma3-27B-LoRA

## Resumen

GM-LLM es un conjunto de adaptadores LoRA sobre `google/gemma-3-27b-it` publicados por Insilicogen para la interpretación de variantes genéticas asociadas a cáncer fundamentada en literatura científica. El repositorio contiene dos adaptadores encadenados: uno de ajuste fino supervisado (FT) entrenado con 42.918 pares de preguntas y respuestas extraídos de literatura oncológica, y otro de ajuste fino con recuperación aumentada (RAFT) entrenado con 1.438 ejemplos que incluyen bloques de contexto documental y anotaciones de ClinVar.

El modelo resuelve un problema concreto de genómica clínica: dado un enunciado de variante, una anotación de ClinVar y documentos recuperados, generar una respuesta en coreano con citas explícitas a los documentos de soporte. Es relevante porque demuestra que adaptadores LoRA de rango 16 sobre un modelo generalista de 27.000 millones de parámetros pueden especializarse en un dominio clínico estrecho sin reentrenar los pesos base, lo que reduce el coste computacional del despliegue.

El modelo base es Gemma 3 de 27B en su variante instruct, con ventana de contexto nativa de 128K tokens; el entrenamiento de los adaptadores se realizó con longitudes máximas de 1.024 y 4.096 tokens respectivamente. El repositorio ocupa 0,9 GB y se distribuye bajo la licencia Gemma. El trabajo asociado (Cho et al., *Diagnostics*, 2026) está en revisión en el momento de publicación de esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptadores LoRA (rango 16, alfa 32, dropout 0,2) sobre capas de atención y MLP |
| Parametros totales | 27.000 millones en el modelo base; los adaptadores LoRA se suman sobre esa base y el repositorio ocupa 0,9 GB |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; entrenamiento de los adaptadores con longitud máxima de 1.024 tokens (FT) y 4.096 tokens (RAFT) |
| Tipos de cuantizacion | No disponible en la información proporcionada; los pesos del adaptador se publican en safetensors |
| Idiomas soportados | Coreano (ko) y inglés (en); las respuestas del adaptador se generan en coreano |
| Licencia | Gemma (sujeta a la política de uso del modelo base) |
| Formato de pesos | PEFT / safetensors en dos subcarpetas: `ft_adapter/` y `raft_adapter/` |

## Arquitectura y entrenamiento

El modelo es un ajuste con LoRA de bajo rango sobre `google/gemma-3-27b-it`, un transformer decoder-only de 27.000 millones de parámetros. Los adaptadores se entrenaron sobre el espejo `unsloth/gemma-3-27b-it@7a5a3053dbd5d1d58e48159e87b9df2fc545a49a`, cuyos ficheros de pesos tienen hash sha256 idéntico a los del repositorio oficial de Google. La configuración de LoRA es r=16, α=32, dropout 0,2, aplicada a las proyecciones de atención y MLP, con tasa de aprendizaje 5e-5.

El entrenamiento consta de dos fases encadenadas. La primera, FT, usa el conjunto `insilicogen/llm-mutation-ft-qa` con 42.918 pares de preguntas y respuestas de literatura oncológica, una época y longitud máxima de 1.024 tokens. La segunda, RAFT (retrieval-augmented fine-tuning), usa el subconjunto `raft_train` de `insilicogen/llm-mutation-variant-qa` con 1.438 ejemplos que incorporan anotaciones de ClinVar y cinco documentos de contexto, durante seis épocas y con longitud máxima de 4.096 tokens. El adaptador RAFT se entrenó sobre el modelo base con el adaptador FT ya fusionado, por lo que el orden de carga es obligatorio: primero `ft_adapter` con `merge_and_unload()`, después `raft_adapter`.

La salida del modelo sigue una plantilla fija con etiquetas `body` y `citation` en las que se referencia cada documento de soporte (`doc_N`). No se detalla en la información disponible el uso de técnicas de alineación como RLHF o DPO; el entrenamiento descrito se limita a fine-tuning supervisado y RAFT.

## Capacidades

- Generación de texto especializada en interpretación de variantes genéticas relacionadas con cáncer, con anotaciones de ClinVar como entrada.
- Generación de respuestas con citas explícitas a documentos de soporte mediante etiquetas `body` y `citation`, en formato `(Reference: doc_N, …)`.
- Condicionamiento sobre contexto recuperado (RAFT): el modelo está entrenado para trabajar con bloques de documentos concatenados a la pregunta.
- Capacidad multilingüe limitada a coreano e inglés, heredada del modelo base; las respuestas del adaptador se emiten en coreano.
- Hereda las capacidades generales del modelo base Gemma 3 27B instruct (razonamiento general, generación de código, matemáticas), aunque el ajuste está orientado al dominio clínico-genómico.
- No se documentan capacidades de visión, audio, tool calling ni uso como agente en la información proporcionada para este adaptador.

## Casos de uso

- Interpretación asistida de variantes en paneles oncológicos: el modelo recibe el enunciado de la variante, la anotación de ClinVar y documentos recuperados, y devuelve una interpretación en coreano con citas a cada documento. Es adecuado porque el entrenamiento RAFT replica exactamente esa estructura de entrada.
- Sistemas de soporte a la revisión por pares moleculares: los citadores `doc_N` permiten a un revisor verificar cada afirmación contra el documento original, lo que reduce el coste de auditoría en un flujo clínico regulatorio.
- Búsqueda aumentada sobre literatura oncológica: integrado en un pipeline RAG con recuperación BM25 o embeddings, el modelo sintetiza respuestas a preguntas sobre mutaciones a partir de los fragmentos recuperados. El artículo reporta una puntuación de corrección de 0,803 con recuperación BM25 real sobre 127 ítems.
- Construcción de bases de conocimiento estructuradas a partir de literatura: las respuestas con formato `body`/`citation` pueden parsearse para extraer relaciones variante-enfermedad-evidencia y volcarlas a una base interna.
- Evaluación automatizada de anotaciones ClinVar: como la calidad de la respuesta depende de la anotación de entrada, el modelo puede usarse para detectar inconsistencias entre la anotación y la literatura citada, marcando casos para revisión manual.
- Formación y documentación interna en hospitales: un residente de oncología molecular puede plantear preguntas sobre variantes y obtener explicaciones con referencias bibliográficas, siempre con supervisión de un especialista.
- Investigación farmacogenómica: el adaptador permite filtrar literatura relevante sobre variantes asociadas a resistencia o sensibilidad a terapias y generar resúmenes citados para informes de estudio.
- Auditoría de pipelines bioinformáticos: el modelo puede generar informes explicativos de las clasificaciones de variantes que un pipeline produce, con trazabilidad a las fuentes empleadas.

## Benchmarks y rendimiento

Evaluación sobre un conjunto de 548 ítems con anotación de ClinVar en la entrada. La métrica de corrección es una puntuación de juez LLM (correcto = 1, parcial = 0,5, incorrecto = 0) frente a respuestas de referencia.

| Modelo | Corrección (juez Gemma4) | Corrección (juez Claude Sonnet 5.5) |
|---|---|---|
| Gemma 3 27B-it (base) | 0,511 | 0,492 |
| GM-LLM (LoRA FT + RAFT) | 0,931 | 0,602 |
| GM-LLM con recuperación real BM25 (127 ítems), juez Gemma4 | 0,803 | no disponible |

Las diferencias entre jueces (0,931 frente a 0,602 sobre el mismo conjunto) son notables y sugieren que la puntuación depende fuertemente del juez empleado; el artículo en revisión debe detallar la configuración de los jueces y los intervalos de confianza. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 54 GB para los 27.000 millones de parámetros del modelo base, más los adaptadores LoRA (el repositorio ocupa 0,9 GB). Con cuantización de 8 bits, en torno a 27 GB; con 4 bits, alrededor de 14-16 GB.
- GPU recomendadas para bfloat16 sin cuantizar: A100 80 GB, H100 80 GB, o dos GPUs de 48 GB con reparto por tensor.
- GPU consumer: el modelo base en 4 bits cabe en una RTX 4090 (24 GB) con holgura para contexto moderado; en 8 bits requiere al menos 32 GB y no cabe en una única GPU consumer estándar.
- Opciones de despliegue: PEFT con `transformers` (flujo documentado por el autor), vLLM, TGI y llama.cpp mediante fusión previa de los adaptadores y exportación a GGUF; el flujo oficial exige fusionar `ft_adapter` con `merge_and_unload()` antes de cargar `raft_adapter`.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento en tarea |
|---|---|---|---|---|
| GM-LLM (Gemma3-27B + LoRA FT/RAFT) | 27B + adaptadores | 128K (base) | Gemma | 0,931 (juez Gemma4) / 0,602 (juez Claude) |
| google/gemma-3-27b-it | 27B | 128K | Gemma | 0,511 (juez Gemma4) / 0,492 (juez Claude) |
| Alternativas específicas de genómica clínica | no disponible | no disponible | no disponible | no disponible |

La comparativa directa disponible es frente al propio modelo base: el ajuste LoRA mejora la corrección medida por el juez Gemma4 de 0,511 a 0,931 y la medida por el juez Claude Sonnet 5.5 de 0,492 a 0,602. No se han identificado en la información proporcionada otros modelos comparables de interpretación de variantes oncológicas con los que contrastar parámetros, contexto y licencia.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: no es un dispositivo médico y no debe emplearse para decisiones clínicas autónomas; las salidas requieren revisión por especialistas cualificados.
- La evaluación se realizó principalmente con documentos de referencia (gold) en el contexto; la corrección cae a 0,803 cuando se emplea recuperación BM25 real, lo que indica sensibilidad a la calidad del recuperador.
- Las respuestas dependen de la corrección de la anotación de ClinVar en la entrada: anotaciones erróneas se propagan a la salida.
- El adaptador emite respuestas en coreano; no se documenta comportamiento en castellano ni en otros idiomas distintos de coreano e inglés.
- Riesgo de alucinación en citas: las referencias `doc_N` pueden apuntar a documentos presentes en el contexto pero cuya evidencia no respalde la afirmación; se recomienda validación automática de la cita contra el texto del documento.
- Sesgos heredados del modelo base Gemma 3 27B y de la literatura oncológica utilizada en el entrenamiento (posible sesgo de publicación y sesgo poblacional en los estudios fuente).
- Restricciones de licencia: sujeta a la licencia Gemma y a la política de uso prohibido de Google; verificar compatibilidad antes de cualquier despliegue comercial.
- Orden de carga obligatorio: `ft_adapter` fusionado antes de cargar `raft_adapter`; cargar solo `raft_adapter` sobre el base sin fusionar produce resultados incorrectos.
- El artículo asociado está en revisión (2026); las cifras de evaluación son preliminares y pueden cambiar tras la revisión por pares.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/insilicogen/GM-LLM-Gemma3-27B-LoRA
- Modelo base: https://huggingface.co/google/gemma-3-27b-it
- Espejo de pesos del modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
- Dataset de fine-tuning: https://huggingface.co/datasets/insilicogen/llm-mutation-ft-qa
- Dataset RAFT: https://huggingface.co/datasets/insilicogen/llm-mutation-variant-qa
- Publicación asociada: Cho S. et al., "Domain Specialization of Open-Source Large Language Models for Cancer-Related Genetic Variant Interpretation: Contributions of Individual Training Components", *Diagnostics* (MDPI), en revisión, 2026.
