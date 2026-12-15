# GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-4bit

## Resumen

Qwen3.8-Flash-Next-FP8-Abliterated-MLX-4bit es una conversión no oficial, publicada por GCSA-AiLab, del modelo Qwen/Qwen3.8-Flash-Next-FP8 en formato MLX cuantizado a 4 bits y con ajustes experimentales para reducir el comportamiento de rechazo (abliteration). El modelo base pertenece a la familia Qwen3.8, es multimodal (visión-lenguaje) y está orientado a tareas de image-text-to-text y conversación multilingüe. La variante añade soporte para el backend MLX de Apple, pensado para ejecución en hardware Apple Silicon.

El repositorio contiene únicamente la versión 4-bit: 275 archivos de pesos que suman aproximadamente 162,139 GiB en disco, lo que refleja el tamaño elevado del modelo base. Requiere soporte de `qwen4_exp` en el runtime y, opcionalmente, archivos MTP separados para decodificación especulativa si el backend los admite. No es un lanzamiento oficial de Qwen y está destinado a investigación de comportamiento, evaluación autorizada y experimentos de despliegue.

Su relevancia radica en que permite probar un modelo de la familia Qwen3.8 en equipos Apple con cuantización 4-bit, aunque con advertencias importantes: los ajustes de abliteration pueden alterar las salvaguardas del modelo base y no garantizan mejor precisión ni capacidades sin cambios. La licencia aplicable es la Qwen Community License 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje), familia Qwen3.8; detalles internos no disponibles |
| Parametros totales | No disponible (el recuento del repo no está verificado y no se debe inferir) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX); el modelo base está en FP8 |
| Idiomas soportados | Multilingüe (lista concreta no disponible) |
| Licencia | Qwen Community License 1.0 (`qwen-community-license-1.0`) |
| Formato de pesos | MLX safetensors (275 archivos, ~162,139 GiB en disco) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3.8-Flash-Next-FP8, un modelo multimodal de la familia Qwen3.8 con pipeline image-text-to-text. La conversión a MLX 4-bit es una cuantización post-entrenamiento realizada por GCSA-AiLab, no un reentrenamiento. El repositorio incluye archivos MTP (multi-token prediction) opcionales, separados, que permiten decodificación especulativa si el runtime los soporta; el export requiere compatibilidad con `qwen4_exp`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF, DPO u otras técnicas de alineamiento. La variante "Abliterated" incorpora ajustes experimentales para modificar el comportamiento de rechazo, pero no se documentan los métodos concretos, el alcance de los cambios ni la evaluación de su impacto en capacidades.

## Capacidades

- Generación de texto y conversación multilingüe (idiomas concretos no listados).
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text, librería mlx-vlm).
- Razonamiento y respuesta conversacional multi-turno (sin datos cuantitativos de rendimiento).
- Decodificación especulativa mediante archivos MTP opcionales, si el backend lo permite.
- Comportamiento de rechazo reducido por abliteration (con caveats de seguridad).
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso.
- No se documenta modo de razonamiento con etiquetas think ni capacidades de audio.

## Casos de uso

- Investigación de comportamiento y seguridad: el modelo permite estudiar cómo la abliteration afecta al comportamiento de rechazo frente al modelo base, en entornos de evaluación controlados.
- Experimentación multimodal en Apple Silicon: uso de mlx-vlm para probar tareas de imagen-texto en equipos Mac con el backend MLX.
- Evaluación comparativa de cuantización: análisis de la degradación de calidad entre el FP8 original y la versión MLX 4-bit en tareas de visión-lenguaje.
- Prototipado de asistentes conversacionales multilingües en local, aprovechando el formato MLX para despliegue en hardware Apple.
- Pruebas de decodificación especulativa: validación de los archivos MTP en runtimes que soporten multi-token prediction.
- Desarrollo de pipelines de investigación reproducibles: el repositorio documenta hashes y fuentes para replicar experimentos con el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma fiable. El repositorio ocupa ~162,139 GiB en disco para los pesos 4-bit; la memoria en tiempo de ejecución será adicional y no está documentada.
- GPU recomendadas: hardware Apple Silicon con soporte MLX (modelos concretos no especificados).
- Cabe en GPU consumer: no confirmado; el tamaño en disco sugiere requisitos muy elevados, fuera de GPUs consumer convencionales.
- Opciones de despliegue: backend MLX con soporte `qwen4_exp` (por ejemplo, oMLX u otros runtimes MLX compatibles); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-4bit | No disponible | No disponible | MLX 4-bit | Qwen Community License 1.0 | Derivado no oficial con abliteration |
| Qwen/Qwen3.8-Flash-Next-FP8 | No disponible | No disponible | FP8 | Qwen Community License 1.0 | Modelo base oficial |
| GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX | No disponible | No disponible | MLX | Qwen Community License 1.0 | Versión MLX sin cuantizar a 4-bit |

No se dispone de datos de rendimiento para establecer comparativas cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- Los ajustes de abliteration pueden alterar las salvaguardas del modelo base; no hay garantía de que las capacidades permanezcan intactas.
- Reducir el rechazo no implica mayor precisión; las salidas pueden ser inexactas.
- Riesgo de alucinación inherente a modelos de lenguaje; no se documentan evaluaciones de fiabilidad.
- Licencia Qwen Community License 1.0: es necesario revisar los términos originales y conservar avisos de copyright y atribución al redistribuir.
- No es un lanzamiento oficial de Qwen; el soporte y la validación corren a cargo del usuario.
- Requiere un runtime con soporte `qwen4_exp`; una descarga correcta no garantiza que el modelo se ejecute.
- El tamaño en disco (~162,139 GiB) hace inviable el despliegue en la mayoría de entornos sin infraestructura específica.
- No se documentan idiomas concretos soportados ni longitud de contexto.
- Uso previsto: investigación de comportamiento, evaluación autorizada y experimentos de despliegue; no para actividades ilícitas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Licencia Qwen Community License 1.0: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Versión MLX sin cuantizar: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX
- Archivos MTP: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX/tree/966cd241b5db68d9a8c6e1a47cdb6e49b81c3c58/MTP
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-4bit/blob/main/docs/en.md
