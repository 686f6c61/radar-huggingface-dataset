# mr-andrey-isachenko/Tenet-26B-A4B-Gemma4-Unslop-v2

## Resumen

Tenet-26B-A4B-Gemma4-Unslop-v2 es un ajuste fino (fine-tune) del modelo multimodal google/gemma-4-26B-A4B-it, desarrollado por el autor independiente mr-andrey-isachenko dentro de su linea de trabajo Tenet. El modelo parte de la arquitectura Mixture of Experts (MoE) del Gemma 4 de Google, con aproximadamente 25.800 millones de parametros totales y un subconjunto de parametros activos por token (la nomenclatura A4B indica alrededor de 4.000 millones de parametros activos). El autor describe el proceso como un trabajo de "de-refusal quirurgico" y "de-slop" mediante su motor Lancet, finalizado con GRPO con compuertas (gated unslop GRPO) y exportado como checkpoint FP8 (E4M3).

El objetivo declarado es ofrecer un modelo listo para proveedores de inferencia: sin codigo personalizado, sin trust_remote_code ni auto_map, de forma que el repositorio pueda cargarse directamente en vLLM, en proveedores de OpenRouter, en GGUF y en MLX. El modelo conserva la naturaleza image-text-to-text del Gemma 4 base y anade capacidades orientadas a agentes, uso de herramientas (tool-use), codigo y conversacion multi-turno.

Es relevante porque combina una ventana de contexto amplia heredada del modelo base con un formato de pesos FP8 optimizado para despliegue en produccion, y porque su licencia Apache-2.0 (heredada del Gemma 4 base segun el autor) facilita el uso comercial. No obstante, los benchmarks publicados son declarados por el autor y no estan verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), base google/gemma-4-26B-A4B-it |
| Parametros totales | 25.805.936.206 (~25,8 mil millones) |
| Parametros activos | ~4 mil millones (denominacion A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) en el checkpoint principal; GGUF y MLX mencionados como formatos de despliegue |
| Idiomas soportados | en, zh, ru (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (FP8 E4M3); compatible con GGUF y MLX |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura MoE del Gemma 4 de Google, con unos 25,8 mil millones de parametros totales y aproximadamente 4 mil millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano total. Al ser un fine-tune, hereda las innovaciones del modelo base (mecanismos de atencion, tokenizador y capacidades multimodales image-text-to-text), aunque la informacion proporcionada no detalla la composicion exacta de la arquitectura interna.

El entrenamiento se describe en la model card como un proceso en varias fases: un trabajo de "de-refusal quirurgico y de-slop" mediante el motor Lancet, seguido de un ajuste con GRPO (Group Relative Policy Optimization) con compuertas para eliminar comportamientos indeseados ("unslop"). Se citan tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, este ultimo orientado a tareas de SQL y agentes. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset. El checkpoint final se exporta en FP8 (E4M3) sin codigo personalizado, lo que facilita su integracion directa en vLLM y otros motores.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento matematico (resultados declarados en MATH-500 y GSM8K).
- Generacion y asistencia de codigo, con soporte declarado para tareas de SQL (dataset Tenet-Incident-SQL-RLVR).
- Uso de herramientas y function calling (tags: tool-use, agentic).
- Razonamiento multi-paso orientado a agentes.
- Capacidades multimodales image-text-to-text heredadas del Gemma 4 base.
- Soporte multilingue limitado a ingles, chino y ruso segun la model card.
- Modo de razonamiento explicito (mencionado como "thinking" en la familia Tenet v2; la model card no detalla etiquetas think concretas para este checkpoint).
- Instrucciones estrictas (alto rendimiento declarado en IFEval).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto amplio y seguir instrucciones estrictas (IFEval prompt-level ~0,88), lo que lo hace adecuado para flujos de soporte con politicas rigidas.
- Generacion de codigo en produccion: con soporte de tool calling y un ajuste especifico en SQL, puede integrarse en pipelines de CI/CD o en asistentes de bases de datos para generar y validar consultas.
- Agentes autonomos multi-paso: la orientacion agentic del ajuste (GRPO, tool-use) permite construir agentes que encadenen llamadas a herramientas y razonamiento intermedio.
- Analisis de documentos con imagen y texto: al heredar la capacidad image-text-to-text del Gemma 4 base, sirve para extraer informacion de capturas, formularios o diagramas combinados con instrucciones textuales.
- Asistencia matematica y STEM: con un 87% declarado en MATH-500, es util para tutoria o resolucion de problemas matematicos de nivel avanzado, aunque su rendimiento en GSM8K es bajo (~46%).
- Despliegue en infraestructura propia con vLLM: el formato FP8 E4M3 y la ausencia de trust_remote_code permiten servirlo en clusters con GPUs modernas y exponerlo via API compatible con OpenAI.
- Routing y moderacion de contenido: el trabajo de de-refusal puede emplearse en escenarios donde se requiere menor tasa de rechazos, siempre con las cautelas de seguridad correspondientes.

## Benchmarks y rendimiento

Datos declarados por el autor (Tenet OpenEvals con vLLM), no verificados de forma independiente:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,8799 |
| IFEval | Instruction-level Strict Accuracy | 0,9137 |
| MATH-500 | Accuracy | 0,87 |
| GSM8K | Strict Match | 0,4329 |
| GSM8K | Accuracy (math_acc) | 0,4640 |
| GSM8K | Flexible Extract | 0,4640 |
| GPQA Diamond | Accuracy / Zero-shot | 0,3232 |
| MMLU-Pro | Accuracy | 0,2460 |

El perfil es desigual: muy buen seguimiento de instrucciones y matematicas avanzadas, pero resultados bajos en GSM8K, GPQA Diamond y MMLU-Pro, lo que sugiere posibles problemas de formato de respuesta o de extraccion en tareas de conocimiento general.

## Requisitos de hardware

- VRAM estimada: en FP8 (E4M3) el checkpoint ronda los 26 GB de pesos, por lo que se necesitan al menos ~30-32 GB de VRAM para inferencia con overhead de activaciones y KV cache.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB; en consumer, RTX 4090 (24 GB) queda justa y probablemente requiera cuantizacion adicional (GGUF Q4/Q5) o descarga parcial.
- Cabe en consumer GPU solo con cuantizacion GGUF agresiva (Q4_K_M o inferior) o mediante offloading.
- Opciones de despliegue: vLLM (soporte nativo declarado), GGUF (llama.cpp/Ollama), MLX, y proveedores de OpenRouter.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser MoE con ~4B parametros activos, el throughput por token deberia ser favorable frente a un denso de 26B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-26B-A4B-Gemma4-Unslop-v2 | ~25,8B totales / ~4B activos | no disponible | Apache-2.0 | Fine-tune de Gemma 4 con de-refusal y GRPO; FP8 listo para vLLM |
| google/gemma-4-26B-A4B-it | ~26B totales / ~4B activos | no disponible | Gemma license (segun Google) | Modelo base sin de-refusal; referencia de rendimiento original |
| Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF | ~14B (MoE) | no disponible | Apache-2.0 | Variante mas pequena de la misma familia, orientada a <10 GiB |
| Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF | ~16B (MoE) | no disponible | Apache-2.0 | Alternativa de la familia Tenet sobre base Qwen |

No se dispone de comparativas independientes con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados; deben tomarse con cautela.
- El rendimiento bajo en GSM8K (~46%), MMLU-Pro (~25%) y GPQA Diamond (~32%) sugiere limitaciones en conocimiento general y en tareas de razonamiento cientifico.
- El trabajo de "de-refusal" puede reducir los mecanismos de seguridad del modelo base; es necesario evaluar el riesgo antes de usarlo en produccion y anadir filtros propios.
- Soporte idiomatico limitado a ingles, chino y ruso; el castellano no figura entre los idiomas declarados.
- La longitud de contexto no esta documentada en la ficha, pese a heredarse del modelo base.
- Aunque la licencia declarada es Apache-2.0, conviene verificar los terminos del modelo base Gemma 4 de Google, que pueden imponer condiciones adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; sin datos especificos de evaluacion de fidelidad.
- El repositorio ocupa 154,9 GB, lo que implica un coste de almacenamiento y descarga considerable.
- Modelo con pocas descargas (2496) y sin likes, por lo que la validacion comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A4B-Gemma4-Unslop-v2
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Informe tecnico (DOI): https://doi.org/10.5281/zenodo.24845085
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Web del proyecto: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- Space de auditoria FP8: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
