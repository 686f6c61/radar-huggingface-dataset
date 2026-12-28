# alesimoes/katana-qwen4

## Resumen

katana-qwen4 es un repositorio espejo publicado por el usuario alesimoes que replica, sin modificaciones, los ficheros GGUF del modelo Qwen4-35B-A3B distribuidos por ggml-org y unsloth. Su propósito no es entrenar ni optimizar un modelo nuevo, sino garantizar la disponibilidad permanente de los ficheros que necesita la herramienta katana (https://github.com/alesimoes/katana), una runtime de inferencia del mismo autor.

El modelo subyacente, Qwen4-35B-A3B, es un transformer de arquitectura MoE (mixture of experts) con 55.518.065.792 parámetros totales en pesos completos y aproximadamente 3.000 millones activos por token, según indica su nomenclatura A3B. El repositorio incluye tres shards de cuantización Q4_K_M y un proyector de visión en F16 (mmproj), lo que habilita la modalidad image-text-to-text declarada en el pipeline.

Su relevancia es operativa: fija una revisión concreta de los ficheros upstream (revisiones 3491e7cd y 3260a77d) para reproducibilidad de despliegues, con licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según tags y nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros totales | 55.518.065.792 |
| Parametros activos | Aproximadamente 3.000 millones (según nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (tres shards) y proyector de visión F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no incluido en este repo) |

## Arquitectura y entrenamiento

Este repositorio no contiene entrenamiento ni conversión propios: es una copia literal de los ficheros de ggml-org/Qwen4-35B-A3B-GGUF (revisión 3491e7cd686ae33d406931faf76db98fc6cb9c06) y del proyector de visión mmproj-F16.gguf de unsloth/Qwen4-35B-A3B-GGUF (revisión 3260a77d6f04ad2a5b227b1915b6a1d148140fad). La model card afirma explícitamente que los ficheros no han sido modificados: no hay reentrenamiento, ni reconversión, ni nueva cuantización.

La arquitectura corresponde al modelo base Qwen4-35B-A3B del equipo Qwen, un MoE con 55.518.065.792 parámetros totales y activación dispersa de aproximadamente 3.000 millones por token. No se dispone en la información proporcionada de detalles sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF/DPO) ni innovaciones técnicas del modelo base. El repositorio añade un proyector multimodal F16 para entrada de imagen, lo que confirma capacidad image-text-to-text.

## Capacidades

- Generación de texto conversacional (tag `conversational`).
- Procesamiento de entradas de imagen junto con texto (pipeline `image-text-to-text` mediante el proyector mmproj F16).
- Ejecución con la runtime katana del autor, con compatibilidad declarada con endpoints (`endpoints_compatible`).
- Arquitectura MoE con activación de aproximadamente 3.000 millones de parámetros por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño total.
- Soporte de tool calling, agentes, razonamiento multi-paso, modo de razonamiento o capacidades de audio: no disponible en la información proporcionada.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Despliegue reproducible en producción: al fijar las revisiones exactas de los shards GGUF y del proyector, permite reconstruir un entorno de inferencia idéntico en distintas máquinas sin depender de que los repositorios upstream mantengan esas revisiones.
- Inferencia local con katana: el repositorio existe precisamente para alimentar la runtime katana; los usuarios de esa herramienta pueden apuntar directamente a estos ficheros.
- Asistentes multimodales en local: la combinación de shards Q4_K_M (unos 33,8 GB de repo) con el proyector de visión F16 permite desplegar un asistente image-text-to-text en hardware con suficiente VRAM o RAM.
- Procesamiento de documentos con imágenes: descripción de capturas, extracción de información de figuras o tablas escaneadas en flujos internos, aprovechando la modalidad imagen-texto.
- Evaluación comparativa de cuantizaciones: al ser ficheros idénticos a los upstream, sirve como referencia para medir calidad y velocidad de Q4_K_M frente a otras cuantizaciones del mismo modelo base.
- Uso en entornos con conectividad restringida o air-gapped: la copia local de los pesos evita dependencias de descarga desde repositorios externos durante el despliegue.
- Integración vía API compatible con endpoints: el tag `endpoints_compatible` facilita exponer el modelo tras una capa HTTP estándar en arquitecturas de microservicios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información proporcionada.

## Requisitos de hardware

- Tamaño del repositorio: 33,8 GB, correspondiente a tres shards Q4_K_M más el proyector F16.
- VRAM/RAM estimada para inferencia: aproximadamente 34-36 GB para cargar los pesos Q4_K_M completos más el proyector y la caché KV; el valor exacto depende de la longitud de contexto, que no está disponible.
- GPU recomendadas: A100 40/80 GB, H100, o configuraciones multi-GPU consumer; no se dispone de datos de rendimiento específicos en la información proporcionada.
- GPU consumer: no cabe en una RTX 4090 (24 GB) en una sola tarjeta con Q4_K_M completo; sería necesario repartir entre GPU y RAM del sistema (offload) o usar cuantizaciones menores no incluidas en este repo.
- Opciones de despliegue: katana (runtime objetivo), llama.cpp y derivados compatibles con GGUF; vLLM, TGI u Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| alesimoes/katana-qwen4 | 55.518.065.792 | No disponible | Apache 2.0 | GGUF (Q4_K_M + mmproj F16) | Copia sin cambios de los ficheros upstream |
| ggml-org/Qwen4-35B-A3B-GGUF | Igual (mismo modelo base) | No disponible | Apache 2.0 | GGUF | Fuente original de los shards |
| unsloth/Qwen4-35B-A3B-GGUF | Igual (mismo modelo base) | No disponible | Apache 2.0 | GGUF | Fuente original del proyector mmproj F16 |
| Qwen/Qwen4-35B-A3B | 55.518.065.792 | No disponible | Apache 2.0 | Pesos originales (no confirmado) | Modelo base oficial del equipo Qwen |

Los tres primeros son el mismo modelo en distintos repositorios; no se dispone de información sobre alternativas de otros fabricantes con especificaciones comparables.

## Limitaciones y advertencias

- El repositorio no aporta ninguna mejora técnica sobre el modelo base: es una copia literal. Cualquier limitación de Qwen4-35B-A3B aplica íntegramente.
- No se dispone de información sobre sesgos, idiomas soportados, longitud de contexto ni comportamiento en tareas de razonamiento; deben consultarse los repositorios upstream antes de usarlo en producción.
- Riesgo de alucinación: no evaluado en la información proporcionada; es un riesgo inherente a los modelos generativos y debe mitigarse con verificación y guardarraíles.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar que la licencia del modelo base Qwen/Qwen4-35B-A3B y de los repositorios upstream sea efectivamente Apache 2.0 en el momento del despliegue.
- El tamaño de 33,8 GB en Q4_K_M excede la VRAM de GPUs consumer de una sola tarjeta, lo que obliga a offload o a infraestructura de mayor capacidad.
- La cuantización Q4_K_M introduce pérdida de precisión frente a los pesos originales; no hay datos en esta ficha sobre el impacto en calidad.
- Las revisiones fijadas (3491e7cd y 3260a77d) son las que garantizan la reproducibilidad; usar otras revisiones upstream cambia el contenido efectivo del despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alesimoes/katana-qwen4
- Runtime katana: https://github.com/alesimoes/katana
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF upstream (ggml-org): https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- GGUF upstream (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
