# Lucebox/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es la distribución en formato GGUF de Muse-Glimmer-1.5-30B, un modelo multimodal de tipo image-text-to-text desarrollado por Meta Superintelligence Labs. Este repositorio, publicado por Lucebox, contiene copias byte a byte idénticas de los ficheros GGUF del repositorio oficial `meta-models/Muse-Glimmer-1.5-30B-GGUF` (revisión `916bf4e6737f6e99751310a7d4c569f21da516aa`), alojadas en un único punto de descarga para el motor de inferencia Lucebox.

El paquete incluye tres artefactos: los pesos principales cuantizados en `INT4-Q4_K` (15,7 GB), un drafter especulativo `DFlash2` también en `INT4-Q4_K` (1,9 GB) y un proyector de visión `mmproj` en `INT4` (1,7 GB). Los metadatos del Hub indican 27.854.794.240 parámetros de pesos completos, lo que sitúa al modelo en la categoría de ~28B.

Su relevancia práctica radica en que permite ejecutar un modelo multimodal de ~28B con decodificación especulativa y atención paginada en una única GPU de consumo profesional (Radeon AI PRO R9700 de 32 GB), con contexto de 65.536 tokens y soporte para 8 usuarios concurrentes, algo poco habitual en modelos de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se detalla en la informacion proporcionada) |
| Parametros totales | 27.854.794.240 (~27,9B) segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (configuracion medida en Lucebox) |
| Tipos de cuantizacion | INT4-Q4_K (pesos principales y drafter), INT4 (proyector de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con USAGE_POLICY.md adicional) |
| Formato de pesos | GGUF (3 ficheros: modelo principal, drafter DFlash2, mmproj) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada: no se especifica si es un transformer denso, MoE o híbrido, ni el número de capas, cabezas de atención o dimensión de los estados ocultos. Tampoco hay datos sobre el corpus de entrenamiento, número de tokens, composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Lo que sí se documenta es el componente de inferencia: el modelo se acompaña de un drafter especulativo denominado `DFlash2`, que opera con bloques de 16 tokens y permite decodificación especulativa. En la configuración medida por Lucebox se emplea atención paginada nativa con `D=128` sobre RDNA4 WMMA y una caché KV de capa completa en `Q8_0`. El modelo base incluye además un codificador de percepción visual (`mmproj`) que habilita la entrada de imágenes junto con texto.

## Capacidades

- Generación de texto conversacional en modo multi-turno (etiqueta `conversational` en el Hub).
- Comprensión de imágenes y texto combinados (pipeline `image-text-to-text`), mediante el proyector de visión `mmproj`.
- Decodificación especulativa con el drafter `DFlash2`, con ganancias de velocidad notables frente a la generación autorregresiva sin drafter.
- Atención paginada con soporte de múltiples slots concurrentes (configuración de 8 slots sobre 64K de contexto).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan en la información disponible capacidades de tool calling, function calling, razonamiento multi-paso, modo thinking ni soporte de audio.

## Casos de uso

- Asistente multimodal conversacional: el modelo acepta imágenes y texto en el mismo turno gracias al proyector `mmproj`, lo que permite responder preguntas sobre capturas, documentos escaneados o fotografías dentro de una conversación de hasta 65.536 tokens de contexto.
- Generación de código interactiva: con decodificación especulativa `DFlash2` en modo greedy se alcanzan 152,6 tok/s en un solo usuario sobre una R9700, un rendimiento adecuado para autocompletado y generación de código en herramientas de desarrollo local.
- Servicio de chat multiusuario autoalojado: la configuración de 8 slots paginados sobre 64K de contexto y 379,9 tok/s agregados permite atender a varios usuarios simultáneamente en una única GPU de 32 GB, sin depender de infraestructura en la nube.
- Procesamiento de documentos largos con imágenes: la ventana de 65.536 tokens combinada con entrada visual sirve para analizar informes, contratos o manuales con figuras y tablas en una sola pasada.
- Redacción y resumen de prosa: el modo de decodificación con `temp=1.0` y drafter DFlash2 rinde 87,8 tok/s, suficiente para tareas de generación de texto largo en local.
- Despliegue en estaciones de trabajo con GPU AMD: el soporte nativo de RDNA4 WMMA y la pila de ~20 GiB permiten ejecutar el modelo completo en una Radeon AI PRO R9700 sin recurrir a hardware de centro de datos.
- Evaluación e investigación de decodificación especulativa: el repositorio incluye el drafter `DFlash2` como fichero independiente, lo que facilita experimentar con configuraciones de bloque y comparar latencias frente a la generación autorregresiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se documentan mediciones de rendimiento de inferencia con el motor Lucebox sobre una Radeon AI PRO R9700 (contexto de 65.536 tokens, KV `Q8_0` de capa completa, `DFlash2` con bloque 16, atención paginada RDNA4 WMMA con `D=128`):

| Carga de trabajo | Velocidad |
|---|---|
| Decode, 1 usuario AR (sin drafter) | 34,5 tok/s |
| Decode, 1 usuario prosa (`temp=1.0`, DFlash2) | 87,8 tok/s |
| Decode, 1 usuario código (greedy, DFlash2) | 152,6 tok/s |
| Decode, 8 usuarios concurrentes (agregado, DFlash2 + paginada) | 379,9 tok/s |
| Prefill, prompt de 2K–4K | 1.484–1.656 tok/s |

## Requisitos de hardware

- VRAM estimada: los tres ficheros GGUF suman aproximadamente 19,2 GB (15,7 GB + 1,9 GB + 1,7 GB). Con la caché KV paginada de 64K y 8 slots en `Q8_0`, el conjunto ocupa unos 20 GiB, según las mediciones de Lucebox.
- GPU recomendada: Radeon AI PRO R9700 de 32 GB, la configuración sobre la que se han publicado las cifras de rendimiento.
- Cabe en GPU de consumo profesional de 32 GB; no se documenta si cabe en tarjetas de 24 GB o menos con contexto reducido.
- Opciones de despliegue: motor Lucebox (`luce_server` con soporte HIP/ROCm), con ficheros descargados vía `hf download`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: 34,5 tok/s sin drafter y hasta 152,6 tok/s con `DFlash2` en un usuario; 379,9 tok/s agregados con 8 usuarios concurrentes; prefill de 1.484–1.656 tok/s para prompts de 2K–4K.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de seguridad del modelo en la información disponible.
- No hay datos sobre tasas de alucinación ni sobre el comportamiento del modelo en tareas de razonamiento o matemáticas.
- Los idiomas soportados no están especificados; no puede asumirse cobertura multilingüe más allá de lo que indique la documentación del modelo base.
- La licencia es Apache 2.0, pero el repositorio incluye un `USAGE_POLICY.md` adicional que debe revisarse antes de un uso comercial en producción.
- Este repositorio es una réplica de los ficheros oficiales de `meta-models/Muse-Glimmer-1.5-30B-GGUF`; las actualizaciones del modelo base no se reflejarán automáticamente aquí.
- Las cifras de rendimiento publicadas corresponden exclusivamente al motor Lucebox sobre una Radeon AI PRO R9700; el rendimiento en otras pilas de inferencia o GPUs no está documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria publicada.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que requieran invocación de funciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucebox/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF oficial del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
