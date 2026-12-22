# mobiusNT/gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator-MLX-5bit

## Resumen

`mobiusNT/gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator-MLX-5bit` es una cuantizacion en 5 bits (group size 64) en formato MLX del modelo `llmfan46/gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator`, un ajuste fino de `google/gemma-4-31B-it` orientado a la traduccion de japones a ingles. El autor de la cuantizacion es mobiusNT y el ajuste fino original corresponde a llmfan46. El pipeline declarado es `image-text-to-text`, lo que indica que conserva el codificador de vision del modelo base, aunque la model card solo documenta el caso de uso de traduccion textual.

La relevancia de esta ficha es acotada: se trata de una conversion de pesos para ejecucion local en Apple Silicon mediante la libreria MLX, no de un modelo nuevo. El repo ocupa 22,3 GB, con el codificador de vision preservado en BF16 y el resto de pesos cuantizados a 5 bits con grupo de 64. El modelo se publica bajo licencia Apache 2.0 y presenta un recuento de descargas de 2 y 0 likes en el momento de la consulta, lo que sugiere un uso muy limitado y sin validacion comunitaria.

No se dispone de informacion sobre la composicion del dataset de ajuste fino, el numero de tokens de entrenamiento ni resultados de evaluacion. Toda la informacion disponible procede de los metadatos de Hugging Face y de la model card del autor de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de la familia Gemma 4, con codificador de vision; detalles de arquitectura no documentados en la informacion proporcionada) |
| Parametros totales | No disponible (el identificador sugiere 31B, pero no se confirma en la informacion proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 5 bits con group size 64 (MLX); codificador de vision en BF16 |
| Idiomas soportados | No disponible (el ajuste fino esta orientado a japones e ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `google/gemma-4-31B-it`. El pipeline declarado es `image-text-to-text`, y la model card indica que la conversion mediante `mlx-vlm` preserva el codificador de vision en BF16 mientras cuantiza el resto de pesos a 5 bits con group size 64. Esto implica que el modelo conserva capacidad multimodal de entrada (imagen y texto), aunque el ajuste fino documentado se centra en traduccion japones-ingles.

El proceso de entrenamiento del ajuste fino original (llmfan46) no esta documentado en la informacion proporcionada: no se indica el numero de tokens, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o similares. El nombre del repositorio incluye los terminos "uncensored" y "heretic", que en la practica de la comunidad suelen asociarse a ajustes finos que reducen los rechazos del modelo ante contenido sensible, pero no hay documentacion tecnica que respalde ni cuantifique ese efecto. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Traduccion de japones a ingles, segun el proposito declarado del ajuste fino y el ejemplo de uso de la model card ("Translate into natural English: ...").
- Entrada multimodal imagen-texto, por el pipeline `image-text-to-text` y la preservacion del codificador de vision en BF16.
- Generacion de texto conversacional, segun el tag `conversational`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; solo se documenta el par japones-ingles.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Traduccion local de documentos japoneses en equipos Apple Silicon: el modelo se ejecuta con `mlx-vlm` y permite traducir texto japones a ingles sin enviar datos a servicios externos, lo que resulta adecuado para material confidencial o con requisitos de privacidad.
- Traduccion de contenido visual con texto en japones: al conservar el codificador de vision, puede procesar imagenes que contengan texto japones (capturas, carteles, documentos escaneados) y generar la traduccion al ingles en una sola pasada.
- Prototipado de pipelines de traduccion en macOS: la cuantizacion a 5 bits reduce el espacio en disco a 22,3 GB, lo que facilita cargar el modelo en un Mac con memoria unificada suficiente para iterar sobre prompts y temperatura sin infraestructura de servidor.
- Preprocesado de corpus japoneses para investigacion: el modelo puede usarse como traductor por lotes en un pipeline de preparacion de datos, generando versiones en ingles de textos japoneses antes de aplicar otros modelos de analisis.
- Evaluacion de ajustes finos "uncensored": el repositorio sirve como referencia para estudiar el efecto de ajustes finos que reducen rechazos, comparando sus salidas con las del modelo base Gemma 4 en tareas de traduccion y contenido sensible.
- Integracion en herramientas de escritorio para traducir interfaces o documentacion tecnica japonesa: mediante la API de `mlx-vlm`, puede invocarse desde scripts locales que traduzcan fragmentos bajo demanda con temperatura baja (la model card sugiere 0.3).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 22,3 GB en disco; la memoria necesaria para inferencia sera superior al tamano de los pesos por los buffers de activacion y la cache KV, pero no se proporciona una cifra concreta. No se debe inferir el tamano a partir del recuento de parametros sin verificar.
- GPU recomendadas: no disponible. El formato MLX esta disenado para Apple Silicon (chips de la serie M), no para GPU NVIDIA.
- Compatibilidad con GPU de consumo: no disponible; el formato MLX no es ejecutable en GPU NVIDIA de consumo sin conversion previa a otro formato.
- Opciones de despliegue: `mlx-vlm` (libreria declarada en la model card, con el comando `python -m mlx_vlm.generate`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| mobiusNT/gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator-MLX-5bit | No disponible | No disponible | MLX safetensors 5-bit | Apache 2.0 | Cuantizacion MLX del ajuste fino de llmfan46 |
| llmfan46/gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator | No disponible | No disponible | No disponible | No disponible | Modelo base del que deriva esta cuantizacion |
| google/gemma-4-31B-it | No disponible | No disponible | No disponible | No disponible | Modelo upstream sin ajuste fino de traduccion |

Los datos de los modelos comparables no estan disponibles en la informacion proporcionada; la tabla se limita a las relaciones de derivacion declaradas en los metadatos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el ajuste fino "uncensored/heretic" puede alterar el comportamiento de rechazo del modelo base de forma no documentada.
- Riesgo de alucinacion: no cuantificado; en tareas de traduccion, un ajuste fino sin evaluacion publicada puede introducir traducciones plausibles pero incorrectas, especialmente en terminologia tecnica o nombres propios.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada y los idiomas soportados figuran como no disponibles; solo se declara el par japones-ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de Gemma 4, cuyos terminos de uso originales no se detallan en la informacion proporcionada; conviene verificar la licencia del modelo upstream antes de un despliegue comercial.
- Caveats para produccion: el modelo tiene 2 descargas y 0 likes, sin evaluaciones comunitarias ni benchmarks; el formato MLX limita el despliegue a Apple Silicon; no hay documentacion sobre el dataset de ajuste fino ni sobre el efecto real de la cuantizacion a 5 bits en la calidad de traduccion.
- El codificador de vision se mantiene en BF16, por lo que el consumo de memoria no se reduce en esa parte del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/mobiusNT/gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator-MLX-5bit
- Modelo base (ajuste fino): https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator
- Modelo upstream: https://huggingface.co/google/gemma-4-31B-it
