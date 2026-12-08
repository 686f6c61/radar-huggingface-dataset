# Morrowmake/Qwen4-35B-A3B-FITQ-5.00bpw-Morrowmake

## Resumen

Qwen4-35B-A3B-FITQ-5.00bpw-Morrowmake es una cuantizacion de precision mixta del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Morrowmake bajo el formato propietario FITQ (trellis encoding con decodificacion directa a INT8). El modelo base es un MoE hibrido multimodal de 40 capas que combina 30 capas Gated DeltaNet con 10 capas de atencion completa, 256 expertos enrutados por capa con top-8 activos, un experto compartido y una torre de vision de 27 capas. La cuantizacion preserva el pipeline image-text-to-text del original y esta pensada para servir el modelo en una unica GPU de 32-64 GB o en dos GPUs de 24 GB con tensor parallelism.

El checkpoint ocupa 44,19 GB en disco, pero solo 21,35 GiB corresponden a pesos de texto en VRAM: los 20,48B parametros de la tabla n-gram PLE se mantienen en RAM del host en formato int8row y se transmiten bajo demanda. La asignacion de bits es guiada por sensibilidad KL medida por experto, con un suelo estricto de 3 bits (cero pesos por debajo de 3 bpw) y un objetivo global de 5,00 bpw. Las capas de atencion, Gated DeltaNet y lm_head se mantienen a 8 bpw, mientras que expertos compartidos, mixers de 4 flujos, proyecciones PLE, normas y routers quedan exactos.

La relevancia actual del modelo radica en que demuestra que un MoE multimodal de ~35B totales puede servirse con fidelidad cercana a BF16 en hardware de consumo o en GPUs de datacenter de gama media, usando decodificacion especulativa mediante un drafter DFlash2 separado. Es una pieza orientada a desarrolladores que necesitan desplegar el modelo en produccion con restricciones de VRAM sin renunciar al pipeline multimodal ni al soporte de tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido multimodal MoE: 40 capas (30 Gated DeltaNet + 10 full-attention), 256 expertos enrutados por capa con top-8 activo, experto compartido, mixers de 4 flujos (hyper-connection), torre de vision de 27 capas, tabla n-gram PLE de 20,48B parametros |
| Parametros totales | ~35B (modelo base); el checkpoint cuantizado incluye la tabla PLE de 20,48B en host-RAM |
| Parametros activos | Top-8 de 256 expertos enrutados por capa (mas experto compartido); el numero exacto de parametros activos no esta disponible |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona KV cache int8 de 256K para la variante de 3,20 bpw) |
| Tipos de cuantizacion | FITQ mixed-precision trellis 3-6 bpw por experto (suelo de 3 bpw), plain8 (8 bpw) para atencion/Gated DeltaNet/lm_head, int8row (8 bpw por fila) para embeddings, tabla n-gram y pesos 2D de vision, exacto (bf16/fp16/fp32) para expertos compartidos, mixers, proyecciones PLE, normas y routers |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.fitq` (un unico fichero de 44.188.811.904 bytes, 32.196 tensores); decodificacion nativa a INT8 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer hibrido que alterna 30 capas Gated DeltaNet (estado recurrente lineal) con 10 capas de atencion completa, lo que reduce el coste de atencion en contextos largos. Cada capa contiene 256 expertos enrutados con activacion top-8 y un experto compartido, ademas de mixers de 4 flujos tipo hyper-connection. Incorpora una torre de vision de 27 capas para entrada image-text-to-text y una tabla n-gram PLE (probabilistic lookup embedding) de 20,48B parametros que actua como memoria de n-gramas transmitida desde RAM. El modelo base incluye capas MTP (multi-token prediction) que esta cuantizacion omite deliberadamente, delegando la decodificacion especulativa a un drafter DFlash2 independiente.

La cuantizacion FITQ se construyo con asignacion de bits por capa y por experto enrutado guiada por sensibilidad KL medida sobre 6 dominios balanceados (chat, codigo, matematicas, multilingue, salida estructurada y uso de herramientas), bajo un objetivo global de 5,00 bpw y un suelo estricto de 3 bits. La calibracion Hessian se realizo de forma secuencial sobre 640 ejemplos de 2.048 tokens generados por el modelo BF16, sin solapamiento con los conjuntos de evaluacion. No se aplico fine-tuning de pesos, escalas ni normas: es una cuantizacion pura. El formato decodifica directamente a INT8 para ejecucion nativa en tensor cores INT8 sin tablas de busqueda.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto largo.
- Razonamiento matematico y resolucion de problemas (la model card reporta fidelidad cercana a BF16 en matematicas).
- Generacion y comprension de codigo (fidelidad BF16 dentro de 1,1x-1,4x en el dominio de codigo).
- Vision image-text-to-text mediante torre de vision de 27 capas, con pesos 2D en int8row y normas/sesgos 1D exactos.
- Tool calling y function calling (dominio evaluado explicitamente en la calibracion y en la evaluacion de fidelidad).
- Salida estructurada (JSON y formatos restringidos).
- Capacidades multilingues (evaluadas como uno de los 6 dominios de calibracion).
- Decodificacion especulativa mediante drafter DFlash2 externo (variantes de 6,00 bpw y 8,00 bpw).
- Compatibilidad nativa con tensor parallelism TP=1 y TP=2 (`--tp-safe 2`).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo y vision (por ejemplo, capturas de pantalla o documentos adjuntos) gracias a la combinacion de capas Gated DeltaNet y atencion completa, con un footprint de 21,35 GiB de pesos de texto que cabe en una RTX 5090.
- Generacion de codigo en produccion: soporta tool calling y salida estructurada, por lo que puede integrarse en pipelines de CI/CD para generar parches, tests o revisiones automatizadas, con fidelidad de codigo cercana a BF16 (1,1x-1,4x en KL).
- Asistente multimodal de documentacion: al conservar la torre de vision y el pipeline image-text-to-text, puede extraer informacion de diagramas, capturas y PDFs renderizados, manteniendo los pesos 2D de vision en int8row.
- Despliegue en hardware de consumo: la variante de 5,00 bpw cabe en una unica GPU de 32-64 GB (RTX 5090, CMP 170HX) o en 2x24 GB con `--tp 2`, lo que permite servir el modelo en estaciones de trabajo sin cluster dedicado.
- Servicio de inferencia con decodificacion especulativa: emparejando el checkpoint con el drafter DFlash2 (455,7 MB o 522,6 MB segun variante) se reduce la latencia en generacion autoregresiva, adecuado para APIs interactivas.
- Razonamiento matematico y analisis de datos: el modelo mantiene fidelidad BF16 en el dominio de matematicas, por lo que sirve para resolver problemas paso a paso y para generar explicaciones tecnicas con salida estructurada.
- Procesamiento batch en GPU de datacenter: la receta Dockerizada para CMP 170HX de 64 GB con TensorFold 1.3.10 permite desplegar el modelo en un unico acelerador con KV cache int8 y soporte de contexto largo.

## Benchmarks y rendimiento

La model card no reporta resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K), sino metricas de fidelidad de cuantizacion frente al modelo BF16 de referencia, medidas con `fitq eval`:

| Metrica | Resultado |
|---|---|
| KL medio frente a BF16 (batch 1 vs batch 16 del propio BF16) | 0,0157-0,0229 (ruido interno del BF16) |
| KL del checkpoint 5,00 bpw relativo al ruido BF16 | 1,70x-1,75x en media; 1,63x-1,90x en cola p99 |
| Fidelidad en matematicas, codigo, salida estructurada y tool calling | 1,1x-1,4x frente a BF16 |
| Acuerdo top-5 | 99,84%-99,85% |
| Flips de tokens confiados | 0,05%-0,11% |
| Pesos por debajo de 3 bpw | 0 (suelo estricto) |
| Distribucion de bits en expertos enrutados | t3: 1.269; t3p5: 1.854; t4: 3.913; t5: 5.498; t6: 7.986 |
| Tensores exactos | 1.004 |
| Tensores plain8 | 71 (lm_head + 13 atencion + 57 Gated DeltaNet) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 21,35 GiB de pesos de texto en GPU (unos 10,9 GiB por tarjeta con `--tp 2`); la tabla n-gram PLE de 20,48B parametros permanece en RAM del host en int8row y no ocupa VRAM.
- GPU recomendadas: 1x RTX 5090 (32 GB), 1x CMP 170HX (64 GB), 1x A100 (64 GB) o 2x24 GB (RTX 3090/4090) con `--tp 2`.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB o en 2x24 GB; la variante de 3,20 bpw (13,93 GiB de pesos de texto) cabe en una unica RTX 3090/4090 de 24 GB con KV cache int8 de 256K.
- Opciones de despliegue: receta Dockerizada con TensorFold 1.3.10 para CMP 170HX/A100 (`github.com/Morrowmake/Qwen4-35B-A3B-CMP-170HX-TensorFold`); decodificador de referencia C99 en `github.com/Morrowmake/fitq`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; la model card solo indica que el drafter DFlash2 externo habilita decodificacion especulativa, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ-5.00bpw (este) | ~35B (MoE, top-8 de 256) | No disponible | FITQ 5,00 bpw, 21,35 GiB GPU | Apache 2.0 | Hugging Face, 106 descargas |
| Qwen4-35B-A3B-FITQ-3.20bpw (mismo autor) | ~35B (MoE, top-8 de 256) | No disponible | FITQ 3,20 bpw, 13,93 GiB GPU | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (BF16, upstream) | ~35B (MoE, top-8 de 256) | No disponible | BF16 | Apache 2.0 | Hugging Face (Qwen) |
| Unsloth Dynamic GGUF (referencia en la model card) | ~35B | No disponible | GGUF dinamico | Apache 2.0 (heredada) | Hugging Face |

La model card incluye una grafica comparativa (`qwen4_5bpw_vs_unsloth.png`) frente a los GGUF dinamicos de Unsloth, pero no se proporcionan los valores numericos de esa comparacion en el texto disponible.

## Limitaciones y advertencias

- La cuantizacion introduce desviaciones respecto a BF16: aunque la fidelidad es 1,70x-1,75x el ruido interno del propio BF16 en media, la cola p99 llega a 1,90x, lo que puede afectar a tareas de alta precision.
- El modelo base es un MoE con 30 capas recurrentes Gated DeltaNet; el propio BF16 muestra ruido interno de 0,0157-0,0229 KL entre batch 1 y batch 16, lo que complica atribuir diferencias unicamente a la cuantizacion.
- Las capas MTP integradas se omiten deliberadamente: sin el drafter DFlash2 externo no hay decodificacion especulativa y el rendimiento autoregresivo puede ser menor.
- La tabla n-gram PLE de 20,48B parametros requiere streaming desde RAM del host; el rendimiento depende del ancho de banda de memoria del sistema y no solo de la GPU.
- No se han publicado datos de benchmarks estandar (MMLU, HumanEval, GSM8K) ni evaluaciones de sesgo, alucinacion o seguridad en la informacion disponible.
- Los idiomas soportados no estan declarados explicitamente; la calibracion cubre un dominio multilingue, pero no se detalla la cobertura.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen4-35B-A3B; conviene verificar la licencia upstream.
- El formato FITQ es propietario y requiere el decodificador de referencia o TensorFold; no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI.
- El checkpoint tiene 106 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es limitada.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/Morrowmake/Qwen4-35B-A3B-FITQ-5.00bpw-Morrowmake
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 3,20 bpw: https://huggingface.co/Morrowmake/Qwen4-35B-A3B-FITQ-3.20bpw-Morrowmake
- Drafter DFlash2 6,00 bpw: https://huggingface.co/Morrowmake/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw-Morrowmake
- Drafter DFlash2 8,00 bpw: https://huggingface.co/Morrowmake/Qwen4-35B-A3B-DFlash2-FITQ-8.00bpw-Morrowmake
- Especificacion del formato FITQ y decodificador C99: https://github.com/Morrowmake/fitq
- Receta de serving Dockerizada (CMP 170HX, TensorFold 1.3.10): https://github.com/Morrowmake/Qwen4-35B-A3B-CMP-170HX-TensorFold
