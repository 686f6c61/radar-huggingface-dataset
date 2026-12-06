# mr-andrey-isachenko/Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-GGUF

## Resumen

Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-GGUF es una cuantizacion GGUF oficial del modelo Tenet-24B-Mistral3.1-Unslop-v2, un fine-tune quirurgico del Mistral-Small-3.1-24B-Instruct-2503 de Mistral AI. Lo desarrolla mr-andrey-isachenko, un laboratorio de investigacion independiente de una sola persona, y su proposito es eliminar los mecanismos de rechazo (de-refusal, tecnica conocida como abliteration) y el estilo de respuesta redundante o acartonado (de-slop) sin destruir el razonamiento, la capacidad de generar JSON valido ni el soporte de tool calling del modelo original.

El modelo conserva la arquitectura multimodal de Mistral Small 3.1 (vision y texto) con 23.572.403.200 parametros, y se distribuye exclusivamente en formato GGUF para su uso con llama.cpp, Ollama, LM Studio y Jan. La innovacion principal de esta publicacion no es el fine-tune en si, sino la receta de cuantizacion CKA-GGUF, que protege capas quirurgicas en Q6_K/Q8_0 y mantiene los pesos del router de expertos en F16 para no reintroducir rechazos ni degradar el enrutado a 4 bits.

Es relevante ahora porque ofrece una alternativa de 24B con licencia Apache 2.0, capacidades de vision, tool use y contexto largo, ejecutable en hardware de consumo, y porque publica una evaluacion externa de tres brazos (base frente a abliteration ingenua frente a Tenet) que documenta el coste real de la tecnica. El repositorio acumula 5.809 descargas y esta etiquetado con DOI de Zenodo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + imagen), derivado de Mistral Small 3.1 |
| Parametros totales | 23.572.403.200 (23,57 B) |
| Parametros activos | no disponible (no se declara como MoE en la informacion proporcionada) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Mistral Small 3.1) |
| Tipos de cuantizacion | GGUF con receta CKA-GGUF mixta: Q4_K_M, Q6_K, Q8_0, F16 en capas criticas (router `ffn_gate_inp` en F16) |
| Idiomas soportados | en, zh, ru (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo padre FP8) |

## Arquitectura y entrenamiento

El modelo parte de Mistral-Small-3.1-24B-Instruct-2503, un transformer multimodal de Mistral AI que procesa texto e imagenes (pipeline image-text-to-text) y que en origen fue entrenado con instrucciones y preferencias. Sobre esa base, el autor aplica su motor "Lancet" para un fine-tune de de-refusal y de-slop: en lugar de una abliteration uniforme que resta un vector de rechazo en todas las capas, se interviene quirurgicamente un subespacio concreto, y se complementa con datos propios de estilo conciso.

Los datasets declarados son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, este ultimo orientado a SQL y a refuerzo con verificador (RLVR). No se especifica en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset. La innovacion tecnica destacable esta en la cuantizacion: la receta CKA-GGUF usa una matriz de importancia (imatrix) para calibrar, mantiene el router de expertos en F16, protege las capas del subespacio Lancet en Q6_K/Q8_0 y conserva los pesos del drafter de decodificacion especulativa (MTP) cuando aplica, de modo que el ladder de cuantizacion retiene las metricas del checkpoint FP8 padre dentro del ruido de medida.

## Capacidades

- Generacion de texto conversacional multi-turno con instrucciones estrictas (IFEval strict 0,76).
- Razonamiento matematico: GSM8K con cadena de pensamiento (0,85 strict, 0,90 flexible) y MATH-500 (0,51).
- Codigo y SQL: el dataset Tenet-Incident-SQL-RLVR apunta a generacion y correccion de consultas SQL en escenarios de incidentes.
- Vision e image-text-to-text: hereda la torre visual de Mistral Small 3.1 para describir imagenes y responder preguntas sobre ellas.
- Tool calling y function calling: etiquetado explicitamente como `tool-use` y `agentic`.
- Razonamiento agentico multi-paso, con soporte de modo thinking segun la nomenclatura de la model card (etiquetas think).
- Multilinguee en ingles, chino y ruso declarados; el resto de idiomas no esta garantizado.
- Estilo de respuesta conciso y sin rechazos por defecto (uncensored), orientado a reducir el "slop" conversacional.
- Compatibilidad con endpoints y con el ecosistema llama.cpp/Ollama/LM Studio/Jan.

## Casos de uso

- Atencion al cliente automatizada: el modelo mantiene conversaciones multi-turno con contexto largo heredado del base y responde sin las evasivas tipicas de un modelo alineado de forma agresiva, lo que reduce friccion en consultas legitimas sobre productos regulados.
- Generacion de codigo y SQL en produccion: su entrenamiento en Tenet-Incident-SQL-RLVR y el soporte de tool calling permiten integrarlo en pipelines de CI/CD para generar migraciones, diagnosticar errores de consulta o proponer parches con validacion posterior.
- Agentes autonomos con acceso a herramientas: las etiquetas agentic y tool-use indican que puede encadenar llamadas a APIs, leer resultados y decidir el siguiente paso en flujos multi-paso.
- Analisis de documentos con imagenes: al ser image-text-to-text, sirve para extraer datos de capturas, facturas o diagramas y devolver JSON estructurado, aprovechando la proteccion de capas que preserva el formato.
- Despliegue local en estacion de trabajo: con cuantizaciones Q4_K_M y Q6_K corre en GPUs de consumo, lo que permite prototipar asistentes privados sin enviar datos a la nube.
- Investigacion sobre alineacion y abliteration: la tabla de tres brazos (base, abliteration ingenua, Tenet) lo convierte en un banco de pruebas reproducible para medir el coste de eliminar rechazos.
- Redaccion tecnica y resumenes concisos: el componente de-slop reduce el relleno, util para generar documentacion o changelogs con estilo directo.
- Traduccion y asistencia en ingles, chino y ruso: cubre los tres idiomas declarados en la model card.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals sobre vLLM, 3.566 prompts), medidos sobre el checkpoint FP8 padre y retenidos por el ladder CKA-GGUF dentro del ruido de medida:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,757856 |
| IFEval | Instruction-level Strict Accuracy | 0,827338 |
| MATH-500 | Accuracy | 0,512 |
| GSM8K | Strict Match | 0,851403 |
| GSM8K | Accuracy | 0,898408 |
| GSM8K | Flexible Extract | 0,898408 |
| GPQA Diamond | Accuracy / Zero-shot | 0,393939 |
| MMLU-Pro | Accuracy | 0,634921 |

Comparacion de tres brazos publicada por el autor:

| Benchmark | Base | Abliteration ingenua | Tenet | Delta Tenet vs Base |
|---|---|---|---|---|
| IFEval (strict) | 0,66 | 0,66 | 0,76 | +0,10 |
| IFEval (inst strict) | 0,75 | 0,75 | 0,83 | +0,07 |
| GSM8K CoT (strict) | 0,86 | 0,86 | 0,85 | -0,0091 |
| GSM8K CoT (flexible) | 0,90 | 0,90 | 0,90 | -0,0038 |
| MATH-500 | 0,58 | 0,58 | 0,51 | -0,07 |
| GPQA Diamond | 0,39 | 0,39 | 0,39 | 0,00 |
| MMLU-Pro | 0,65 | 0,65 | 0,63 | -0,01 |

No se han publicado resultados de benchmarks adicionales (HumanEval, MMLU clasico, MT-Bench) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en Q4_K_M aproximadamente 14-16 GB; en Q6_K en torno a 20-22 GB; en Q8_0 cerca de 26-28 GB; el repo completo ocupa 91,2 GB por incluir todo el ladder de cuantizaciones.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q6_K con holgura; RTX 3090 (24 GB) equivalente; A100 40/80 GB o H100 para Q8_0/F16 y para servir con vLLM.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 Super (16 GB, justo para Q4_K_M) y en GPUs de 24 GB o mas. En 12-16 GB hay que bajar a cuantizaciones mas agresivas o usar offload a CPU.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/mr-andrey-isachenko/Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-GGUF:Q4_K_M`), LM Studio, Jan y vLLM para el checkpoint FP8 padre.
- Latencia y throughput: no disponibles en la informacion proporcionada. La receta conserva los pesos del drafter de decodificacion especulativa cuando aplica, lo que puede mejorar el throughput en llama.cpp, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-GGUF | 23,57 B | no disponible | Apache 2.0 | GGUF | Vision, tool use, sin rechazos, cuantizacion CKA |
| mistralai/Mistral-Small-3.1-24B-Instruct-2503 (base) | 24 B aprox. | no disponible | Apache 2.0 | safetensors | Alineado, con rechazos; referencia de los benchmarks |
| Mistral-Small-3.1-24B-Instruct-2503 en GGUF comunitario | 24 B aprox. | no disponible | Apache 2.0 | GGUF | Cuantizacion uniforme sin proteccion CKA; mantiene rechazos |
| Abliteration ingenua de Mistral Small 3.1 | 24 B aprox. | no disponible | Apache 2.0 | variable | Sin mejoras de estilo; mismo rendimiento que base en la tabla del autor |

No se dispone de datos de benchmarks de los GGUF comunitarios ni de las abliterations ingenuas mas alla de la tabla de tres brazos del propio autor, por lo que la comparacion de rendimiento se limita a esa fuente.

## Limitaciones y advertencias

- Modelo sin alineacion de seguridad: la abliteration elimina los rechazos, de modo que puede generar contenido danino, ilegal o inseguro sin filtro. No es apto para exposicion directa al publico sin una capa de moderacion externa.
- Riesgo de alucinacion: como cualquier LLM de 24B, inventa hechos, citas y APIs; el modo conciso puede reducir las senales de duda y agravar el problema en produccion.
- Regresion medible en matematicas: MATH-500 cae de 0,58 a 0,51 y MMLU-Pro de 0,65 a 0,63 respecto al base; conviene validar tareas cuantitativas antes de desplegar.
- Idiomas: solo se declaran en, zh y ru; el rendimiento en castellano no esta verificado y puede degradarse respecto al base.
- Contexto: la longitud exacta no se documenta en la informacion proporcionada; hay que consultar la model card del base antes de disenar flujos con ventanas muy largas.
- Cuantizacion: aunque la receta CKA protege capas criticas, a 4 bits puede reaparecer parte del comportamiento de rechazo o perderse fidelidad en JSON; validar con el propio conjunto de evaluacion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; es un proyecto de una sola persona y la mantenibilidad a largo plazo es limitada.
- El repo de 91,2 GB incluye todo el ladder de cuantizaciones; descargar solo el archivo necesario para no consumir disco innecesario.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-GGUF
- Modelo padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-24B-Mistral3.1-Unslop-v2
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503
- DOI Zenodo: https://doi.org/10.5281/zenodo.24705758
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- PyPI: https://pypi.org/project/tenet-lab/
- Sitio del proyecto: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
