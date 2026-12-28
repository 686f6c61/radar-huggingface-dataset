# Eyesix/gemma-4-E2B-it-eoc-min-GGUF

## Resumen

`Eyesix/gemma-4-E2B-it-eoc-min-GGUF` es una cuantización GGUF compacta del modelo instructivo `google/gemma-4-E2B-it`, publicada por el usuario Eyesix dentro de la serie EoC-Min, cuyo objetivo declarado es reducir al máximo la huella de memoria manteniendo una generación coherente en hardware local limitado. No es un modelo entrenado desde cero, sino una conversión y cuantización del checkpoint original de Google en formato GGUF para su uso con llama.cpp y Ollama.

El repositorio contiene un único archivo, `gemma-4-E2B-it-eoc-min.gguf`, de 1,30 GB (1.301,4 MB), lo que permite cargar el modelo en equipos con 8 GB de RAM o VRAM. El modelo base figura con 4.647.450.147 parámetros según los metadatos del Hub, aunque la model card no describe la arquitectura interna, el contexto nativo, los idiomas soportados ni los datos de entrenamiento.

Su relevancia es práctica: ofrece una vía de despliegue local de un modelo instructivo de Google sin infraestructura de GPU de datacenter, con integración directa en `llama-cli` y `ollama run`, y licencia Apache-2.0 en los metadatos del Hub (con remisión a la Gemma 4 License del modelo original).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: google/gemma-4-E2B-it; familia Gemma 4, sin detalle arquitectónico en la información) |
| Parametros totales | 4.647.450.147 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica si es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF cuantizado; nivel exacto de cuantización no especificado ("eoc-min") |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 en metadatos; model card indica Gemma 4 License del modelo original |
| Formato de pesos | GGUF (single file, 1,30 GB) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base `google/gemma-4-E2B-it` en los datos proporcionados: no se especifica si emplea transformer denso, Mezcla de Expertos, atención lineal, decodificación especulativa ni el número de capas o cabezas. El número de parámetros reportado por los metadatos del Hub (4,65 mil millones) sugiere un modelo denso de escala media, pero es una inferencia y no un dato confirmado.

Tampoco hay datos sobre el entrenamiento: ni volumen de tokens, ni composición del dataset, ni si se aplicaron RLHF, DPO u otras técnicas de alineación, ni si existe modo de razonamiento con etiquetas think. La model card únicamente describe el proceso de compresión: la serie EoC-Min busca "empujar la compresión de pesos abiertos a la huella de memoria válida más pequeña posible donde la generación coherente multidominio aún se mantenga en hardware local restringido", y remite a una build equilibrada hermana (`gemma-4-E2B-it-eoc-GGUF`) para el caso de uso por defecto.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`) en el modelo base instructivo.
- Razonamiento y conocimiento general en varios dominios, según declara la model card al referirse a "generación coherente multidominio"; no se detallan dominios concretos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo think, visión, audio): no disponibles en los datos proporcionados.
- Compatible con endpoints de Hugging Face (`endpoints_compatible` en tags) y con `llama.cpp` y `Ollama` mediante `-ngl 99 -fa on`.

## Casos de uso

- Asistente conversacional local en portátil sin GPU dedicada: con 1,30 GB de archivo GGUF y una ventana de contexto no especificada, el modelo puede ejecutarse enteramente en CPU mediante `llama-cli` y responder consultas de propósito general sin conexión a red ni coste por token.
- Prototipado rápido de aplicaciones con Ollama: `ollama run hf.co/Eyesix/gemma-4-E2B-it-eoc-min-GGUF` permite levantar un servidor local compatible con la API de Ollama para integrar generación de texto en scripts y prototipos en minutos.
- Edición o resumen de documentos en entornos air-gapped: al no depender de servicios externos, se puede usar en máquinas aisladas para resumir notas, correos o fichas técnicas, siempre que la longitud del texto quepa en el contexto nativo (no disponible).
- Generación de texto en dispositivos de borde con 4-8 GB de memoria: la build no pretende máxima fidelidad, por lo que encaja en tareas de borradores rápidos, plantillas o etiquetado ligero donde prioriza la huella frente al rendimiento.
- Evaluación comparativa de cuantizaciones: útil como referencia en Estudios comparativos entre la build `eoc-min` y la build equilibrada `eoc-GGUF` para medir el impacto de la compresión en coherencia y perplejidad.
- Integración en pipelines de llama.cpp con `-ngl 99 -fa on`: permite descargar todas las capas a la GPU cuando hay VRAM suficiente, o dejarlas en CPU si no la hay, sin cambiar el archivo de pesos.
- Base para fine-tuning posterior o adapters sobre un modelo abierto de Google con licencia permisiva, siempre que se verifiquen los términos de la Gemma 4 License.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,5-2,5 GB, dado que el archivo GGUF ocupa 1,30 GB y hemos de añadir el contexto KV cache (dependiente de la longitud de contexto, no disponible) y los buffers de llama.cpp.
- GPU recomendadas: cualquier GPU consumer con 2-4 GB de VRAM (por ejemplo, GTX 1650 4 GB, RTX 3050 6 GB, RTX 3060 12 GB, RTX 4090 24 GB) puede cargar el modelo con `-ngl 99`; en GPUs de datacenter como A100 o H100 sobra capacidad y no es el público objetivo de esta build.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB o más, y también en CPU con 4-8 GB de RAM del sistema.
- Opciones de despliegue: `llama.cpp` (`llama-cli -m ... -ngl 99 -fa on -p "Hello!"`), Ollama (`ollama run hf.co/Eyesix/gemma-4-E2B-it-eoc-min-GGUF`) y endpoints compatibles de Hugging Face. vLLM y TGI no se mencionan en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Distribución | Comentario |
|---|---|---|---|---|---|
| Eyesix/gemma-4-E2B-it-eoc-min-GGUF | 4.647.450.147 (metadatos) | No disponible | Apache-2.0 / Gemma 4 License | GGUF 1,30 GB | Build mínima de la serie EoC-Min |
| Eyesix/gemma-4-E2B-it-eoc-GGUF | No disponible | No disponible | No disponible | GGUF | Build equilibrada de la misma serie, referenciada en la model card |
| google/gemma-4-E2B-it | No disponible en la información (base del repositorio) | No disponible | Gemma 4 License | Checkpoint original | Modelo instructivo fuente |
| Otras build GGUF de gemma-4-E2B-it | No disponibles | No disponibles | No disponibles | GGUF | No se han encontrado referencias en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay análisis de sesgos publicado en la información.
- Riesgo de alucinación: no cuantificado, pero la propia model card advierte de que la compresión extrema puede degradar la coherencia; es previsible un mayor riesgo de errores factuales que en la build equilibrada.
- Limitación de contexto e idioma: la longitud de contexto y los idiomas soportados no se declaran, por lo que no se puede garantizar el uso en otros idiomas distintos del que soporte el modelo base.
- Restricciones de licencia: los metadatos del Hub indican Apache-2.0, pero la model card remite a la Gemma 4 License del modelo original; antes de uso comercial conviene verificar cuál de los dos términos prevalece y sus obligaciones de atribución y uso aceptable.
- La cuantización `eoc-min` está optimizada para huella mínima, no para máxima calidad; para producción con requisitos de fiabilidad es más razonable usar la build `eoc-GGUF` o el checkpoint original.
- Repositorio con 0 descargas y 0 likes en la fecha de consulta: se trata de una publicación reciente sin validación comunitaria, por lo que las afirmaciones de coherencia no están verificadas de forma independiente.
- Nivel exacto de cuantización (bits por peso, tipo de cuantización) no especificado; afecta a comparaciones de calidad y a la planificación de memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Eyesix/gemma-4-E2B-it-eoc-min-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Build equilibrada hermana: https://huggingface.co/Eyesix/gemma-4-E2B-it-eoc-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
