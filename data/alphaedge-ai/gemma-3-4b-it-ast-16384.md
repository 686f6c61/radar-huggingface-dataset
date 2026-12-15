# alphaedge-ai/gemma-3-4b-it-ast-16384

## Resumen

`gemma-3-4b-it-ast-16384` es una variante "trimmed" (recortada) de `google/gemma-3-4b-it`, publicada por el usuario `alphaedge-ai`, optimizada específicamente para el idioma asturiano (codigo `ast`). El modelo reduce el vocabulario original de Gemma 3 4B de 262.144 tokens a solo 16.384 (una reduccion del 93,75%), lo que se traduce en un modelo un 14,63% mas pequeno en numero de parametros: pasa de 4.300.079.472 a 3.670.770.032 parametros.

La tecnica de trimming consiste en eliminar del vocabulario y de las matrices de embeddings los tokens poco frecuentes en el idioma objetivo, manteniendo el resto del modelo (capas, atencion, MLP) intacto. El resultado es un modelo mas ligero en memoria y mas eficiente en inferencia para asturiano, aunque con una degradacion notable en otros idiomas. Es relevante para desarrolladores que despliegan modelos en entornos con recursos limitados o que necesitan servir exclusivamente contenido en asturiano con menor huella de VRAM.

El modelo conserva la arquitectura multimodal de Gemma 3 (image-text-to-text) y la licencia Gemma Terms of Use, aunque la model card solo documenta el pipeline de generacion de texto. El repositorio ocupa 7,3 GB y usa formato safetensors con la libreria `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Gemma 3), derivada de `google/gemma-3-4b-it` |
| Parametros totales | 3.670.770.032 (frente a 4.300.079.472 del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el sufijo "16384" del nombre sugiere ventana de contexto de 16.384 tokens, pero no se confirma en la model card) |
| Tipos de cuantizacion | no disponible en la model card; el repo contiene pesos safetensors en precision completa |
| Idiomas soportados | asturiano (`ast`); el autor advierte que puede rendir mal en otros idiomas |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una version trimmed de `google/gemma-3-4b-it`. La tecnica de trimming (documentada en el blog de Hugging Face "Introduction to Trimming") reduce el vocabulario y las matrices de embedding asociadas, eliminando los tokens que no aparecen de forma relevante en el corpus del idioma objetivo. En este caso, el vocabulario pasa de 262.144 a 16.384 tokens, y el numero total de parametros se reduce en 14,63%.

El dataset de minado utilizado para seleccionar los tokens a conservar es `lbourdois/fineweb-2-trimming`, con 63.347 textos empleados para el minado. No se documenta en la model card si hubo reentrenamiento adicional, fine-tuning, RLHF o DPO tras el recorte; el modelo base mantiene las caracteristicas de entrenamiento de Gemma 3 (que incluye instruction tuning y tecnicas de alineacion en el modelo original), pero la model card no detalla si esas capacidades se preservan completamente tras el trimming.

La innovacion tecnica principal es la reduccion del vocabulario: al eliminar tokens no relevantes para el asturiano, se reduce el tamano de las matrices de embedding y de la capa de salida, lo que disminuye el uso de memoria y puede acelerar la generacion. El coste es una perdida de cobertura lexica para otros idiomas.

## Capacidades

- Generacion de texto conversacional en asturiano, con soporte de chat template (`apply_chat_template`).
- Razonamiento y generacion de codigo heredados del modelo base Gemma 3 4B (no se documenta degradacion especifica, pero el trimming puede afectar a tokens de codigo si no se incluyeron en el minado).
- Capacidad multimodal image-text-to-text heredada de Gemma 3 (el tag `image-text-to-text` esta presente, aunque la model card solo muestra uso de texto).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al asturiano por diseno; el autor advierte explicitamente de que el rendimiento en otros idiomas puede degradarse.
- Modo "thinking": no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de contenido en asturiano: el modelo puede redactar textos, resumenes y respuestas conversacionales en asturiano con una huella de memoria reducida, adecuado para medios locales o administraciones que publican en esta lengua.
- Chatbots de atencion ciudadana en asturiano: despliegue de asistentes conversacionales para servicios publicos o locales que atienden en asturiano, aprovechando el menor coste de inferencia del modelo trimmed.
- Traduccion y adaptacion de contenidos al asturiano: uso como generador de texto en pipelines de localizacion, aunque conviene validar la calidad frente al modelo base.
- Educacion y materiales didacticos: generacion de ejercicios, explicaciones y material de apoyo en asturiano para centros educativos o programas de normalizacion linguistica.
- Prototipado en entornos con VRAM limitada: al ser un 14,63% mas pequeno que el modelo base, permite experimentar con Gemma 3 4B en GPUs consumer o en entornos de desarrollo con menos memoria.
- Investigacion sobre trimming y eficiencia de vocabulario: util como caso de estudio reproducible para evaluar el impacto del recorte de vocabulario en el rendimiento por idioma.
- Despliegue en el borde (edge) o en servidores modestos: el menor tamano del repo (7,3 GB) y de parametros facilita servir el modelo en infraestructura con recursos limitados para audiencias asturianohablantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones comparativas frente al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card; como referencia, un modelo de 3.670.770.032 parametros en fp16 requiere aproximadamente 7,3 GB solo para pesos, mas overhead de activaciones y KV cache.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabria en GPUs con 16 GB o mas (por ejemplo, RTX 4080/4090, A10, L4) en fp16, y en GPUs consumer de 8-12 GB con cuantizacion (aunque el repo no publica versiones cuantizadas).
- Cabe en consumer GPU: previsiblemente si en GPUs de 16 GB o mas en fp16; en GPUs de 8-12 GB requeriria cuantizacion no incluida en el repo.
- Opciones de despliegue: `transformers` (documentado en la model card), `text-generation-inference` (tag presente), `endpoints_compatible` (tag presente). No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-4b-it-ast-16384` | 3.670.770.032 | no disponible (sufijo sugiere 16.384) | asturiano | Gemma Terms of Use | Hugging Face (10 descargas, 1 like) |
| `google/gemma-3-4b-it` | 4.300.079.472 | no disponible en esta ficha | multilingue | Gemma Terms of Use | Hugging Face (modelo base oficial) |
| Otras variantes trimmed de Gemma 3 4B | no disponible | no disponible | segun idioma objetivo | Gemma Terms of Use | no disponible en la informacion proporcionada |

El modelo se posiciona como una alternativa especializada en asturiano frente al Gemma 3 4B original, con un 14,63% menos de parametros y un vocabulario 93,75% menor, a cambio de perder cobertura multilingue.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del asturiano puede degradarse notablemente, ya que se eliminaron tokens no frecuentes en el idioma objetivo.
- No se han publicado benchmarks que cuantifiquen la perdida de calidad frente al modelo base; la afirmacion del autor de que "deberia rendir de forma similar" no esta respaldada por evaluaciones en la model card.
- Riesgo de alucinacion heredado de Gemma 3 4B, sin datos especificos tras el trimming.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan los del modelo base.
- Restricciones de licencia: uso sujeto a Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google.
- El modelo tiene muy baja adopcion (10 descargas, 1 like) y fue creado en 2026-05-05, por lo que la validacion comunitaria es practicamente inexistente.
- No se documenta si las capacidades multimodales (vision) o de tool calling se preservan tras el trimming.
- El sufijo "16384" del nombre sugiere contexto de 16.384 tokens, pero no se confirma en la model card; conviene verificarlo antes de usarlo en produccion con contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-4b-it-ast-16384
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
