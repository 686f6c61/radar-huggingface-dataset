# aweussom/gemma-4-E4B-it-int8-ov

## Resumen

`aweussom/gemma-4-E4B-it-int8-ov` es una exportación a OpenVINO INT8 del modelo multimodal `google/gemma-4-E4B-it` de Google, publicada por el usuario independiente aweussom. No se trata de un modelo nuevo ni de un fine-tune, sino de una conversión de pesos orientada a inferencia en hardware Intel (CPU, iGPU y GPU Arc), empaquetada con la librería `openvino` y cuantizada con NNCF. El pipeline declarado es `image-text-to-text`, es decir, un modelo de visión-lenguaje conversacional.

La particularidad de esta exportación frente a la versión oficial de Intel es que el grafo conserva las operaciones `ScaledDotProductAttention` fusionadas (42, una por capa), lo que permite a `openvino_genai` aplicar la transformación `SDPAToPagedAttention` y habilitar el backend de continuous batching con prefix (KV) caching. La exportación de Intel, trazada con atención descompuesta (42 nodos `SoftMax` en su lugar), no puede usar ese camino y queda sin caché de prefijo.

El autor marca el repositorio como superado desde el 11 de octubre de 2026: Intel reexportó su propio modelo el 17 de septiembre de 2026 con atención fusionada, con tiempos de turno idénticos y carga más rápida (17 s frente a 23-26 s), requiriendo OpenVINO 2026.4 o superior. Este repositorio se mantiene únicamente por compatibilidad con instalaciones existentes. El tamaño del repo es de 8,4 GB y acumula 9 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje) de la familia Gemma 4; 42 capas según los artefactos de la exportación |
| Parametros totales | no disponible (la nomenclatura E4B sugiere tamaño efectivo de 4B, sin confirmación en la información) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 asimétrico canal a canal (pesos), vía NNCF |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use |
| Formato de pesos | OpenVINO IR (`openvino_language_model.xml`/`.bin`, `openvino_tokenizer.xml`), no safetensors ni GGUF |
| Tamaño en disco | 7,8 GB (8,4 GB de repositorio) |
| KV cache | 84 KB por token |
| Versión de OpenVINO registrada | 2026.3.0-22451 |
| Toolchain de exportación | optimum-intel 2.2.0.dev0+e1de5be, transformers 5.5.4 |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base más allá de su naturaleza multimodal y del recuento de 42 capas en el grafo exportado. Se trata de un transformer de la familia Gemma 4 en variante instruct (`-it`), con torre de visión y pipeline `image-text-to-text`. Los detalles sobre número de tokens de entrenamiento, composición del dataset, fases de RLHF/DPO o innovaciones de atención no aparecen en la model card y se marcan como no disponibles.

Lo relevante técnicamente es el proceso de conversión. La exportación se realizó con `optimum-cli export openvino --task image-text-to-text --weight-format int8`, con la salvedad de que `optimum-intel` solo fija la implementación de atención para las clases listadas en `FORCE_ATTN_MODEL_CLASSES` (`phi3_v`, `gemma2`, `llama4`); `gemma4` no está incluida, de modo que el entorno de exportación determina si la atención queda fusionada o descompuesta. La cuantización INT8 es asimétrica y canal a canal sobre los pesos. Adicionalmente, la plantilla de chat queda embebida en `openvino_tokenizer.xml` en tiempo de exportación, por lo que editarla después no tiene efecto; la plantilla original de Google usa concatenación implícita de cadenas dentro de `raise_exception(...)`, sintaxis válida en Jinja2 pero rechazada por el parser C++ de `openvino_genai`, por lo que hubo de sustituirse en el directorio origen antes de exportar.

## Capacidades

- Generación de texto conversacional multi-turno con pipeline `image-text-to-text`.
- Comprensión de imágenes: la model card documenta pruebas de OCR de texto pequeño (incluida la lectura de un número de serie arbitrario), lectura de una rejilla de letras 3x3, conteo de objetos, reconocimiento de dígitos, colores y formas.
- Razonamiento visual básico sobre la imagen aportada en el turno.
- Soporte de prefix (KV) caching con continuous batching mediante `SchedulerConfig`, lo que habilita reutilización de prefijos largos y estables.
- Ejecución en CPU, iGPU y GPU Intel Arc a través de `openvino_genai.VLMPipeline`.
- Soporte de tool calling, function calling, agentes multi-paso, modo thinking o audio: no disponible en la información.

## Casos de uso

- Bucles de agente con system prompt largo y fijo: con un prefijo repetido de ~7,9k tokens, el modelo baja de 5,92 s en el primer turno a 1,16 s en los turnos 2 y 3, unas 2,6 veces más rápido por turno que la exportación de Intel. Es el escenario para el que se creó esta conversión.
- OCR y extracción de campos en documentos: la model card valida la lectura de texto pequeño y de un número de serie arbitrario, lo que encaja en digitalización de facturas, albaranes o etiquetas en entornos con hardware Intel.
- Inspección visual en línea de producción: conteo de objetos y verificación de colores y formas sobre imágenes capturadas, ejecutando en iGPU o GPU Arc sin depender de CUDA.
- Asistente conversacional con contexto visual persistente: al mantener el prefijo cacheado entre turnos, resulta adecuado para sesiones de chat donde el mismo contexto de sistema se reutiliza muchas veces.
- Despliegue en estaciones de trabajo sin GPU dedicada: al ser OpenVINO IR INT8, corre sobre CPU Intel con un consumo de memoria contenido (7,8 GB de pesos más 84 KB por token de KV).
- Servicio de inferencia local con NoLlama: el autor lo sirve a través de ese servidor, con prefix caching activado por defecto para slots VLM en GPU y CPU.
- Prototipado de aplicaciones de visión-lenguaje en portátiles con gráfica integrada Intel, donde otras rutas (CUDA, ROCm) no están disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí aporta una comparación de latencia medida en una Intel Arc Pro B60 (24 GB) con OpenVINO 2026.3 y un prefijo repetido de aproximadamente 7,9k tokens:

| Escenario | Turno 1 | Turno 2 | Turno 3 |
|---|---|---|---|
| `OpenVINO/gemma-4-E4B-it-int8-ov` | 2,63 s | 3,06 s | 3,03 s |
| Este repositorio | 5,92 s | 1,16 s | 1,16 s |

En calidad, la comparación sobre un conjunto de sondas idéntico (OCR de texto pequeño con número de serie arbitrario, lectura de rejilla 3x3, conteo de objetos, dígitos, colores y formas, más un control de texto) dio 7 de 7 respuestas idénticas byte a byte, incluidas las dos respuestas incorrectas de la exportación de Intel. El punto de equilibrio se alcanza en el tercer turno; en inferencia de una sola pasada con imagen, la exportación de Intel es más rápida en frío.

## Requisitos de hardware

- Almacenamiento: 7,8 GB de pesos en INT8, 8,4 GB de repositorio.
- Memoria para KV cache: 84 KB por token; un prefijo de 7,9k tokens ocupa aproximadamente 663 MB adicionales.
- GPU validadas: Intel Arc Pro B60 (24 GB) con OpenVINO 2026.3; el autor indica que la versión de Intel requiere OpenVINO 2026.4 o superior.
- Cabe en GPU de consumo: sí, en el ecosistema Intel (Arc A/B series e iGPU), al ser un INT8 de 7,8 GB. No es compatible con CUDA sin conversión adicional.
- Opciones de despliegue: `openvino_genai.VLMPipeline` con `SchedulerConfig` (prefix caching y continuous batching), servidor NoLlama del propio autor. No hay artefactos GGUF, por lo que llama.cpp, Ollama o vLLM no son aplicables directamente.
- Latencia: 1,16 s por turno con prefijo cacheado de ~7,9k tokens en Arc Pro B60; 5,92 s en el turno frío. Carga del modelo: 23-26 s en esta exportación frente a 17 s en la de Intel.
- Throughput agregado: no disponible.

## Comparativa con modelos similares

| Modelo | Formato | Cuantización | Tamaño | Prefix caching | Licencia | Estado |
|---|---|---|---|---|---|---|
| `aweussom/gemma-4-E4B-it-int8-ov` | OpenVINO IR | INT8 | 7,8 GB | Sí | Gemma | Superado, sin mantenimiento |
| `OpenVINO/gemma-4-E4B-it-int8-ov` | OpenVINO IR | INT8 | 7,8 GB | Sí (desde reexportación 2026-09-17) | Gemma | Recomendado por el autor |
| `OpenVINO/gemma-4-E2B-it-int4-ov` | OpenVINO IR | INT4 | no disponible | Sí | Gemma | Activo |
| `OpenVINO/gemma-4-26b-a4b-it-int4-ov` | OpenVINO IR | INT4 | no disponible | Sí | Gemma | Activo |

La diferencia funcional entre las dos primeras filas es únicamente el grafo de atención: 42 nodos `ScaledDotProductAttention` frente a 0 (42 `SoftMax`). Calidad idéntica en las pruebas del autor; la versión de Intel carga más rápido y es preferible para inferencia de una sola pasada, mientras que esta iguala en velocidad por turno una vez cacheado el prefijo.

## Limitaciones y advertencias

- Repositorio superado y sin mantenimiento desde el 11 de octubre de 2026; el propio autor recomienda migrar a la exportación de Intel.
- Requiere OpenVINO 2026.3 en esta build; la alternativa de Intel exige 2026.4 o superior, lo que puede romper instalaciones antiguas.
- El turno frío es más lento que la exportación de Intel (5,92 s frente a 2,63 s) por el prefilling del camino de continuous batching; sin precalentamiento, el primer usuario percibe esa penalización.
- Solo es utilizable en el stack OpenVINO; no hay GGUF ni safetensors, lo que excluye llama.cpp, Ollama, vLLM y TGI.
- La plantilla de chat está embebida en el tokenizador: modificarla a posteriori no tiene efecto y obliga a reexportar.
- La model card no documenta sesgos, tasas de alucinación, cobertura idiomática ni evaluación de seguridad; no hay datos para valorarlos.
- La cuantización INT8 puede degradar tareas de precisión fina; el autor solo verifica paridad con la exportación de Intel, no con el modelo en precisión completa.
- Licencia Gemma Terms of Use: uso comercial sujeto a los términos de Google, con las restricciones de redistribución que impone la licencia original.
- El modelo base es de Google; este repositorio solo redistribuye una conversión cuantizada y no añade garantías propias.
- El número de descargas (9) y la ausencia de likes indican una validación comunitaria mínima.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aweussom/gemma-4-E4B-it-int8-ov
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Exportación oficial de Intel (recomendada): https://huggingface.co/OpenVINO/gemma-4-E4B-it-int8-ov
- Exportación hermana INT4 E2B: https://huggingface.co/OpenVINO/gemma-4-E2B-it-int4-ov
- Exportación hermana INT4 26B-A4B: https://huggingface.co/OpenVINO/gemma-4-26b-a4b-it-int4-ov
- Servidor NoLlama del autor: https://github.com/aweussom/NoLlama
- Optimum Intel: https://github.com/huggingface/optimum-intel
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
