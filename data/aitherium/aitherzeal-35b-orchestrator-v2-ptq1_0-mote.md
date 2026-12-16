# Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE

## Resumen

AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE es un modelo multimodal de tipo Mixture-of-Ternary-Experts (MoTE) desarrollado por Aitherium a partir de Qwen/Qwen4-35B-A3B (licencia Apache-2.0). Se trata de una cuantizacion extrema de tipo ternario (PTQ1_0, 1,75 bits por peso en los expertos enrutados) obtenida mediante destilacion secuencial a nivel de secuencia (SFT) y entrenamiento con conscientizacion de cuantizacion (QAT) con profesor congelado y perdida KL simetrica, junto con dropout estocastico de router (p = 0,08). El resultado es un modelo de aproximadamente 39.400 millones de parametros totales con solo unos 3.000 millones activos por token, que cabe en 8,81 GiB de VRAM de GPU (21,93 GiB de GGUF completo, con 13,11 GiB de embeddings por capa en Q5_0 alojados en RAM del host).

El modelo destaca por combinar una huella de memoria muy reducida con capacidades de produccion: contexto de hasta 1 millon de tokens, vision nativa mediante proyector ViT de 27 capas, decodificacion especulativa con cabezas MTP (Multi-Token Prediction), soporte de tool calling y agentes, y compatibilidad con LoRAs intercambiables en caliente de 25 a 36 MiB. En la suite interna AitherBench de 345 tareas deterministas obtiene 0,7377 (+/- 0,0029), y en pruebas de contexto largo alcanza 24/24 aciertos desde 36K hasta 1.016.167 tokens con 86,9-90,1 tok/s en batch=1 sobre una RTX 5090. Es relevante ahora porque demuestra que un modelo de 35B con vision y contexto de 1M puede ejecutarse en una unica GPU de consumo con cuantizacion ternaria, sin renunciar a tool calling estricto ni a decodificacion especulativa sin perdida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Ternary-Experts (MoTE), transformer con expertos enrutados cuantizados a 1,75 bpw, rotacion Walsh-Hadamard por bloques de 512 |
| Parametros totales | 39.401.452.672 (aproximadamente 39,4B) |
| Parametros activos | Aproximadamente 3B (denominacion 35B-A3B del modelo base) |
| Longitud de contexto | Hasta 1.016.167 tokens (1M+) verificados en pruebas |
| Tipos de cuantizacion | PTQ1_0 (tipo GGUF 143, ternario), Q5_0 para embeddings por capa, Q8_0 y F16 para el proyector multimodal, tq2 para KV cache |
| Idiomas soportados | Ingles (segun metadatos del Hub) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria gguf), con variantes MTP y mmproj separadas |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con aproximadamente 35B de parametros totales y unos 3B activos. Aitherium aplica una cuantizacion ternaria PTQ1_0 (1,75 bits por peso) sobre los expertos enrutados, con rotacion Walsh-Hadamard por bloques de 512 elementos para reducir el error de cuantizacion. El proceso de entrenamiento consta de dos etapas: primero una destilacion secuencial a nivel de secuencia mediante SFT, y despues un QAT con profesor congelado y perdida KL simetrica, anadiendo dropout estocastico de router con probabilidad 0,08 para mejorar la robustez del enrutamiento tras la cuantizacion. Los embeddings por capa se mantienen en Q5_0 (13,11 GiB) y se alojan en RAM del host, de modo que solo 8,81 GiB de pesos residen en VRAM.

Como innovaciones tecnicas destacables, el modelo incluye cabezas MTP de una capa en PTQ1_0 para decodificacion especulativa sin perdida (236,08 MiB la v2 con 2,8-4,3 tokens por paso y 0 diferencias greedy; 252,58 MiB la v1 con 168,17 tok/s en codigo y 179,33 tok/s en edicion JSON/codigo, con paridad greedy 18/18 hasta 16K de contexto). Tambien incorpora un proyector multimodal nativo de 27 capas ViT con merger espacial 2x2, disponible en Q8_0 (580,7 MiB) y F16 (855,9 MiB), que alcanza 118,14-126,82 ms de codificacion de vision en caliente y 57,11-57,66 tok/s de decodificacion (132,93 tok/s extremo a extremo en RTX 5090). La cache KV en tq2 ocupa 4,805 GiB para el contexto de 1M.

## Capacidades

- Generacion de texto y razonamiento en ingles, con modo de orquestacion orientado a flujos agente.
- Tool calling y function calling con formato compatible con OpenAI (la model card reporta 5/5 en tool calling estricto y tool_reach de 0,9333 en AitherBench).
- Razonamiento multi-paso y soporte de agentes, con workflow de 0,9333 y routing_model de 0,9333 en la suite AitherBench.
- Vision nativa: entrada image-text-to-text mediante proyector ViT de 27 capas, con OCR de planos de ingenieria e indicadores (4/4, 100% en las pruebas del autor).
- Contexto largo de hasta 1M+ tokens, con 24/24 aciertos entre 36K y 1.016.167 tokens.
- Decodificacion especulativa mediante cabezas MTP (v1 y v2), con paridad greedy sin perdida hasta 16K de contexto.
- Soporte de LoRAs intercambiables en caliente de 25 a 36 MiB para adaptacion por tarea.
- Capacidades multilingues limitadas al ingles segun los metadatos del Hub.

## Casos de uso

- Asistente de programacion agente en estacion de trabajo: el modelo puede ejecutar bucles multi-paso con tool calling estricto y edicion de codigo, aprovechando la decodificacion especulativa MTP (168-179 tok/s en tareas de codigo y JSON) y los 1M de contexto para mantener el estado de repositorios grandes sin truncar.
- Atencion al cliente automatizada multi-turno: con 1M de tokens de ventana y 86,9-90,1 tok/s en batch=1, puede gestionar conversaciones largas con historial extenso y documentos de referencia adjuntos sin perder coherencia.
- Analisis de documentacion tecnica y planos: la vision nativa con OCR de planos de ingenieria e indicadores (4/4 en las pruebas del autor) permite extraer informacion de diagramas y esquemas en flujos de revision tecnica.
- Orquestacion de agentes en pipelines internos: el perfil Orchestrator, con routing_model de 0,9333 y workflow de 0,9333, esta disenado para decidir que herramienta invocar en cadenas de automatizacion con multiples pasos.
- Despliegue local en portatiles de 12 GB: la variante 128E del mismo repositorio (5,49 GiB de pesos, 66,7% en AitherBench, 55-73 tok/s en RTX 5070 Laptop) permite ejecutar el modelo en equipos de gama media para prototipado y uso personal.
- Procesamiento de contexto masivo (analisis de logs, auditoria de codigo, resumen de corpus): los 1M+ tokens verificados con 24/24 aciertos permiten pasar documentos completos en una sola peticion, con TTFT en cache de 116-218 ms.
- Adaptacion rapida por dominio con LoRAs: los adaptadores de 25-36 MiB intercambiables en caliente permiten especializar el modelo para tareas concretas (soporte, legal, codigo interno) sin recargar los 8,81 GiB de pesos base.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| AitherBench 345 tareas (23 dimensiones) | 0,7377 +/- 0,0029 | 345/345 juzgadas, tool_reach=0,9333, workflow=0,9333, routing_model=0,9333, sobre RTX 5090 |
| AitherBench contexto largo | 24/24 (100%) | Desde 36K hasta 1.016.167 tokens, 86,9-90,1 tok/s batch=1, TTFT en cache 116-218 ms |
| Vision (OCR de planos e indicadores) | 4/4 (100%) | Codificacion en caliente 118,14-126,82 ms, decodificacion 57,11-57,66 tok/s, E2E 132,93 tok/s en RTX 5090 |
| MTP v2 (blk.40) | 2,8-4,3 tok/step | 0 diferencias greedy en RTX 5090 y DGX Spark |
| MTP v1 | 168,17 tok/s codigo nuevo; 179,33 tok/s edicion JSON/codigo | Paridad greedy 18/18 hasta 16K de contexto |
| Variante 128E (12 GB) | 66,7% (228/345) en AitherBench | 55-73 tok/s en RTX 5070 Laptop |
| Variante v2.1 (referencia del mismo autor) | 0,8894 en 65 items (k=16 Eq. 4) | 128-145 tok/s en RTX 5090, 0/5 bucles con AWZEAL_LOOP_STEER=1 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; los datos anteriores son de la suite interna AitherBench del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,81 GiB de pesos en GPU (21,93 GiB de GGUF completo, con 13,11 GiB de embeddings Q5_0 en RAM del host); cache KV tq2 de 4,805 GiB para 1M de contexto; proyector de vision 580,7 MiB (Q8_0) o 855,9 MiB (F16); cabezas MTP 236,08 MiB (v2) o 252,58 MiB (v1).
- GPU recomendadas: RTX 5090 para el perfil completo con vision, MTP y 1M de contexto; DGX Spark verificado para MTP v2 sin diferencias greedy; RTX 5070 Laptop para la variante 128E.
- Cabe en GPU de consumo: si, en RTX 5090 (24 GB) con margen para KV y proyector; la variante 128E (5,49 GiB) cabe en portatiles de 12 GB.
- Opciones de despliegue: formato GGUF compatible con llama.cpp y derivados (Ollama, LM Studio); la model card menciona compatibilidad con endpoints (tag endpoints_compatible). No se especifican vLLM ni TGI en la informacion disponible.
- Latencia y throughput: 86,9-90,1 tok/s en batch=1 con contexto de 1M; 116-218 ms de TTFT en cache; 132,93 tok/s E2E con vision en RTX 5090; 168,17-179,33 tok/s con MTP v1; 55-73 tok/s en la variante 128E sobre RTX 5070 Laptop.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE (este) | 39,4B totales, ~3B activos | 1M+ tokens | 0,7377 en AitherBench 345; 24/24 en contexto largo | Apache-2.0 | Hugging Face, GGUF |
| AitherZeal-35B-v2.1-PTQ1_0-MoTE | 39,4B totales, ~3B activos | 1M+ tokens | 0,8894 en 65 items (k=16 Eq. 4); 128-145 tok/s en RTX 5090 | Apache-2.0 | Hugging Face, GGUF |
| AitherZeal-35B-Engineer-v1-Mixed | 39,4B totales, ~3B activos | No disponible | 75,42% en AitherBench 345; 56,58 tok/s en DGX Spark | Apache-2.0 | Hugging Face, GGUF |
| AitherZeal-35B-v2-128E-PTQ1_0-MoTE | 39,4B totales, ~3B activos (128 expertos plegados) | No disponible | 66,7% en AitherBench 345; 55-73 tok/s en RTX 5070 Laptop | Apache-2.0 | Hugging Face, GGUF |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales, ~3B activos | No disponible | No disponible | Apache-2.0 | Hugging Face |

La comparativa se limita a variantes de la misma familia Aitherium y al modelo base Qwen4-35B-A3B, ya que la informacion disponible no incluye datos de modelos de terceros con cuantizacion ternaria comparable.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de Qwen4-35B-A3B y entrenarse principalmente en ingles, hereda los sesgos del modelo base y del corpus de destilacion.
- Riesgo de alucinacion: no se reportan tasas de alucinacion; la cuantizacion ternaria de los expertos (1,75 bpw) puede degradar la precision en tareas de conocimiento factual frente al modelo base en precision completa.
- Limitaciones de contexto o idioma: el soporte multilingue se limita al ingles segun los metadatos del Hub; el contexto de 1M+ requiere cache KV tq2 de 4,805 GiB y puede degradar la calidad en tareas de recuperacion fina dentro de ventanas extremas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B impone sus propios terminos; conviene revisar la licencia del base antes de produccion.
- Caveats para produccion: los resultados de AitherBench son de una suite interna del autor (345 tareas deterministas) y no equivalen a benchmarks academicos estandar; la variante Orchestrator v2 obtiene 0,7377 frente a 0,8894 de la v2.1 en la metrica de 65 items, por lo que para cargas de razonamiento puro puede ser preferible la v2.1; el despliegue depende de GGUF y llama.cpp, sin soporte documentado de vLLM o TGI; la decodificacion especulativa MTP requiere cargar artefactos adicionales y su paridad sin perdida solo se ha verificado hasta 16K de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante v2.1: https://huggingface.co/Aitherium/AitherZeal-35B-v2.1-PTQ1_0-MoTE
- Variante Engineer v1 Mixed: https://huggingface.co/Aitherium/AitherZeal-35B-Engineer-v1-Mixed
- Variante 128E (12 GB): https://huggingface.co/Aitherium/AitherZeal-35B-v2-PTQ1_0-MoTE/blob/main/AitherZeal-35B-v2-128E-PTQ1_0-MoTE.gguf
- Variante WebGPU LB2 v2: https://huggingface.co/Aitherium/AitherZeal-35B-v2-LB2-v2
- Repositorio aitherkvcache (release 128E): https://github.com/Aitherium/aitherkvcache/releases/tag/aitherzeal-35b-v2-128e-ptq1-mote
- Paper referenciado en tags (arXiv:2504.11651): https://arxiv.org/abs/2504.11651
