# chengpingan/ParamMute-7B

## Resumen

ParamMute-7B es un checkpoint histórico publicado originalmente como PIP-KAG-7B, resultado del trabajo de investigación "ParamMute: Suppressing Knowledge-Critical FFNs for Faithful Retrieval-Augmented Generation", presentado en NeurIPS 2025 por autores de la Universidad de Northeastern (China), Tsinghua University y OpenBMB, entre otros. El modelo parte de Meta-Llama-3-8B-Instruct y se afina para mitigar un problema concreto de los sistemas RAG: cuando el contexto recuperado contradice el conocimiento paramétrico del modelo, este tiende a ignorar el contexto y responder con información desactualizada o incorrecta.

La innovación central es la supresión selectiva de las capas feed-forward (FFN) que contienen conocimiento crítico, de modo que el modelo dependa más del contexto recuperado que de su memoria paramétrica. Esto mejora la fidelidad a las fuentes en tareas de generación aumentada por recuperación, a costa de cierto rendimiento en conocimiento cerrado.

Este checkpoint corresponde a la primera versión del arXiv (v1) y ha sido sustituido por las versiones finales ParamMute-8B-SFT y ParamMute-8B-KTO. Se distribuye con licencia MIT, en inglés, y con un tamaño de repositorio de 0,6 GB (pesos en safetensors, probablemente en cuantización de 8 bits o similar).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3) con supresión selectiva de FFN |
| Parametros totales | 8B (etiquetado como 7B en el nombre del checkpoint) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 3-8B-Instruct, 8.192 tokens según el modelo base) |
| Tipos de cuantizacion | no disponible (repo de 0,6 GB, compatible con transformers y safetensors) |
| Idiomas soportados | inglés |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Meta-Llama-3-8B-Instruct, un transformer decoder-only con 32 capas, atención multi-cabeza con GQA y 8.192 tokens de contexto. La contribución de ParamMute consiste en identificar y suprimir (mutear) las capas feed-forward que codifican conocimiento crítico, de forma que el modelo reduzca su dependencia del conocimiento paramétrico y aumente la fidelidad al contexto recuperado en pipelines RAG.

El ajuste se realiza mediante fine-tuning supervisado (SFT) sobre datos de entrenamiento publicados en el dataset ParamMute-Training-Data, orientados a tareas de question answering con contexto contradictorio. La evaluación se realiza sobre el benchmark CoFaithfulQA, diseñado específicamente para medir la fidelidad a las fuentes frente a conflictos de conocimiento. Las versiones finales del trabajo incorporan además KTO (Kahneman-Tversky Optimization) como alternativa a SFT.

## Capacidades

- Generación de texto y respuesta a preguntas en inglés.
- Generación aumentada por recuperación (RAG) con mayor fidelidad al contexto recuperado.
- Manejo de conflictos entre conocimiento paramétrico y contexto externo.
- Razonamiento multi-turno básico heredado de Llama 3-8B-Instruct.
- Soporte de tool calling y function calling heredado del modelo base (no verificado específicamente en este checkpoint).
- Capacidades multilingües limitadas al inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Sistemas RAG sobre documentación corporativa: el modelo prioriza el contenido recuperado frente a conocimiento obsoleto del entrenamiento, reduciendo respuestas desactualizadas en bases de conocimiento que cambian con frecuencia.
- Atención al cliente con base de conocimiento dinámica: útil cuando las políticas o precios cambian y el modelo debe responder según el contexto actualizado en lugar de su memoria paramétrica.
- Asistentes sobre normativa o legislación: adecuado para dominios donde el conocimiento del modelo base está desfasado y la fidelidad a la fuente es crítica.
- Verificación de hechos en pipelines de generación: al suprimir FFNs críticas, el modelo es más propenso a citar y respetar el contexto, lo que facilita la trazabilidad de respuestas.
- Investigación en fidelidad de RAG: sirve como checkpoint de referencia para reproducir los experimentos de la primera versión del paper.
- Evaluación comparativa de métodos anti-alucinación: útil como baseline en estudios sobre conflictos conocimiento-contexto.
- Generación de resúmenes sobre documentos recuperados: reduce la contaminación con información no presente en las fuentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al paper de NeurIPS 2025 y al arXiv para los resultados completos, pero no incluye tablas numéricas en el README.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB en FP16 para los 8B parámetros; el repositorio de 0,6 GB sugiere pesos cuantizados (probablemente 8 bits), lo que reduciría el requisito a unos 8-9 GB.
- GPU recomendadas: A100 40GB, H100, L40S para producción; RTX 4090 (24 GB) o RTX 3090 para FP16.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en FP16 y en GPUs de 8-12 GB con cuantización de 8 o 4 bits (sujeto a conversión a GGUF/AWQ, no incluida en el repo).
- Opciones de despliegue: transformers (nativo), vLLM y TGI para serving; llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ParamMute-7B | 8B | 8.192 (heredado) | RAG fiel, supresión FFN | MIT | Hugging Face |
| Meta-Llama-3-8B-Instruct | 8B | 8.192 | Instrucción general | Llama 3 Community | Hugging Face |
| ParamMute-8B-SFT | 8B | no disponible | RAG fiel, versión final | MIT | Hugging Face |
| ParamMute-8B-KTO | 8B | no disponible | RAG fiel, KTO | MIT | Hugging Face |

## Limitaciones y advertencias

- Checkpoint histórico: corresponde al arXiv v1 y ha sido sustituido por ParamMute-8B-SFT y ParamMute-8B-KTO; no se recomienda para producción.
- Solo inglés: no soporta castellano ni otros idiomas.
- La supresión de FFNs puede degradar el conocimiento cerrado del modelo; su rendimiento en tareas sin contexto recuperado probablemente sea inferior al de Llama 3-8B-Instruct.
- Riesgo de alucinación persiste, especialmente cuando el contexto recuperado es irrelevante o de baja calidad.
- Licencia MIT permite uso comercial, pero el modelo base Llama 3-8B-Instruct está sujeto a la Llama 3 Community License, cuyos términos deben respetarse.
- Sin datos publicados de benchmarks en la model card; la validación requiere consultar el paper.
- Sin pipeline declarado ni métricas de throughput/latencia; despliegue en producción requiere evaluación propia.
- Repositorio con 0 descargas y 2 likes: ecosistema mínimo, sin soporte comunitario verificado.

## Enlaces

- Hugging Face: https://huggingface.co/chengpingan/ParamMute-7B
- Paper NeurIPS 2025: https://doi.org/10.52202/085713-3356
- arXiv: https://arxiv.org/abs/2502.15543
- Código y evaluación: https://github.com/OpenBMB/ParamMute
- Página del proyecto: https://passionate11.github.io/ParamMute-project-page/
- Dataset de entrenamiento: https://huggingface.co/datasets/chengpingan/ParamMute-Training-Data
- Benchmark CoFaithfulQA: https://huggingface.co/datasets/chengpingan/CoFaithfulQA
- Checkpoint SFT final: https://huggingface.co/chengpingan/ParamMute-8B-SFT
- Checkpoint KTO final: https://huggingface.co/chengpingan/ParamMute-8B-KTO
