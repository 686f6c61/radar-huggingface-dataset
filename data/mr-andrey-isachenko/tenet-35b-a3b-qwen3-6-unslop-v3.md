# mr-andrey-isachenko/Tenet-35B-A3B-Qwen3.6-Unslop-v3

## Resumen

Tenet-35B-A3B-Qwen3.6-Unslop-v3 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.6-35B-A3B realizado por el desarrollador independiente mr-andrey-isachenko dentro del proyecto Tenet. El trabajo se centra en lo que el autor denomina "de-refusal y de-slop quirurgico" mediante su motor Lancet, es decir, la reduccion de rechazos excesivos y de respuestas genericas o de relleno, finalizado con un proceso de GRPO (optimizacion por politica proximal con recompensa) orientado a reducir el "slop" y exportado como checkpoint FP8 (E4M3) listo para proveedores de inferencia.

El modelo es un MoE (mezcla de expertos) de arquitectura Qwen3.5-MoE con 35.951.822.704 parametros totales y aproximadamente 3B parametros activos por token, segun la nomenclatura A3B. Esta pensado para cargas de trabajo agenticas: uso de herramientas, generacion de codigo, razonamiento multi-paso y conversacion, con soporte declarado de decodificacion especulativa mediante MTP (multi-token prediction).

Su relevancia actual radica en que ofrece un checkpoint listo para produccion (sin `trust_remote_code` ni `auto_map`) que se integra directamente en vLLM, proveedores de OpenRouter, GGUF y MLX, con licencia Apache-2.0 y pesos en safetensors/FP8. El repo ocupa 116,8 GB y acumula 3002 descargas en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3.5-MoE, `qwen3_5_moe`) |
| Parametros totales | 35.951.822.704 |
| Parametros activos | Aproximadamente 3B (nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) en el checkpoint publicado; el autor menciona exportacion a GGUF y MLX |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP8 E4M3) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un transformer con mezcla de expertos de 35,9B parametros totales y unos 3B activos por token. Sobre esa base, el autor aplica su motor Lancet para el trabajo de de-refusal y de-slop, seguido de un proceso de GRPO con compuertas (gated unslop GRPO) que ajusta el comportamiento del modelo hacia respuestas mas directas y menos genericas. El pipeline incluye tambien soporte de decodificacion especulativa mediante MTP (multi-token prediction), lo que permite acelerar la generacion en servidores compatibles.

El autor referencia tres datasets propios en la model card: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere un entrenamiento orientado a contraste de anclas, evaluacion de "slop" y tareas de tipo SQL/incidente. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion detallada del dataset. El checkpoint final se exporta en FP8 (E4M3) sin codigo personalizado, sin `trust_remote_code` y sin `auto_map`, de modo que se puede cargar directamente en vLLM y en proveedores de OpenRouter.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento matematico: obtiene 0,824 en MATH-500 y 0,943 en GSM8K (strict match) segun el autor.
- Generacion de codigo: el modelo esta etiquetado como `coding` y `agentic`.
- Uso de herramientas (tool calling / function calling): etiquetado explicitamente como `tool-use`.
- Razonamiento agentico multi-paso: etiquetado como `agentic`.
- Instrucciones complejas: 0,828 de precision estricta a nivel de prompt y 0,882 a nivel de instruccion en IFEval.
- Capacidades multilingues en ingles, chino y ruso.
- Soporte de decodificacion especulativa mediante MTP.
- Capacidad de vision declarada por el pipeline `image-text-to-text` en los tags del repo, aunque la model card no detalla su alcance.
- Modo de razonamiento con etiquetas think (mencionado en la model card como parte del comportamiento del modelo base).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto amplio y un comportamiento menos propenso a rechazos innecesarios, lo que reduce friccion en consultas legitimas.
- Generacion de codigo en produccion: al soportar tool calling y estar etiquetado como `coding`, puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar parches.
- Agentes autonomos con uso de herramientas: su etiqueta `agentic` y el soporte de function calling lo hacen adecuado para orquestar llamadas a APIs y razonamiento multi-paso.
- Analisis de incidentes y consultas SQL: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento especifico para tareas de diagnostico y generacion de SQL en contextos de incidentes.
- Asistentes de investigacion matematica: con 0,824 en MATH-500 y 0,943 en GSM8K, es util para resolver problemas paso a paso y verificar calculos.
- Despliegue en proveedores de inferencia: al exportarse en FP8 E4M3 sin codigo personalizado, se puede servir directamente en vLLM u OpenRouter con latencia reducida gracias a MTP.
- Evaluacion de calidad de instrucciones: su rendimiento en IFEval (0,828 prompt-level) lo hace util para tareas que exigen seguir formatos y restricciones estrictas.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en Tenet OpenEvals con vLLM:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,828096 |
| IFEval | Instruction-level Strict Accuracy | 0,882494 |
| MATH-500 | Accuracy | 0,824 |
| GSM8K | Strict Match | 0,943897 |
| GSM8K | Accuracy | 0,943139 |
| GSM8K | Flexible Extract | 0,943139 |
| GPQA Diamond | Accuracy | 0,434343 |
| GPQA Diamond | Zero-shot Accuracy | 0,434343 |
| MMLU-Pro | Accuracy | 0,746032 |

No se han publicado en la informacion disponible resultados de HumanEval ni de otros benchmarks de codigo.

## Requisitos de hardware

- VRAM estimada: el checkpoint FP8 (E4M3) de 35,9B parametros requiere aproximadamente 36 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se necesitan del orden de 48-80 GB para inferencia comoda.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200 o multiples GPU de 24-48 GB en tensor parallel.
- Cabe en consumer GPU: no en una sola GPU de 24 GB en FP8; seria necesario cuantizar a GGUF (Q4/Q5) o usar configuraciones multi-GPU.
- Opciones de despliegue: vLLM (soporte nativo declarado), proveedores de OpenRouter, GGUF (llama.cpp/Ollama) y MLX.
- Latencia y throughput: no disponibles; el soporte de MTP (decodificacion especulativa) deberia mejorar el throughput en vLLM, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-35B-A3B-Qwen3.6-Unslop-v3 | 35,9B | ~3B | no disponible | Apache-2.0 | Hugging Face, FP8, GGUF, MLX |
| Qwen/Qwen3.6-35B-A3B (base) | 35,9B | ~3B | no disponible | Apache-2.0 | Hugging Face |
| Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF | 16B | ~3B | no disponible | no disponible | Hugging Face (GGUF) |
| Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF | 14B | ~4B | no disponible | no disponible | Hugging Face (GGUF) |

La comparativa directa con el modelo base Qwen3.6-35B-A3B es la mas relevante: este fine-tune modifica el comportamiento de rechazo y estilo, pero no cambia el tamano ni la arquitectura. Las alternativas Compact de la familia Tenet v4 reducen el tamano a menos de 10 GiB en GGUF, a costa de retener alrededor del 96,5% en codigo y matematicas segun el autor.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados (`verified: false`); deben tomarse como indicativos.
- El trabajo de de-refusal puede aumentar el riesgo de respuestas a solicitudes que el modelo base rechazaria; conviene revisar politicas de seguridad en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en GPQA Diamond, donde la precision es de 0,434.
- Idiomas soportados limitados a ingles, chino y ruso; el castellano no esta declarado oficialmente.
- No se especifica la longitud de contexto en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el autor comercializa packs de pago (AppSec Pro Pack) y conviene verificar terminos adicionales.
- El repo es grande (116,8 GB) y el checkpoint FP8 exige hardware de gama alta para servirse sin cuantizacion adicional.
- El modelo tiene 0 likes y un autor independiente; la madurez y el soporte comunitario son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-35B-A3B-Qwen3.6-Unslop-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Informe tecnico (DOI): https://doi.org/10.5281/zenodo.24845085
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Web del proyecto: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Space de auditoria FP8: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF: https://huggingface.co/tenet-lab/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF: https://huggingface.co/tenet-lab/Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF: https://huggingface.co/tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF
