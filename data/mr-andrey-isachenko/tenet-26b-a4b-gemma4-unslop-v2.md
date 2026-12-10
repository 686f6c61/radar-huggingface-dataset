# mr-andrey-isachenko/Tenet-26B-A4B-Gemma4-Unslop-v2

## Resumen

Tenet-26B-A4B-Gemma4-Unslop-v2 es un ajuste fino (fine-tune) del modelo google/gemma-4-26B-A4B-it, desarrollado por un laboratorio de investigación independiente de una sola persona bajo el alias mr-andrey-isachenko (Tenet Lab). El modelo parte de la arquitectura Gemma 4 en configuración MoE (mixture of experts) con 25.805.936.206 parámetros totales y 4B parámetros activos, e incorpora un proceso de "cirugía" denominado Lancet que elimina la dirección de rechazo (de-refusal) mediante proyección bi-direccional con preservación de norma, seguido de un entrenamiento GRPO con compuertas (gated unslop GRPO) para reducir respuestas evasivas y verbosidad excesiva.

El resultado se exporta como checkpoint FP8 (E4M3) listo para proveedores, sin código personalizado, sin trust_remote_code y sin auto_map, de modo que se puede desplegar directamente en vLLM, proveedores de OpenRouter, GGUF y MLX. La relevancia actual radica en que ofrece un modelo multimodal (image-text-to-text) de 26B con capacidades agénticas, tool-use y coding, con licencia Apache 2.0, pensado para entornos de producción donde se necesita un comportamiento menos restrictivo y más directo que el del modelo base.

El modelo se publica con fecha de creación en noviembre de 2026 y actualización en diciembre de 2026, acumula 2450 descargas y un tamaño de repositorio de 154,9 GB. Los idiomas declarados en la model card son inglés, chino y ruso.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4), multimodal image-text-to-text |
| Parametros totales | 25.805.936.206 |
| Parametros activos | 4B (configuración A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) nativo; GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) en repo companion; MLX-4bit (Strata-MLX mixed-precision) |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (FP8 E4M3); GGUF y MLX en repositorios companion |

## Arquitectura y entrenamiento

El modelo se basa en google/gemma-4-26B-A4B-it, un transformer con arquitectura de mezcla de expertos (MoE) que activa aproximadamente 4B parámetros de los 25,8B totales, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño. Conserva la torre de visión del modelo base, ya que la pipeline declarada es image-text-to-text además de text-generation.

El entrenamiento se estructura en dos fases principales. Primero, el motor Lancet aplica una cirugía de subespacio con preservación de norma y proyección bi-direccional: la dirección de rechazo se identifica tanto en la entrada (residual stream) como en la salida (unembedding), lo que según el autor evita la ablación ingenua y preserva la ortogonalidad del subespacio. Después, se finaliza con GRPO con compuertas (gated unslop GRPO) sobre datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset. El autor advierte que los cuantizadores uniformes genéricos comprimen las compuertas del router MoE de forma uniforme y degradan la ortogonalidad del subespacio Lancet, por lo que recomienda usar los GGUF oficiales protegidos por CKA.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento matemático (resultados declarados en MATH-500 y GSM8K).
- Capacidades de coding y uso de herramientas (tool-use, function calling), según los tags del modelo.
- Comportamiento agéntico y razonamiento multi-paso (tag agentic).
- Procesamiento de imagen y texto (image-text-to-text) gracias a la torre de visión heredada de Gemma 4.
- Multilingüe en inglés, chino y ruso.
- Comportamiento "deslop": respuestas menos evasivas y menos verbosas que el modelo base tras el GRPO con compuertas.
- Compatibilidad directa con vLLM, OpenRouter, llama.cpp, Ollama, LM Studio y MLX.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto amplio y un comportamiento menos evasivo, adecuado para flujos donde el modelo base tiende a rechazar o diluir respuestas.
- Generación de código en producción: los tags de coding y tool-use permiten integrarlo en pipelines de CI/CD para autocompletado, revisión de parches y generación de tests con llamadas a herramientas.
- Agentes autónomos multi-paso: la combinación de tool calling y razonamiento agéntico permite construir agentes que consulten APIs, ejecuten SQL y encadenen acciones; el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento específico en consultas SQL de incidentes.
- Asistencia matemática y análisis cuantitativo: con un 87% declarado en MATH-500, es utilizable para resolución de problemas matemáticos y explicación de pasos intermedios.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede extraer información de capturas, formularios o diagramas y combinarla con texto en un mismo flujo.
- Despliegue en hardware de consumo: gracias a los GGUF oficiales (Q4_K_M, IQ4_XS) y a los pesos MLX-4bit, puede ejecutarse en equipos con VRAM limitada o en Apple Silicon con memoria unificada.
- Moderación y reescritura de contenido: el proceso de de-refusal permite usarlo en tareas de reescritura o análisis de contenido sensible donde el modelo base rechazaría la petición, siempre con las salvaguardas adecuadas.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, fuente Tenet OpenEvals con vLLM):

| Benchmark | Métrica | Valor |
|---|---|---|
| IFEval | Prompt-level strict accuracy | 0,879852 |
| IFEval | Instruction-level strict accuracy | 0,913669 |
| MATH-500 | Accuracy | 0,87 |
| GSM8K | Strict match | 0,432904 |
| GSM8K | Accuracy | 0,463988 |
| GSM8K | Flexible extract | 0,463988 |
| GPQA Diamond | Accuracy | 0,323232 |
| GPQA Diamond | Zero-shot accuracy | 0,323232 |
| MMLU-Pro | Accuracy | 0,246032 |

No se han publicado en la información disponible resultados comparativos con otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada: en FP8 (E4M3), el checkpoint de 25,8B parámetros ocupa aproximadamente 26 GB, por lo que requiere al menos 32 GB de VRAM para inferencia con margen de caché KV.
- GGUF Q4_K_M: el repo companion ofrece cuantizaciones que reducen el peso a un rango aproximado de 14-16 GB, apto para GPUs de 16-24 GB.
- GGUF IQ4_XS: cuantización más agresiva, orientada a equipos con menos VRAM.
- MLX-4bit: pesos para Apple Silicon con memoria unificada y LM Studio.
- GPU recomendadas: A100 40/80 GB, H100 para FP8 nativo; RTX 4090 (24 GB) para cuantizaciones Q4/Q5; GPUs de 16 GB con IQ4_XS.
- Cabe en GPU de consumo: sí, mediante los GGUF oficiales y MLX-4bit; no en FP8 con menos de 32 GB.
- Opciones de despliegue: vLLM (recomendado, compatible con FP8), llama.cpp, Ollama (`ollama run hf.co/...:Q4_K_M`), LM Studio, MLX y proveedores de OpenRouter.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Tenet-26B-A4B-Gemma4-Unslop-v2 | 25,8B | 4B | no disponible | Apache 2.0 | safetensors FP8, GGUF, MLX |
| google/gemma-4-26B-A4B-it (base) | 25,8B | 4B | no disponible | Gemma (términos propios) | safetensors |
| Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4 | 16B | 3B | no disponible | no disponible | GGUF (9,7 GiB) |
| Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4 | 14B | 4B | no disponible | no disponible | GGUF (9,7 GiB) |

La comparativa con el modelo base es la más directa: mismo tamaño y arquitectura, pero el fine-tune añade de-refusal, reducción de verbosidad y exportación FP8 lista para proveedores. Frente a las variantes compactas de la propia familia Tenet, este modelo es el de mayor tamaño y el único con torre de visión y FP8 nativo en esta ficha.

## Limitaciones y advertencias

- El proceso de de-refusal (Lancet) elimina deliberadamente la dirección de rechazo del modelo base; esto puede aumentar el riesgo de generar contenido que el modelo original rechazaría, y exige salvaguardas externas en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad en la información disponible.
- El rendimiento en GSM8K es bajo (46,4% de accuracy) en comparación con MATH-500 (87%), lo que sugiere inconsistencias en razonamiento aritmético simple.
- MMLU-Pro (24,6%) y GPQA Diamond (32,3%) son resultados bajos para un modelo de 26B, lo que indica limitaciones en conocimiento general y razonamiento científico.
- Los benchmarks están declarados por el autor y marcados como no verificados; deben tomarse con cautela.
- Los cuantizadores uniformes genéricos degradan las compuertas del router MoE y la ortogonalidad del subespacio Lancet; se recomienda usar exclusivamente los GGUF oficiales protegidos por CKA.
- Idiomas limitados a inglés, chino y ruso; no se declara soporte de castellano.
- La longitud de contexto no está disponible en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 puede arrastrar términos adicionales de Google que conviene revisar.
- Modelo mantenido por un laboratorio unipersonal; el soporte y la longevidad del proyecto no están garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A4B-Gemma4-Unslop-v2
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-GGUF
- Pesos MLX-4bit: https://huggingface.co/mr-andrey-isachenko/Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-MLX-4bit
- GitHub del proyecto: https://github.com/mrAndreyIsachenko/tenet-lab
- Web del proyecto: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- PyPI: https://pypi.org/project/tenet-lab/
- Space de auditoría FP8: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Colección Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI: https://doi.org/10.5281/zenodo.24845085
