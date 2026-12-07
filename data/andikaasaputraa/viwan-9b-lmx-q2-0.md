# Andikaasaputraa/viwan-9b-lmx-q2-0

## Resumen

VIWAN 1 - 9B LMX es un modelo de lenguaje denso de 9 mil millones de parametros publicado por el usuario Andikaasaputraa en Hugging Face bajo licencia Apache 2.0. Su rasgo mas distintivo es el uso de pesos ternarios ({-1, 0, +1}), lo que se traduce en aproximadamente 2 bits por peso y permite distribuir el modelo completo en un fichero GGUF de solo 2,6 GB, frente a los aproximadamente 18 GB que ocuparia un modelo denso de 9B en FP16. Esta compresion extrema, combinada con una ventana de contexto de 256K tokens, lo posiciona como una opcion orientada a despliegue local en hardware de consumo.

La arquitectura, identificada como "viwan", combina atencion hibrida: 8 capas con atencion completa y 24 capas con atencion lineal, con un tamano oculto de 4096 y 32 capas en total. El modelo declara capacidades de generacion de texto, llamada a herramientas (tool calling) y un modo de razonamiento paso a paso (thinking). Segun la model card, esta pensado para programacion, resolucion de problemas tecnicos, analisis, redaccion y conversacion tanto en indonesio como en ingles.

El modelo es relevante en el contexto actual de modelos ultracomprimidos: demuestra que es posible mantener puntuaciones altas en benchmarks de matematicas y codigo (MATH500 98,60; GSM8K 95,07; HumanEval+ 89,02) con pesos ternarios, a costa de una menor retencion en tareas agenticas (92,4% frente a pesos completos). No obstante, la ausencia de documentacion sobre el proceso de entrenamiento, la falta de verificacion independiente y el reducido numero de descargas (326) obligan a tratar sus cifras con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida (8 capas full-attention + 24 capas linear-attention); identificador "viwan" |
| Parametros totales | 8.953.803.264 (9B), pesos ternarios {-1, 0, +1} |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | Q2_0 (ternaria, ~2 bits por peso); fichero GGUF de 2,6 GB |
| Idiomas soportados | Indonesio e ingles (segun model card); no disponible lista oficial |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `ViWan-1.0-9B-LMX-Q2_0.gguf`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de 32 capas con un esquema de atencion hibrido: 8 capas emplean atencion completa con 16 cabezas de consulta y 4 de clave/valor (GQA), con dimension de cabeza 256, mientras que las 24 capas restantes usan atencion lineal con 16 cabezas de clave, 32 de valor, dimension de cabeza 128 y kernel de convolucion 4. El tamano oculto es 4096 y la capa MLP intermedia tiene 12.288 unidades. El vocabulario es notablemente amplio: 248.320 tokens. Los pesos son ternarios, lo que implica que cada parametro se representa con aproximadamente 2 bits, logrando una compresion de alrededor de 7x frente a FP16.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. La model card menciona un "modo thinking" para razonamiento paso a paso, pero no detalla el mecanismo de entrenamiento asociado. Tampoco se documenta la tecnica de cuantizacion ternaria empleada (por ejemplo, si se trata de quantization-aware training o de post-training quantization). Esta ausencia de trazabilidad es una limitacion importante para evaluar la reproducibilidad del modelo.

## Capacidades

- Generacion de texto estructurado y conciso, con enfasis declarado en respuestas directas sin divagacion.
- Razonamiento matematico y resolucion de problemas paso a paso mediante modo thinking.
- Generacion y explicacion de codigo (Python y otros lenguajes, segun ejemplos de la model card).
- Llamada a herramientas y function calling, con soporte para flujos agenticos de varios pasos.
- Razonamiento multi-paso y planificacion de tareas.
- Conversacion multi-turno con contexto largo (hasta 256K tokens).
- Capacidad multilingue limitada a indonesio e ingles segun la documentacion.
- Modo thinking para preguntas que requieren razonamiento secuencial (etiquetas think).
- Sin capacidades de vision (el fichero GGUF no incluye proyector visual; el modelo es solo texto).

## Casos de uso

- Asistente de programacion en local: el modelo genera funciones y explica codigo con un fichero de 2,6 GB que cabe en GPUs de 8 GB, lo que permite integrarlo en entornos de desarrollo sin conexion a la nube.
- Razonamiento matematico asistido: con MATH500 en 98,60 y GSM8K en 95,07, es adecuado para tutoria de matematicas y resolucion de problemas paso a paso en aplicaciones educativas.
- Agente con tool calling en produccion: su soporte de function calling y su puntuacion en BFCLv3 (71,81) permiten construir agentes que consulten APIs o bases de datos, aunque con menor fiabilidad que modelos de mayor precision.
- Atencion al cliente automatizada: la ventana de 256K tokens permite gestionar conversaciones multi-turno con historial extenso y documentacion de referencia incluida en el contexto.
- Procesamiento de documentos largos: analisis y resumen de contratos, informes o codigo fuente de gran extension gracias al contexto de 262.144 tokens y al bajo coste de KV cache (8 GiB a contexto completo).
- Despliegue en dispositivos con recursos limitados: su tamano de 2,6 GB y requisito de ~5,3 GB de VRAM a contexto corto lo hacen viable en portatiles con GPU de 8 GB o incluso en CPU con ~7 GB de RAM.
- Generacion de codigo en pipelines de CI/CD: puede integrarse en herramientas de revision automatica o generacion de tests, con la ventaja de ejecutarse en infraestructura modesta.

## Benchmarks y rendimiento

Resultados publicados por el autor (medidos sobre los pesos completos, no sobre la variante cuantizada de Ollama):

| Benchmark | Categoria | Puntuacion |
|---|---|---|
| MATH500 | Matematicas | 98,60 |
| GSM8K | Matematicas | 95,07 |
| IFEval | Seguimiento de instrucciones | 90,02 |
| HumanEval+ | Codigo | 89,02 |
| MMLU-Redux | Conocimiento y razonamiento | 86,95 |
| AIME26 | Matematicas | 82,50 |
| BFCLv4 Mobile | Agentico y tool calling | 78,02 |
| Tau2Bench | Agentico y tool calling | 73,02 |
| BFCLv3 | Agentico y tool calling | 71,81 |
| MBPP+ | Codigo | 71,96 |
| GPQA Diamond | Conocimiento y razonamiento | 69,90 |
| MuSR | Conocimiento y razonamiento | 66,53 |
| IFBench | Seguimiento de instrucciones | 57,00 |

Retencion de puntuacion frente a pesos completos:

| Categoria | Retencion |
|---|---|
| Agentico y tool calling | 92,4% |
| Matematicas | 98,2% |
| Seguimiento de instrucciones | 100,0% |
| Codigo | 100,1% |
| Conocimiento y razonamiento | 93,0% |

No se han publicado mediciones propias del autor (identidad, multilingue, velocidad) en la informacion disponible; la model card las marca como "coming soon".

## Requisitos de hardware

- VRAM minima a contexto corto (~4K): aproximadamente 5,3 GB, lo que en la practica requiere una GPU de 8 GB.
- RAM en modo solo CPU a contexto corto: aproximadamente 7 GB.
- VRAM a contexto completo (256K): aproximadamente 13 GB, lo que requiere una GPU de 16 GB.
- KV cache: 32 KiB por token (solo las 8 capas de atencion completa almacenan KV); 128 MiB a 4.096 tokens y 8 GiB a 262.144 tokens.
- GPU recomendadas: RTX 3060/4060 Ti de 8-16 GB para contexto corto; RTX 4090, A100 o H100 para contexto completo y mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con contexto reducido.
- Opciones de despliegue: Ollama (imagen oficial `NJIR/viwan:1.0-9b-lmx`), llama.cpp y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles (no se han publicado mediciones de velocidad).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VIWAN 1 - 9B LMX | 9B denso | 256K | Ternaria Q2_0 (2,6 GB) | Apache 2.0 | Hugging Face, Ollama |
| Llama 3.1 8B | 8B denso | 128K | FP16, GGUF (Q4 ~4,9 GB) | Llama 3.1 Community | Hugging Face, Ollama |
| Qwen2.5 7B | 7B denso | 128K | FP16, GGUF (Q4 ~4,7 GB) | Apache 2.0 | Hugging Face, Ollama |
| Gemma 2 9B | 9B denso | 8K | FP16, GGUF (Q4 ~5,4 GB) | Gemma Terms | Hugging Face, Ollama |

La ventaja principal de VIWAN frente a estas alternativas es la combinacion de contexto de 256K con un fichero de solo 2,6 GB, muy por debajo de los tamanos Q4 de modelos comparables. Sin embargo, la falta de verificacion independiente de sus benchmarks y la ausencia de documentacion de entrenamiento impiden una comparacion de rendimiento fiable; las cifras declaradas (MATH500 98,60, HumanEval+ 89,02) superan a las de modelos establecidos de tamano similar, lo que exige escepticismo hasta que existan evaluaciones de terceros.

## Limitaciones y advertencias

- Los benchmarks son autodeclarados por el autor y no han sido verificados de forma independiente; las puntuaciones en matematicas y codigo son inusualmente altas para un modelo de 9B y deben tratarse con cautela.
- No se documenta el proceso de entrenamiento (datos, tokens, RLHF/DPO), lo que impide evaluar sesgos, contaminacion de benchmarks y reproducibilidad.
- La cuantizacion ternaria degrada la retencion en tareas agenticas (92,4%) y de conocimiento (93,0%); el rendimiento real en produccion puede diferir de los pesos completos.
- Idiomas limitados a indonesio e ingles segun la model card; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la compresion extrema de pesos y la falta de datos de evaluacion de fiabilidad.
- El fichero GGUF no incluye proyector visual; no dispone de capacidades multimodales pese a que la model card mencione vision en la tabla de especificaciones.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo tiene un historial muy limitado (326 descargas, 0 likes) y no hay evidencia de mantenimiento.
- No se han publicado mediciones de velocidad ni de latencia, por lo que el rendimiento en produccion es desconocido.

## Enlaces

- Hugging Face: https://huggingface.co/Andikaasaputraa/viwan-9b-lmx-q2-0
- Ollama: `NJIR/viwan:1.0-9b-lmx` (https://ollama.com/NJIR/viwan)
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
