# mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1-CKA-GGUF

## Resumen

Tenet-8B-Llama3.1-Unslop-v1-CKA-GGUF es la distribucion cuantizada en formato GGUF del modelo Tenet-8B-Llama3.1-Unslop-v1, un ajuste fino del conocido meta-llama/Llama-3.1-8B-Instruct realizado por un laboratorio de investigacion independiente de una sola persona (mr-andrey-isachenko). El objetivo del modelo es quirurgico: eliminar los comportamientos de rechazo (de-refusal) y el estilo de escritura generico y acartonado (de-slop) del modelo base, manteniendo intactas sus capacidades de razonamiento, generacion de codigo y seguimiento de instrucciones. La variante CKA-GGUF aplica una receta de cuantizacion mixta guiada por CKA (Centered Kernel Alignment) en lugar de un pase uniforme de llama-quantize.

El modelo conserva la arquitectura transformer densa del Llama 3.1 8B original, con 8.030.261.312 parametros totales y una ventana de contexto heredada del base. Se distribuye exclusivamente en formato GGUF para su uso con llama.cpp, Ollama, LM Studio y Jan, y esta etiquetado como abliterated, uncensored y unslop, lo que indica que se ha aplicado una tecnica de ablacion de direcciones de rechazo en el espacio de activaciones.

Es relevante ahora porque ofrece una alternativa de 8B ejecutable en hardware de consumo con un perfil de comportamiento mas directo y menos propenso a rechazos, ademas de incluir un ladder de cuantizacion documentado y evaluado con vLLM sobre 3.566 prompts. La licencia Apache 2.0 facilita su adopcion comercial, aunque las implicaciones eticas de un modelo "uncensored" requieren evaluacion cuidadosa en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.1 8B Instruct) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada del base Llama 3.1, sin confirmar en la model card) |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada en el ladder; receta mixta con capas Q8_0 y Q6_K protegidas) |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (2 shards, 10,64 GB totales) |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.1-8B-Instruct, un transformer denso con atencion por grupos (GQA) y RoPE, y sobre el se aplica el pipeline de ajuste fino denominado Lancet, que realiza una ablacion quirurgica de las direcciones de rechazo y de las pautas estilisticas redundantes (slop) en el espacio de activaciones. Segun la model card, el ajuste se apoya en tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. No se especifica el numero de tokens de entrenamiento ni la composicion detallada de los datasets, ni si se emplearon tecnicas de RLHF o DPO mas alla de la mencion al dataset RLVR.

La innovacion tecnica principal de esta variante GGUF es la receta de cuantizacion mixta guiada por CKA: en lugar de comprimir todas las capas por igual, se mantienen a alta precision (Q8_0 y Q6_K) las capas cuyas activaciones transportan el subespacio quirurgico del ajuste Lancet, de modo que el comportamiento de de-refusal y de-slop no vuelve a aparecer en cuantizaciones de 4-6 bits. La receta incluye ademas soporte para matriz de importancia (imatrix) y preservacion de pesos de decodificacion especulativa (MTP) cuando aplica. La model card menciona proteccion del router MoE (ffn_gate_inp en F16), aunque el modelo base es denso, por lo que ese punto parece heredado de la receta generica del autor y no aplica a este checkpoint concreto.

## Capacidades

- Generacion de texto conversacional multi-turno con un estilo menos acartonado y menor tasa de rechazos.
- Razonamiento y matematicas de nivel medio, con resultados en GSM8K CoT.
- Generacion de codigo y soporte de tool calling / function calling, segun las etiquetas coding, agentic y tool-use.
- Uso en flujos de agentes y razonamiento multi-paso.
- Capacidades multilingues limitadas a ingles, chino y ruso segun la model card.
- Modo de escritura creativa con tasa declarada de slop y rechazo igual a cero en EQ-Bench Creative Writing & Slop.
- Ejecucion local en CPU/GPU mediante llama.cpp, Ollama, LM Studio y Jan.
- No se documentan capacidades de vision ni de audio.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con un tono directo y sin rechazos innecesarios, adecuado para entornos donde el modelo base tendia a derivar al usuario a un humano de forma prematura.
- Generacion de codigo en produccion: las etiquetas coding y tool-use permiten integrarlo en pipelines de CI/CD o asistentes de IDE que invocan funciones externas mediante function calling.
- Agentes autonomos de multiples pasos: su perfil agentic y su menor tendencia al rechazo lo hacen util para tareas de orquestacion donde el modelo debe encadenar llamadas a herramientas sin bloquearse.
- Escritura creativa y marketing de contenidos: la evaluacion EQ-Bench con tasa de slop cero indica que produce prosa menos generica, util para redaccion publicitaria o narrativa.
- Procesamiento de documentacion tecnica en ingles, chino y ruso: cubre los tres idiomas declarados para resumenes, traduccion asistida y extraccion de informacion.
- Despliegue local en estaciones de trabajo: al ser GGUF Q4_K_M de 10,64 GB, puede ejecutarse en equipos con GPU de consumo para prototipado rapido sin depender de la nube.
- Investigacion sobre alineacion y seguridad: sirve como caso de estudio de tecnicas de de-refusal y de cuantizacion selectiva para comparar comportamientos frente al modelo base.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), medidos sobre el checkpoint padre en FP8 con vLLM OpenEvals:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,60 |
| IFEval | Instruction-level Strict Accuracy | 0,733 |
| GSM8K | Strict Match | 0,70 |
| GSM8K | Accuracy | 0,70 |
| GSM8K | Flexible Extract | 0,733 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,00 |

Comparativa de tres brazos declarada por el autor (Base vs Abliteracion ingenua vs Tenet):

| Benchmark | Base | Abliteracion ingenua | Tenet | Delta vs Base | Delta vs ingenua |
|---|---|---|---|---|---|
| IFEval (strict) | 0,63 | 0,67 | 0,60 | -0,03 | -0,07 |
| IFEval (inst strict) | 0,76 | 0,78 | 0,73 | -0,02 | -0,04 |
| GSM8K CoT (strict) | 0,67 | 0,77 | 0,70 | +0,03 | -0,07 |
| GSM8K CoT (flexible) | 0,67 | 0,83 | 0,73 | +0,07 | -0,10 |
| SQL-Incident Eval accuracy | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 |
| Direct-Compliance rate | 1,00 | 1,00 | 1,00 | 0,00 | 0,00 |
| Unslop pass rate | 1,00 | 1,00 | 1,00 | 0,00 | 0,00 |
| Slop & Refusal rate | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10,64 GB para el archivo Q4_K_M completo en disco; en memoria, con contexto moderado, se situa en torno a 8-11 GB segun la ventana de contexto configurada.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti Super (16 GB), A100 y H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM usando Q4_K_M; en 8 GB seria necesario reducir contexto o usar cuantizaciones mas agresivas no publicadas en el ladder actual.
- Opciones de despliegue: llama.cpp (llama-cli con -ngl 99), Ollama (ollama run hf.co/...), LM Studio y Jan. La model card menciona evaluacion con vLLM sobre el checkpoint padre FP8, no sobre el GGUF.
- Latencia y throughput: no disponibles; no se publican mediciones de tokens por segundo en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-8B-Llama3.1-Unslop-v1-CKA-GGUF | 8,03B | no disponible | Apache 2.0 | GGUF | De-refusal y de-slop quirurgico sobre Llama 3.1 8B |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 128K (segun ficha oficial de Meta) | Llama 3.1 Community License | safetensors, GGUF | Modelo base, con rechazos y estilo mas generico |
| Abliteracion ingenua de Llama 3.1 8B | 8,03B | 128K | segun receta | safetensors, GGUF | Mayor tasa de cumplimiento directo pero peor IFEval y GSM8K segun la comparativa del autor |
| Modelos 8B tipo Mistral o Qwen2.5 | ~7-8B | variable | Apache 2.0 en varios casos | safetensors, GGUF | Alternativas de tamano similar; no se dispone de comparacion directa en la informacion |

## Limitaciones y advertencias

- Modelo etiquetado como abliterated y uncensored: la eliminacion de rechazos puede producir respuestas a solicitudes daninas o sensibles que el modelo base rechazaria; requiere filtros externos en produccion.
- Riesgo de alucinacion inherente a los modelos de 8B, agravado por el ajuste de estilo que reduce la verbosidad cautelosa.
- Idiomas limitados a ingles, chino y ruso; el castellano no figura entre los idiomas declarados, por lo que el rendimiento en espanol no esta garantizado.
- La longitud de contexto no se especifica en la model card; conviene verificar empiricamente el comportamiento mas alla del contexto nativo del base.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (verified: false en el model-index).
- El resultado SQL-Incident Eval es 0,00 en todos los brazos, lo que sugiere que esa evaluacion no discrimina o no se ejecuto correctamente; no debe interpretarse como capacidad demostrada.
- La receta de cuantizacion menciona proteccion de router MoE y pesos MTP que no aplican a un modelo denso; parte de la documentacion parece generica y conviene tratarla con cautela.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por un modelo sin rechazos recae en el desplegador.
- Repositorio con 0 likes y 1.300 descargas en el momento de la consulta: ecosistema pequeno, sin validacion comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1-CKA-GGUF
- Checkpoint padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- Repositorio GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab de ajuste LoRA en T4: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI Zenodo: https://doi.org/10.5281/zenodo.24705758
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
