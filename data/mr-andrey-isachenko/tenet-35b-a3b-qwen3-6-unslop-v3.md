# mr-andrey-isachenko/Tenet-35B-A3B-Qwen3.6-Unslop-v3

## Resumen

Tenet-35B-A3B-Qwen3.6-Unslop-v3 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.6-35B-A3B, desarrollado por un laboratorio de investigación independiente de una sola persona (mr-andrey-isachenko) bajo el paraguas del proyecto Tenet. El modelo aplica lo que el autor denomina "cirugía Lancet": una técnica de modificación de subespacios con preservación de norma y doble proyección (entrada y salida) orientada a eliminar comportamientos de rechazo (de-refusal) y a reducir el "slop" o relleno verboso en las respuestas, finalizando con un proceso de GRPO con compuertas (gated unslop GRPO). Se distribuye como checkpoint FP8 (E4M3) listo para proveedores de inferencia.

Arquitectónicamente es un transformer de mezcla de expertos (MoE) con 35.951.822.704 parámetros totales y 3B de parámetros activos (según la nomenclatura A3B del nombre), heredado de la familia Qwen3.6. El modelo está pensado para despliegues agénticos con tool calling, generación de código y razonamiento multi-paso, e incorpora soporte de decodificación especulativa (MTP) y compatibilidad con vLLM, OpenRouter, GGUF y MLX.

Su relevancia actual radica en que ofrece un checkpoint "listo para producción" sin código personalizado ni `trust_remote_code`, con licencia Apache 2.0, lo que facilita su integración en pipelines existentes. El repositorio pesa 116,8 GB y acumula 2.824 descargas en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), familia Qwen3.6 |
| Parametros totales | 35.951.822.704 |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) oficial; GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) en repo companion; MLX-4bit en repo companion |
| Idiomas soportados | en, zh, ru (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF y MLX en repositorios companion |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un transformer MoE con 35.951.822.704 parámetros totales y aproximadamente 3B activos por token. Sobre esa base, el autor aplica la "Lancet surgery engine", descrita como una cirugía de subespacios con preservación de norma y doble proyección: la dirección de rechazo se identifica tanto en la proyección de entrada (residual stream) como en la de salida (unembedding), y se modifica de forma quirúrgica en lugar de mediante abliteración ingenua. El proceso se finaliza con un GRPO con compuertas (gated unslop GRPO) orientado a reducir verbosidad y relleno.

El entrenamiento utiliza tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. El autor indica que todos los checkpoints y la escalera CKA-GGUF se calibran y evalúan sobre el conjunto completo de vLLM OpenEvals (3.566 prompts). El checkpoint se exporta en FP8 (E4M3) sin código personalizado, sin `auto_map` y sin necesidad de `trust_remote_code`. Incorpora soporte de decodificación especulativa mediante MTP (multi-token prediction).

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento matemático (GSM8K, MATH-500) y de conocimiento general (MMLU-Pro, GPQA Diamond).
- Generación de código y tareas de coding agéntico.
- Tool calling y function calling (etiquetas del modelo: tool-use, agentic).
- Razonamiento multi-paso y flujos agénticos.
- Capacidades multimodales de entrada imagen-texto (pipeline image-text-to-text).
- Modo de razonamiento con etiquetas think (según la nomenclatura terse-think del ecosistema Tenet).
- Soporte multilingüe en inglés, chino y ruso.
- Decodificación especulativa vía MTP para acelerar la inferencia.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar sistemas internos (pedidos, estado de cuenta) y mantener un tono conciso gracias al entrenamiento de reducción de "slop".
- Generación de código en producción: su soporte de tool calling y su naturaleza agéntica permiten integrarlo en pipelines de CI/CD para autocompletar, revisar o generar tests, con cuantización FP8 para servir en vLLM.
- Agentes autónomos de resolución de incidencias: el dataset Tenet-Incident-SQL-RLVR sugiere especialización en consultas SQL ante incidentes; puede usarse como agente que diagnostica y propone consultas correctivas.
- Asistente de análisis de documentos con imagen: al aceptar entrada imagen-texto, puede extraer información de capturas, diagramas o formularios y razonar sobre ellos.
- Razonamiento matemático asistido: con un 94,4% en GSM8K y 82,4% en MATH-500, es adecuado para tutores o verificadores de cálculos en entornos educativos o financieros.
- Despliegue en hardware de consumo: gracias a los cuantizados GGUF oficiales (Q4_K_M, Q5_K_M) y MLX-4bit, puede ejecutarse en estaciones de trabajo con GPU consumer o en Apple Silicon para prototipado local.
- Backend de proveedor de inferencia: el checkpoint FP8 está pensado para integrarse directamente en OpenRouter y vLLM sin código adicional.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals sobre vLLM; no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,828096 |
| IFEval | Instruction-level Strict Accuracy | 0,882494 |
| MATH-500 | Accuracy | 0,824 |
| GSM8K | Strict Match | 0,943897 |
| GSM8K | Accuracy | 0,943139 |
| GSM8K | Flexible Extract | 0,943139 |
| GPQA Diamond | Accuracy | 0,434343 |
| MMLU-Pro | Accuracy | 0,746032 |

No se han publicado en la información disponible resultados comparativos con otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint oficial en FP8 (E4M3) requiere aproximadamente 36 GB solo para pesos, más overhead de KV cache; en la práctica, unos 40-48 GB para contextos moderados.
- Cuantizados GGUF: IQ4_XS y Q4_K_M reducen el peso a aproximadamente 18-20 GB; Q5_K_M a unos 24 GB; Q6_K a unos 28 GB; Q8_0 a unos 36 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para FP8; RTX 4090 (24 GB) viable con Q4_K_M o Q5_K_M; RTX 3090 (24 GB) similar.
- Cabe en GPU consumer: sí, con cuantizados Q4/Q5 en GPUs de 24 GB; también en Apple Silicon mediante MLX-4bit.
- Opciones de despliegue: vLLM (recomendado, soporta FP8 y MTP), llama.cpp, Ollama, LM Studio, MLX, OpenRouter.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-35B-A3B-Qwen3.6-Unslop-v3 | 35,95B | ~3B | no disponible | Apache 2.0 | Hugging Face, GGUF, MLX, OpenRouter |
| Qwen/Qwen3.6-35B-A3B (base) | 35,95B | ~3B | no disponible | Apache 2.0 | Hugging Face |
| Alternativas MoE de ~30-40B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de resultados de benchmarks de modelos comparables para establecer una comparación de rendimiento cuantitativa.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (campo `verified: false`).
- El proceso de de-refusal ("abliteration quirúrgica") puede reducir la eficacia de las salvaguardas del modelo base; el autor no documenta en la información disponible una evaluación de seguridad posterior.
- Riesgo de alucinación inherente a los modelos de lenguaje; el modo "terse-think" puede reducir la verbosidad pero no elimina errores factuales.
- Idiomas soportados oficialmente limitados a inglés, chino y ruso; el rendimiento en castellano no está documentado.
- Longitud de contexto no especificada en la información disponible; conviene verificarla antes de desplegar en casos de contexto largo.
- Los cuantizados automáticos de terceros pueden degradar la ortogonalidad de los subespacios de Lancet; el autor recomienda usar exclusivamente los GGUF oficiales con protección CKA.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3.6 conviene revisar los términos del modelo base.
- Proyecto mantenido por una sola persona; riesgo de soporte y mantenimiento limitado a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-35B-A3B-Qwen3.6-Unslop-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio GGUF: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF
- Repositorio MLX-4bit: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-MLX-4bit
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Space de auditoría FP8: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Colección Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- PyPI: https://pypi.org/project/tenet-lab/
- Sitio web: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI: https://doi.org/10.5281/zenodo.24705758
