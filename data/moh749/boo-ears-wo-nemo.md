# MOH749/boo-ears-wo-nemo

## Resumen

Boo ears (Wolof) es un modelo de reconocimiento automático del habla (ASR) en streaming para wolof, obtenido mediante ajuste fino de `nvidia/nemotron-3.5-asr-streaming-0.6b` sobre las filas de wolof del corpus Bocalantics 2.0 (con el marcado de anotación eliminado). Lo publica el usuario MOH749 en Hugging Face bajo el identificador `MOH749/boo-ears-wo-nemo`, con el run de entrenamiento `boca2-wol-v1` de 8.000 pasos finalizado el 3 de octubre de 2026.

El modelo emplea una arquitectura FastConformer con decodificador RNNT y decodificación cache-aware, lo que permite transcripción incremental con ventanas de contexto configurables de 0,56 s (`att_context_size=[56,6]`) o 1,12 s (`[56,13]`). Cuenta con 648.268.960 parámetros y está distribuido en formato NeMo (`.nemo`), no en safetensors ni GGUF pese a la etiqueta `gguf` presente en los metadatos del repositorio.

Su relevancia radica en cubrir una lengua de bajos recursos como el wolof con un modelo de streaming de menos de 700 millones de parámetros, ajustado desde una base de NVIDIA bajo licencia OpenMDW-1.1, y con un WER de validación de 0,43 en la época 7. El repositorio incluye la receta de entrenamiento (`ears_run.py`) y una copia de los pesos con el slot de prompt de idioma renombrado a `wo` para habilitar `target_lang=wo`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador RNNT y decodificacion cache-aware en streaming |
| Parametros totales | 648.268.960 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de atencion configurables de 0,56 s (`[56,6]`) y 1,12 s (`[56,13]`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Wolof (`wo`) |
| Licencia | OpenMDW-1.1 (`other` en metadatos del Hub) |
| Formato de pesos | NeMo (`.nemo`); etiqueta `gguf` presente en metadatos, sin archivos GGUF descritos en la model card |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/nemotron-3.5-asr-streaming-0.6b`, un ASR en streaming de NVIDIA con arquitectura FastConformer y decodificador RNNT. El ajuste fino se realizó sobre las filas de wolof del corpus Bocalantics 2.0 (dataset `MOH749/Bocalantics-2.0`), con el marcado de anotación eliminado, durante 8.000 pasos en el run `boca2-wol-v1`, finalizado el 3 de octubre de 2026. La model card indica explícitamente que el modelo base no fue entrenado por el autor, solo ajustado.

La innovación operativa del ajuste es el renombrado del slot de prompt de idioma 105 a `wo`, de modo que el modelo puede invocarse con `target_lang=wo`. El repositorio publica la receta `ears_run.py` y los pesos finales en `boca2-wol-v1/final/boca2-wol-v1-wo.nemo`, que comparten pesos con `boca2-wol-v1.nemo` y solo difieren en la configuración. No se detallan en la información disponible el número de tokens de audio de entrenamiento, la composición completa del dataset ni el uso de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en streaming para wolof.
- Decodificación cache-aware con ventanas de contexto de 0,56 s y 1,12 s ajustables mediante `att_context_size`.
- Selección de idioma por prompt con `target_lang=wo` y eliminación de etiquetas de idioma con `strip_lang_tags=true`.
- Inferencia por lotes con manifiestos JSONL (`dataset_manifest`, `batch_size`).
- Ejecución de la inferencia de ejemplo mediante `speech_to_text_cache_aware_streaming_infer.py` de NeMo.
- No se documentan capacidades de visión, audio generativo, tool calling, razonamiento multietapa ni agentes.

## Casos de uso

- Transcripción en tiempo real de audio en wolof: el modelo procesa flujos con ventanas de 0,56 s, adecuado para subtitulado o dictado en directo con latencia baja gracias a la decodificación cache-aware.
- Atención al cliente en wolof: se puede integrar en un pipeline de llamadas que transcriba cada turno y entregue el texto a un sistema posterior, usando `target_lang=wo` para evitar confusiones de idioma.
- Generación de subtítulos para medios en wolof: la inferencia por lotes sobre manifiestos JSONL permite procesar ficheros de audio completos y producir transcripciones con marcas de tiempo.
- Evaluación y grabación de corpus lingüísticos: el modelo sirve para preanotar audio en wolof y acelerar la creación de datasets, con revisión humana posterior dado el WER de 0,43.
- Transcripción de reuniones y notas de voz: al caber en GPUs de consumo por su tamaño de 648 millones de parámetros, permite desplegar transcripción local sin enviar audio a servicios externos.
- Integración en aplicaciones de accesibilidad: dictado por voz en wolof dentro de aplicaciones móviles o de escritorio, con la inferencia ejecutada en servidor o en local según el hardware disponible.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| WER de validación | 0,43 | Época 7, evaluación del 3 de octubre de 2026 sobre el conjunto de validación de Bocalantics 2.0 |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o GSM8K, no aplicables a un modelo ASR) en la información disponible, ni comparativas con otros modelos ASR en wolof.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 648 millones de parámetros en precisión completa el peso ronda los 2,6 GB en FP32 y cerca de 1,3 GB en BF16/FP16, más el estado de la caché de streaming.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, cabría en GPUs de consumo como RTX 4090, RTX 3090 o RTX 4080.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4 GB de VRAM en BF16, aunque no hay mediciones publicadas.
- Opciones de despliegue: NeMo (script `speech_to_text_cache_aware_streaming_infer.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la latencia depende de la ventana configurada (0,56 s o 1,12 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOH749/boo-ears-wo-nemo | 648.268.960 | Ventanas de 0,56 s y 1,12 s | WER validación 0,43 | OpenMDW-1.1 | Hugging Face, formato NeMo |
| nvidia/nemotron-3.5-asr-streaming-0.6b | no disponible en la información | no disponible en la información | no disponible en la información | OpenMDW-1.1 | Hugging Face, formato NeMo |
| Otros modelos ASR en wolof | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos para establecer una comparativa de rendimiento; la única comparación directa posible es con el modelo base, del que esta ficha no incluye cifras.

## Limitaciones y advertencias

- El WER de validación de 0,43 es alto: aproximadamente cuatro de cada diez palabras se transcriben incorrectamente, lo que limita su uso en producción sin revisión humana.
- Solo cubre wolof; no hay evidencia de generalización a otras lenguas ni de mezcla de idiomas en la misma grabación.
- Riesgo de alucinación en audio con ruido, silencios largos o vocabulario fuera del dominio del corpus Bocalantics 2.0, dado el tamaño reducido del ajuste (8.000 pasos).
- La licencia OpenMDW-1.1 se hereda del modelo base y obliga a conservar la licencia y los avisos, así como a citar y acreditar a NVIDIA; conviene revisar los términos completos antes de un uso comercial.
- El repositorio ocupa 69,0 GB y contiene múltiples artefactos de entrenamiento; para inferencia debe usarse únicamente `boca2-wol-v1/final/boca2-wol-v1-wo.nemo`.
- La etiqueta `gguf` aparece en los metadatos del Hub, pero la model card no describe archivos GGUF ni cuantizaciones; no debe asumirse su disponibilidad.
- No hay información sobre sesgos demográficos, dialectales ni de género en el rendimiento del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MOH749/boo-ears-wo-nemo
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Dataset Bocalantics 2.0: https://huggingface.co/datasets/MOH749/Bocalantics-2.0
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Script de inferencia citado: `NeMo/examples/asr/asr_cache_aware_streaming/speech_to_text_cache_aware_streaming_infer.py` (repositorio NeMo; sin URL incluida en la información disponible)
- Nombre anterior del repositorio: MOH749/yaatal-ears-nemotron-wol (sin URL incluida en la información disponible)
