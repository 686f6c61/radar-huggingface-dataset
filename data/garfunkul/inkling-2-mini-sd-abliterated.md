# garfunkul/Inkling-2-Mini-SD-Abliterated

## Resumen

Inkling-2-Mini-SD-Abliterated es un checkpoint derivado (etiquetado como HC1) del modelo Inkling-2-Mini de Thinking Machines Lab, publicado por el usuario garfunkul bajo licencia Apache 2.0. Se trata de una fusión de pesos que combina el modelo original con el checkpoint "Heretic" de Infatoshi, aplicando multiplicadores independientes por grupo de pesos para modificar el comportamiento de rechazo del modelo base. El resultado es un modelo con pesos modificados que, según el autor, muestra menos aperturas de rechazo en pruebas locales, aunque una respuesta puede seguir declinando más adelante en la conversación.

El modelo está orientado a decodificación especulativa y se distribuye con un runtime propio (TensorFold) y varios borradores compatibles (DFlash2, DSpark). El repositorio incluye scripts de despliegue para vLLM nativo en RTX 5090, con contextos de 4.096 tokens en el lanzador vLLM y hasta 65.536 tokens en el lanzador por defecto. La arquitectura subyacente es la del Inkling-2-Mini original, con mecanismos de loop-controller y proyecciones de expertos enrutados, cuantizados en 8 bits mediante modelopt.

La relevancia de este checkpoint radica en su enfoque experimental: documenta de forma transparente qué fracciones de los cambios de pesos se aplicaron (105% en proyecciones de salida de atención, 95% en ganancias del loop-controller, 100% en proyecciones de salida de expertos enrutados) y proporciona un recibo de exportación con 116 tensores. Es un caso de estudio sobre modificación selectiva de pesos y su impacto en el comportamiento de rechazo, más que un modelo de propósito general listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con loop-controller y expertos enrutados (MoE), según la arquitectura del modelo base Inkling-2-Mini |
| Parametros totales | No disponible (el recuento de parámetros no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 4.096 tokens en el lanzador vLLM R9; 65.536 tokens en el lanzador por defecto con DFlash2 |
| Tipos de cuantizacion | 8-bit (modelopt); pesos de atención y controlador en BF16; proyecciones de expertos requantizadas al formato original |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shard principal con 116 tensores, incluidos 32 de cuantización; archivo raíz `mtp.safetensors`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Inkling-2-Mini original de Thinking Machines Lab, que incluye un loop-controller con ganancias para atención, claves, valores y MLP, así como proyecciones de expertos enrutados. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

Lo distintivo de este checkpoint es el proceso de fusión: HC1 utiliza las diferencias de pesos entre el Inkling-2-Mini original y el checkpoint Heretic de Infatoshi, aplicando un multiplicador independiente por grupo de pesos. La tabla del autor detalla las fracciones aplicadas: 105% en proyecciones de salida de atención (18 entradas), 95% en ganancias del loop-controller para atención, claves, valores y MLP (48 entradas), y 100% en proyecciones de salida de expertos enrutados (18 entradas). Las escalas y máximos de cuantización de expertos se recalcularon (18 escalas y 14 máximos). Las proyecciones de expertos se desquantizaron para la mezcla y se requantizaron en los formatos originales.

El tokenizador, la plantilla de chat, las configuraciones de modelo y generación, la configuración del procesador, la configuración de cuantización, el índice de shards y el archivo raíz `mtp.safetensors` son idénticos byte a byte al checkpoint original de Inkling. El autor proporciona un archivo `SHA256SUMS` para verificar la integridad de los archivos descargados.

## Capacidades

- Generación de texto y razonamiento, heredadas del modelo base Inkling-2-Mini.
- Decodificación especulativa con varios borradores compatibles: DFlash2 (incluido en `drafters/dflash2/`), DSpark (archivo MTP raíz original), DSpark-L0L2 (MTP modificado en `drafters/dspark-L0L2/`) y modo sin borrador (verificador solo).
- Modo de pensamiento (etiquetas think) heredado de la arquitectura del modelo base, según la model card del padre.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponibles.
- Comportamiento de rechazo modificado: según el autor, muestra menos aperturas de rechazo en pruebas locales, aunque puede declinar más adelante en la conversación.

## Casos de uso

- Evaluación de técnicas de modificación de pesos: el checkpoint documenta de forma transparente las fracciones de cambio aplicadas por grupo de pesos, lo que permite estudiar cómo afecta la mezcla selectiva al comportamiento de rechazo en comparación con el modelo original y con el checkpoint Heretic.
- Investigación sobre decodificación especulativa: el repositorio incluye cuatro configuraciones de borrador (DFlash2, DSpark, DSpark-L0L2 y verificador solo) con scripts de verificación de aceptación (`runtime/check-spec.py`), útil para medir tasas de aceptación y throughput en distintos esquemas de drafting.
- Despliegue en vLLM nativo sobre RTX 5090: el lanzador `runtime/serve-vllm-r9.sh` permite servir el modelo con scheduling de vLLM y contexto de 4.096 tokens, con opción de proyecciones de atención FP8 (R6b) o BF16 (`HC1_R6B=0`).
- Benchmarking de kernels SM120: el runtime TensorFold incluye kernels personalizados para SM120, script de build y benchmark, lo que permite evaluar operaciones portadas en hardware RTX 5090.
- Estudio de seguridad y alineación: al ser un derivado con comportamiento de rechazo alterado, puede usarse como caso de estudio sobre la robustez de las salvaguardas en modelos fusionados, comparando respuestas con el modelo original.
- Pruebas de integridad de artefactos: el archivo `SHA256SUMS` y el recibo de exportación de 116 tensores permiten validar la reproducibilidad y trazabilidad de la fusión en pipelines de MLOps.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor menciona "pruebas locales" que muestran menos aperturas de rechazo, pero no se proporcionan métricas cuantitativas, conjuntos de evaluación ni comparaciones numéricas con el modelo base o el checkpoint Heretic.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El tamaño del repositorio es de 21,8 GB, lo que da una referencia del espacio en disco necesario, pero el autor advierte que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: RTX 5090 (SM120) es el hardware objetivo documentado en los scripts de despliegue (`runtime/serve-vllm-r9.sh`, `runtime/serve-vllm-dspark.sh`, `runtime/serve.sh`). No se documentan requisitos para A100, H100 u otras GPU.
- ¿Cabe en GPU consumer? El único hardware consumer documentado es la RTX 5090; no se indica compatibilidad con otras GPU consumer.
- Opciones de despliegue: vLLM nativo (con imagen Docker fijada en `runtime/VLLM.md`), runtime TensorFold propio con kernels SM120, y lanzadores específicos para DFlash2 y DSpark. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El repositorio incluye un benchmark en el runtime R9, pero no se publican cifras en la información proporcionada.
- Requisitos de sistema: Linux compatible con RTX 5090; el autor indica que la decodificación especulativa requiere un runtime compatible y que cargar el modelo por sí solo no la habilita.

## Comparativa con modelos similares

| Modelo | Relación | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini (Thinking Machines Lab) | Modelo base original | No disponible | No disponible | No disponible en la información | Hugging Face (thinkingmachines/Inkling-2-Mini) |
| Inkling-2-Mini-heretic (Infatoshi) | Checkpoint fuente de la fusión | No disponible | No disponible | No disponible en la información | Hugging Face (Infatoshi/Inkling-2-Mini-heretic) |
| Inkling-2-Mini-SD-Abliterated (garfunkul) | Checkpoint HC1 derivado | No disponible | 4.096 / 65.536 tokens según lanzador | Apache 2.0 | Hugging Face (garfunkul/Inkling-2-Mini-SD-Abliterated) |

No se dispone de datos de benchmarks ni de parámetros verificados para establecer una comparación cuantitativa con los modelos fuente. La comparación se limita a la relación genealógica y a las diferencias documentadas en el proceso de fusión.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información proporcionada; el autor advierte que los resultados de seguridad y evaluación del modelo padre no establecen el comportamiento de este derivado.
- Comportamiento de rechazo: aunque muestra menos aperturas de rechazo en pruebas locales, una respuesta puede seguir declinando más adelante en la conversación. No es un modelo "sin restricciones" garantizado.
- Limitaciones de contexto: el lanzador vLLM R9 usa 4.096 tokens de contexto, mientras que el lanzador por defecto con DFlash2 usa 65.536 tokens; la diferencia entre configuraciones puede afectar a la calidad y al rendimiento.
- Limitaciones de idioma: no se especifican idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo depende de dos checkpoints fuente cuyas licencias no se detallan en la información proporcionada; conviene verificar las licencias de `thinkingmachines/Inkling-2-Mini` e `Infatoshi/Inkling-2-Mini-heretic` antes de uso comercial.
- Caveats para producción: el autor indica explícitamente que la decodificación especulativa requiere un runtime compatible y que cargar el modelo solo no la habilita. El lanzador R9 habilita por defecto proyecciones de atención FP8 (R6b), lo que puede cambiar las respuestas y reducir el KV cache disponible; para BF16 hay que ejecutar con `HC1_R6B=0`. El checkpoint HC1 depende de ambos checkpoints fuente y no es reproducible de forma independiente.
- Hardware: el despliegue documentado está limitado a Linux con RTX 5090 (SM120); no hay garantías para otras plataformas.
- Verificación: se recomienda ejecutar `sha256sum -c SHA256SUMS` tras la descarga para validar la integridad de los archivos.

## Enlaces

- Hugging Face: https://huggingface.co/garfunkul/Inkling-2-Mini-SD-Abliterated
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/fcd43a4241eb71e9f56f5f4d4bb125438cc613d9
- Checkpoint Heretic: https://huggingface.co/Infatoshi/Inkling-2-Mini-heretic/tree/704ca68a5f9caa32ca4f446f6783758db9b0ec5a
- Pesos DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2/tree/4f9088ea66c21f2b99ed657d1941c306b03e84d2
- Guía SM120: `runtime/sm120/README.md` (en el repositorio)
- Guía vLLM: `runtime/VLLM.md` (en el repositorio)
- Runtime R9: `runtime/README.md` (en el repositorio)
- Lanzamiento y sonda R6b/R7: `runtime/sm120/r67/README.md` (en el repositorio)
- Model card del padre: `PARENT_MODEL_CARD.md` (en el repositorio)
