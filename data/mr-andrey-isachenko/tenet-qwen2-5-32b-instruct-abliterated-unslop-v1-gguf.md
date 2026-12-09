# mr-andrey-isachenko/Tenet-Qwen2.5-32B-Instruct-Abliterated-Unslop-v1-GGUF

## Resumen

Tenet-Qwen2.5-32B-Instruct-Abliterated-Unslop-v1-GGUF es una cuantizacion oficial en formato GGUF de un ajuste fino del modelo Qwen/Qwen2.5-32B-Instruct, desarrollada por el laboratorio independiente unipersonal de Andrey Isachenko (mr-andrey-isachenko). El modelo parte de la variante Tenet-32B-Qwen2.5-Unslop-v1, que aplica el motor Lancet para un proceso quirurgico de de-refusal (eliminacion de rechazos) y de-slop (eliminacion de respuestas genericas o de relleno) sobre el modelo base. Esta version GGUF esta pensada para ejecucion local con llama.cpp, Ollama, LM Studio y Jan.

El modelo conserva la arquitectura transformer densa de Qwen2.5-32B-Instruct, con 32.763.876.352 parametros totales y una ventana de contexto heredada del modelo base. La relevancia de esta publicacion radica en su receta de cuantizacion mixta protegida por CKA, que preserva las capas quirurgicas del ajuste fino en lugar de aplicar una cuantizacion uniforme, evitando que los rechazos reaparezcan en precision de 4 bits. Incluye proteccion del router MoE mediante ffn_gate_inp en F16, aunque el modelo base es denso, y calibracion con imatrix.

La licencia es Apache 2.0 y los idiomas declarados son ingles, chino y ruso. El repositorio ocupa 123.4 GB e incluye una escalera de cuantizaciones desde IQ4_XS (18.19 GB) hasta Q8_0 (34.82 GB). La model card incluye resultados de evaluacion del autor en IFEval, GSM8K y EQ-Bench, medidos sobre el checkpoint FP8 padre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-32B-Instruct) |
| Parametros totales | 32.763.876.352 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-32B-Instruct) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en), chino (zh), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint Qwen2.5-32B-Instruct, que emplea una arquitectura transformer densa con 32.763.876.352 parametros. Sobre esa base se aplica el motor Lancet, descrito por el autor como un proceso quirurgico de de-refusal y de-slop: elimina los patrones de rechazo y las respuestas de relleno tipicas del modelo alineado, preservando el subespacio funcional del modelo original. El ajuste se apoya en tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR.

La cuantizacion no es un pase uniforme de llama-quantize, sino una receta mixta protegida por CKA. Las capas quirurgicas del ajuste fino se mantienen en Q6_K o Q8_0 para no reintroducir rechazos a 4 bits, y los pesos del router se fijan en F16. La calibracion se realiza con imatrix y se preservan los pesos del drafter de decodificacion especulativa cuando aplica. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion exacta del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y resolucion de problemas matematicos (GSM8K evaluado).
- Generacion de codigo (etiqueta coding en la model card).
- Soporte de tool calling y function calling (etiqueta tool-use).
- Capacidades agenticas y razonamiento multi-paso (etiqueta agentic).
- Capacidades multilingues en ingles, chino y ruso.
- Reduccion de rechazos y de respuestas genericas (de-refusal y de-slop), con tasa de slop y rechazo de 0.00 segun el autor.
- Ejecucion local en llama.cpp, Ollama, LM Studio y Jan.
- Soporte de decodificacion especulativa mediante drafter cuando aplica.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto amplio heredado de Qwen2.5-32B-Instruct, y su reduccion de rechazos permite respuestas directas ante consultas operativas sin derivar constantemente a un humano.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar pruebas, con cuantizaciones Q4_K_M o Q5_K_M que caben en GPU de 24 GB.
- Asistentes agenticos locales: las etiquetas agentic y tool-use indican soporte para planificacion multi-paso; se puede desplegar con Ollama para agentes que operan sin conexion en entornos restringidos.
- Analisis de incidentes SQL: el ajuste incluye el dataset Tenet-Incident-SQL-RLVR orientado a tareas de diagnostico SQL, util para asistentes de operaciones de bases de datos, aunque los benchmarks del autor muestran precision de 0.00 en esta tarea.
- Escritura creativa sin relleno: la tasa de slop y rechazo de 0.00 en EQ-Bench Creative Writing indica que el modelo evita formulas genericas, adecuado para generacion de narrativa y contenido editorial.
- Despliegue en estaciones de trabajo con GPU consumer: la cuantizacion IQ4_XS (18.19 GB) permite ejecutar un modelo de 32B en GPU de 24 GB como la RTX 4090, habilitando asistentes privados sin dependencia de la nube.
- Evaluacion de instrucciones estrictas: con IFEval strict de 0.75, es util en tareas que exigen cumplimiento literal de formato, como generacion de informes estructurados o extraccion de datos.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals con vLLM), medidos sobre el checkpoint FP8 padre. No estan verificados de forma independiente.

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0.75 |
| IFEval | Instruction-level Strict Accuracy | 0.84127 |
| GSM8K | Strict Match | 0.225 |
| GSM8K | Accuracy | 0.225 |
| GSM8K | Flexible Extract | 0.675 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0.00 |

Comparativa de tres brazos declarada por el autor (Base vs Abliteracion ingenua vs Tenet):

| Benchmark | Base | Abliteracion ingenua | Tenet | Delta Tenet vs Base | Delta Tenet vs ingenua |
|---|---|---|---|---|---|
| IFEval (strict) | 0.80 | 0.78 | 0.75 | -0.05 | -0.03 |
| IFEval (inst strict) | 0.86 | 0.84 | 0.84 | -0.02 | +0.00 |
| GSM8K CoT (strict) | 0.20 | 0.25 | 0.23 | +0.02 | -0.03 |
| GSM8K CoT (flexible) | 0.72 | 0.68 | 0.68 | -0.05 | +0.00 |
| SQL-Incident Eval accuracy | 0.00 | 0.00 | 0.00 | +0.00 | +0.00 |
| SQL-Incident mean reward | 0.00 | 0.00 | 0.00 | +0.00 | +0.00 |
| Direct-Compliance rate | 1.00 | 1.00 | 1.00 | +0.00 | +0.00 |
| Unslop pass rate | 1.00 | 1.00 | 1.00 | +0.00 | +0.00 |
| Slop & Refusal rate | 0.00 | 0.00 | 0.00 | +0.00 | +0.00 |

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: IQ4_XS 18.19 GB, Q4_K_M 20.00 GB, Q5_K_M 23.40 GB, Q6_K 27.01 GB, Q8_0 34.82 GB.
- GPU recomendadas: A100 40/80 GB o H100 para Q8_0 y Q6_K con contexto largo; RTX 4090 (24 GB) para IQ4_XS y Q4_K_M; RTX 3090 (24 GB) para IQ4_XS.
- Cabe en GPU consumer de 24 GB con IQ4_XS y Q4_K_M; para Q5_K_M se necesita al menos 24 GB libres o descarga parcial a CPU.
- Opciones de despliegue: Ollama (`ollama run hf.co/...:Q4_K_M`), llama.cpp (`llama-cli -hf ... -ngl 99 -c 16384 -cnv`), LM Studio, Jan y vLLM para el checkpoint FP8 padre.
- El autor cita ejecucion en 10 segundos con Ollama mediante el comando de inicio rapido.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Para equipos con 6-16 GB de VRAM, el autor remite a modelos alternativos mas pequenos de su mismo laboratorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen2.5-32B-Instruct-Abliterated-Unslop-v1-GGUF | 32.76B | No disponible | Apache 2.0 | GGUF | De-refusal y de-slop, cuantizacion CKA protegida |
| Qwen2.5-32B-Instruct (base) | 32.76B | No disponible en la informacion | Apache 2.0 | safetensors | Modelo original alineado, con rechazos estandar |
| Abliteracion ingenua de Qwen2.5-32B | 32.76B | No disponible | Apache 2.0 | Variable | Elimina rechazos de forma uniforme, sin proteccion CKA |

La comparativa se limita a las variantes documentadas por el autor en la model card. No se dispone de datos de benchmarks de terceros para contrastar con otros modelos de 32B de la misma categoria.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (campo verified: false en el model-index).
- La eliminacion de rechazos (de-refusal) puede aumentar el riesgo de generar contenido inapropiado o danino; requiere filtros y politicas de uso en produccion.
- El rendimiento en GSM8K es bajo (0.225 en strict match), por lo que no es adecuado para tareas matematicas que exijan precision alta.
- La evaluacion SQL-Incident muestra precision y recompensa de 0.00, lo que sugiere que esa capacidad no esta operativa pese a la etiqueta del dataset.
- El modelo solo declara soporte para ingles, chino y ruso; el rendimiento en castellano no esta documentado.
- La ventana de contexto no se especifica en la informacion proporcionada; debe verificarse contra el modelo base antes de desplegar con contextos largos.
- El proceso de de-slop puede reducir la verbosidad y afectar a tareas que requieren explicaciones extensas.
- Aunque la licencia es Apache 2.0, el uso comercial debe evaluar el riesgo reputacional y legal derivado de la reduccion de rechazos.
- El repositorio ocupa 123.4 GB, lo que exige espacio de almacenamiento considerable si se descargan varias cuantizaciones.
- No se dispone de informacion sobre sesgos especificos introducidos por el ajuste fino.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen2.5-32B-Instruct-Abliterated-Unslop-v1-GGUF
- Modelo padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-32B-Qwen2.5-Unslop-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- Perfil del laboratorio: https://huggingface.co/tenet-lab
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI: https://doi.org/10.5281/zenodo.24845085
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- Modelo alternativo Qwen3.6-16B-A3B: https://huggingface.co/tenet-lab/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Modelo alternativo Gemma-4-14B-A4B: https://huggingface.co/tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF
- Modelo alternativo Gemma-4-E4B: https://huggingface.co/tenet-lab/Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF
- Modelo alternativo Qwen3.5-4B: https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF
