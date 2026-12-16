# GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q6_K

## Resumen

Inkling-2-Mini-Uncensored-GGUF-Q6_K es una cuantizacion GGUF en formato Q6_K del modelo multimodal Inkling-2-Mini, desarrollado originalmente por thinkingmachines y redistribuido por GCSA-AiLab en una variante con el comportamiento de rechazo debilitado (etiquetada como "Uncensored" y asociada al metodo abliterix). El modelo base es una arquitectura Mixture-of-Experts (MoE) con capacidad de entrada imagen-texto y un total de 26.070.385.152 parametros en los pesos completos, segun los metadatos del Hub.

La relevancia de esta publicacion radica en que ofrece una version cuantizada a Q6_K (aproximadamente 22,474 GiB de descarga) junto con un proyector de vision en BF16 (`mmproj`), pensada para ejecutarse en llama.cpp y en entornos compatibles con endpoints. Al estar bajo licencia Apache-2.0, es una opcion atractiva para despliegues locales de un modelo multimodal MoE de ~26B parametros, aunque con las advertencias propias de una variante sin censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal (image-text-to-text); detalles de capas y atencion no disponibles |
| Parametros totales | 26.070.385.152 (~26,07B) segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (unica incluida en este repositorio); proyector de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de vision GGUF BF16 (`mmproj-Inkling-2-Mini-BF16.gguf`) |

## Arquitectura y entrenamiento

El modelo base, thinkingmachines/Inkling-2-Mini, emplea una arquitectura Mixture-of-Experts (MoE) con soporte multimodal de tipo image-text-to-text, segun las etiquetas del repositorio. El pipeline declarado es `image-text-to-text`, lo que implica que el modelo acepta imagenes junto con texto y genera texto como salida. La variante publicada por GCSA-AiLab aplica una modificacion del comportamiento de rechazo (mencionada en la model card como "Changes to refusal behavior may weaken safeguards") y se etiqueta con el termino "abliterix".

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.) en la informacion proporcionada. La cuantizacion Q6_K reduce el peso del modelo a aproximadamente 22,474 GiB, manteniendo el proyector de vision en BF16 para preservar la calidad de la entrada visual.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational`).
- Procesamiento multimodal de entrada imagen-texto (pipeline `image-text-to-text`), con proyector de vision BF16 incluido.
- Arquitectura MoE, lo que en principio permite un coste de inferencia inferior al de un modelo denso del mismo tamano total, aunque los parametros activos no estan especificados.
- Compatibilidad con endpoints (`endpoints_compatible`) y con llama.cpp.
- Comportamiento de rechazo debilitado respecto al modelo base (variante "Uncensored").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo de razonamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local para analisis de imagenes: el modelo puede recibir una imagen y texto asociado (por ejemplo, capturas de pantalla, diagramas o fotos de documentos) y generar descripciones o respuestas, gracias al proyector de vision BF16 incluido en el repositorio.
- Despliegue en estaciones de trabajo con llama.cpp: al estar en formato GGUF Q6_K y ser compatible con llama.cpp, puede ejecutarse en entornos locales sin infraestructura de servidor, integrandose en aplicaciones de escritorio o scripts de linea de comandos.
- Prototipado de aplicaciones conversacionales con entrada visual: la etiqueta `conversational` y el pipeline `image-text-to-text` lo hacen adecuado para chatbots que combinen texto e imagenes en un flujo de conversacion.
- Investigacion sobre comportamiento de rechazo y seguridad: al ser una variante "Uncensored", puede utilizarse en estudios comparativos sobre como la modificacion del comportamiento de rechazo afecta a la calidad y seguridad de las respuestas, siempre con fines legitimos.
- Evaluacion de arquitecturas MoE multimodales: con ~26B parametros totales, sirve como banco de pruebas para medir latencia, consumo de VRAM y calidad en comparacion con modelos densos equivalentes.
- Integracion en pipelines de endpoints compatibles: la etiqueta `endpoints_compatible` permite servirlo a traves de interfaces compatibles con APIs de inferencia, facilitando su uso en aplicaciones web o microservicios.
- Generacion de descripciones y etiquetado de imagenes en lotes: el modelo puede procesar imagenes acompanadas de instrucciones textuales para tareas de anotacion o resumen visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q6_K ocupa aproximadamente 22,474 GiB en disco, por lo que se necesita al menos ese espacio en VRAM o en memoria unificada, mas el proyector de vision BF16 y el overhead de contexto y runtime. Como referencia practica, se recomienda un minimo de ~24 GB de VRAM o memoria unificada para cargar el modelo completo en Q6_K, y mas si se amplia el contexto.
- GPU recomendadas: no hay datos especificos del autor; por tamano, GPUs con 24 GB o mas (RTX 4090, RTX 3090, A6000, A100 40/80 GB, H100) son las candidatas razonables para cargar el Q6_K completo. En GPUs consumer de 16 GB o menos no cabe el Q6_K completo y habria que recurrir a cuantizaciones menores no incluidas en este repositorio.
- Cabe en consumer GPU: si, en GPUs de 24 GB como la RTX 4090 o RTX 3090, siempre que se ajuste el contexto y se tenga en cuenta el proyector de vision.
- Opciones de despliegue: llama.cpp (requiere una build que soporte Inkling 2 Mini y su proyector BF16), oMLX (mencionado en la model card), y backends compatibles con endpoints. vLLM, Ollama y TGI no estan confirmados en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparativa se limita a los datos estructurales disponibles:

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-GGUF-Q6_K | ~26,07B (MoE) | no disponible | Apache-2.0 | GGUF Q6_K + mmproj BF16 | Variante sin censura, multimodal |
| thinkingmachines/Inkling-2-Mini (modelo base) | no disponible | no disponible | no disponible en esta ficha | safetensors (presumible, no confirmado) | Modelo original, con salvaguardas intactas |
| Otros modelos MoE multimodales de ~26B | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- La modificacion del comportamiento de rechazo ("Uncensored") puede debilitar las salvaguardas del modelo; la propia model card advierte de que se revisen la calidad y la seguridad de las salidas para la tarea concreta.
- No debe usarse para causar dano ni para infringir la ley; el autor remite a la Acceptable Use Policy de thinkingmachines y a la legislacion aplicable.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a los modelos generativos; se recomienda validacion humana en produccion.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan declarados, lo que impide garantizar un rendimiento multilingue o contextos largos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben conservarse los avisos de licencia, copyright y atribucion al redistribuir; el software de runtime (llama.cpp, oMLX) tiene sus propios terminos.
- La cuantizacion Q6_K introduce perdida de precision respecto al modelo base; no se han publicado evaluaciones del impacto en calidad.
- El repositorio solo contiene Q6_K; no se ofrecen otras cuantizaciones (Q4_K_M, Q5_K_M, Q8_0, etc.) en esta publicacion.
- Es necesario un build de llama.cpp que soporte Inkling 2 Mini y su proyector BF16; una descarga correcta no garantiza que el backend pueda ejecutar el modelo.
- El modelo se publico el 2026-12-16 con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de funcionamiento en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q6_K
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio fuente (GCSA-AiLab, version completa): https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF
- Guia original (README fuente): https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF/blob/4ad5c5c763c59f4352b1fd0901ae8dd69b983241/README.md
- Archivos fuente (commit 4ad5c5c7): https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF/tree/4ad5c5c763c59f4352b1fd0901ae8dd69b983241
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Acceptable Use Policy de thinkingmachines: https://thinkingmachines.ai/model-acceptable-use-policy/
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q6_K/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q6_K/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q6_K/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q6_K/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q6_K/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q6_K/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q6_K/blob/main/docs/pt.md
