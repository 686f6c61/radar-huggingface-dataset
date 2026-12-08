# mzakersh/NIL-Parsi-Sare-2B-MLX-8bit

## Resumen

NIL-Parsi-Sare-2B-MLX-8bit es un modelo de lenguaje publicado en Hugging Face por el usuario mzakersh bajo licencia Gemma. Por el nombre se deduce que se trata de una conversión a formato MLX con cuantización de 8 bits de un modelo base de aproximadamente 2.000 millones de parámetros, orientado presumiblemente al idioma persa ("Parsi") y con algún tipo de especialización no documentada ("Sare", "NIL"). La model card publicada no contiene más información que la etiqueta de licencia, por lo que no es posible confirmar la arquitectura, el proceso de entrenamiento ni las capacidades reales del modelo a partir de la información disponible.

El modelo tiene cero descargas y cero "likes" en el momento de la consulta, y fue creado y actualizado en la misma fecha (2026-12-08), lo que sugiere una publicación reciente y sin validación comunitaria. Su relevancia práctica es, a día de hoy, muy limitada: se trata de un artefacto derivado (una cuantización MLX) de un modelo original cuya identidad y procedencia no se documentan en el repositorio.

La ficha que sigue refleja exclusivamente lo que puede inferirse de los metadatos y del nombre del repositorio. Cualquier dato no confirmado se marca explícitamente como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer, por el tamaño y el formato de pesos) |
| Parámetros totales | ~2B (inferido del nombre del repositorio; no confirmado) |
| Parámetros activos | no disponible (no hay indicios de que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits en formato MLX (según el nombre del repositorio) |
| Idiomas soportados | no disponible (el nombre sugiere persa, sin confirmar) |
| Licencia | Gemma (según la etiqueta `license:gemma`) |
| Formato de pesos | MLX (cuantización 8-bit); no se indica si hay safetensors o GGUF |

## Arquitectura y entrenamiento

No hay información publicada sobre la arquitectura del modelo en la model card ni en los metadatos del repositorio. El tamaño de ~2B y el sufijo "MLX-8bit" indican que se trata de una conversión cuantizada a 8 bits para el framework MLX de Apple, lo que implica que los pesos están pensados para ejecutarse en hardware Apple Silicon (M1/M2/M3/M4) mediante la librería `mlx-lm`. El modelo original del que deriva esta conversión no se identifica en el repositorio.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, si hubo ajuste fino supervisado, RLHF o DPO, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. Todo ello debe considerarse "no disponible".

## Capacidades

- Generación de texto: presumible, dado que se trata de un modelo de lenguaje de ~2B, aunque no está documentado.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el nombre "Parsi" sugiere orientación al persa, sin confirmación.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ejecución local en Apple Silicon: sí, por el formato MLX 8-bit.

## Casos de uso

- Experimentación con MLX en Apple Silicon: el modelo puede cargarse con `mlx-lm` para probar inferencia cuantizada a 8 bits en un Mac, como banco de pruebas de pipelines locales.
- Evaluación de modelos derivados: útil para quien quiera inspeccionar cómo se comporta una cuantización MLX 8-bit de un modelo de ~2B frente a su versión original, siempre que se localice el modelo base.
- Procesamiento de texto en persa (hipotético): si el nombre refleja realmente un ajuste al idioma persa, podría emplearse en tareas de generación o resumen en ese idioma, previa validación empírica.
- Prototipado de asistentes locales de bajo consumo: un modelo de ~2B en 8 bits ocupa del orden de 2-3 GB, lo que permite desplegarlo en portátiles sin GPU dedicada.
- Investigación sobre cuantización: comparar la degradación de calidad entre el modelo original y esta versión de 8 bits en tareas controladas.
- Educación y demos: servir de ejemplo de conversión a MLX en talleres o materiales docentes sobre despliegue local de LLM.

En todos los casos, el uso en producción requeriría antes una evaluación rigurosa, dado que no hay benchmarks ni documentación de capacidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de ~2B parámetros en 8 bits, el peso ronda los 2-3 GB; en memoria unificada de Apple Silicon el consumo total con contexto moderado puede situarse en torno a 3-5 GB.
- GPU recomendadas: el formato MLX está diseñado para Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No es directamente compatible con CUDA sin conversión previa.
- ¿Cabe en GPU de consumo? Sí, en cualquier Mac con al menos 8 GB de memoria unificada; en el ecosistema NVIDIA requeriría reconvertir los pesos a otro formato (por ejemplo GGUF o safetensors) para usarse con llama.cpp o vLLM.
- Opciones de despliegue: `mlx-lm` es la vía natural; para otros entornos habría que convertir los pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No es posible establecer una comparativa fiable porque no se ha identificado el modelo base ni se dispone de benchmarks. A modo orientativo, se compara con alternativas genéricas de ~2B en formato ejecutable local, sin datos de rendimiento:

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NIL-Parsi-Sare-2B-MLX-8bit | ~2B (inferido) | no disponible | Gemma | MLX 8-bit | Hugging Face, 0 descargas |
| Gemma 2 2B | 2,6B | 8K | Gemma | safetensors, GGUF | Ampliamente disponible |
| Qwen2.5 1.5B | 1,5B | 32K | Apache 2.0 | safetensors, GGUF, MLX | Ampliamente disponible |
| Phi-3-mini | 3,8B | 4K | MIT | safetensors, GGUF | Ampliamente disponible |

La comparación de rendimiento con estos modelos no está disponible para el modelo objeto de la ficha.

## Limitaciones y advertencias

- Documentación inexistente: la model card no describe arquitectura, datos de entrenamiento ni evaluación, lo que impide verificar cualquier afirmación sobre el modelo.
- Procedencia incierta: no se identifica el modelo base del que deriva esta cuantización, lo que dificulta auditar su comportamiento y sus sesgos.
- Riesgo de alucinación: desconocido, pero en modelos de ~2B es habitualmente elevado; sin evaluación no puede cuantificarse.
- Sesgos: no disponibles; al no conocerse el dataset de entrenamiento no puede evaluarse el sesgo lingüístico, cultural o de género.
- Limitaciones de idioma: si el modelo está especializado en persa, su rendimiento en castellano podría ser deficiente; no confirmado.
- Licencia Gemma: impone restricciones de uso (política de uso aceptable de Google, obligaciones de atribución y cláusulas de uso comercial) que deben revisarse antes de cualquier despliegue en producción.
- Compatibilidad: el formato MLX limita su uso a hardware Apple; no es directamente desplegable en CUDA sin conversión.
- Madurez: cero descargas y cero interacciones sugieren ausencia de validación por parte de la comunidad; no se recomienda su uso en producción sin una evaluación propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mzakersh/NIL-Parsi-Sare-2B-MLX-8bit
- Documentación de MLX: https://github.com/ml-explore/mlx
- Librería mlx-lm: https://github.com/ml-explore/mlx-examples/tree/main/llms
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
