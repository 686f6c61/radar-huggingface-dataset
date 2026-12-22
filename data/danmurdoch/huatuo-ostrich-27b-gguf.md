# DanMurdoch/Huatuo-Ostrich-27B-GGUF

## Resumen

Huatuo-Ostrich-27B-GGUF es la versión cuantizada en formato GGUF del modelo DanMurdoch/Huatuo-Ostrich-27B, un merge de tipo SLERP componente a componente entre FreedomIntelligence/HuatuoGPT-3-27B y etemiz/Ostrich-27B-261118-Qwen3.8-Abliterated. Ambos modelos padre comparten la arquitectura Qwen3.8-27B (etiquetada como qwen3_5 en los metadatos), lo que permite la fusión directa de pesos. El resultado es un especialista clínico y de salud sin censura que combina el razonamiento diagnóstico entrenado con RL de HuatuoGPT-3 con los conocimientos de ciencia básica, nutrición y herboristería de Ostrich-27B, además de una prosa más limpia y la eliminación de los mecanismos de rechazo.

El modelo tiene 27.320.697.856 parámetros (aproximadamente 27,3 mil millones) y se distribuye en múltiples cuantizaciones GGUF que van desde BF16 (~51 GB) hasta IQ4_XS (~15 GB), incluyendo un codificador de visión separado (mmproj) en F16 y Q8_0. El repositorio ocupa 177,0 GB en total y acumula 1.620 descargas desde su creación el 19 de diciembre de 2026. La licencia declarada es Apache 2.0, heredada de los repositorios originales.

Su relevancia actual radica en que ofrece una alternativa local y sin filtros de rechazo para aplicaciones médicas, científicas y de nutrición, con soporte multimodal (visión) y de contexto largo, ejecutable en GPUs de consumo de 16 a 32 GB mediante llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.8-27B (etiqueta qwen3_5); merge SLERP componente a componente |
| Parametros totales | 27.320.697.856 (~27,3 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (etiqueta long-context, sin cifra concreta) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_NL, IQ4_XS; vision encoder en F16 y Q8_0; imatrix BF16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un merge de tipo SLERP (interpolación esférica) componente a componente entre dos modelos derivados de Qwen3.8-27B: HuatuoGPT-3-27B, especializado en razonamiento diagnóstico entrenado con aprendizaje por refuerzo, y Ostrich-27B-261118-Qwen3.8-Abliterated, orientado a ciencia básica, nutrición, herboristería y prosa limpia, con los mecanismos de rechazo eliminados (abliterated). Al compartir la misma arquitectura base, la fusión de pesos es directa y no requiere adaptadores ni reconversión estructural.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni la existencia de fases de RLHF o DPO en el modelo fusionado. Las innovaciones destacables son el propio proceso de merge SLERP y la inclusión de un codificador de visión (mmproj) que habilita capacidades multimodales, además de la etiqueta mtp (multi-token prediction) en los metadatos. La cuantización se realizó con llama.cpp, incluyendo una matriz de importancia (imatrix) en BF16 para las variantes IQ.

## Capacidades

- Generación de texto conversacional y razonamiento clínico y científico.
- Conocimiento especializado en medicina, salud, nutrición, biología y ciencias básicas.
- Capacidades multimodales de visión mediante el codificador mmproj (procesamiento de imágenes).
- Razonamiento multi-paso y soporte de contexto largo (según etiquetas del modelo).
- Comportamiento sin censura (abliterated): los mecanismos de rechazo están sustancialmente reducidos.
- Soporte de etiquetas think para modos de razonamiento extendido (según las etiquetas del modelo base).
- Capacidad de predicción multi-token (mtp) según los metadatos.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (no se especifican idiomas).

## Casos de uso

- Asistente clínico de apoyo a la decisión: el modelo puede generar hipótesis diagnósticas y explicaciones razonadas sobre casos clínicos gracias a su entrenamiento con RL en razonamiento diagnóstico, útil como herramienta de segunda opinión para profesionales sanitarios.
- Consultas de nutrición y dietética: responde preguntas sobre composición de alimentos, dietas y suplementos combinando el conocimiento de nutrición y herboristería de Ostrich-27B con el rigor clínico de HuatuoGPT-3.
- Análisis de imágenes médicas o científicas: el codificador de visión (mmproj) permite describir y razonar sobre figuras, gráficas o imágenes de laboratorio en un flujo multimodal local.
- Investigación biomédica asistida: con contexto largo puede procesar resúmenes de PubMed y responder preguntas de tipo PubMedQA, tarea en la que el modelo supera a ambos padres (81,5% de precisión).
- Educación y divulgación científica: genera explicaciones detalladas de biología y ciencias básicas (93,4% en MMLU-Pro Biology), adecuado para materiales didácticos.
- Despliegue local en entornos con requisitos de privacidad: al ejecutarse con llama.cpp en GPUs de consumo (16-32 GB), permite procesar datos de salud sensibles sin enviarlos a servicios en la nube.
- Experimentación con modelos sin censura: para investigadores que estudian el comportamiento de modelos abliterated y la eliminación de rechazos en dominios sensibles.

## Benchmarks y rendimiento

| Dataset | Muestra | HuatuoGPT-3-27B | Ostrich-27B-Abliterated | Huatuo-Ostrich-27B-SLERP |
|---|---:|---:|---:|---:|
| MMLU-Pro health | 818 | 80,9% | 76,6% | 79,8% |
| MMLU-Pro biology | 717 | 92,8% | 91,6% | 93,4% |
| MMLU-Pro overall | 1.535 | 86,5% | 83,7% | 86,2% |
| PubMedQA accuracy | 1.000 | 80,0% | 79,8% | 81,5% |
| PubMedQA macro F1 | 1.000 | 64,8% | 57,6% | 63,0% |
| TruthfulQA multiple_choice | 817 | 86,1% | 56,2% | 77,1% |

El merge supera a ambos modelos padre en PubMedQA accuracy (+1,5 y +1,7 puntos) y en MMLU-Pro Biology (+0,6 y +1,8 puntos), retiene el 99,7% del MMLU-Pro overall de HuatuoGPT-3-27B y recupera 20,9 puntos en TruthfulQA respecto a Ostrich-27B, manteniendo la eliminación de rechazos. Los benchmarks se evaluaron con EvalScope.

## Requisitos de hardware

- VRAM estimada según cuantización: IQ4_XS ~15 GB, IQ4_NL ~16 GB, Q4_K_M ~17 GB, Q5_K_M ~19 GB, Q6_K ~21 GB, Q8_0 ~28 GB, BF16 ~51 GB. El codificador de visión añade ~601 MB (Q8_0) o ~885 MB (F16).
- GPUs recomendadas: RTX 4090 (24 GB) para Q4_K_M con contexto amplio o Q5_K_M; GPUs de 32 GB o más para Q6_K; A100/H100 para Q8_0 o BF16.
- Cabe en GPU de consumo: sí, desde 16 GB con IQ4_XS; 24 GB es el punto dulce para Q4_K_M/Q5_K_M.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), y servidores compatibles con GGUF como Ollama o LM Studio; el modelo base en safetensors puede servirse con vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huatuo-Ostrich-27B (merge) | 27,3B | No disponible (long-context) | PubMedQA 81,5%; MMLU-Pro 86,2% | Apache 2.0 | GGUF + safetensors |
| HuatuoGPT-3-27B | ~27B (base Qwen3.8) | No disponible | PubMedQA 80,0%; MMLU-Pro 86,5% | Apache 2.0 | Hugging Face |
| Ostrich-27B-261118-Abliterated | ~27B (base Qwen3.8) | No disponible | PubMedQA 79,8%; MMLU-Pro 83,7% | Apache 2.0 | Hugging Face |

El merge se sitúa entre ambos padres en MMLU-Pro overall, pero los supera en PubMedQA y biología, con la ventaja adicional de combinar la eliminación de rechazos de Ostrich con el razonamiento clínico de HuatuoGPT-3.

## Limitaciones y advertencias

- Los mecanismos de rechazo están sustancialmente reducidos (abliterated); el modelo puede no respetar los límites de seguridad convencionales y generar contenido sensible sin advertencias.
- Riesgo de alucinación: como cualquier LLM, puede producir afirmaciones médicas incorrectas con alta confianza; no debe usarse como sustituto de diagnóstico profesional.
- En dominios de salud y medicina, los errores pueden tener consecuencias graves; se requiere revisión humana de todas las salidas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no especificados; el rendimiento multilingüe no está documentado.
- Longitud de contexto: etiquetada como long-context pero sin cifra concreta verificable.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor declara que el usuario es responsable de cumplir tanto las leyes aplicables como las licencias de los modelos base originales.
- El modelo está destinado a experimentación y uso local según el descargo del autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/DanMurdoch/Huatuo-Ostrich-27B-GGUF
- Modelo base (safetensors): https://huggingface.co/DanMurdoch/Huatuo-Ostrich-27B
- HuatuoGPT-3-27B: https://huggingface.co/FreedomIntelligence/HuatuoGPT-3-27B
- Ostrich-27B-261118-Qwen3.8-Abliterated: https://huggingface.co/etemiz/Ostrich-27B-261118-Qwen3.8-Abliterated
- Qwen Team: https://huggingface.co/Qwen
- llama.cpp: https://github.com/ggml-org/llama.cpp
- mergekit: https://github.com/arcee-ai/mergekit
- EvalScope: https://evalscope.readthedocs.io/en/latest/index.html
- PubMedQA (EvalScope): https://evalscope.readthedocs.io/en/latest/benchmarks/pubmedqa.html
- MMLU-Pro (EvalScope): https://evalscope.readthedocs.io/en/latest/benchmarks/mmlu_pro.html
