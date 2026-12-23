# jasonjimnz/BOE-SHEL-ministral-06-merged-v1

## Resumen

BOE-SHEL-ministral-06-merged-v1 es un modelo de lenguaje de 8.019.808.256 parámetros (aproximadamente 8B) especializado en el dominio legal en español, publicado por el usuario jasonjimnz. Se trata de un fine-tune mediante LoRA sobre el modelo base jasonjimnz/Ministral-8B-Instruct-2410, con los adaptadores fusionados en pesos completos mediante `merge_and_unload` de PEFT. El modelo forma parte de una cadena de iteraciones denominada BOE-SHEL, donde cada iteración entrena sobre el resultado fusionado de la anterior (checkpoint `ckpt-ministral-06-it1`).

El modelo se distribuye en formato safetensors bajo licencia MIT, con un tamaño de repositorio de 24,5 GB, y está orientado a generación de texto conversacional en el ámbito legal español (BOE, SHEL). Su relevancia radica en ser un ejemplo de ajuste ligero y trazable sobre una base instruct de 8B, aunque carece de evaluaciones publicadas y de documentación detallada sobre el dataset de entrenamiento, que es privado.

La información disponible no incluye longitud de contexto, idiomas declarados en metadatos ni resultados de benchmarks, por lo que las especificaciones se limitan a los datos del Hub y de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Mistral/Ministral, según tags `mistral`) |
| Parametros totales | 8.019.808.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones no publicadas) |
| Idiomas soportados | no disponible en metadatos; tag `es` en la model card |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | jasonjimnz/Ministral-8B-Instruct-2410 |
| Metodo de ajuste | LoRA fusionado (merge_and_unload, PEFT) |
| Tamano del repositorio | 24,5 GB |
| Pipeline | text-generation |
| Libreria | transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Ministral-8B-Instruct-2410, un transformer decoder-only de aproximadamente 8B parámetros, etiquetado con `mistral` en los tags del Hub. Sobre esta base se aplicó un fine-tune LoRA entrenado en GPUs dedicadas ("Nan dedicated GPUs") con datos en formato JSONL de tipo `messages`, es decir, conversacionales con roles. Posteriormente, los adaptadores se fusionaron en los pesos completos mediante `merge_and_unload` ejecutado en CPU, fuera de la GPU GB10, para no consumir VRAM destinada a vLLM.

El dataset de entrenamiento es privado: según la model card, se trata de un sub-dataset generado del tema `06` almacenado en RustFS y no se publica, con referencia a un ledger BOE-SHEL del loop de entrenamiento. No se documenta el número de tokens, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se describen innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) más allá del propio proceso de fusión LoRA. La publicación se realizó automáticamente mediante el script `train/chain.py` del loop BOE-SHEL.

## Capacidades

- Generación de texto conversacional en formato instruct, heredada del modelo base Ministral-8B-Instruct-2410.
- Especialización declarada en dominio legal en español (tags `legal` y `es`), orientada a contenidos tipo BOE/SHEL.
- Soporte de conversaciones multi-turno en formato `messages` (rol usuario/asistente), dado el formato del dataset de entrenamiento.
- Capacidad de razonamiento, código y matemáticas heredada del modelo base, aunque no documentada ni evaluada en esta iteración.
- Soporte de tool calling / function calling: no disponible en la documentación proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación proporcionada.
- Capacidades multilingües: no disponibles; solo se declara el tag `es`.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Consulta y resumen de normativa legal española: el modelo está ajustado sobre datos del dominio BOE/SHEL, por lo que puede emplearse para resumir artículos, explicar disposiciones o responder preguntas sobre textos legales en español, siempre con revisión humana dada la ausencia de evaluaciones.
- Asistencia conversacional en despachos y administraciones: al estar entrenado con datos en formato `messages`, es adecuado para diálogos multi-turno de apoyo a la consulta documental, aunque la longitud de contexto no está documentada.
- Generación de borradores de textos administrativos: puede redactar plantillas y borradores de escritos con terminología legal en español, sirviendo como punto de partida para revisión por profesionales.
- Clasificación y extracción de información en documentos legales: integrado en pipelines de procesamiento documental para identificar secciones, fechas o referencias normativas en textos del BOE.
- Base para fine-tunes posteriores en la cadena BOE-SHEL: al ser una iteración fusionada y publicada con licencia MIT, puede servir como punto de partida para nuevas iteraciones LoRA sobre el mismo dominio.
- Experimentación en investigación sobre ajuste ligero: su trazabilidad (base, checkpoint LoRA, método de merge) lo hace útil como caso de estudio reproducible de fine-tuning con PEFT y despliegue con vLLM.
- Despliegue en entornos con recursos limitados: al ser un modelo de 8B en safetensors, puede servirse con vLLM o transformers en una única GPU, integrándose en APIs compatibles con text-generation-inference (tag `endpoints_compatible`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente "sin eval registrado todavía".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Como referencia orientativa para un modelo de 8B en safetensors (16 bits), se requieren aproximadamente 16 GB de VRAM para los pesos, más memoria para el contexto y el runtime; en cuantizaciones de 8 bits o 4 bits el requisito bajaría, pero no se han publicado versiones cuantizadas.
- GPU recomendadas: no especificadas por el autor. El propio proceso de entrenamiento y merge menciona una GPU GB10 y despliegue con vLLM.
- Cabe en GPU de consumo: no confirmado por el autor; por tamaño (8B) sería viable en GPUs de consumo de gama alta con suficiente VRAM, pero no hay datos publicados al respecto.
- Opciones de despliegue: transformers (ejemplo incluido en la model card), vLLM (mencionado en el proceso de merge), y compatibilidad declarada con text-generation-inference (`text-generation-inference`, `endpoints_compatible`). No se documentan GGUF, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BOE-SHEL-ministral-06-merged-v1 | 8.019.808.256 | no disponible | MIT | Hugging Face (10 descargas, 0 likes) | Fine-tune LoRA legal en español sobre Ministral-8B-Instruct-2410 |
| Ministral-8B-Instruct-2410 (base) | ~8B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face | Modelo base instruct de Mistral AI; sin especialización legal |
| Otros modelos legales en español de ~8B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

La comparativa se limita al modelo base, ya que no se han proporcionado datos de alternativas de la misma categoría (modelos legales en español de tamaño similar). No se dispone de benchmarks que permitan comparar rendimiento.

## Limitaciones y advertencias

- Ausencia total de evaluaciones: la model card indica "sin eval registrado todavía", por lo que no hay evidencia publicada de calidad, precisión ni robustez.
- Dataset privado y no documentado: no se conoce el número de tokens, la composición ni la procedencia exacta de los datos de entrenamiento, lo que dificulta evaluar sesgos y cobertura.
- Riesgo de alucinación: como todo modelo generativo de 8B sin evaluación, puede inventar referencias normativas, artículos o fechas; en dominio legal esto es especialmente crítico y exige verificación humana.
- Longitud de contexto no documentada: se desconoce la ventana máxima efectiva tras el fine-tune, lo que limita el diseño de aplicaciones con documentos largos.
- Idiomas: solo se declara el tag `es`; el soporte multilingüe no está documentado y podría degradarse respecto al modelo base.
- Sesgos conocidos: no disponibles; no se han publicado análisis de sesgo.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución y sin garantía; no obstante, el modelo base y los datos de entrenamiento podrían tener condiciones adicionales no reflejadas en esta ficha.
- Madurez del proyecto: 10 descargas y 0 likes, publicación automática por un loop de entrenamiento, sin documentación de versiones estables ni soporte; no se recomienda su uso en producción sin validación previa.
- Formato de pesos: solo safetensors; no hay versiones cuantizadas publicadas, lo que condiciona el despliegue en hardware limitado.

## Enlaces

- Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-ministral-06-merged-v1
- Modelo base: https://huggingface.co/jasonjimnz/Ministral-8B-Instruct-2410
- No se han encontrado en la información proporcionada otros enlaces (papers, blogs, repositorios o demos) asociados al modelo.
