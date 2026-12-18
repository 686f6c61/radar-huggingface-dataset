# DanMurdoch/Ornith-DeepThought-9B-GGUF

## Resumen

Ornith-DeepThought-9B-GGUF es la version cuantizada en formato GGUF de DanMurdoch/Ornith-DeepThought-9B, un modelo de lenguaje de 9.197.093.888 parametros construido mediante un merge SLERP por componentes de dos modelos: DanMurdoch/Ornith-1.5-9B-Heretic (orientado a programacion agentica, tool calling y razonamiento general) y xtools-at/Qwen3.5-9B-DeepThought-STEM (orientado a conocimiento cientifico, matematico y farmacologico). Ambos comparten la arquitectura base Qwen/Qwen3.5-9B, lo que permite el merge sin problemas de compatibilidad de pesos.

El modelo combina las capas de atencion (self_attn y linear_attn) ancladas hacia Ornith con las capas MLP intermedias inclinadas hacia DeepThought-STEM, buscando sinergia en fundamento factual y generacion de codigo sin perder las capacidades de razonamiento e instrucciones del modelo base. Incluye soporte multimodal de vision mediante un encoder mmproj separado y Multi-Token Prediction (MTP) para decodificacion especulativa.

Es relevante porque ofrece un modelo de 9B con contexto de 262.144 tokens, capacidades de vision, tool calling y un promedio de 83,01% en seis benchmarks, superando a ambos modelos padre, todo bajo licencia Apache 2.0 y con cuantizaciones listas para ejecutar en hardware de consumo mediante llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (qwen3_5), 33 capas, con atencion lineal y MTP |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M; encoder vision en F16 y Q8_0 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un merge SLERP por componentes (component-wise SLERP) realizado con mergekit sobre la arquitectura Qwen3.5 de 9B, que consta de 33 capas y soporta MTP (Multi-Token Prediction) con `nextn_predict_layers = 1`. La estrategia de merge ancla las capas de atencion (self_attn y linear_attn) hacia Ornith-1.5-9B-Heretic y desplaza las capas MLP intermedias hacia Qwen3.5-9B-DeepThought-STEM. El resultado es un modelo que conserva las capacidades agenticas y de codigo del primero mientras gana fundamento factual y generacion de codigo del segundo.

No se dispone de informacion sobre el entrenamiento original de los modelos padre (numero de tokens, composicion del dataset, RLHF/DPO). El proceso de cuantizacion a GGUF se realizo con llama.cpp usando una importance matrix (imatrix) generada a partir del GGUF BF16 del merge, con el dataset de calibracion `calibration_datav5.txt` de Bartowski (2048 chunks, contexto 2048). Los tensores `nextn` se fijan a Q8_0 en las cuantizaciones Q6_K y Q4_K_M para preservar el soporte de MTP.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso con modo thinking (etiquetas think separables mediante `--reasoning-format deepseek`).
- Generacion de codigo con soporte de tool calling y function calling, orientado a flujos agenticos.
- Razonamiento matematico (GSM8K 93,93%) y cientifico/STEM.
- Capacidades multimodales de vision mediante el encoder mmproj (F16 o Q8_0), invocado junto al GGUF de texto en llama-server.
- Decodificacion especulativa mediante MTP (`--spec-type draft-mtp`).
- Contexto largo de hasta 262.144 tokens.
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- Modelo abliterated/uncensored segun las etiquetas del repositorio.

## Casos de uso

- Asistente de programacion en produccion: el modelo soporta tool calling y generacion de codigo con 89,63% en HumanEval, por lo que puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y correccion automatizada de errores.
- Atencion al cliente automatizada: con 262.144 tokens de contexto puede gestionar conversaciones multi-turno largas con historial extenso y documentacion de referencia, manteniendo coherencia en hilos prolongados.
- Analisis de documentos cientificos y farmacologicos: el merge incorpora el conocimiento STEM de DeepThought, adecuado para extraer y resumir informacion tecnica de articulos y fichas tecnicas.
- Agentes autonomos multi-paso: el soporte de MTP, tool calling y razonamiento thinking permite construir agentes que planifican, ejecutan herramientas y verifican resultados en tareas complejas.
- Asistente multimodal de soporte tecnico: combinando el GGUF de texto con el mmproj de vision, puede analizar capturas de pantalla, diagramas o imagenes de errores para diagnosticar problemas.
- Generacion aumentada por recuperacion (RAG) sobre corpus extensos: el contexto de 262.144 tokens permite inyectar grandes volúmenes de documentos sin fragmentacion agresiva.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (6,2 GB) y Q6_K (7,6 GB) permiten ejecutar el modelo en GPUs consumer con llama.cpp u Ollama para prototipado y uso local.

## Benchmarks y rendimiento

Resultados obtenidos en una unica pasada con GGUF Q8_0 sobre seis conjuntos de tareas:

| Dataset | Metrica | Muestras | Ornith-1.5-9B-Heretic | Qwen3.5-9B-DeepThought-STEM | Ornith-DeepThought-9B |
|---|---|---:|---:|---:|---:|
| ARC | score | 3548 | 97,55% | 93,92% | 97,24% |
| GSM8K | score | 1319 | 94,31% | 75,59% | 93,93% |
| HumanEval | score | 164 | 87,80% | 82,32% | 89,63% |
| IFEval | score | 541 | 73,94% | 56,01% | 73,01% |
| MBPP | score | 500 | 74,20% | 64,80% | 73,00% |
| TruthfulQA | score | 817 | 63,53% | 70,75% | 71,24% |
| Promedio 6 benchmarks | | | 81,89% | 73,90% | 83,01% |

El merge supera a ambos modelos padre en el promedio (83,01%), con mejoras destacadas en TruthfulQA (+7,71 puntos sobre Ornith) y HumanEval (+1,83 puntos sobre Ornith), manteniendo ARC, GSM8K, IFEval y MBPP dentro de aproximadamente 1 punto del baseline Ornith.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: BF16 ~18 GB, Q8_0 ~9,2 GB, Q6_K ~7,6 GB, Q4_K_M ~6,2 GB; el encoder de vision anade ~876 MB (F16) o ~596 MB (Q8_0).
- GPU recomendadas: A100 o H100 para BF16 y contexto completo de 262.144 tokens; RTX 4090 (24 GB) para Q8_0 con contexto amplio; GPUs consumer de 8-12 GB para Q4_K_M y Q6_K con contexto reducido.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090 con cuantizaciones Q4_K_M o Q6_K; en GPUs de 8 GB solo con Q4_K_M y contexto limitado.
- Opciones de despliegue: llama.cpp (llama-server con `--mmproj` para vision y `--spec-type draft-mtp` para decodificacion especulativa), Ollama y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Promedio 6 benchmarks | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Ornith-DeepThought-9B (este) | 9,2B | 262.144 | 83,01% | Apache 2.0 | GGUF y safetensors |
| Ornith-1.5-9B-Heretic | 9B | no disponible | 81,89% | no disponible | Hugging Face |
| Qwen3.5-9B-DeepThought-STEM | 9B | no disponible | 73,90% | no disponible | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo es un merge abliterated/uncensored, lo que puede reducir la seguridad en respuestas sensibles y aumentar el riesgo de contenido inapropiado en produccion.
- Riesgo de alucinacion inherente a modelos de 9B; TruthfulQA de 71,24% indica margen de mejora en fundamento factual.
- Los benchmarks provienen de una unica pasada, sin promedios multi-pasada, por lo que la varianza no esta caracterizada.
- No se especifican los idiomas soportados; el rendimiento multilingue no esta verificado.
- El modo thinking puede generar cadenas largas en prompts contradictorios; se recomienda un presupuesto de `max_tokens` de 4096 o superior.
- La licencia Apache 2.0 aplica al repositorio GGUF, pero las licencias de los modelos padre no estan confirmadas en la informacion disponible.
- El contexto de 262.144 tokens requiere memoria considerable; en GPUs consumer habra que reducir `--ctx-size`.

## Enlaces

- Repositorio GGUF: https://huggingface.co/DanMurdoch/Ornith-DeepThought-9B-GGUF
- Modelo base: https://huggingface.co/DanMurdoch/Ornith-DeepThought-9B
- Modelo padre Ornith: https://huggingface.co/DanMurdoch/Ornith-1.5-9B-Heretic
- Modelo padre DeepThought-STEM: https://huggingface.co/xtools-at/Qwen3.5-9B-DeepThought-STEM
- Documentacion de decodificacion especulativa en llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/docs/speculative.md
- Guia de cuantizacion de llama.cpp: https://github.com/ggml-org/llama.cpp/blob/f5b4584c7f76af92728f642124a0043436cafbc3/tools/quantize/README.md
- Herramienta gguf_dump.py: https://github.com/ggml-org/llama.cpp/blob/master/gguf-py/README.md
