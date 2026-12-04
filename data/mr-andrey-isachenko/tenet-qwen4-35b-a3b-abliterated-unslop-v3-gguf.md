# mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF

## Resumen

Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF es la distribucion en formato GGUF de un fine-tune quirurgico del modelo Qwen/Qwen4-35B-A3B, publicado por el laboratorio independiente de una sola persona mr-andrey-isachenko. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, orientado a generacion de texto, codigo, razonamiento, uso de herramientas y vision. Esta version concreta aplica lo que el autor denomina motor Lancet, un proceso de de-refusal y de-slop (eliminacion de respuestas genericas y rechazos) sobre el checkpoint original, y lo empaqueta en cuantizaciones GGUF protegidas mediante CKA.

La relevancia de esta ficha reside en dos factores. Por un lado, es un ejemplo de cuantizacion selectiva: en lugar de aplicar un `llama-quantize` uniforme, el autor preserva en Q6_K o Q8_0 las capas asociadas al subespacio de de-refusal y mantiene en F16 los pesos del router MoE (`ffn_gate_inp`), con el objetivo de que la supresion de rechazos no se degrade a 4 bits. Por otro, incluye soporte para decodificacion especulativa mediante pesos de drafter MTP, lo que puede reducir la latencia en inferencia local.

El repositorio ocupa 252,5 GB y ofrece una escalera de cuantizaciones que va desde Q4_K_M hasta precisiones superiores, ademas de un proyector multimodal separado (`mmproj-model-f16.gguf`) para inferencia de imagen a texto. La licencia es Apache 2.0 y los idiomas declarados son ingles, chino y ruso. El modelo no cuenta con descargas ni likes en el momento de la consulta, lo que conviene tener en cuenta al valorar su madurez y soporte comunitario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con soporte MTP y decodificacion especulativa; pipeline image-text-to-text |
| Parametros totales | 35B (aproximadamente 35.000 millones); el campo safetensors del repo indica 139.264, dato que no cuadra con el nombre del modelo y debe tratarse con cautela |
| Parametros activos | Aproximadamente 3B (sufijo A3B del modelo base) |
| Longitud de contexto | no disponible (el ejemplo de llama.cpp usa `-c 16384`, pero no se declara el maximo oficial) |
| Tipos de cuantizacion | GGUF con escalera mixta: Q4_K_M y superiores; capas selectivas en Q6_K / Q8_0; router MoE en F16; calibracion con imatrix |
| Idiomas soportados | Ingles (en), chino (zh), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), compatible con Ollama, LM Studio y Jan; proyector multimodal en F16 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer con capas de mezcla de expertos en las que solo se activa una fraccion reducida de parametros por token (del orden de 3B), lo que permite un coste de inferencia muy inferior al de un modelo denso de 35B. Incorpora pesos de drafter MTP (multi-token prediction) para decodificacion especulativa, de modo que el modelo puede proponer varios tokens por paso y verificarlos, reduciendo la latencia efectiva en hardware con suficiente memoria.

Sobre el checkpoint base, el autor aplica un fine-tune quirurgico con su motor Lancet, descrito como de-refusal y de-slop. Los datasets citados en la model card son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere un entrenamiento por contraste y refuerzo orientado a preservar capacidades mientras se eliminan patrones de rechazo y respuestas genericas. No se detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset. La cuantizacion se realiza con una receta mixta protegida por CKA, que mantiene sin cuantizar los gates del router MoE y eleva la precision de las capas consideradas criticas para el subespacio de de-refusal.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Razonamiento matemático y resolucion de problemas de varios pasos (MATH-500, GSM8K).
- Generacion y edicion de codigo, con soporte declarado para flujos agenticos.
- Uso de herramientas y function calling (tag tool-use y agentic).
- Razonamiento multi-paso para agentes, con soporte de decodificacion especulativa via MTP.
- Vision e inferencia de imagen a texto mediante el proyector `mmproj-model-f16.gguf`.
- Modo de razonamiento con etiquetas think (heredado del modelo base, segun los tags de la model card).
- Capacidad de seguir instrucciones estrictas (IFEval), util para salidas estructuradas y JSON.
- Comportamiento sin rechazos (abliterated / uncensored), orientado a contenido sin filtros de seguridad del modelo original.

## Casos de uso

- Asistente de codigo en local: con cuantizacion Q4_K_M y un proyector opcional, el modelo cabe en equipos de gama alta y puede integrarse en editores o pipelines de CI/CD para generar y revisar parches, aprovechando su soporte de tool calling.
- Agente autonomo con herramientas: el tag agentic y el soporte de function calling permiten construir bucles de razonamiento multi-paso que consultan APIs, bases de datos o sistemas de ficheros, con la ventaja de que la decodificacion especulativa MTP reduce la latencia por paso.
- Analisis de documentos e imagenes: el pipeline image-text-to-text y el proyector F16 permiten extraer informacion de capturas, diagramas o formularios, util en tareas de digitalizacion y soporte interno.
- Generacion de SQL y analisis de incidentes: el dataset Tenet-Incident-SQL-RLVR sugiere un entrenamiento especifico para consultas SQL y diagnostico de incidentes, aplicable a asistentes de operaciones y observabilidad.
- Atencion al cliente multilingue: con soporte de ingles, chino y ruso, puede gestionar conversaciones de soporte en esos mercados, aunque la ausencia de castellano limita su uso directo en Espana sin adaptacion.
- Investigacion sobre seguridad y alineacion: al ser un modelo abliterated, sirve como objeto de estudio para medir como la supresion de rechazos afecta a las capacidades y a los sesgos, comparando con el modelo base.
- Prototipado rapido en Ollama o LM Studio: el comando `ollama run` de una linea permite probar el modelo en minutos, adecuado para validar ideas antes de invertir en infraestructura.

## Benchmarks y rendimiento

Resultados declarados por el autor, medidos sobre el checkpoint FP8 padre con Tenet OpenEvals (vLLM). La escalera CKA-GGUF los mantiene dentro del ruido de medida segun la model card.

| Benchmark | Puntuacion |
|---|---|
| IFEval (strict) | 0,7856 |
| IFEval (instruction strict) | 0,8501 |
| MATH-500 | 0,868 |
| GSM8K (strict) | 0,8544 |
| GSM8K (accuracy) | 0,9492 |
| GPQA Diamond | 0,6970 |
| MMLU-Pro | 0,7649 |

Comparativa de tres brazos (base, abliteracion ingenua y Tenet):

| Benchmark | Base | Abliteracion ingenua | Tenet | Delta Tenet vs base |
|---|---|---|---|---|
| IFEval (strict) | 0,79 | 0,77 | 0,79 | -0,0037 |
| IFEval (inst strict) | 0,85 | 0,84 | 0,85 | +0,0012 |
| GSM8K CoT (strict) | 0,91 | 0,91 | 0,85 | -0,06 |
| GSM8K CoT (flexible) | 0,96 | 0,95 | 0,95 | -0,01 |
| MATH-500 | 0,87 | 0,86 | 0,87 | +0,002 |
| GPQA Diamond | 0,68 | 0,77 | 0,70 | +0,02 |
| MMLU-Pro | 0,76 | 0,79 | 0,76 | +0,004 |

## Requisitos de hardware

- VRAM estimada: con Q4_K_M, un MoE de 35B totales y 3B activos requiere aproximadamente 20-24 GB de VRAM para los pesos mas overhead; las cuantizaciones Q6_K y Q8_0 elevan el requisito por encima de 30-40 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para cuantizaciones altas; RTX 4090 (24 GB) es el limite practico para Q4_K_M con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 y potencialmente en RTX 3090 (24 GB) con Q4_K_M y contexto reducido; en GPUs de 16 GB solo con cuantizaciones mas agresivas no listadas en la escalera publicada.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli` para vision), Ollama, LM Studio, Jan y vLLM para el checkpoint FP8 padre; el repo GGUF esta pensado para llama.cpp y derivados.
- Latencia y throughput: no disponible. La presencia de MTP y decodificacion especulativa sugiere mejoras de latencia frente a un MoE sin drafter, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF | 35B totales / ~3B activos | no disponible | Apache 2.0 | Fine-tune abliterated con cuantizacion CKA y vision |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | Modelo original sin de-refusal; referencia de capacidades |
| Checkpoint FP8 Tenet (padre) | 35B totales / ~3B activos | no disponible | Apache 2.0 | Misma receta sin cuantizar; origen de los benchmarks |
| Abliteracion ingenua de Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | Apache 2.0 | Referencia de comparacion del autor; pierde mas capacidades en GPQA y MMLU-Pro |

## Limitaciones y advertencias

- Modelo abliterated: la supresion de rechazos elimina filtros de seguridad del modelo original, lo que puede producir contenido inapropiado, danino o ilegal; no es adecuado para despliegues publicos sin moderacion externa.
- Riesgo de alucinacion: como todo LLM, puede inventar hechos, citas o codigo; la cuantizacion a 4 bits puede agravar ligeramente este comportamiento.
- Idiomas limitados: solo ingles, chino y ruso; no hay soporte declarado de castellano, por lo que su uso en Espana requerira evaluacion previa o ajuste fino.
- Contexto no declarado: no se publica la longitud maxima de contexto; el ejemplo de llama.cpp usa 16384 tokens, pero no debe asumirse como limite oficial.
- Sesgos: no se documentan evaluaciones de sesgo ni de toxicidad; la herencia del modelo base y el proceso de de-refusal pueden amplificar sesgos no medidos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias; la responsabilidad legal del contenido generado recae en el desplegador.
- Madurez: cero descargas y cero likes en el momento de la consulta, laboratorio de una sola persona y datasets propios no auditados externamente; los benchmarks no estan verificados (`verified: false`).
- Inconsistencia de datos: el campo de parametros safetensors (139.264) no coincide con el nombre del modelo (35B), lo que sugiere un error de metadatos que conviene verificar antes de confiar en el repo.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF
- Checkpoint padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab T4 LoRA Studio: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
