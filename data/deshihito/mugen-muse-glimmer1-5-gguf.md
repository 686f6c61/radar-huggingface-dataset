# deshihito/Mugen-Muse-glimmer1.5-GGUF

## Resumen

Mugen-Muse-glimmer1.5-GGUF es una conversión a GGUF del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario deshihito. No se trata de un modelo nuevo: los pesos son idénticos a los del modelo base, pero se acompañan de una capa de gestión de memoria denominada Mugen que permite ampliar la ventana de contexto efectiva hasta 10 millones de tokens manteniendo un buffer residente de KV cache de tamaño acotado. Dentro de la ventana nativa de 1.048.576 tokens la salida es bit-exacta respecto al modelo oficial; más allá, las 13 capas de atención completa paginan su caché KV y recuperan bajo demanda las páginas relevantes para la consulta actual.

El modelo tiene 27.854.794.240 parámetros (aproximadamente 27,9 mil millones) y pipeline image-text-to-text, lo que indica capacidades de visión además de generación de texto. La relevancia actual radica en que propone una solución práctica al cuello de botella de memoria en contextos largos: el KV cache residente permanece constante independientemente de la longitud de la conversación, y las sesiones pueden guardarse en disco, reanudarse en otro proceso, bifurcarse y revertirse. La verificación del autor está en curso (Kaggle T4 x2, iniciada el 2026-12-23), por lo que parte de los resultados de rendimiento aún no están consolidados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 13 capas de atención completa y 39 capas de atención deslizante (sliding attention); multimodal image-text-to-text |
| Parametros totales | 27.854.794.240 (~27,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens nativos; hasta 10M tokens con paginación Mugen |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), más projector de visión `mmproj` y modelo draft `dflash` |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal de 27,9 mil millones de parámetros con una configuración híbrida de atención: 13 capas de atención completa y 39 capas de atención deslizante, según se desprende de la descripción de Mugen sobre el comportamiento de paginación. El pipeline es image-text-to-text, con un projector de visión separado (`mmproj-Muse-Glimmer-1.5-30B`). La conversión a GGUF fue realizada por ggml-org y copiada del lado del servidor; el modelo base es meta-models/Muse-Glimmer-1.5-30B.

La innovación técnica destacable es el mecanismo Mugen de paginación de KV cache: dentro de la ventana nativa de 1.048.576 tokens la inferencia es bit-exacta con el modelo oficial; más allá, las capas de atención completa trasladan los tokens antiguos a páginas y recuperan las páginas relevantes para la consulta actual dentro de una ventana residente acotada. Se incluye además un modelo draft (`dflash-*`) para decodificación especulativa y dos runtimes: `mugen_llama_cli` (integración con llama.cpp, requiere b10353 o superior para la arquitectura `muse-glimmer`) y un harness de transformers (`mugen_glimmer/`). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (hasta 10M tokens con paginación).
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text, con projector de visión).
- Razonamiento sobre documentos extensos mediante recuperación selectiva de páginas del KV cache.
- Persistencia de sesiones: guardado en disco, reanudación en un proceso nuevo, bifurcación y rollback.
- Decodificación especulativa mediante modelo draft incluido (`dflash`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Modo de razonamiento extendido (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: el modelo puede ingerir un documento completo (`--ingest-file`) y responder preguntas sobre él; la paginación Mugen permite procesar corpus de varios millones de tokens sin crecer en VRAM, como demuestra el caso de la aguja plantada al inicio de un documento de ~6k tokens respondida correctamente.
- Asistentes conversacionales de sesión larga: el KV cache residente permanece constante independientemente de la duración de la conversación, lo que hace viable mantener sesiones de días o semanas sin reiniciar el contexto.
- Auditoría y trazabilidad de sesiones: las sesiones pueden guardarse, reanudarse en otro proceso, bifurcarse y revertirse, lo que resulta adecuado para flujos con necesidad de rollback o comparación de ramas de razonamiento.
- Procesamiento de imágenes con contexto largo: al ser un modelo image-text-to-text, puede combinar entrada visual con documentos extensos, por ejemplo para revisar capturas o diagramas junto a especificaciones técnicas largas.
- Búsqueda y respuesta sobre bases documentales: la recuperación selectiva de páginas funciona como un mecanismo de atención sobre fragmentos relevantes, útil en escenarios de question answering sobre repositorios de documentación.
- Despliegue en hardware limitado: las cuantizaciones Q4_K_M (17,9 GiB) y Q8_0 (27,6 GiB) permiten ejecutar el modelo en GPUs de consumo o en configuraciones multi-GPU modestas mediante llama.cpp.
- Evaluación de técnicas de contexto largo: el harness de transformers incluido (`kaggle/verify_mugen.py`) mide bit-exactitud, recall de aguja, NLL de respuesta y cola, velocidad y estabilidad de offset de posición hasta 10M, lo que lo convierte en una herramienta para investigación en memoria de atención.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que la verificación está en curso (Kaggle T4 x2, iniciada el 2026-12-23) y que los resultados se publicarán cuando finalice. Los únicos datos de verificación disponibles son cualitativos: el GGUF BF16 con ventana residente de 1.792 slots respondió correctamente a una aguja plantada al inicio de un documento de ~6k tokens, también tras reanudar la sesión guardada en un proceso nuevo. Las builds Q4_K_M y Q8_0 se detienen actualmente en la sonda de invariancia de desplazamiento de KV de Mugen, porque las 39 capas de atención deslizante de Glimmer rompen la suposición de desplazamiento que la integración con llama.cpp comprueba antes de paginar; existe un fallback de re-decodificación en el CLI cuya verificación está pendiente.

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 ~51,9 GiB; Q8_0 ~27,6 GiB; Q4_K_M ~17,9 GiB (tamaños de fichero GGUF; el KV cache residente de Mugen es acotado y constante, por lo que no crece con la longitud de la conversación).
- GPU recomendadas: para BF16, A100 80GB o H100; para Q8_0, A100 40GB o dos GPUs de 24GB; para Q4_K_M, una RTX 4090 (24GB) o similar.
- Cabe en GPU de consumo: sí, con Q4_K_M en GPUs de 24GB (RTX 4090, RTX 3090) o en configuraciones multi-GPU de 16GB.
- Opciones de despliegue: llama.cpp (requiere b10353 o superior para la arquitectura `muse-glimmer`) mediante `mugen_llama_cli`; transformers mediante `mugen_glimmer/`; compatible con endpoints.
- Latencia y throughput estimados: no disponible; la verificación de velocidad está pendiente en el harness de Kaggle.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (multimodales de ~28B con contexto extendido) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Batch size 1 más allá de la ventana directa: no se soporta procesamiento por lotes cuando se activa la paginación.
- El recall es selectivo, no sin pérdida: una página que no se recupera no atiende, por lo que puede perderse información relevante si el mecanismo de selección falla.
- Las builds cuantizadas Q4_K_M y Q8_0 no han superado todavía la sonda de invariancia de desplazamiento de KV; su verificación a través del fallback de re-decodificación está pendiente.
- La verificación completa (bit-exactitud, recall, NLL, velocidad, estabilidad hasta 10M) está en curso y los resultados no están consolidados.
- Idiomas soportados no especificados; no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación: no se han publicado evaluaciones al respecto.
- Sesgos conocidos: no disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base (meta-models/Muse-Glimmer-1.5-30B) y de la conversión GGUF de ggml-org.
- El repositorio ocupa 120,6 GB, lo que implica requisitos de almacenamiento considerables para descargar todas las variantes.

## Enlaces

- Hugging Face: https://huggingface.co/deshihito/Mugen-Muse-glimmer1.5-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Conversión GGUF de ggml-org: https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF
- Repositorio Mugen: https://github.com/deshihito/Mugen
