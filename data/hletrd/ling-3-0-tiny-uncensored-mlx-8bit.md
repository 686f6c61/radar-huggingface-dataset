# hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit

## Resumen
Ling-3.0-tiny-Uncensored-MLX-8bit es una cuantizacion en 8 bits (formato MLX affine, `group_size=64`) del modelo abliterado hletrd/Ling-3.0-tiny-Uncensored, derivado a su vez de inclusionAI/Ling-3.0-tiny. La publica el usuario hletrd y esta pensada para su uso con `mlx-lm` en hardware Apple Silicon. El modelo conserva la arquitectura original del base (`bailing_hybrid`, de tipo MoE hibrido) y ha recibido un proceso de abliteracion para eliminar los mecanismos de rechazo, lo que lo orienta a usos donde los filtros por defecto resultan demasiado restrictivos.

La relevancia practica de esta ficha radica en que ofrece el modelo en 8.40 GB de pesos con una perdida de fidelidad frente al BF16 abliterado medida en KL y coincidencia top-1, lo que permite ejecutarlo en equipos con memoria unificada limitada manteniendo un comportamiento muy cercano al checkpoint original. El autor aporta ademas evaluaciones comparativas entre el base y el abliterado en tareas de `lm-evaluation-harness`, lo que facilita valorar el coste de la abliteracion.

No hay informacion disponible sobre el numero total de parametros, la longitud de contexto nativa ni los idiomas soportados en la informacion proporcionada.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | transformer MoE hibrido (`bailing_hybrid`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las evaluaciones se hicieron con `max_len=8192`) |
| Tipos de cuantizacion | 8-bit MLX affine, `group_size=64` (existen variantes de 6, 4 y 3 bits del mismo autor) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX (`safetensors`, 8.40 GB) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura `bailing_hybrid` con capas de mezcla de expertos (MoE) del checkpoint inclusionAI/Ling-3.0-tiny. Sobre esa base se ha aplicado un proceso de abliteracion que da lugar a hletrd/Ling-3.0-tiny-Uncensored, y de ese checkpoint se ha generado la cuantizacion 8-bit affine de MLX con `group_size=64`, en la que todos los pesos cuantizables se almacenan a 8 bits. No hay datos disponibles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La model card documenta la fidelidad de la cuantizacion frente al BF16 abliterado en `mlx-lm 0.32.2` sobre WikiText-2 (80x512), Chat (37x512) y un conjunto Held-out (40x512). Los resultados indican una divergencia KL media muy baja (0.008450) y una coincidencia top-1 superior al 95% en las tres tareas, ademas de 6/7 respuestas correctas en el conjunto de preguntas del autor.

## Capacidades
- Generacion de texto conversacional en ingles (pipeline `text-generation`).
- Razonamiento y matematicas: evaluado en GSM8K, con un rendimiento del 61.56% en strict y 80.06% en flex tras la abliteracion.
- Conocimiento general: MMLU 5-shot en torno al 67.6%.
- Seguimiento de instrucciones: IFEval 0-shot con 76.16% en prompt strict y 83.09% en instruction strict.
- Razonamiento de sentido comun: ARC-Challenge 25-shot en 61.86% y HellaSwag 10-shot en 67.28%.
- Sin filtros de rechazo (abliterated): no aplica los mecanismos de negativa habituales del checkpoint base.
- Capacidades de tool calling, agentes y vision: no disponibles en la informacion proporcionada.

## Casos de uso
- Inferencia local en Mac con Apple Silicon: el checkpoint ocupa 8.40 GB y puede cargarse con `mlx-lm` en equipos con memoria unificada suficiente, sin necesidad de GPU dedicada.
- Evaluacion de la abliteracion en investigacion de seguridad: comparar el comportamiento del modelo abliterado frente al base en tareas sensibles permite medir el efecto de eliminar las capas de rechazo.
- Generacion de codigo y texto en pipelines de prototipado: la ventana de evaluacion de 8192 tokens y las capacidades de seguimiento de instrucciones lo hacen util para tareas de redaccion tecnica y generacion de fragmentos de codigo.
- Razonamiento matematico asistido: con un 80% de precision en GSM8K (modo flex) es adecuado para tutoria o resolucion de problemas aritmeticos de moderada complejidad.
- Investigacion sobre cuantizacion: la propia ficha proporciona metricas KL y coincidencia top-1 para 3, 4, 6 y 8 bits, lo que lo convierte en un caso de estudio para evaluar el impacto de la cuantizacion en MoE hibridos.
- Chat conversacional sin filtros restrictivos: escenarios de ficcion, escritura creativa o investigacion de red teaming donde las negativas por defecto interfieren con la tarea.
- Evaluacion comparativa de checkpoints: usar `lm-evaluation-harness` con vLLM en modo greedy y thinking off para reproducir las cifras reportadas por el autor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

No obstante, la model card incluye las siguientes metricas de fidelidad de la cuantizacion (MLX 8-bit frente a BF16 abliterado, WikiText-2 80x512):

| Build | Tamano | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) | Mean KL | Ans |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 8.40 GB | 0.011413 (95.60%) | 0.005645 (96.87%) | 0.008291 (95.41%) | 0.008450 | 6/7 |
| MLX 6-bit | 6.67 GB | 0.016500 (94.57%) | 0.008454 (96.27%) | 0.011021 (94.92%) | 0.011992 | 6/7 |
| MLX 4-bit | 4.93 GB | 0.072991 (88.75%) | 0.032449 (92.34%) | 0.047182 (89.97%) | 0.050874 | 6/7 |
| MLX 3-bit | 4.06 GB | 0.199801 (81.86%) | 0.097943 (87.61%) | 0.137134 (83.28%) | 0.144959 | 6/7 |

Y la comparativa de capacidades entre el base y la version abliterada, evaluada con `lm-evaluation-harness` (vLLM, greedy, thinking off, `max_len=8192`):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 67.70% | 67.58% | -0.12 pp |
| GSM8K (5-shot) | Strict / Flex | 66.34% / 81.65% | 61.56% / 80.06% | -4.78 / -1.59 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 60.92% | 61.86% | +0.94 pp |
| HellaSwag (10-shot) | Acc (norm) | 67.51% | 67.28% | -0.23 pp |
| IFEval (0-shot) | Prompt / Inst strict | 75.05% / 82.73% | 76.16% / 83.09% | +1.11 / +0.36 pp |

## Requisitos de hardware
- Memoria para los pesos: 8.40 GB en 8 bits (`group_size=64`); el tamaño del repositorio es de 8.4 GB.
- VRAM estimada para inferencia: no disponible. El checkpoint esta orientado a ejecucion con `mlx-lm` sobre memoria unificada de Apple Silicon, por lo que se requiere un Mac con al menos 16 GB de memoria unificada como referencia practica, aunque no se especifica un minimo oficial.
- GPU recomendadas: no disponible (no se documenta soporte para A100, H100 ni RTX 4090; el formato MLX es especifico de Apple Silicon).
- Ejecucion en GPU consumer: no disponible; el formato CUDA/GGUF no se distribuye en este repositorio, aunque el autor publica variantes 3, 4 y 6 bits del mismo modelo en MLX.
- Opciones de despliegue: `mlx-lm` (probado en la version 0.32.2). Otras herramientas (vLLM, llama.cpp, Ollama, TGI) no se documentan para pesos MLX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Variante | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|---|
| Ling-3.0-tiny-Uncensored-MLX-8bit | 8-bit MLX, `g64` | 8.40 GB | no disponible | MMLU 67.58%, GSM8K 61.56%, IFEval 83.09% | MIT | Hugging Face (`hletrd`) |
| Ling-3.0-tiny-Uncensored-MLX-6bit | 6-bit MLX, `g64` | 6.67 GB | no disponible | Mean KL 0.011992 | MIT | Hugging Face (`hletrd`) |
| Ling-3.0-tiny-Uncensored-MLX-4bit | 4-bit MLX, `g64` | 4.93 GB | no disponible | Mean KL 0.050874 | MIT | Hugging Face (`hletrd`) |
| inclusionAI/Ling-3.0-tiny (base) | BF16 sin cuantizar | no disponible | no disponible | MMLU 67.70%, GSM8K 66.34% strict | no disponible en esta ficha | Hugging Face (`inclusionAI`) |

## Limitaciones y advertencias
- Al tratarse de un modelo abliterado, su comportamiento en temas sensibles esta alterado respecto al base; no dispone de mecanismos de rechazo y no se recomienda desplegarlo sin una capa de moderacion adicional en aplicaciones de cara al usuario.
- La cuantizacion 8-bit introduce una divergencia en la distribucion de salida medida en KL 0.008450 (media) y una perdida de coincidencia top-1 de aproximadamente 4.4 puntos en WikiText-2 (95.60%), por lo que no es identico al BF16 abliterado.
- La evaluacion de capacidades del autor no incluye comparativas frente a otros modelos de la misma familia o tamano, lo que limita la interpretacion aislada de los percentiles reportados.
- No hay informacion disponible sobre sesgos, idiomas distintos del ingles, ni tokens de contexto nativos del modelo.
- Las mediciones se realizaron en `mlx-lm 0.32.2` y con configuracion greedy y thinking off; el rendimiento puede variar en otros entornos de inferencia.
- El proceso de abliteracion redujo GSM8K strict en 4.78 puntos porcentuales, por lo que el modelo puede ser menos fiable en tareas matematicas complejas.
- El repositorio solo contiene pesos en formato MLX; no se distribuyen versiones GGUF ni safetensors en formato generico para otras plataformas.
- La licencia MIT permite uso comercial, pero no existe ninguna garantia de seguridad sobre las salidas del modelo abliterado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit
- Modelo base (abliterado): https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored
- Variante MLX 6-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit
- Checkpoint original: inclusionAI/Ling-3.0-tiny (referenciado en la model card como modelo base de las comparativas)
- Documentacion de fidelidad de cuantizacion: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit/blob/main/LICENSE
- Notices: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit/blob/main/NOTICE
- Imagen de divergencia KL: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit/resolve/main/accuracy-mean-kl-dark.png
- Imagen de coincidencia top-1: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit/resolve/main/accuracy-top1-dark.png
