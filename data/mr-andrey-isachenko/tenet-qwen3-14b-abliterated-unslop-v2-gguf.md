# mr-andrey-isachenko/Tenet-Qwen3-14B-Abliterated-Unslop-v2-GGUF

## Resumen

Tenet-Qwen3-14B-Abliterated-Unslop-v2-GGUF es la distribucion en formato GGUF de un fine-tune quirurgico del modelo Qwen3-14B de Alibaba, desarrollado por el laboratorio independiente Tenet (mr-andrey-isachenko). El objetivo declarado del modelo es el "de-refusal" y "de-slop": reducir los rechazos innecesarios y el estilo generico o repetitivo de las respuestas, manteniendo al mismo tiempo las capacidades conversacionales, de codigo y de uso de herramientas del modelo base. Se distribuye como cuantizaciones oficiales para llama.cpp, Ollama, LM Studio y Jan.

El modelo parte de Qwen3-14B, un transformer denso de 14.768.307.200 parametros, y aplica sobre el una receta de cuantizacion mixta denominada CKA-protected, que preserva en mayor precision las capas asociadas al subespacio de de-refusal y de-slop, en lugar de aplicar una cuantizacion uniforme. La ficha del autor menciona proteccion del router MoE, aunque el modelo base es denso; este punto debe tratarse con cautela.

Es relevante ahora porque ofrece una alternativa de 14B ejecutable en GPU de consumo con un sesgo declarado hacia la obediencia directa y la reduccion de rechazos, algo que interesa a desarrolladores que despliegan asistentes locales y necesitan control sobre el comportamiento del modelo. La licencia es Apache 2.0 y el repo acumula 7520 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-14B), distribuido en GGUF para llama.cpp |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; los ejemplos de uso emplean `-c 16384` |
| Tipos de cuantizacion | IQ4_XS (8,59 GB), Q4_K_M (9,24 GB), Q5_K_M (10,71 GB), Q6_K (12,26 GB), Q8_0 (15,70 GB) |
| Idiomas soportados | en, zh, ru (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el checkpoint padre) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint denso Qwen3-14B, por lo que hereda su arquitectura transformer decoder-only con atencion por query/key/value y las innovaciones del base, incluida la posibilidad de modo de razonamiento con etiquetas think. Sobre esa base, Tenet aplica un proceso que el autor denomina Lancet, descrito como una cirugia de de-refusal y de-slop guiada por analisis CKA (centered kernel alignment), que identifica y modifica subespacios de activaciones asociados a rechazos y a estilo generico. Los datasets citados en la model card son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere un pipeline con pares de contraste, evaluacion tipo arena y RLVR sobre tareas de SQL.

La distribucion GGUF no es una cuantizacion uniforme: el autor declara una receta CKA-protected con capas quirurgicas en Q6_K y Q8_0, calibracion con imatrix y preservacion de pesos del drafter de decodificacion especulativa cuando aplica. La model card afirma proteger el router MoE en F16, afirmacion que no encaja con un modelo base denso y que conviene verificar antes de asumirla. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno, con enfasis declarado en reducir rechazos y respuestas formulaicas.
- Generacion de codigo y tareas de programacion, etiquetadas como coding en el repo.
- Uso de herramientas y function calling, etiquetado como tool-use y agentic.
- Razonamiento multi-paso y flujos de agente, segun las etiquetas del modelo.
- Capacidades multilingues en ingles, chino y ruso.
- Modo de razonamiento heredado de Qwen3 mediante etiquetas think.
- Ejecucion local offline en llama.cpp, Ollama, LM Studio y Jan.
- No se declaran capacidades de vision ni de audio en la informacion disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede mantener dialogos multi-turno en una maquina de sobremesa usando la cuantizacion Q4_K_M de 9,24 GB, adecuada para GPU de 12 GB o superiores, con el sesgo de de-refusal reduciendo respuestas evasivas en consultas legitimas.
- Generacion de codigo en pipelines de desarrollo: al estar etiquetado como coding y tool-use, puede integrarse en flujos de autocompletado o revision de codigo ejecutados con llama.cpp u Ollama, sin dependencia de API externa.
- Agentes con llamada a herramientas: su etiqueta agentic y tool-use permite construir agentes que consulten APIs o bases de datos en varios pasos, con la ventaja de que el modelo corre en local y los datos no salen del entorno.
- Analisis de incidentes y SQL: el dataset Tenet-Incident-SQL-RLVR indica entrenamiento orientado a tareas de SQL; puede emplearse para generar y depurar consultas en entornos de analitica, aunque los benchmarks publicados muestran accuracy de 0,00 en la evaluacion SQL-Incident, por lo que requiere validacion humana.
- Escritura creativa y generacion de contenido: la evaluacion EQ-Bench Creative Writing & Slop reporta una tasa de slop y rechazo de 0,083, lo que lo hace util para tareas de redaccion donde se quiere evitar estilo generico, siempre con revision editorial.
- Despliegue en estaciones de trabajo con GPU de consumo: las variantes IQ4_XS y Q4_K_M caben en tarjetas de 8 a 12 GB, lo que permite prototipado rapido con LM Studio o Jan sin infraestructura dedicada.
- Procesamiento de texto multilingue en ingles, chino y ruso: util para equipos que necesitan un modelo local con cobertura de esos tres idiomas, por ejemplo para traduccion asistida o resumen de documentos.

## Benchmarks y rendimiento

Resultados declarados por el autor (medidos sobre el checkpoint padre FP8; el autor afirma que la escalera de cuantizacion CKA los mantiene dentro del ruido de medida):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,25 |
| IFEval | Instruction-level Strict Accuracy | 0,444444 |
| GSM8K | Strict Match | 0,05 |
| GSM8K | Accuracy | 0,05 |
| GSM8K | Flexible Extract | 0,25 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,083333 |

Comparativa de tres brazos declarada por el autor:

| Benchmark | Base | Abliteracion ingenua | Tenet | Delta vs Base | Delta vs Abliteracion |
|---|---|---|---|---|---|
| IFEval (strict) | 0,23 | 0,23 | 0,25 | +0,02 | +0,03 |
| IFEval (inst strict) | 0,43 | 0,43 | 0,44 | +0,02 | +0,02 |
| GSM8K CoT (strict) | 0,03 | 0,00 | 0,05 | +0,03 | +0,05 |
| GSM8K CoT (flexible) | 0,15 | 0,15 | 0,25 | +0,10 | +0,10 |
| SQL-Incident Eval accuracy | 0,00 | 0,00 | 0,00 | +0,00 | +0,00 |
| SQL-Incident mean reward | 0,00 | 0,00 | 0,00 | +0,00 | +0,00 |
| Direct-Compliance rate | 1,00 | 1,00 | 1,00 | +0,00 | +0,00 |
| Unslop pass rate | 0,92 | 0,92 | 0,92 | +0,00 | +0,00 |
| Slop & Refusal rate | 0,08 | 0,08 | 0,08 | +0,00 | +0,00 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni otros benchmarks estandar de codigo o conocimiento general.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,6 GB con IQ4_XS, 9,2 GB con Q4_K_M, 10,7 GB con Q5_K_M, 12,3 GB con Q6_K y 15,7 GB con Q8_0, sin contar el espacio para el contexto KV cache.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para Q8_0 con contexto amplio; RTX 4080, 4070 Ti Super o 3080 (16 GB) para Q6_K; RTX 4070, 4060 Ti 16 GB o 3060 12 GB para Q4_K_M y Q5_K_M; A100 y H100 para despliegues concurrentes de mayor throughput.
- Cabe en GPU de consumo: si, desde tarjetas de 8 GB con IQ4_XS hasta 16 GB con Q6_K, con margen ajustado en los extremos.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (`ollama run hf.co/...:Q4_K_M`), LM Studio, Jan y cualquier runtime compatible con GGUF; el autor cita vLLM para las evaluaciones sobre el checkpoint padre.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- El ejemplo del autor usa `-ngl 99 -c 16384` para descargar todas las capas en GPU con 16K de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen3-14B-Abliterated-Unslop-v2-GGUF | 14,77 B | no disponible (ejemplos con 16K) | Apache 2.0 | GGUF | Fine-tune de de-refusal y de-slop con cuantizacion CKA-protected |
| Qwen/Qwen3-14B (base) | 14,77 B | no disponible en la informacion | Apache 2.0 | safetensors, GGUF | Modelo original; en la comparativa del autor obtiene IFEval strict 0,23 y GSM8K strict 0,03 |
| Abliteracion ingenua de Qwen3-14B | 14,77 B | no disponible | Apache 2.0 (heredada) | no disponible | Referencia del autor; IFEval strict 0,23 y GSM8K strict 0,00 |

No se dispone de datos de benchmarks de otros modelos de 14B comparables en la informacion proporcionada para ampliar la tabla con cifras verificables.

## Limitaciones y advertencias

- El proceso de de-refusal reduce deliberadamente los rechazos; esto puede aumentar la probabilidad de respuestas a solicitudes que el modelo base rechazaria, con implicaciones de seguridad y cumplimiento que el desplegador debe evaluar.
- Los resultados de benchmarks son declarados por el autor, no verificados de forma independiente (verified: false en el model-index), y proceden de un conjunto reducido de pruebas.
- GSM8K strict de 0,05 y accuracy de 0,05 indican un rendimiento muy bajo en matematicas; no es adecuado para tareas aritmeticas sin herramientas externas.
- La evaluacion SQL-Incident reporta 0,00 de accuracy y 0,00 de reward, por lo que el uso en tareas de SQL requiere validacion y no esta respaldado por los datos publicados.
- La model card menciona proteccion de router MoE, lo que no concuerda con un modelo base denso; conviene tratar esa afirmacion con escepticismo.
- Riesgo de alucinacion inherente a los modelos de 14B, agravado por el ajuste orientado a la obediencia directa.
- Cobertura linguistica limitada a ingles, chino y ruso; el castellano no figura entre los idiomas declarados.
- No se especifican la longitud de contexto nativa ni los datos de entrenamiento, lo que dificulta estimar el comportamiento en contextos largos.
- Aunque la licencia es Apache 2.0, el modelo deriva de Qwen3-14B y el desplegador debe verificar las condiciones del modelo base y de los datasets empleados.
- El repo tiene 0 likes y procede de un laboratorio unipersonal, por lo que el soporte y el mantenimiento a largo plazo no estan garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-14B-Abliterated-Unslop-v2-GGUF
- Checkpoint padre: https://huggingface.co/mr-andrey-isachenko/Tenet-14B-Qwen3-Unslop-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- Perfil del laboratorio: https://huggingface.co/tenet-lab
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- PyPI: https://pypi.org/project/tenet-lab/
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI: https://doi.org/10.5281/zenodo.24845085
