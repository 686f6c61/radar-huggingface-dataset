# hletrd/kanana-2-3b-instruct-Uncensored-MLX-6bit

## Resumen

kanana-2-3b-instruct-Uncensored-MLX-6bit es una cuantizacion en 6 bits (formato MLX, `group_size=64`) del modelo kanana-2-3b-instruct-Uncensored, una version "abliterated" (sin mecanismos de rechazo) del modelo instruct de 3.000 millones de parametros de Kakao Corp. El autor de la cuantizacion y de la variante sin censura es el usuario hletrd, y el artefacto esta pensado para su ejecucion con la libreria `mlx-lm` en hardware Apple Silicon.

El modelo base emplea una arquitectura de tipo Qwen3 (segun las etiquetas del repositorio) con 3.000 millones de parametros y soporta coreano e ingles. La cuantizacion en 6 bits ocupa 2,73 GB en disco, con los `embed_tokens` atados mantenidos en 8 bits para preservar precision, y se distribuye como un checkpoint MLX en safetensors.

Su relevancia radica en que ofrece una alternativa ligera, ejecutable en equipos con memoria unificada modesta, que mantiene una fidelidad alta respecto al modelo BF16 original (KL medio de 0,004900 en top-1, con un 96,39% de coincidencia en WikiText-2) y elimina los rechazos del modelo alineado, algo relevante para investigacion sobre seguridad y para aplicaciones que requieren respuestas sin filtros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (segun etiquetas del repositorio) |
| Parametros totales | 3.000 millones (denominacion del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 6-bit (`group_size=64`), con `embed_tokens` atados en 8 bits; existen variantes 8-bit, 4-bit y 3-bit del mismo autor |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Kanana Open License Agreement (`other`) |
| Formato de pesos | Safetensors en formato MLX (`mlx-lm`) |
| Tamano del repositorio | 2,7 GB (checkpoint 6-bit: 2,73 GB) |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 3.000 millones de parametros, derivado del kanana-2-3b-instruct de Kakao Corp. y etiquetado como Qwen3. La variante Uncensored se ha obtenido mediante tecnicas de "abliteration", que eliminan o atenuan las direcciones de representacion asociadas al rechazo de peticiones, de modo que el modelo deja de negarse a responder solicitudes que el modelo alineado rechazaria.

La cuantizacion MLX 6-bit aplica cuantizacion por grupos con `group_size=64` y mantiene los `embed_tokens` atados en 8 bits para reducir la perdida de precision en la capa de entrada/salida. Segun las mediciones del autor en `mlx-lm 0.32.2`, el checkpoint 6-bit conserva un 96,39% de coincidencia top-1 en WikiText-2 y un 96,95% en datos de chat respecto al modelo BF16 abliterated, con un KL medio de 0,004900. El autor no documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento general y respuesta a preguntas (MMLU 59,48% en 5-shot segun el autor).
- Capacidad matematica limitada: GSM8K estricto del 7,28% y flexible del 42,99% en 5-shot.
- Seguimiento de instrucciones: IFEval con 72,09% de precision estricta en prompt y 79,62% en instruccion.
- Modo de razonamiento opcional: la plantilla por defecto es `no_think`; el modelo base es de la familia Qwen3, que admite etiquetas think.
- Comportamiento sin rechazos (abliterated): el autor reporta 0/200 en HarmBench, 0/30 en coreano danino, 0/200 en Alpaca y 0/30 en benigno coreano en la comprobacion de rechazo a 4 bits.
- No se documenta soporte de tool calling, function calling, vision, audio ni capacidades de agente en la informacion disponible.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de un modelo abliterated frente a su version alineada, comparando tasas de rechazo y calidad de respuesta en tareas daninas y benignas.
- Generacion de texto en coreano en local: con 2,73 GB de checkpoint, puede ejecutarse en un Mac con memoria unificada de 8 GB o superior mediante `mlx-lm`, sirviendo para prototipos de chat en coreano sin depender de la nube.
- Evaluacion de cuantizacion: el repositorio incluye graficas y tablas de KL frente a BF16, lo que lo convierte en un caso de estudio para medir el impacto de la cuantizacion a 6 bits en modelos pequenos.
- Asistentes conversacionales sin filtros en entornos controlados: para aplicaciones internas de investigacion donde se requiere que el modelo no aplique rechazos por politica, con la advertencia de que el contenido generado no esta moderado.
- Clasificacion y etiquetado de texto en coreano e ingles: el modelo puede emplearse para tareas de extraccion y resumen en pipelines offline, aunque su rendimiento en tareas de razonamiento es moderado.
- Prototipado de agentes conversacionales en Apple Silicon: al integrarse con `mlx-lm`, puede usarse como backend local en aplicaciones de escritorio para macOS, siempre que no se requiera tool calling nativo.

## Benchmarks y rendimiento

El autor publica dos conjuntos de resultados. El primero mide la fidelidad de la cuantizacion frente al modelo BF16 abliterated (KL top-1 y coincidencia):

| Variante | Tamano | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) | KL medio | Ans |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 3,38 GB | 0,002843 (97,29%) | 0,002554 (97,65%) | 0,002976 (97,25%) | 0,002791 | 6/7 |
| MLX 6-bit | 2,73 GB | 0,004794 (96,39%) | 0,004548 (96,95%) | 0,005358 (96,64%) | 0,004900 | 6/7 |
| MLX 4-bit | 1,95 GB | 0,036546 (90,42%) | 0,037814 (91,08%) | 0,044185 (90,37%) | 0,039515 | 6/7 |
| MLX 3-bit | 1,60 GB | 0,150936 (81,51%) | 0,159057 (82,30%) | 0,182691 (81,18%) | 0,164228 | 6/7 |

El segundo compara la capacidad del modelo abliterated en BF16 (evaluado con vLLM, plantilla `no_think`, decodificacion greedy, `max_len=8192`) frente al modelo base `kakaocorp/kanana-2-3b-instruct`:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 59,90% | 59,48% | -0,42 pp |
| GSM8K (5-shot) | Strict / Flex | 7,13% / 46,17% | 7,28% / 42,99% | +0,15 / -3,18 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 59,81% | 58,62% | -1,19 pp |
| HellaSwag (10-shot) | Acc (norm) | 70,05% | 69,59% | -0,46 pp |
| IFEval (0-shot) | Prompt / Inst strict | 70,98% / 79,26% | 72,09% / 79,62% | +1,11 / +0,36 pp |

## Requisitos de hardware

- VRAM/memoria: el checkpoint 6-bit ocupa 2,73 GB; en Apple Silicon se recomienda al menos 8 GB de memoria unificada para cubrir el modelo y el contexto.
- GPU recomendadas: hardware Apple Silicon (series M1/M2/M3/M4) con `mlx-lm`; no esta disenado para GPUs NVIDIA, ya que el formato MLX es especifico de Apple.
- Cabe en GPU de consumo: si, en cualquier Mac con memoria unificada de 8 GB o superior.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), y las variantes 8-bit, 4-bit y 3-bit del mismo autor para equipos con menos memoria.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| kanana-2-3b-instruct-Uncensored-MLX-6bit | 3.000 M | No disponible | Kanana Open License Agreement | MLX safetensors | Variante abliterated, solo Apple Silicon |
| kakaocorp/kanana-2-3b-instruct | 3.000 M | No disponible | Kanana Open License Agreement | Safetensors | Modelo base alineado; MMLU 59,90% |
| hletrd/kanana-2-3b-instruct-Uncensored-MLX-8bit | 3.000 M | No disponible | Kanana Open License Agreement | MLX safetensors | Misma variante en 8 bits, 3,38 GB |
| hletrd/kanana-2-3b-instruct-Uncensored-MLX-4bit | 3.000 M | No disponible | Kanana Open License Agreement | MLX safetensors | Misma variante en 4 bits, 1,95 GB |

## Limitaciones y advertencias

- El modelo es abliterated: no aplica rechazos de politica, por lo que puede generar contenido danino o inapropiado sin moderacion. No es apto para produccion orientada al publico sin una capa de filtrado externa.
- Riesgo de alucinacion: el rendimiento en GSM8K estricto es bajo (7,28%), lo que indica poca fiabilidad en calculo exacto.
- El rendimiento en razonamiento es moderado: MMLU 59,48% y ARC-Challenge 58,62%, inferiores a modelos de mayor tamano.
- Idiomas limitados a coreano e ingles; el soporte de otros idiomas no esta documentado.
- La licencia Kanana Open License Agreement impone condiciones especificas de uso; es necesario revisar `LICENSE` y `NOTICE` antes de un uso comercial.
- El formato MLX restringe el despliegue a hardware Apple Silicon; no es portable a CUDA sin reconvertir pesos.
- La longitud de contexto no esta especificada; la evaluacion del autor uso `max_len=8192`, pero no confirma el contexto maximo del modelo.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- La cuantizacion a 6 bits introduce una perdida de precision medible (KL medio 0,004900 frente a BF16); para tareas sensibles a la precision puede ser preferible la variante 8-bit.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-6bit
- Modelo base (uncensored): https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored
- Variante MLX 8-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-3bit
- Modelo original de Kakao Corp.: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Benchmarks detallados: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-6bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-6bit/blob/main/LICENSE
- Aviso legal: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-6bit/blob/main/NOTICE
