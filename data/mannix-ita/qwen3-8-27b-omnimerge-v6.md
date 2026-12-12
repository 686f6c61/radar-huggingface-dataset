# ManniX-ITA/Qwen3.8-27B-Omnimerge-v6

## Resumen

Qwen3.8-27B-Omnimerge-v6 es un modelo multimodal de tipo image-text-to-text publicado por ManniX-ITA, construido mediante fusión aritmética de pesos (task-arithmetic merge) sobre la base Qwen3.8-27B de Alibaba. No se trata de un fine-tune ni de un destilado propio: el autor combina tres checkpoints ya publicados (Claude-Opus-Reasoning-Distilled de rico03, Esper3.1 de ValiantLabs y Opus4.6-reasoning de kai-os) calculando sus deltas respecto a Qwen3.6-27B y aplicándolos sobre la generación 3.8. El resultado conserva el tokenizador, la plantilla de chat, la torre de visión y la cabeza MTP de la base.

El modelo tiene 27.781.427.952 parámetros en safetensors (unos 27,78B densos), arquitectura Qwen3.5 según la model card, pipeline image-text-to-text y licencia Apache 2.0. Su relevancia actual reside en que demuestra una técnica de merge más rigurosa de lo habitual: verifica la identidad del vocabulario, la integridad bit a bit de los 333 tensores de visión y el trasplante de deltas frente a la base correcta, en lugar de asumir que el merge ha funcionado.

La model card reporta una mejora destacada en LiveCodeBench (0,883 frente a 0,818 de la versión v4, +6,5 pp) dentro de una cohorte de cinco benchmarks, mientras el resto de resultados queda dentro del ruido de medición. El modelo está pensado para cargas de razonamiento, código y visión en inglés, con cuantizaciones GGUF propias y de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer denso multimodal, según model card) |
| Parametros totales | 27.781.427.952 (27,78B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: 19 niveles propios (con cabeza MTP y proyector de visión F16); estáticos Q2_K–Q8_0 e imatrix i1-Q2_K–i1-Q6_K de mradermacher; safetensors en BF16 |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 55,6 GB), GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer denso multimodal de la familia Qwen3.5, con torre de visión (`model.visual.*`, 333 tensores) y una cabeza MTP (multi-token prediction) de 15 tensores que se conserva intacta desde la base Qwen3.8-27B. No hay entrenamiento propio: el autor aplica el método `omnimerge_v2`, que combina DARE-TIES como base, OBIM-lite, DAREx con q=0,75 y elección EMR, con densidad 0,53 y semilla 42. Las capas `mlp.gate_proj`, `up_proj`, `down_proj` y todos los tensores `mtp.*` se heredan directamente de la base sin fusionar.

La decisión técnica clave es el uso de `--task-base`: los tres checkpoints fuente fueron fine-tuneados desde Qwen3.6-27B, por lo que los deltas deben calcularse contra 3.6 y aplicarse después sobre 3.8. Sin este paso, el merge incorporaría el inverso de la actualización generacional 3.6→3.8 y corrompería las 7 filas de embedding nuevas (audio/TTS, ids 248070–248076). La verificación sobre un `q_proj` muestreado da una distancia de 1,09 frente a Qwen3.8 y de 67,78 frente a Qwen3.6, confirmando que el trasplante se asienta sobre la base nueva. El vocabulario es idéntico en sha256 entre 3.6 y 3.8, y los tres modelos fuente coinciden exactamente con el vocabulario de 3.8.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) heredado de las fuentes de razonamiento.
- Generación de código: la model card destaca LiveCodeBench y MultiPL-E como benchmarks principales.
- Comprensión de imágenes: pipeline image-text-to-text con torre de visión intacta de Qwen3.8.
- Razonamiento matemático y de lógica, implícito en las fuentes de tipo reasoning distill.
- Capacidad de seguir instrucciones (IFEval reportado).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Multilingüe: limitado a inglés según el campo `language`.
- Cabeza MTP para decodificación especulativa (afecta a la tasa de aceptación del draft, no a la calidad).

## Casos de uso

- Generación de código en producción: el modelo rinde 0,883 en LiveCodeBench (68/77) y 0,976 en HumanEval, por lo que es adecuado para autocompletado, generación de tests y refactorización en pipelines de CI/CD donde se requiera un modelo denso de 27B desplegable en una sola GPU.
- Asistencia a la programación con contexto visual: al aceptar entrada image-text-to-text, puede interpretar capturas de pantalla, diagramas de arquitectura o mensajes de error renderizados y proponer correcciones de código.
- Razonamiento técnico documentado: el modo de pensamiento permite generar cadenas de razonamiento auditables para revisión de código, análisis de incidencias o explicación de decisiones de diseño.
- Extracción de información de documentos escaneados: la torre de visión permite procesar facturas, formularios o tablas en imagen y devolver texto estructurado, con la ventaja de que el proyector de visión es bit a bit idéntico al de la base Qwen3.8.
- Evaluación comparativa de técnicas de merge: sirve como referencia reproducible para investigadores que estudien task arithmetic, DARE-TIES u OBIM, ya que el autor publica el método, los pesos y las verificaciones.
- Despliegue local con llama.cpp u Ollama: la disponibilidad de 19 niveles GGUF propios (incluido Q6_K recalibrado con imatrix de AtomicChat sobre 9.703 chunks) y de cuantizaciones comunitarias facilita su uso en estaciones de trabajo con una sola GPU consumer de gama alta.
- Prototipado de asistentes de razonamiento en inglés: para equipos que necesiten un modelo Apache 2.0 con modo thinking y no quieran depender de licencias restrictivas.

## Benchmarks y rendimiento

Resultados de la cohorte muestreada del autor (temperatura 0,6, top-p 0,95, top-k 20, `do_sample=true`, Q6_K, llama.cpp). El propio autor advierte que solo son comparables entre sí y no deben agruparse con resultados de decodificación greedy de otras fichas.

| Benchmark | Resultado v6 (imatrix AtomicChat) | Resultado v6 (imatrix anterior) | Δ |
|---|---|---|---|
| HumanEval (thinking) | 0,976 | 0,982 | -0,60 pp |
| IFEval (100) | 0,940 | 0,960 | -2,00 pp |
| LiveCodeBench (77q) | 0,883 | 0,883 | ±0,00 |
| MultiPL-E (100) | 0,893 | 0,887 | +0,60 pp |
| Media (4) | 0,923 | 0,928 | -0,50 pp |

Comparación directa v6 frente a v4 en la misma cohorte de cinco benchmarks: LiveCodeBench 0,883 frente a 0,818 (+6,5 pp, 68/77 frente a 63/77), el único resultado fuera de la banda de medición; GPQA queda 2 pp por debajo. El resto de resultados empata o cae dentro del ruido. No se han publicado resultados de MMLU ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: en BF16, unos 56 GB de pesos más overhead, lo que exige 64–80 GB. En Q8_0, alrededor de 30 GB; en Q6_K, unos 23–24 GB; en Q4_K_M, aproximadamente 17–18 GB; en Q2_K, en torno a 10–11 GB.
- GPU recomendadas: A100 80 GB o H100 80 GB para BF16; A100 40 GB no es suficiente en precisión completa. Para cuantizaciones Q6_K/Q8_0, una RTX 4090 (24 GB) o RTX 5090 resultan adecuadas; Q4_K_M cabe en GPUs de 24 GB con margen para contexto.
- Cabe en GPU consumer: sí, en RTX 4090/5090 con cuantizaciones Q4_K_M o inferiores; en GPUs de 16 GB solo con Q2_K o i1-Q2_K, con pérdida de calidad apreciable.
- Opciones de despliegue: llama.cpp y Ollama (hay tag de Ollama publicado), además de transformers con safetensors. vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles. La cabeza MTP conservada puede mejorar la tasa de aceptación de decodificación especulativa, pero el autor no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-27B-Omnimerge-v6 | 27,78B | no disponible | Apache 2.0 | Merge de tres fine-tunes; LiveCodeBench 0,883 |
| Qwen/Qwen3.8-27B (base) | 27,78B | no disponible | Apache 2.0 | Base oficial; sin los refuerzos de razonamiento del merge |
| ManniX-ITA/Qwen3.6-27B-Omnimerge-v4 | ~27B (generación 3.6) | no disponible | Apache 2.0 | Predecesor directo; LiveCodeBench 0,818, GPQA 2 pp superior |
| rico03/Qwen3.6-27B-Claude-Opus-Reasoning-Distilled | ~27B | no disponible | no disponible | Fuente con peso 0,40 en el merge |

La comparación con modelos de otros autores (por ejemplo, Llama o Mistral de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés según el campo `language`; no hay evidencia de capacidades multilingües.
- La longitud de contexto no se documenta en la información disponible, lo que impide planificar cargas con ventanas largas.
- Riesgo de alucinación inherente a los modelos de razonamiento con modo thinking; el autor no reporta evaluaciones de factualidad.
- Los benchmarks publicados son de una cohorte muestreada con un sampler concreto y no son comparables con resultados greedy de otras fichas; el propio autor lo advierte explícitamente.
- GPQA cae 2 pp respecto a v4, por lo que en tareas de razonamiento científico estricto la versión anterior puede ser preferible.
- La recalibración imatrix está incompleta: solo Q6_K está reconstruido sobre los 9.703 chunks de AtomicChat; el resto de niveles se está resubiendo, por lo que las cuantizaciones disponibles pueden cambiar.
- El modelo piensa sustancialmente más tiempo que v4 (según la sección "Thinking profile" de la model card), lo que incrementa la latencia y el coste por consulta.
- La cabeza MTP no se fusiona por diseño; si se activa `MERGE_MTP=1` se aplica un delta entrenado sobre 3.6 a la cabeza de 3.8, con posible degradación silenciosa de la tasa de aceptación del draft.
- Licencia Apache 2.0 permite uso comercial, pero las licencias de los checkpoints fuente deben verificarse por separado antes de redistribuir derivados.
- El modelo no ha sido fine-tuneado ni destilado por el autor; la calidad depende enteramente de la de las fuentes y del método de merge.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-Omnimerge-v6
- GGUF propios con MTP: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-MTP-GGUF
- GGUF estáticos de mradermacher: https://huggingface.co/mradermacher/Qwen3.8-27B-Omnimerge-v6-GGUF
- GGUF imatrix de mradermacher: https://huggingface.co/mradermacher/Qwen3.8-27B-Omnimerge-v6-i1-GGUF
- Predecesor v4: https://huggingface.co/ManniX-ITA/Qwen3.6-27B-Omnimerge-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Base de la tarea (deltas): https://huggingface.co/Qwen/Qwen3.6-27B
- Fuente con peso 0,40: https://huggingface.co/rico03/Qwen3.6-27B-Claude-Opus-Reasoning-Distilled
- Fuente con peso 0,35: https://huggingface.co/ValiantLabs/Qwen3.6-27B-Esper3.1
- Fuente con peso 0,25: https://huggingface.co/kai-os/Qwen3.6-27b-Opus4.6-reasoning
- Corpus de calibración: https://huggingface.co/datasets/AtomicChat/calib-corpora
