# ConjunctionCreature/pplx-decider-v1.3-GGUF

## Resumen

pplx-decider-v1.3-GGUF es la conversión no oficial a formato GGUF del modelo `perplexity-ai/pplx-decider-v1.3`, un modelo de decisión desarrollado por Perplexity AI. A diferencia de los modelos generativos habituales, este modelo no produce texto libre: responde preguntas estructuradas de tipo `noul`, `choice`, `score` y `locate` sobre un texto de entrada, con o sin imágenes asociadas. Es decir, actúa como un cabezal de decisión que clasifica, elige entre opciones, puntúa fragmentos o localiza spans concretos dentro del contenido.

La conversión la firma el usuario ConjunctionCreature y no está respaldada por Perplexity. El modelo base tiene 12.406.449.664 parámetros (aproximadamente 12,4 mil millones) y se distribuye bajo licencia Apache 2.0. La relevancia de esta ficha radica en que el formato GGUF permite ejecutar el modelo en hardware de consumo, pero con una restricción crítica: **no funciona con llama.cpp estándar**, sino únicamente con el runtime `gufo` y su extensión específica para pplx-decider, ya que el modelo lee el texto en ambas direcciones y responde mediante un cabezal de decisión en lugar de generar tokens.

El repositorio ocupa 51,2 GB e incluye tres archivos: el modelo principal en Q8_0 (29,8 GB), una variante int4 más ligera (20,5 GB) y un archivo de proyección visual BF16 (0,93 GB) para preguntas con imágenes. La arquitectura exacta del modelo base no se detalla en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de decisión con lectura bidireccional y cabezal de decisión; detalles del transformer no especificados) |
| Parametros totales | 12.406.449.664 (~12,4 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (capas en 8 bits, capa de salida en BF16) e int4 (ffn_gate, ffn_up y ffn_down de capas 1 a 62 en 4 bits) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (requiere runtime gufo, no compatible con llama.cpp estándar) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base `perplexity-ai/pplx-decider-v1.3` más allá de que se trata de un modelo de decisión que lee el texto en ambas direcciones y responde a través de un cabezal de decisión en lugar de generar texto autoregresivamente. El pipeline declarado en el Hub es `text-classification`, lo que confirma que su salida es una decisión estructurada y no una secuencia de tokens.

La conversión a GGUF se realizó desde la revisión `1e8da83870a39a7213293b152d895c69ca8182e1` del repositorio de Perplexity. En el archivo Q8_0, los pesos se cuantizan a 8 bits y la capa de salida se mantiene en 16 bits (BF16). En la variante int4, las matrices `ffn_gate`, `ffn_up` y `ffn_down` de las capas 1 a 62 (de un total de 0 a 63) se cuantizan a 4 bits, y la extensión redondea también su entrada a 4 bits; el resto de pesos permanece igual que en el archivo Q8_0. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Responde preguntas estructuradas de cuatro tipos sobre un texto: `noul` (decisión binaria o de rechazo), `choice` (elección entre opciones), `score` (puntuación de un fragmento) y `locate` (localización de spans).
- Procesamiento multimodal: admite imágenes mediante el archivo de proyección visual `mmproj-pplx-decider-v1.3-BF16.gguf` (0,93 GB), activado con el flag `--mmproj`.
- Lectura bidireccional del texto, lo que permite evaluar el contexto completo de una decisión en lugar de depender solo de la dirección de generación.
- Modo de decisión aislado (`--decider-mode isolated`) para ejecutar el cabezal de decisión de forma independiente.
- Soporte de preguntas `locate` mediante la carpeta `locate-span` y el archivo `locate_config.json`, que se descargan desde el repositorio de Perplexity.
- Capacidad de rechazo (refusals) consistente con la implementación de referencia de Perplexity.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones multi-turno en el sentido habitual.

## Casos de uso

- **Clasificación de contenido en pipelines de moderación**: el modelo puede recibir un texto (o texto e imagen) y responder con una decisión `noul` o `choice` para filtrar, etiquetar o enrutar contenido. Su cabezal de decisión evita la ambigüedad de parsear texto generado.
- **Enrutamiento de consultas en sistemas RAG**: con preguntas `choice`, el modelo puede decidir a qué fuente, índice o herramienta debe dirigirse una consulta antes de recuperar información, actuando como clasificador previo en el pipeline.
- **Puntuación de relevancia de fragmentos**: mediante preguntas `score`, permite asignar una puntuación a pasajes candidatos en un sistema de recuperación, con la ventaja de que el modelo lee el texto en ambas direcciones para evaluar el contexto completo.
- **Localización de spans en documentos**: las preguntas `locate` permiten extraer fragmentos concretos (entidades, citas, respuestas) de un texto, útil en extracción de información estructurada y anotación automática.
- **Evaluación de imágenes con preguntas de decisión**: gracias al archivo `mmproj`, el modelo puede responder preguntas `choice` o `score` sobre contenido visual, por ejemplo para clasificar imágenes o verificar si una imagen cumple un criterio.
- **Verificación de respuestas en pipelines de QA**: el modelo puede puntuar si una respuesta candidata es correcta o suficiente respecto a un contexto, integrándose como paso de validación antes de devolverla al usuario.
- **Control de calidad en anotación de datos**: con `score` y `locate`, se pueden preetiquetar datasets de texto o imagen y revisar solo los casos cercanos al umbral de decisión, reduciendo el coste de anotación manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que la extensión `pplx-decider-gufo-extension` incluye benchmarks y resultados de tests en sus archivos `docs/BENCHMARKS.md` y `tests/README.md`, pero no se proporcionan cifras concretas en la información disponible. Sí se indica que el archivo int4 es entre 1,2 y 1,5 veces más rápido que el Q8_0 en un AMD Strix Halo y consume entre 9 GB menos de memoria GPU (21-28 GB frente a 30-37 GB), a cambio de mayor desviación respecto a las respuestas de Perplexity, incluyendo spans perdidos o añadidos en preguntas `locate`.

## Requisitos de hardware

- **VRAM estimada**: el archivo Q8_0 ocupa 29,8 GB en disco y, según la model card, usa entre 30 y 37 GB de memoria GPU en un AMD Strix Halo. El archivo int4 ocupa 20,5 GB y usa entre 21 y 28 GB. El archivo de visión añade 0,93 GB.
- **GPU recomendadas**: no se especifican GPU concretas en la información disponible. Por el consumo de memoria, el Q8_0 requiere GPUs con al menos 32-40 GB de VRAM (por ejemplo, A100 40 GB o H100), mientras que el int4 podría ejecutarse en GPUs de 24 GB en configuraciones ajustadas.
- **GPU de consumo**: el int4 (21-28 GB de uso) queda por encima de una RTX 4090 de 24 GB en el rango alto; el Q8_0 no cabe en GPUs de consumo estándar. No se dispone de datos sobre ejecución en GPUs de consumo concretas.
- **Opciones de despliegue**: exclusivamente el runtime `gufo` con la extensión `pplx-decider-gufo-extension`. No es compatible con llama.cpp estándar, vLLM, Ollama ni TGI según la model card.
- **Latencia y throughput**: no disponibles. Solo se indica que el int4 es 1,2-1,5 veces más rápido que el Q8_0 en un AMD Strix Halo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas con modelos de la misma categoría en la información proporcionada. La model card menciona una variante pequeña de la familia, `ConjunctionCreature/pplx-decider-flash-v1.3-GGUF`, de la que no se detallan parámetros ni rendimiento.

| Modelo | Parametros | Contexto | Licencia | Formato | Runtime |
|---|---|---|---|---|---|
| pplx-decider-v1.3-GGUF (Q8_0) | ~12,4 mil millones | No disponible | Apache 2.0 | GGUF | gufo + extension |
| pplx-decider-v1.3-GGUF (int4) | ~12,4 mil millones | No disponible | Apache 2.0 | GGUF | gufo + extension |
| pplx-decider-flash-v1.3-GGUF | No disponible | No disponible | No disponible | GGUF | gufo + extension |

## Limitaciones y advertencias

- **Incompatibilidad con llama.cpp estándar**: los archivos solo se ejecutan con `gufo` y la extensión `pplx-decider-gufo-extension`. Cualquier intento de cargarlos en herramientas convencionales fallará.
- **No es un modelo generativo**: no produce texto libre; solo responde a los cuatro tipos de pregunta (`noul`, `choice`, `score`, `locate`). No sirve para chat, redacción ni generación de código.
- **Solo inglés**: el único idioma declarado es `en`.
- **Conversión no oficial**: no está hecha ni respaldada por Perplexity; los resultados pueden diferir de la implementación de referencia, especialmente cerca de los bordes de decisión (empates entre opciones o spans con puntuación cercana al umbral de 0,5).
- **Degradación en int4**: la variante int4 pierde spans en preguntas `locate`, incluidos algunos claros con puntuación de hasta 0,95, y desvía más las respuestas respecto a Perplexity. El Q8_0 es el archivo por defecto recomendado.
- **Dependencia de archivos externos**: las preguntas `locate` requieren la carpeta `locate-span` del repositorio de Perplexity, fijada a una revisión concreta; no se incluye en este repositorio.
- **Riesgo de alucinación**: no se documenta en la información disponible, pero al tratarse de un modelo de decisión, los errores se manifiestan como decisiones incorrectas o spans espurios, no como texto inventado.
- **Licencia**: Apache 2.0 permite uso comercial, pero el archivo `NOTICE` incluye el aviso de Perplexity y debe conservarse. Las limitaciones de la model card original de Perplexity siguen aplicando.
- **Longitud de contexto no disponible**: no se puede evaluar la idoneidad para documentos largos sin consultar la model card de Perplexity.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ConjunctionCreature/pplx-decider-v1.3-GGUF
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-v1.3
- Licencia del modelo base: https://huggingface.co/perplexity-ai/pplx-decider-v1.3/blob/1e8da83870a39a7213293b152d895c69ca8182e1/LICENSE
- Carpeta locate-span del modelo base: https://huggingface.co/perplexity-ai/pplx-decider-v1.3/tree/1e8da83870a39a7213293b152d895c69ca8182e1/locate-span
- Variante pequeña de la familia: https://huggingface.co/ConjunctionCreature/pplx-decider-flash-v1.3-GGUF
- Runtime gufo: https://github.com/gufo-org/gufo
- Extensión pplx-decider para gufo: https://github.com/ConjunctionCreature/pplx-decider-gufo-extension
- Benchmarks de la extensión: https://github.com/ConjunctionCreature/pplx-decider-gufo-extension/blob/main/docs/BENCHMARKS.md
- Resultados de tests de la extensión: https://github.com/ConjunctionCreature/pplx-decider-gufo-extension/blob/main/tests/README.md
- Notas de fidelidad de la extensión: https://github.com/ConjunctionCreature/pplx-decider-gufo-extension/blob/main/docs/fidelity.md
