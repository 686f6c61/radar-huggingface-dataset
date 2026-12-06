# mr-andrey-isachenko/Tenet-Qwen3.8-Flash-Next-125B-A6B-Abliterated-Unslop-v3-GGUF

## Resumen

Tenet-Qwen3.8-Flash-Next-125B-A6B-Abliterated-Unslop-v3-GGUF es una cuantización GGUF oficial del fine-tune Tenet-125B-A6B-Qwen3.8-Unslop-v3, desarrollado por el laboratorio independiente de una persona mr-andrey-isachenko. Parte del modelo base Qwen/Qwen3.8-Flash-Next (Qwen) y aplica lo que el autor denomina motor Lancet, un proceso quirúrgico de de-refusal (abliteración) y de-slop (eliminación de respuestas vacías o redundantes) sobre una arquitectura MoE de 125B con aproximadamente 6B de parámetros activos. El resultado es un modelo conversacional, orientado a código y agentes, sin los filtros de rechazo del original.

La relevancia de esta ficha está en su pipeline de cuantización: en lugar de un `llama-quantize` uniforme, emplea una receta mixta protegida por CKA que mantiene en F16 las puertas del router MoE (`ffn_gate_inp`) y en Q6_K/Q8_0 las capas sensibles al subspacio de de-refusal, además de calibrar con `imatrix` y preservar los pesos del drafter de decodificación especulativa (MTP). El repo ocupa 1,06 TB y contiene la escalera completa de cuantizaciones para llama.cpp, Ollama, LM Studio y Jan.

El modelo declara 179.551.050.368 parámetros totales en safetensors, aunque el nombre comercial indica 125B-A6B, lo que sugiere que el recuento incluye pesos auxiliares o el drafter. Soporta texto e imagen (pipeline image-text-to-text), tool calling, razonamiento multi-paso y decodificación especulativa, con licencia Apache 2.0 y soporte declarado de inglés, chino y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MTP (multi-token prediction) y decodificacion especulativa |
| Parametros totales | 179.551.050.368 (safetensors); nombre comercial 125B-A6B |
| Parametros activos | ~6B (A6B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Escalera GGUF CKA-protegida (Q4_K_M y otras variantes); router MoE en F16, capas sensibles en Q6_K/Q8_0 |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer de mezcla de expertos (MoE) con aproximadamente 125B parámetros totales y unos 6B activos por token, e incluye módulos de multi-token prediction (MTP) que habilitan decodificación especulativa. Sobre esa base, el autor aplica el pipeline Lancet: una abliteración quirúrgica que elimina la dirección de rechazo en el espacio de activaciones y un proceso de de-slop que reduce respuestas de relleno. Los detalles exactos de datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada; la model card solo referencia tres datasets propios del autor: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR.

La innovación técnica destacable está en la cuantización: la receta CKA-GGUF protege las puertas del router MoE en F16 para no degradar el enrutamiento de expertos, mantiene en Q6_K/Q8_0 las capas que contienen el subspacio de de-refusal para evitar que los rechazos reaparezcan a 4 bits, calibra con matrices de importancia (`imatrix`) y conserva los pesos del drafter de decodificación especulativa. El autor reporta que la escalera CKA mantiene las métricas del checkpoint FP8 padre dentro del ruido de medición.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y ruso.
- Razonamiento matemático y de sentido común (GSM8K, MATH-500, GPQA).
- Generación y edición de código, con soporte declarado para flujos agenticos.
- Tool calling y function calling.
- Razonamiento multi-paso y uso como agente.
- Capacidades de visión e image-text-to-text (pipeline declarado).
- Decodificación especulativa mediante pesos MTP.
- Modo de razonamiento con etiquetas think, según los tags de la model card.
- Comportamiento "uncensored" / "abliterated": ausencia de rechazos por políticas de contenido.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno y tool calling para consultar sistemas internos; la ventana de contexto exacta no está disponible, por lo que conviene validarla antes de desplegar.
- Generación de código en producción: integrable en pipelines de CI/CD como revisor o generador de parches, con soporte de function calling para invocar linters y tests.
- Agentes autónomos de resolución de incidencias: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento específico para diagnóstico y consultas SQL en incidentes, lo que lo hace adecuado para asistentes de operaciones.
- Asistencia matemática y análisis cuantitativo: con 0,97 en GSM8K y 0,53 en MATH-500, es útil para problemas aritméticos y de razonamiento moderado, no para investigación matemática avanzada.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede extraer información de capturas, diagramas o formularios combinados con texto.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M permiten ejecutarlo con Ollama o LM Studio en hardware de gama alta de consumo, útil para prototipado sin depender de la nube.
- Investigación sobre alineación y abliteración: sirve como referencia para estudiar el impacto de eliminar la dirección de rechazo en métricas de instrucciones y razonamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), medidos con Tenet OpenEvals sobre vLLM con 3.566 prompts:

| Benchmark | Tenet (CKA-GGUF) | Base | Abliteracion ingenua | Δ vs base |
|---|---|---|---|---|
| IFEval (strict) | 0,665 | 0,71 | 0,69 | -0,04 |
| IFEval (inst. strict) | 0,650 | 0,68 | 0,67 | -0,03 |
| GSM8K CoT (strict) | 0,969 | 0,93 | 0,94 | +0,04 |
| GSM8K CoT (flexible) | 0,970 | 0,96 | 0,96 | +0,01 |
| MATH-500 | 0,532 | 0,43 | 0,43 | +0,10 |
| GPQA Diamond | 0,348 | 0,42 | 0,39 | -0,08 |
| MMLU-Pro | 0,513 | 0,59 | 0,61 | -0,07 |

El patrón es claro: la abliteración y el de-slop mejoran matemáticas (MATH-500 +0,10) y GSM8K, pero degradan el seguimiento de instrucciones, el conocimiento experto (GPQA -0,08) y el conocimiento general (MMLU-Pro -0,07 frente al base y -0,10 frente a la abliteración ingenua).

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para un MoE de ~125B con ~6B activos, una cuantización Q4_K_M requiere del orden de 70-80 GB de VRAM o RAM unificada, y las variantes Q6_K/Q8_0 superan los 100 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para las cuantizaciones altas; una RTX 4090 de 24 GB no es suficiente para el modelo completo, solo para offloading parcial.
- Consumer GPU: no cabe en GPUs de consumo de 24 GB ni en 48 GB; requiere RAM del sistema abundante o descarga a disco con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/...:Q4_K_M`), LM Studio, Jan y vLLM para el checkpoint FP8 padre.
- Latencia y throughput: no disponibles; la decodificación especulativa vía MTP debería mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-Qwen3.8-Flash-Next-125B-A6B-Unslop-v3 | 125B totales / ~6B activos | no disponible | Apache 2.0 | Abliterado y de-slop, GGUF CKA |
| Qwen/Qwen3.8-Flash-Next (base) | 125B totales / ~6B activos | no disponible | Apache 2.0 | Modelo original con filtros de rechazo |
| Tenet-125B-A6B-Qwen3.8-Unslop-v3 (FP8) | 125B totales / ~6B activos | no disponible | Apache 2.0 | Checkpoint padre sin cuantizar |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterado: no aplica rechazos de seguridad, lo que lo hace inadecuado para aplicaciones expuestas a usuarios finales sin moderación externa.
- Degradación medible en seguimiento de instrucciones estricto (IFEval -0,04), GPQA (-0,08) y MMLU-Pro (-0,07 frente al base); no recomendable para tareas que exijan precisión factual experta.
- Riesgo de alucinación no cuantificado en la información disponible; el proceso de de-slop no garantiza veracidad.
- Idiomas limitados a inglés, chino y ruso; el castellano no está declarado, por lo que el rendimiento en español es incierto.
- El autor es un laboratorio independiente de una persona y los benchmarks no están verificados (`verified: false`).
- El repo ocupa 1,06 TB, lo que exige almacenamiento considerable y descargas largas.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de rechazo traslada al desplegador toda la responsabilidad legal y ética sobre el contenido generado.
- El recuento de parámetros (179,5B) no coincide con el nombre comercial (125B), lo que puede complicar el dimensionamiento de hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.8-Flash-Next-125B-A6B-Abliterated-Unslop-v3-GGUF
- Checkpoint padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-125B-A6B-Qwen3.8-Unslop-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Sitio del proyecto: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI Zenodo: https://doi.org/10.5281/zenodo.24705758
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
