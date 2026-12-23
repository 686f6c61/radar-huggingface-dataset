# hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-MLX-8bit

## Resumen

`hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-MLX-8bit` es una cuantizacion en 8 bits, en formato MLX, del modelo `hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored`, a su vez una variante "abliterated" (sin las capas de rechazo del ajuste de seguridad) del modelo Kanana 2 de 30B con arquitectura MoE (30B totales, 3B activos, segun el nombre del identificador). El modelo base original pertenece a la familia Kanana de Kakao Corp, orientada a coreano e ingles, y esta aqui redistribuido por el usuario `hletrd` con pesos cuantizados para su uso con `mlx-lm` en hardware Apple Silicon.

La ficha corresponde a la version cuantizada: pesos de 8 bits con `group_size=64` que ocupan 32,79 GB en el repositorio. La cuantizacion se ha medido contra el checkpoint BF16 abliterated mediante divergencia KL sobre WikiText-2, un conjunto de chat y un conjunto held-out, con una KL media de 0,008649 y una tasa de acuerdo top-1 superior al 95 % en los tres conjuntos. El modelo esta pensado para generacion de texto conversacional en coreano e ingles.

Su relevancia actual es acotada: se trata de una cuantizacion comunitaria de un modelo derivado, no de un lanzamiento oficial, y esta sujeta a la licencia Kanana License Agreement, que condiciona el uso comercial. Resulta util para quien quiera ejecutar localmente en Mac un MoE de 30B/3B activos con pesos de 8 bits y comportamiento sin filtros de rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo DeepSeek-V3 (tag `deepseek_v3`, `moe`) |
| Parametros totales | 30B (segun el identificador; recuento no verificado) |
| Parametros activos | 3B (segun el identificador; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits MLX, `group_size=64` |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Kanana License Agreement (`other`) |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repositorio | 32,8 GB (pesos cuantizados: 32,79 GB) |
| Libreria | mlx-lm |
| Modelo base | `hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored` (relacion: quantized) |
| Descargas / likes | 146 / 0 |
| Fecha de creacion | 2026-12-12 |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura de mezcla de expertos (MoE) del tipo `deepseek_v3`, con 30B parametros totales y 3B activos por token segun la nomenclatura del identificador. No se detalla en la informacion disponible el numero de expertos, el ratio de enrutamiento, la atencion empleada (estandar o MLA), ni la longitud de contexto nativa. Tampoco se especifican los datos de entrenamiento del modelo original: numero de tokens, composicion del corpus, ni si hubo RLHF, DPO u otra fase de alineamiento.

La variante `Uncensored` es un ajuste de tipo "abliterated", es decir, una modificacion de pesos orientada a eliminar el comportamiento de rechazo del modelo instruct original. La model card no documenta la tecnica exacta de abliteracion ni el conjunto de datos usado para medirla. La cuantizacion a 8 bits MLX se ha evaluado con `mlx-lm 0.32.2` frente al checkpoint BF16 abliterated: KL media de 0,008649, con acuerdo top-1 del 95,43 % en WikiText-2 (80x512), 96,56 % en Chat (33x512) y 96,44 % en Held-out (39x512), y 7/7 respuestas correctas en la prueba "Ans".

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y matematicas basicas, con resultados medidos en MMLU (75,15 % en 5-shot) y GSM8K (84,23 % estricto en 5-shot) para el checkpoint BF16 abliterated.
- Seguimiento de instrucciones, con IFEval de 83,92 % prompt strict y 88,85 % instruction strict en 0-shot (BF16 abliterated).
- Comportamiento sin filtros de rechazo por la abliteracion, orientado a contenido que el modelo original rechazaria.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX con `group_size=64` esta pensado para ejecutarse con `mlx-lm` en Mac con memoria unificada, lo que permite usar un MoE de 30B/3B activos sin GPU dedicada.
- Asistentes conversacionales en coreano: el modelo esta entrenado para ko y en, por lo que es adecuado para atencion al cliente o chat interno en coreano con un modelo autoalojado.
- Investigacion sobre abliteracion y seguridad: permite comparar el comportamiento del modelo original frente a la variante sin rechazo en tareas de evaluacion de sesgos y jailbreaks.
- Generacion de respuestas en entornos con requisitos de contenido permisivo: por ejemplo, redaccion creativa o analisis de textos sensibles donde el modelo original bloquearia la respuesta.
- Evaluacion de cuantizacion: la model card publica metricas de KL y acuerdo top-1 frente a BF16, util para estudiar el impacto de la cuantizacion 8-bit en MoE.
- Prototipado de pipelines de generacion de texto en local: con `mlx-lm.generate` se puede integrar en scripts de Python para tareas de resumen, clasificacion o generacion condicionada.
- Benchmarking comparativo de modelos coreanos: sirve como referencia para comparar Kanana 2 con otros modelos ko/en en MMLU, GSM8K, ARC-Challenge, HellaSwag e IFEval.

## Benchmarks y rendimiento

Metricas de la cuantizacion MLX 8-bit frente al checkpoint BF16 abliterated (medidas en `mlx-lm 0.32.2`):

| Build | Tamano | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) | KL media | Ans |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 32,79 GB | 0,009611 (95,43 %) | 0,006358 (96,56 %) | 0,009979 (96,44 %) | 0,008649 | 7/7 |

Capacidad del checkpoint BF16 abliterated frente al modelo base oficial `kakaocorp/kanana-2-30b-a3b-instruct-2601` (evaluado con `lm-evaluation-harness`, vLLM, greedy, `max_len=8192`):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 75,05 % | 75,15 % | +0,10 pp |
| GSM8K (5-shot) | Strict / Flex | 83,78 % / 76,04 % | 84,23 % / 73,16 % | +0,45 / -2,88 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 68,60 % | 67,66 % | -0,94 pp |
| HellaSwag (10-shot) | Acc (norm) | 82,67 % | 82,05 % | -0,63 pp |
| IFEval (0-shot) | Prompt / Inst strict | 86,88 % / 90,89 % | 83,92 % / 88,85 % | -2,96 / -2,04 pp |

## Requisitos de hardware

- VRAM/memoria estimada: los pesos cuantizados ocupan 32,79 GB, por lo que se necesita al menos 33-36 GB de memoria unificada o VRAM para cargar el modelo completo, mas margen para el contexto KV.
- Hardware objetivo: Mac con Apple Silicon y memoria unificada de 48 GB o superior (64 GB recomendado para contexto largo). No es un formato pensado para GPUs NVIDIA; para esas plataformas habria que usar una cuantizacion GGUF o safetensors estandar del modelo base.
- GPU consumer: no cabe en una RTX 4090 (24 GB) ni en GPUs con menos de 48 GB en el formato MLX. En Mac, un M2/M3/M4 Max o Ultra con 64 GB es el escenario realista.
- Despliegue: `mlx-lm` (comando `mlx_lm.generate` o API de Python). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un MoE con 3B parametros activos, el coste por token es inferior al de un modelo denso de 30B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-MLX-8bit` | 30B totales / 3B activos (no verificado) | no disponible | Kanana License Agreement | Hugging Face, formato MLX |
| `kakaocorp/kanana-2-30b-a3b-instruct-2601` (base oficial) | 30B totales / 3B activos | no disponible | Kanana License Agreement | Hugging Face, BF16 |
| `hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored` (BF16 abliterated) | 30B totales / 3B activos | no disponible | Kanana License Agreement | Hugging Face, BF16 |

No se dispone de datos de benchmarks de otros modelos comparables (por ejemplo, otros MoE coreanos o modelos abliterated de tamano similar) en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina los filtros de rechazo del modelo original: el modelo puede generar contenido danino, ilegal o sensible sin negarse. No es apto para despliegues publicos sin moderacion externa.
- Las metricas muestran una caida de rendimiento tras la abliteracion en IFEval (-2,96 pp prompt strict, -2,04 pp instruction strict), ARC-Challenge (-0,94 pp) y HellaSwag (-0,63 pp), y en GSM8K flex (-2,88 pp), aunque MMLU mejora ligeramente (+0,10 pp).
- La cuantizacion 8-bit introduce una divergencia respecto a BF16 (KL media 0,008649); aceptable para uso general, pero puede afectar a tareas de precision.
- Contexto nativo no documentado: no se puede garantizar el comportamiento en ventanas largas.
- Solo coreano e ingles; no hay soporte declarado de espanol.
- La licencia Kanana License Agreement es restrictiva y debe revisarse antes de cualquier uso comercial; no es una licencia permisiva tipo Apache o MIT.
- El recuento de parametros del identificador no esta verificado por Hugging Face; el tamano real de pesos es 32,79 GB en 8 bits.
- El modelo es una cuantizacion comunitaria con 146 descargas y 0 likes; no hay garantia de mantenimiento ni soporte.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a GPUs NVIDIA sin reconvertir.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-MLX-8bit
- Modelo base abliterated: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored
- Modelo oficial de referencia: https://huggingface.co/kakaocorp/kanana-2-30b-a3b-instruct-2601
- BENCHMARKS.md del repositorio: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-MLX-8bit/blob/main/LICENSE
- Aviso legal: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-MLX-8bit/blob/main/NOTICE
- Grafica de KL media: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-MLX-8bit/resolve/main/accuracy-mean-kl-dark.png
- Grafica de acuerdo top-1: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-MLX-8bit/resolve/main/accuracy-top1-dark.png
