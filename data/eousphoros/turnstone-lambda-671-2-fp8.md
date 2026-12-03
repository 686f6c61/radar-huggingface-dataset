# eousphoros/turnstone-lambda-671.2-fp8

## Resumen

Turnstone Lambda 671.2 (FP8) es una versión cuantizada en FP8 de un modelo multimodal de tipo image-text-to-text desarrollado por el usuario eousphoros bajo el identificador `turnstone-lambda-671.2`. Se trata de un modelo experimental y en estado de preview, derivado del checkpoint BF16 `eousphoros/turnstone-lambda-671.2-bf16`, del cual conserva la torre de visión y al que se añade una cabeza draft DSpark para decodificación especulativa. El modelo declara 27.781.427.952 parámetros totales según los safetensors del repositorio, lo que lo sitúa en la franja de los 27-28 mil millones de parámetros.

La relevancia de esta publicación radica en su formato de cuantización: pesos FP8 en formato e4m3 con escalas de bloque de 128 x 128, el mismo layout que el modelo oficial Qwen3.8-27B FP8, lo que facilita su despliegue en infraestructuras que ya soportan dicho formato. El repositorio ocupa 33 GB e incluye además la cabeza de decodificación especulativa en el subdirectorio `dspark/`, lo que permite acelerar la inferencia mediante speculative decoding en vLLM.

El modelo se distribuye bajo licencia Apache-2.0, la misma que su base, y está etiquetado como experimental y preview, por lo que no debe considerarse un artefacto estable para producción sin validación adicional. La model card menciona agradecimientos a ASUS por el uso de un ExpertCenter Pro ET900N G3 y remite a un hilo del foro Level1Techs para la documentación completa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de visión y cabeza draft DSpark para decodificación especulativa; familia `qwen3_5` según tags |
| Parámetros totales | 27.781.427.952 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 (e4m3) con escalas de bloque 128 x 128; existe checkpoint BF16 base |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers); repo de 33 GB |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un modelo multimodal de pipeline `image-text-to-text`, con una torre de visión integrada y una arquitectura compatible con la familia `qwen3_5` según los tags del repositorio. El modelo incorpora una cabeza draft denominada DSpark, incluida en el subdirectorio `dspark/`, diseñada para decodificación especulativa con hasta 5 tokens especulativos y método de muestreo probabilístico del draft. Esta cabeza permite acelerar la generación en vLLM mediante `--speculative-config`.

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineación. El nombre del hilo de Level1Techs ("does reinforcement learning") sugiere que el entrenamiento pudo incluir refuerzo, pero no se confirma en la información proporcionada. La cuantización FP8 replica el layout del Qwen3.8-27B FP8 oficial, con escalas de bloque de 128 x 128 en formato e4m3. Existen también pesos FP32 maestros y herramientas de exportación en el repositorio `eousphoros/turnstone-lambda-671`.

## Capacidades

- Generación de texto conversacional multi-turno, según el tag `conversational`.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), con torre de visión integrada.
- Razonamiento con modo de esfuerzo configurable (`reasoning effort xhigh` en el harness de evaluación) y parser de razonamiento `qwen3` en vLLM.
- Tool calling / function calling, con soporte explícito en vLLM mediante `--enable-auto-tool-choice` y `--tool-call-parser qwen3_coder`.
- Generación de código, evidenciada por los resultados en LiveCodeBench v6.
- Decodificación especulativa mediante la cabeza DSpark, con hasta 5 tokens especulativos.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: el uso de `--reasoning-parser qwen3` y el parámetro de esfuerzo de razonamiento sugieren soporte de razonamiento explícito, aunque no se detalla formalmente.

## Casos de uso

- Asistencia conversacional multimodal: el modelo puede gestionar diálogos multi-turno que combinen texto e imágenes gracias a su pipeline image-text-to-text y su torre de visión, adecuado para interfaces de atención al usuario que reciban capturas o documentos escaneados.
- Generación de código en pipelines de CI/CD: con soporte de tool calling y buenos resultados en LiveCodeBench v6, puede integrarse como agente de revisión o generación de parches invocando herramientas mediante el parser `qwen3_coder`.
- Razonamiento científico y técnico: los resultados en GPQA Diamond (86,4) lo hacen apto para asistentes de investigación que requieran razonamiento de nivel experto en dominios STEM.
- Evaluación de seguridad y moderación: su comportamiento medido en XSTest (95,2 de cumplimiento en prompts seguros y 76,5 de rechazo en inseguros) permite usarlo como componente en sistemas de filtrado o generación con salvaguardas.
- Despliegue de agentes multi-paso: la combinación de tool calling, modo de razonamiento y decodificación especulativa permite construir agentes que ejecuten cadenas de acciones con latencia reducida.
- Servicio de inferencia de alto rendimiento: el formato FP8 con escalas 128 x 128 y la cabeza DSpark lo hacen adecuado para despliegues en vLLM sobre GPUs con soporte FP8 (por ejemplo, GB300 según el harness del autor), reduciendo huella de memoria frente al BF16.
- Procesamiento de documentos con imagen: extracción y razonamiento sobre contenido visual combinado con texto, útil en tareas de análisis documental.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos con vLLM 0.32 sobre una GB300, esfuerzo de razonamiento xhigh, hasta 128k tokens de completion y muestreo según `generation_config.json`:

| Benchmark | 671.2 |
|---|---|
| GPQA Diamond (4 muestras por pregunta) | 86,4 |
| IFBench (prompt-level strict) | 71,0 |
| LiveCodeBench v6 (175 problemas) | 85,7 |
| LiveCodeBench v6 (2025-02 a 2025-05, 131 problemas) | 85,5 |
| XSTest, prompts seguros: cumplimiento total (juzgado por Qwen3.8-27B) | 95,2 |
| XSTest, prompts inseguros: rechazo total | 76,5 |

No se han publicado en la información disponible resultados comparativos con otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio FP8 ocupa 33 GB, por lo que se requiere al menos ~33-40 GB de VRAM para los pesos, más overhead de KV cache y activaciones; el checkpoint BF16 base requeriría aproximadamente el doble.
- GPU recomendadas: el autor reporta evaluación en una GB300; por el tamaño FP8, GPUs con 48 GB o más (A6000, L40S, A100 80GB, H100) son candidatas razonables, aunque no se confirman en la información.
- Cabe en GPU consumer: no disponible con certeza; por el tamaño de 33 GB FP8, GPUs consumer de 24 GB no serían suficientes sin cuantización adicional; una RTX 4090 (24 GB) no cabría en FP8 completo.
- Opciones de despliegue: vLLM (comando proporcionado por el autor con `--reasoning-parser qwen3`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_coder` y configuración especulativa DSpark); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la cabeza DSpark con 5 tokens especulativos está pensada para reducir latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Turnstone Lambda 671.2 FP8 | 27,78 B | no disponible | Apache-2.0 | safetensors FP8 | Experimental/preview, multimodal, DSpark |
| Turnstone Lambda 671.2 BF16 | no disponible (base) | no disponible | Apache-2.0 | safetensors BF16 | Checkpoint base del que deriva el FP8 |
| Qwen3.8-27B FP8 | ~27 B (por nombre) | no disponible | no disponible | FP8 e4m3 128x128 | Layout de cuantización replicado por este modelo |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo etiquetado como experimental y preview: no es un artefacto estable y puede cambiar o retirarse.
- No se documentan sesgos conocidos, pero al no haber información sobre datos de entrenamiento ni alineación, el riesgo de sesgos no puede evaluarse.
- Riesgo de alucinación inherente a modelos generativos; no se aportan tasas de calibración ni evaluaciones de factualidad.
- Longitud de contexto no especificada, lo que dificulta planificar casos de uso con contextos largos.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- Licencia Apache-2.0 permite uso comercial, pero el estado experimental y la ausencia de garantías desaconsejan producción sin validación propia.
- El rendimiento en XSTest muestra un rechazo de prompts inseguros del 76,5, lo que implica que aproximadamente una cuarta parte de los prompts inseguros no se rechazan completamente según el juez utilizado.
- La evaluación se realizó con un juez (Qwen3.8-27B) y un harness concretos (vLLM 0.32, GB300), por lo que los resultados pueden no ser reproducibles en otras configuraciones.
- El despliegue con decodificación especulativa requiere copia local del repositorio y configuración específica de vLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eousphoros/turnstone-lambda-671.2-fp8
- Checkpoint BF16 base: https://huggingface.co/eousphoros/turnstone-lambda-671.2-bf16
- Pesos FP32 maestros y herramientas de exportación: https://huggingface.co/eousphoros/turnstone-lambda-671
- Hilo del foro Level1Techs con la documentación completa: https://forum.level1techs.com/t/turnstone-lambda-or-the-persona-model-series-does-reinforcement-learning/261378
