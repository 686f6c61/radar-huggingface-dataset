# alphaedge-ai/gemma-3-270m-it-spa-32768

## Resumen

`gemma-3-270m-it-spa-32768` es una variante podada (*trimmed*) del modelo `google/gemma-3-270m-it`, publicada por el usuario `alphaedge-ai`. La modificacion consiste en reducir el vocabulario del tokenizador de 262.144 a 32.768 tokens, seleccionando los tokens mas frecuentes en un corpus en espanol de 200.000 textos del dataset `lbourdois/fineweb-2-trimming` y eliminando del modelo todas las filas de la matriz de embeddings y de la cabeza de salida asociadas a tokens descartados.

El resultado es un modelo de 121.297.536 parametros frente a los 268.098.176 del original, es decir, un 54,76 % menos de parametros y un 87,50 % menos de vocabulario, con un repositorio de 0,2 GB en formato safetensors. Al conservar la arquitectura y los pesos del modelo base (solo se recortan filas de embedding y de la capa de salida), el comportamiento esperado es equivalente al original en espanol, con una huella de memoria notablemente menor.

Su relevancia practica es la de un modelo conversacional muy pequeno, orientado a espanol, que puede ejecutarse en CPU o en GPUs de consumo muy modestas y desplegarse con `transformers`, TGI o endpoints compatibles. Es util como pieza de bajo coste en tareas de generacion de texto acotadas y como ejemplo reproducible de la tecnica de *trimming* de vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, `gemma3_text`) |
| Parametros totales | 121.297.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el modelo base admite cuantizacion estandar, pero no se detalla en la ficha) |
| Idiomas soportados | es (espanol); el autor advierte de que el rendimiento en otros idiomas puede degradarse por la reduccion de vocabulario |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamano del repo 0,2 GB, pipeline `text-generation`, libreria `transformers`, 40 descargas y 0 likes en el momento de la consulta. Modelo base: `google/gemma-3-270m-it` (relacion `quantized`/podado). Vocabulario resultante: 32.768 tokens frente a 262.144 del original.

## Arquitectura y entrenamiento

La arquitectura es la del modelo base `google/gemma-3-270m-it`: un transformer decoder-only de la familia Gemma 3, con 268.098.176 parametros en su version original. La intervencion aplicada aqui no es un reentrenamiento, sino un *trimming* de vocabulario: se identifican los tokens mas frecuentes en un corpus en espanol de 200.000 textos procedente del dataset `lbourdois/fineweb-2-trimming`, se construye un nuevo tokenizador de 32.768 tokens y se recortan las filas correspondientes de la matriz de embeddings de entrada y de la proyeccion de salida. El resto de capas y pesos se mantiene sin cambios.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion de su dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion; esos detalles pertenecen a la model card de `google/gemma-3-270m-it` y no se reproducen en la informacion proporcionada. Tampoco se documentan innovaciones tecnicas adicionales introducidas por esta variante mas alla del propio proceso de *trimming*, descrito en el blog de Hugging Face referenciado en la ficha.

## Capacidades

- Generacion de texto conversacional en espanol, con plantilla de chat (`apply_chat_template`) y formato de mensajes `role`/`content`.
- Razonamiento basico y respuesta a instrucciones heredados del modelo `-it` de Gemma 3, aunque limitados por el reducido numero de parametros (121 millones).
- Generacion de codigo y matematicas sencillas, sin garantias de fiabilidad por el tamano del modelo.
- Capacidades multilingues: limitadas al espanol; el autor advierte explicitamente de que los tokens poco frecuentes en espanol fueron eliminados del vocabulario, por lo que otros idiomas pueden degradarse.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el tamano del modelo hace poco realista su uso como agente autonomo.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; el modelo es exclusivamente de texto (`gemma3_text`).
- Compatibilidad con `text-generation-inference` y endpoints compatibles, segun los tags del repositorio.

## Casos de uso

- Clasificacion y etiquetado de texto en espanol: el modelo puede generar etiquetas o categorias a partir de un prompt cerrado; su bajo coste de inferencia permite procesar lotes grandes en CPU.
- Generacion de respuestas cortas en asistentes conversacionales: con la plantilla de chat y `max_new_tokens` acotado, sirve para respuestas de una o dos frases en dominios restringidos.
- Prototipado rapido de pipelines de NLP: al ocupar 0,2 GB en disco y ~121 M de parametros, permite iterar en portatiles sin GPU y validar prompts antes de migrar a modelos mayores.
- Resumen extractivo de textos breves: util para condensar parrafos cortos en espanol cuando la latencia y el coste importan mas que la calidad maxima.
- Generacion de datos sinteticos de bajo coste: puede producir variaciones de frases o ejemplos para aumentar datasets pequenos en espanol, con revision posterior.
- Educacion y demostraciones de tecnicas de compresion: sirve como caso reproducible de *trimming* de vocabulario y de su impacto en el tamano del modelo.
- Despliegue en entornos con recursos muy limitados: contenedores pequenos, dispositivos edge o funciones serverless con memoria restringida, donde un modelo de 121 M de parametros cabe holgadamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de tamano (vocabulario y numero de parametros) y no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de calidad en espanol.

## Requisitos de hardware

- VRAM estimada en fp32: ~0,49 GB solo para pesos (121,3 M × 4 bytes), mas activaciones y cache KV.
- VRAM estimada en fp16/bf16: ~0,24 GB para pesos.
- VRAM estimada en cuantizacion de 8 bits: ~0,12 GB; en 4 bits: ~0,06 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; el modelo cabe en RTX 3060, RTX 4060, RTX 4090, A100 o H100 sin problema. En la practica es viable incluso en CPU.
- Cabe en consumer GPU: si, en practicamente todas, incluidas GPUs integradas con memoria compartida suficiente.
- Opciones de despliegue: `transformers` (libreria declarada en el repo), `text-generation-inference` (tag `text-generation-inference`), endpoints compatibles; no se documenta soporte de GGUF, llama.cpp ni Ollama en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-270m-it-spa-32768` | 121.297.536 | 32.768 | no disponible | gemma | Podado para espanol; repo 0,2 GB |
| `google/gemma-3-270m-it` | 268.098.176 | 262.144 | no disponible | gemma | Modelo base original, multilingue |
| Otros modelos ~100-300 M en espanol | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

La comparativa se limita al modelo base, ya que no se han proporcionado datos de alternativas de la misma categoria. Frente a `google/gemma-3-270m-it`, esta variante reduce parametros un 54,76 % y vocabulario un 87,50 %, a cambio de perder cobertura lexica fuera del espanol.

## Limitaciones y advertencias

- La reduccion de vocabulario elimina tokens poco frecuentes en espanol; el rendimiento en otros idiomas, en jerga tecnica o en dominios con vocabulario especializado puede degradarse de forma notable.
- Riesgo de alucinacion alto por el reducido numero de parametros (121 M); no es adecuado para tareas que exijan precision factual sin verificacion.
- No se han publicado evaluaciones de calidad ni benchmarks; el rendimiento real en espanol no esta cuantificado.
- La longitud de contexto no se detalla en la informacion proporcionada; conviene consultar la ficha del modelo base antes de usarlo en tareas de contexto largo.
- Restricciones de licencia: uso gobernado por los Gemma Terms of Use; es obligatorio aceptar dichos terminos y el modelo no esta afiliado ni respaldado por Google.
- El autor indica que el modelo deriva de `google/gemma-3-270m-it` y que la relacion declarada en el Hub es `quantized`; conviene verificar el comportamiento tras el podado antes de llevarlo a produccion.
- No hay evidencia documentada de soporte de tool calling ni de modo agente; no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-spa-32768
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Gemma 3 Technical Report (arXiv): https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
