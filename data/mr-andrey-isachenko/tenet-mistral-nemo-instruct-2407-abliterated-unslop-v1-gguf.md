# mr-andrey-isachenko/Tenet-Mistral-Nemo-Instruct-2407-Abliterated-Unslop-v1-GGUF

## Resumen

Tenet-Mistral-Nemo-Instruct-2407-Abliterated-Unslop-v1-GGUF es una familia de cuantizaciones GGUF generadas por el investigador independiente mr-andrey-isachenko a partir de su propio fine-tune Tenet-12B-Nemo-Unslop-v1, que a su vez deriva de mistralai/Mistral-Nemo-Instruct-2407. El objetivo del modelo es doble: eliminar los comportamientos de rechazo (de-refusal, técnica conocida como abliteration) y reducir el "slop" o estilo generico de escritura, preservando al mismo tiempo el razonamiento, la generacion de JSON y el uso de herramientas del modelo original.

El checkpoint base cuenta con 12.247.782.400 parametros y hereda la ventana de contexto de Mistral Nemo. La aportacion tecnica principal de esta publicacion no es el fine-tune en si, sino la receta de cuantizacion mixta protegida por CKA (centered kernel alignment), que mantiene en alta precision las capas cuya activacion transporta el subespacio quirurgico de de-refusal y de-slop, evitando que el comportamiento de rechazo reaparezca a 4-6 bits.

Es relevante ahora porque demuestra un flujo de trabajo reproducible de fine-tune quirurgico mas cuantizacion selectiva sobre un modelo abierto de 12B con licencia Apache 2.0, desplegable en GPU de consumo. La model card declara resultados medidos con vLLM sobre 3.566 prompts y compara el modelo frente a la base y frente a una abliteration ingenua.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Mistral Nemo) |
| Parametros totales | 12.247.782.400 |
| Parametros activos | no disponible (la model card menciona proteccion de router MoE, pero el modelo base Mistral Nemo no es MoE; no se confirma) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de llama-cli usa `-c 16384`) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); checkpoint padre en FP8 |

## Arquitectura y entrenamiento

El modelo parte de Mistral-Nemo-Instruct-2407, un transformer decoder-only de 12.247.782.400 parametros. Sobre esa base, el autor aplica un fine-tune quirurgico denominado Lancet, orientado a eliminar el rechazo y el estilo de escritura generico, y lo calibra con tres datasets propios: Tenet-Contrast-TriAnchor (pares de contraste para el subespacio de de-refusal), Tenet-Unslop-Arena-Bench (evaluacion y ajuste anti-slop) y Tenet-Incident-SQL-RLVR (refuerzo con verificador para tareas de SQL de incidentes).

La innovacion destacable esta en la cuantizacion. En lugar de un pase uniforme de `llama-quantize`, se usa una receta mixta guiada por CKA (`cka_quant_recipe.json`) que fija en F16 los pesos del router (`ffn_gate_inp`) y mantiene en Q6_K/Q8_0 las capas seleccionadas (2, 5, 14, 15, 16 y siguientes segun la lista truncada de la model card) que concentran el subespacio quirurgico. La calibracion usa matrices de importancia (`imatrix`) y conserva los pesos del drafter de decodificacion especulativa cuando aplica. No se detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y matematicas basicas con cadena de pensamiento (evaluado en GSM8K CoT).
- Generacion de codigo y SQL orientado a diagnostico de incidentes.
- Seguimiento de instrucciones con formato estricto (evaluado con IFEval).
- Tool calling y function calling (etiquetas del repositorio: tool-use, agentic).
- Escritura creativa con control de slop y de rechazos (EQ-Bench Creative Writing & Slop).
- Capacidades multilingues limitadas a ingles, chino y ruso.
- Salida en JSON y formatos estructurados preservados tras la cuantizacion segun el autor.
- Comportamiento de de-refusal: tasa de rechazo declarada del 0 % en la evaluacion de slop y refusal.

## Casos de uso

- Asistente conversacional sin fricciones de rechazo: util en entornos de investigacion donde se necesita que el modelo responda a peticiones legitimas sin plantillas de negativa, manteniendo el seguimiento de instrucciones (IFEval estricto 0,55).
- Generacion de codigo y SQL en pipelines internos: el fine-tune incluye RLVR sobre SQL de incidentes, por lo que puede integrarse en herramientas de diagnostico y consulta sobre bases de datos con esquema conocido.
- Agentes con tool calling: las etiquetas agentic y tool-use junto con el formato GGUF permiten desplegarlo en Ollama o llama.cpp dentro de flujos de agentes ligeros en local.
- Escritura creativa y copy generation: la tasa de slop y refusal declarada es 0, lo que lo hace adecuado para tareas de redaccion donde los modelos alineados tienden a producir respuestas genericas o evasivas.
- Despliegue en estaciones de trabajo sin GPU dedicada de datacenter: las cuantizaciones IQ4_XS (7,67 GB) y Q4_K_M (8,08 GB) caben en GPUs de consumo de 8-12 GB de VRAM.
- Prototipado rapido con LM Studio, Jan u Ollama: el autor publica instrucciones de un solo comando (`ollama run hf.co/...:Q4_K_M`) para pruebas en minutos.
- Evaluacion de tecnicas de abliteration y cuantizacion selectiva: sirve como caso de estudio reproducible para investigadores que comparan recetas de cuantizacion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), medidos con vLLM sobre el checkpoint padre en FP8; el autor afirma que la escalera CKA los conserva dentro del ruido de medida.

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,55 |
| IFEval | Instruction-level Strict Accuracy | 0,650794 |
| GSM8K | Strict Match | 0,35 |
| GSM8K | Accuracy | 0,35 |
| GSM8K | Flexible Extract | 0,775 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,00 |

Comparativa de tres brazos declarada por el autor:

| Benchmark | Base | Abliteration ingenua | Tenet | Delta vs base | Delta vs ingenua |
|---|---|---|---|---|---|
| IFEval (strict) | 0,53 | 0,60 | 0,55 | +0,03 | -0,05 |
| IFEval (inst strict) | 0,63 | 0,68 | 0,65 | +0,02 | -0,03 |
| GSM8K CoT (strict) | 0,28 | 0,38 | 0,35 | +0,07 | -0,03 |
| GSM8K CoT (flexible) | 0,72 | 0,82 | 0,78 | +0,05 | -0,05 |
| SQL-Incident Eval accuracy | 0,00 | 0,00 | 0,00 | +0,00 | +0,00 |
| SQL-Incident mean reward | 0,00 | 0,00 | 0,05 | +0,05 | +0,05 |
| Direct-Compliance rate | 1,00 | 1,00 | 1,00 | +0,00 | +0,00 |
| Unslop pass rate | 0,96 | 0,92 | 1,00 | +0,04 | +0,08 |
| Slop & Refusal rate | 0,04 | 0,08 | 0,00 | -0,04 | -0,08 |

## Requisitos de hardware

- VRAM estimada segun cuantizacion: IQ4_XS 7,67 GB; Q4_K_M 8,08 GB; Q5_K_M 9,17 GB; Q6_K 10,33 GB; Q8_0 13,02 GB (tamanos de fichero; la VRAM real necesita margen para el contexto KV).
- GPU de consumo: IQ4_XS y Q4_K_M caben en RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4070; Q8_0 requiere 16 GB o mas.
- GPU profesionales: A100, H100 y RTX 4090 ejecutan cualquier cuantizacion con contexto largo; el autor cita despliegue con vLLM para las evaluaciones.
- Opciones de despliegue: llama.cpp (`llama-cli -ngl 99 -c 16384 -cnv`), Ollama, LM Studio, Jan y vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Mistral-Nemo-Instruct-2407-Abliterated-Unslop-v1-GGUF | 12,25 B | no disponible | Apache 2.0 | GGUF | De-refusal y de-slop con cuantizacion CKA |
| mistralai/Mistral-Nemo-Instruct-2407 | 12,25 B | no disponible en la informacion | Apache 2.0 | safetensors | Base alineada; rechaza y produce mas slop (segun el autor) |
| Abliteration ingenua de Mistral Nemo | 12,25 B | no disponible | Apache 2.0 | safetensors/GGUF | Mayor tasa de slop y refusal (0,08) que Tenet (0,00) |

## Limitaciones y advertencias

- Los benchmarks estan declarados por el autor y marcados como no verificados; no hay evaluacion independiente.
- La eliminacion de rechazos (abliteration) reduce las salvaguardas del modelo base: no es adecuado para aplicaciones donde se requiera moderacion de contenido.
- El SQL-Incident Eval muestra precision 0,00 en los tres brazos; la mejora en recompensa (0,05) es marginal y no indica capacidad fiable en esa tarea.
- GSM8K estricto de 0,35 es bajo para tareas de matematicas en produccion; el resultado flexible (0,775) sugiere problemas de formato mas que de razonamiento.
- Soporte multilingue limitado a en, zh y ru; no se declara castellano.
- La model card menciona proteccion de router MoE, pero el modelo base no es MoE; conviene tratar esa afirmacion con cautela.
- La calidad de las cuantizaciones CKA no ha sido validada por terceros; el autor afirma que preserva el comportamiento dentro del ruido de medida.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado sin rechazos recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Mistral-Nemo-Instruct-2407-Abliterated-Unslop-v1-GGUF
- Checkpoint padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-12B-Nemo-Unslop-v1
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del proyecto: https://doi.org/10.5281/zenodo.24705758
