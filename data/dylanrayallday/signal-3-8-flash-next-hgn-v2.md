# dylanrayallday/Signal-3.8-Flash-Next-HGN-v2

## Resumen

Signal-3.8-Flash-Next-HGN-v2 es una conversión cuantizada del modelo Qwen3.8-Flash-Next al formato HGN (Halogen), publicada por el usuario dylanrayallday (con atribución a Quat3rnion) el 12 de diciembre de 2026. No se trata de un modelo entrenado desde cero, sino de un artefacto de conversión derivado de una cuantización GGUF Q8_0 intermedia del modelo base de Qwen, con los tensores auxiliares de MTP y visión reconstruidos a partir del repositorio original en BF16.

La publicación es de tipo "baseline-plus-delta": el repositorio no contiene un paquete autónomo, sino únicamente los ficheros de runtime que difieren byte a byte de una línea base inmutable (peonist-ai/halogen-qwen3.8-flash-next en la revisión 5cc17cea1a10b502b4a5db41d8d2b1a0f22dba26), más metadatos de procedencia y un ensamblador que reconstruye el paquete completo de 14 ficheros. El tamaño del repo es de 118,8 GB.

El modelo hereda la arquitectura y capacidades del Qwen3.8-Flash-Next original (no documentadas en la información disponible), y su relevancia es principalmente como pieza de infraestructura para quienes necesitan ejecutar el modelo en el runtime Halogen con verificación de procedencia e integridad criptográfica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.8-Flash-Next; detalles no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion HGN (formato Halogen); origen Q8_0 GGUF |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como "other") |
| Formato de pesos | HGN (model.hgn, ngram.hgn, vision.hgn); origen GGUF Q8_0 |
| Tamano del paquete ensamblado | 118.812.702.598 bytes (14 ficheros) |
| Tensores de origen | 1.658 |
| Tensores de salida | 2.349 |
| Payload verificado | 118.785.466.780 bytes |
| Repositorio | 118,8 GB (delta, no snapshot completo) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base Qwen3.8-Flash-Next (número de capas, dimensión oculta, mecanismo de atención, si es denso o MoE). Lo que sí se documenta es el proceso de conversión: se parte del fichero `Q8_0/Signal-3.8-Flash-Next-Q8_0.gguf` (188.225.032.736 bytes, SHA-256 `98fb2414...a66cdd`) del repositorio agentionai/Signal-3.8-Flash-Next-GGUF en la revisión inmutable `4d30467d...`, y se convierte con la herramienta `bf16-to-hgn` 0.1.0, perfil v2, semilla 0, 2 hilos, haz HT de 128, backends HIP para HT e I4R y CPU para Q4CP.

Los tensores auxiliares MTP y de visión se reconstruyeron a partir de los tensores originales de Qwen/Qwen3.8-Flash-Next en la revisión `de4b8e4d...`. La verificación de decodificación HIP completa attestó 1.658 tensores de origen, 2.349 de salida y 118.785.466.780 bytes de payload. Se incluye la plantilla de chat exacta del GGUF de Signal, con el `tokenizer_config.json` modificado únicamente en el campo `chat_template`. El manifiesto de conversión (`conversion-manifest.json`) se publica sin modificar, con SHA-256 `f1afa092...fb7df4`. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF/DPO.

## Capacidades

- Generación de texto: el pipeline declarado es text-generation.
- Razonamiento multi-paso: se infiere del modelo base Qwen3.8-Flash-Next, aunque no se detalla en la información disponible.
- Visión: se incluye un fichero `qwen38-flash-next-vision.hgn` (897.916.416 bytes), lo que indica soporte de entrada multimodal de imagen, aunque las capacidades concretas no están documentadas.
- MTP (multi-token prediction): los tensores MTP convertidos se incluyen en el paquete principal `model.hgn`, lo que sugiere soporte de decodificación especulativa o predicción multi-token.
- N-gram: se incluye `qwen38-flash-next-ngram.hgn` (51.200.246.084 bytes), probablemente para decodificación asistida por n-gramas.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue en el runtime Halogen: el paquete está diseñado para ensamblarse y ejecutarse con el runtime HGN, lo que permite a equipos de infraestructura ejecutar Qwen3.8-Flash-Next con verificación de integridad byte a byte mediante SHA-256 de cada fichero.
- Auditoría de procedencia de modelos: los manifiestos `assembly-manifest.json`, `conversion-manifest.json` y `provenance/conversion.json` permiten reconstruir la cadena de custodia desde el BF16 original hasta el artefacto final, útil en entornos regulados que exigen trazabilidad.
- Investigación en cuantización: sirve como caso de estudio reproducible de conversión GGUF Q8_0 a HGN con perfiles y semillas fijas, para comparar fidelidad numérica entre formatos.
- Evaluación de decodificación especulativa: la inclusión de tensores MTP y n-gram en el paquete permite experimentar con decodificación asistida y medir su impacto en latencia.
- Réplica de entornos de producción: al fijar revisiones inmutables y hashes, facilita la reconstrucción exacta de un entorno de inferencia en otra máquina Linux con soporte de `renameat2`.
- Integración multimodal: el fichero de visión separado permite desplegar la rama de imagen de forma independiente del checkpoint principal, útil en pipelines que solo procesan texto y quieren ahorrar espacio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La verificación documentada (1.658 tensores de origen, 2.349 de salida, 118.785.466.780 bytes de payload) attesta la corrección numérica y de procedencia de la conversión, no la calidad de las tareas del modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El payload del modelo principal (`model.hgn`) es de 66.687.683.040 bytes (~62,1 GiB), por lo que la inferencia requiere al menos esa cantidad de memoria más overhead del runtime.
- El fichero n-gram añade 51.200.246.084 bytes (~47,7 GiB) y el de visión 897.916.416 bytes (~856 MiB); el paquete completo ensamblado ocupa 118.812.702.598 bytes (~110,6 GiB).
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, el checkpoint principal no cabe en GPUs de consumo de 24 GB (RTX 4090) ni de 48 GB; requeriría GPUs de 80 GB (A100, H100) o configuraciones multi-GPU.
- Consumer GPU: no cabe en ninguna GPU de consumo actual con el formato HGN publicado.
- Opciones de despliegue: runtime Halogen (HGN); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Requisitos de plataforma: Linux con soporte de `renameat2` atómico, Python 3 y el paquete oficial `huggingface_hub` para el ensamblado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Signal-3.8-Flash-Next-HGN-v2 | no disponible | no disponible | HGN (delta) | qwen-community-license-1.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | BF16 (safetensors) | qwen-community-license-1.0 | Hugging Face (oficial) |
| agentionai/Signal-3.8-Flash-Next-GGUF | no disponible | no disponible | GGUF Q8_0 | no disponible | Hugging Face |
| peonist-ai/halogen-qwen3.8-flash-next | no disponible | no disponible | HGN (baseline) | no disponible | Hugging Face (línea base requerida) |

La información disponible no permite comparar parámetros, contexto ni rendimiento entre estos artefactos; solo se documenta la relación de derivación (Qwen BF16 → Signal GGUF Q8_0 → HGN v2 sobre baseline Halogen).

## Limitaciones y advertencias

- No es un snapshot autónomo: requiere descargar la línea base inmutable peonist-ai/halogen-qwen3.8-flash-next en la revisión `5cc17cea1a10b502b4a5db41d8d2b1a0f22dba26` y ejecutar el ensamblador para obtener los 14 ficheros de runtime.
- La conversión parte de un GGUF Q8_0 intermedio, no del BF16 original; el propio autor advierte que no hay equivalencia numérica con BF16.
- Los tensores auxiliares MTP y visión se reconstruyeron desde Qwen original; la afirmación del publicador de Signal de que son inmutables es procedencia, no comparación byte a byte contra los tensores cuantizados de Signal.
- La plantilla de chat y el `tokenizer_config.json` no deben sustituirse por versiones de la línea base aunque otros activos del tokenizer coincidan.
- No se deben sustituir los ficheros `model.hgn`, `ngram.hgn` o `vision.hgn` por los de la línea base ni por los de otra plantilla/config de Signal.
- Licencia qwen-community-license-1.0: es necesario revisar sus términos para uso comercial; la model card la etiqueta como "other".
- Sesgos, riesgo de alucinación y limitaciones idiomáticas: no disponibles en la información proporcionada.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de uso en producción.
- Requiere Linux con `renameat2` atómico; no se documenta soporte en macOS ni Windows.
- La verificación HIP attesta integridad numérica y de procedencia, no calidad de tareas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dylanrayallday/Signal-3.8-Flash-Next-HGN-v2
- Repositorio atribuido: https://huggingface.co/Quat3rnion/Signal-3.8-Flash-Next-HGN-v2
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Revisión del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/tree/de4b8e4d43b917e7706784d8bb445c9af86a3540
- Licencia Qwen community: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/de4b8e4d43b917e7706784d8bb445c9af86a3540/LICENSE
- GGUF de origen: https://huggingface.co/agentionai/Signal-3.8-Flash-Next-GGUF/tree/4d30467d9f087cd88640762808c05d14131a329b
- Línea base Halogen: https://huggingface.co/peonist-ai/halogen-qwen3.8-flash-next/tree/5cc17cea1a10b502b4a5db41d8d2b1a0f22dba26
