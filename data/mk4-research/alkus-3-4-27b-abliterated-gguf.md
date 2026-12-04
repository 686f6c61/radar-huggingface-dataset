# MK4-Research/Alkus-3.4-27B-Abliterated-GGUF

## Resumen

Alkus 3.4 es un fine-tune de razonamiento compacto sobre Qwen3.8-27B, desarrollado por MK4-Research y distribuido exclusivamente en formato GGUF cuantizado Q4_K_M. Se trata de un adaptador QLoRA (r=16, alpha=32) entrenado sobre un corpus privado de razonamiento escrito a mano y fusionado posteriormente con una variante abliterada del modelo base, es decir, con los mecanismos de rechazo eliminados. El checkpoint publicado corresponde a la segunda época de entrenamiento (checkpoint-166).

El objetivo declarado del autor no es superar al modelo base en capacidad bruta, sino modificar el registro de razonamiento: obtener los hechos correctos primero, mantener la cadena de pensamiento compacta y telegráfica, verificar una sola vez y responder de forma concisa. Según la model card, en benchmarks neutrales el modelo se sitúa a la par que el base, y la diferencia real está en el estilo y la brevedad del razonamiento, no en la precisión.

Con 26.895.998.464 parámetros totales (aproximadamente 26,9 mil millones) y un repositorio de 33,1 GB, el modelo se distribuye como un único archivo GGUF de 16,5 GB con 851 tensores en formato GGUF v3. Es relevante ahora porque ofrece una vía práctica de ejecutar un modelo de 27B con razonamiento estilizado en hardware de consumo mediante LM Studio o llama.cpp, aunque con las salvedades importantes de licencia y de seguridad que se detallan más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B; detalles internos no disponibles) |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (configuracion sugerida por el autor); contexto nativo del base no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | qwen (heredada de Qwen3.8-27B; la model card indica "other" con license_name "qwen" y pide confirmar los terminos exactos) |
| Formato de pesos | GGUF v3 (851 tensores) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer de aproximadamente 26,9 mil millones de parámetros. Sobre una variante abliterada de ese base se aplicó un adaptador QLoRA con rango 16 y alpha 32, entrenado durante 2 épocas con tasa de aprendizaje 1e-4. El checkpoint distribuido es el de la época 2 (checkpoint-166). La abliteración elimina los rechazos del modelo y, según el autor, es ortogonal a las capacidades de razonamiento y código.

El corpus de entrenamiento es una versión restaurada y compactada del conjunto de razonamiento Alkus 1.8: se redujo manualmente a aproximadamente el 63% de su longitud original y se restauraron las trazas de autocorrección (las capturas de tipo "wait") y los patrones de explorar-y-verificar. El corpus no se ha publicado. No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset, y no se menciona el uso de RLHF o DPO. La innovación técnica destacable es precisamente el estilo de razonamiento inducido: cadenas cortas, verificación única y ausencia de generaciones desbocadas (el base presentaba 6 casos en la evaluación del autor).

## Capacidades

- Generación de texto conversacional y razonamiento de estilo compacto, con cadenas de pensamiento breves y telegráficas.
- Razonamiento matemático básico y resolución de problemas aritméticos (evaluado con GSM8K-50).
- Capacidad de autocorrección durante el razonamiento, con trazas de tipo "wait" restauradas en el corpus.
- Razonamiento con etiquetas think (heredado del formato de Qwen3), orientado a respuestas concisas tras una única verificación.
- Capacidad de código: no evaluada explícitamente en la model card; se asume la del modelo base, aunque no hay datos publicados.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas soportados no se especifican.
- Visión y audio: no disponibles (el pipeline es text-generation).

## Casos de uso

- Asistentes conversacionales con respuestas concisas: el estilo telegráfico y la verificación única reducen la longitud de las respuestas, lo que abarata la inferencia en despliegues con muchos turnos y contexto largo (hasta 131.072 tokens según la configuración sugerida).
- Razonamiento matemático en producción ligera: con un 90% en GSM8K-50 y ~89 tokens de razonamiento medio, es adecuado para pipelines de resolución de problemas aritméticos donde el coste por token importa y no se requiere el máximo absoluto de precisión.
- Ejecución local en hardware de consumo: al distribuirse como GGUF Q4_K_M de 16,5 GB, puede cargarse en LM Studio o llama.cpp en equipos con suficiente memoria unificada o VRAM, sin necesidad de infraestructura de servidor.
- Generación de trazas de razonamiento compactas para destilación o anotación: sus cadenas cortas y verificadas pueden servir como datos de entrenamiento para modelos más pequeños.
- Prototipado de agentes con razonamiento acotado: la ausencia de generaciones desbocadas (0 frente a 6 del base en la evaluación del autor) lo hace apropiado para bucles donde una salida infinita rompería el pipeline.
- Evaluación comparativa de estilos de razonamiento: útil en investigación para contrastar el efecto de la compactación de trazas sobre la precisión, comparándolo con Alkus 1.8 y Alkus 3.1.

## Benchmarks y rendimiento

Resultados medidos por el autor con pipeline local (greedy; conjunto de trampas de 10 casos + GSM8K-50):

| Metrica | Alkus 3.4 | Referencia |
|---|---|---|
| Conjunto de trampas (10 casos) | 10 / 10 | Alkus 1.8: 10/10 |
| GSM8K-50 | 90% | Alkus 1.8: 90% (@117 tok); Alkus 3.1: 94% |
| Longitud media de razonamiento | ~89 tokens | más compacto que Alkus 1.8 |
| Generaciones desbocadas | 0 | modelo base: 6 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa 16,5 GB; se necesita al menos esa cantidad más el espacio para el contexto y la caché K/V. Con contexto de 131.072 tokens y caché K/V en Q8_0, el requisito de memoria crece de forma significativa.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una GPU de 24 GB (RTX 4090, A10G) puede alojar los pesos, pero el contexto completo requeriría más memoria; A100 40/80 GB y H100 ofrecen margen holgado.
- GPU de consumo: cabe en tarjetas de 24 GB en cuantización Q4_K_M con contexto moderado; en equipos con memoria unificada (Apple Silicon de 32 GB o más) es viable con contexto mayor.
- Opciones de despliegue: LM Studio y llama.cpp (soporte nativo GGUF); runtimes compatibles con GGUF en general. No se mencionan vLLM ni TGI, que no soportan GGUF de forma nativa.
- Latencia y throughput: no disponibles. La model card sugiere Flash Attention activado, caché K/V en Q8_0 y una generación concurrente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K-50 | Licencia | Formato |
|---|---|---|---|---|---|
| Alkus 3.4 | ~26,9 B | 131.072 (sugerido) | 90% | qwen | GGUF Q4_K_M |
| Alkus 3.1 | no disponible | no disponible | 94% | no disponible | no disponible |
| Alkus 1.8 | no disponible | no disponible | 90% (@117 tok) | no disponible | no disponible |
| Qwen3.8-27B (base) | ~26,9 B | no disponible | no disponible | qwen | safetensors/GGUF |

La comparación con modelos externos de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización Q4_K_M introduce una pérdida de calidad respecto a la precisión completa.
- El ajuste modifica el estilo y la longitud del razonamiento, no el conocimiento subyacente; en benchmarks neutrales el rendimiento es cercano al del modelo base.
- El modelo base está abliterado, es decir, se han eliminado los rechazos: puede generar contenido que el modelo original rechazaría. El autor recomienda uso responsable.
- Licencia ambigua: la model card declara "other" con license_name "qwen" y pide confirmar y fijar los términos exactos antes de confiar en la redistribución; no debe asumirse uso comercial libre sin verificar la licencia de Qwen3.8-27B.
- No se especifican los idiomas soportados; el rendimiento multilingüe es desconocido.
- El corpus de entrenamiento es privado y no se ha publicado, lo que limita la reproducibilidad.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, es susceptible a él.
- Sesgos conocidos: no documentados en la información proporcionada.
- Solo se distribuye en GGUF Q4_K_M; no hay pesos en safetensors ni otras cuantizaciones en este repositorio.
- El contexto de 131.072 tokens es una configuración sugerida por el autor, no una especificación verificada del contexto nativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MK4-Research/Alkus-3.4-27B-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
