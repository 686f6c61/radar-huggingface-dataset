# mradermacher/Ornith-DeepThought-9B-i1-GGUF

## Resumen

Ornith-DeepThought-9B-i1-GGUF es la version cuantizada en formato GGUF del modelo DanMurdoch/Ornith-DeepThought-9B, publicada por el usuario mradermacher. Se trata de un modelo de 9.197.093.888 parametros (aproximadamente 9,2 mil millones) obtenido mediante un merge con mergekit (metodo SLERP) a partir de componentes de la familia Qwen 3.5, segun las etiquetas del repositorio. El modelo se distribuye bajo licencia Apache 2.0 y esta orientado a conversacion, codigo, razonamiento de tipo STEM, contexto largo y capacidades multimodales de vision.

El repositorio destaca por ofrecer cuantizaciones de tipo "i1" generadas con matriz de importancia (imatrix), con tamanos que van desde 3,1 GB en IQ1_S hasta 7,7 GB en Q6_K, lo que permite desplegar un modelo de 9B en GPU de consumo con calidad razonable. La model card tambien menciona que el modelo base es una variante "abliterated" o "uncensored", es decir, con las capas de rechazo atenuadas, lo que condiciona tanto su uso responsable como su comportamiento en produccion.

Su relevancia actual reside en que combina un tamano manejable (9B), soporte multimodal de vision, contexto largo y una amplia bateria de cuantizaciones GGUF listas para usar en llama.cpp, Ollama y otros motores locales, lo que lo hace atractivo para despliegues en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen 3.5 (merge SLERP con mergekit); etiquetas que indican multimodal/vision y MTP (multi-token prediction) |
| Parametros totales | 9.197.093.888 (aproximadamente 9,2B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (etiqueta "long-context" sin cifra concreta) |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base DanMurdoch/Ornith-DeepThought-9B es un merge realizado con mergekit mediante el metodo SLERP, a partir de componentes asociados a Qwen 3.5. Las etiquetas del repositorio mencionan "qwen3_5", "heretic", "abliterated", "uncensored", "multimodal", "vision" y "mtp" (multi-token prediction), lo que sugiere una arquitectura transformer con cabeceras multimodales de vision y posiblemente decodificacion especulativa o prediccion de multiples tokens. No se dispone de detalles sobre el numero de capas, dimensiones de atencion, ventana de contexto exacta ni composicion del dataset de entrenamiento.

Respecto al proceso de cuantizacion, mradermacher ha generado cuantizaciones "i1" (con matriz de importancia, imatrix) a partir del modelo base en safetensors, lo que suele mejorar la fidelidad frente a las cuantizaciones estaticas equivalentes en modelos de este tamano. La model card indica que existe un repositorio hermano con cuantizaciones estaticas y que los ficheros mmproj (necesarios para vision) se encuentran en ese repositorio estatico, no en el i1.

## Capacidades

- Generacion de texto conversacional en ingles, con etiquetas que apuntan a un modo de razonamiento ("DeepThought", posiblemente con etiquetas think, aunque la model card no las detalla).
- Generacion de codigo y resolucion de tareas de programacion (etiqueta "coding").
- Razonamiento STEM (etiqueta "stem").
- Capacidades multimodales de vision (etiqueta "vision" y "multimodal"), con ficheros mmproj disponibles en el repositorio estatico.
- Soporte de contexto largo (etiqueta "long-context", sin cifra concreta).
- Prediccion multi-token (etiqueta "mtp").
- Modelo "abliterated"/"uncensored": las capas de rechazo han sido atenuadas, lo que reduce las negativas a peticiones sensibles.
- No se documenta explicitamente soporte de tool calling, function calling ni agentes multi-paso en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede gestionar dialogos multi-turno en estaciones de trabajo con GPU de consumo, usando cuantizaciones Q4_K_M (5,9 GB) o Q5_K_M (6,8 GB) para equilibrar calidad y velocidad.
- Generacion de codigo en entornos sin conexion: gracias a la etiqueta "coding" y a su tamano de 9B, puede integrarse en editores o pipelines locales de CI/CD para autocompletado y revision de codigo sin depender de APIs externas.
- Analisis de documentos e imagenes: con los ficheros mmproj del repositorio estatico, puede procesar capturas, diagramas o graficos junto con texto para tareas de extraccion de informacion o resumenes tecnicos.
- Razonamiento STEM en entornos educativos o de investigacion: la etiqueta "stem" y el supuesto modo de razonamiento lo hacen adecuado para resolver problemas matematicos o cientificos paso a paso en local.
- Procesamiento de conversaciones largas: la etiqueta "long-context" permite resumir hilos extensos, actas de reunion o documentacion tecnica en una sola pasada (siempre que se confirme la ventana real de contexto).
- Prototipado de agentes y asistentes experimentales: al ser un modelo "uncensored", puede emplearse en investigacion sobre comportamiento de modelos sin filtros, siempre con las salvaguardas adecuadas en el sistema que lo envuelve.
- Despliegue en dispositivos con poca VRAM: las cuantizaciones IQ2/IQ3 (3,4-4,7 GB) permiten ejecutarlo en GPUs de 6-8 GB o incluso en CPU con llama.cpp, aunque con perdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni overhead):
  - i1-IQ1_S / IQ1_M: aproximadamente 3,1-3,2 GB.
  - i1-IQ2_XXS a IQ2_M: aproximadamente 3,4-3,9 GB.
  - i1-Q2_K / IQ3_XXS: aproximadamente 4,1-4,2 GB.
  - i1-IQ3_XS a IQ3_M: aproximadamente 4,5-4,7 GB.
  - i1-Q3_K_M / Q3_K_L: aproximadamente 4,9-5,3 GB.
  - i1-IQ4_XS / Q4_K_S / Q4_K_M: aproximadamente 5,5-5,9 GB.
  - i1-Q5_K_S / Q5_K_M: aproximadamente 6,6-6,8 GB.
  - i1-Q6_K: aproximadamente 7,7 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones Q4-Q6 con contexto moderado; A100/H100 solo si se requiere alto throughput o contexto muy largo. En GPUs de 8 GB caben cuantizaciones IQ3/IQ4 con contexto corto.
- Cabe en GPU de consumo: si, desde GPUs de 6-8 GB con cuantizaciones IQ2/IQ3, y de forma comoda en 12-16 GB con Q4/Q5.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y otros motores compatibles con GGUF. Para vision es necesario cargar tambien el fichero mmproj del repositorio estatico.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, este modelo comparte familia (Qwen 3.5) y tamano (9B) con otras variantes de 8-9B de la misma familia, pero no hay cifras verificables para comparar rendimiento, contexto o calidad de cuantizacion.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ornith-DeepThought-9B-i1-GGUF | 9,2B | No disponible | Apache 2.0 | GGUF (i1) | Merge SLERP, uncensored, vision, imatrix |
| Alternativas Qwen 3.5 de ~9B | No disponible | No disponible | No disponible | No disponible | No se aportan datos en la informacion disponible |

## Limitaciones y advertencias

- Modelo "abliterated"/"uncensored": las capas de rechazo estan atenuadas, por lo que puede generar contenido sensible o inapropiado; requiere filtros y politicas de uso en produccion.
- Solo soporta ingles de forma declarada; el rendimiento en castellano no esta garantizado.
- No se documenta la longitud exacta de contexto ni el comportamiento en contextos muy largos.
- Riesgo de alucinacion propio de modelos de 9B, especialmente en cuantizaciones agresivas (IQ1/IQ2) donde la calidad cae notablemente.
- Las cuantizaciones IQ1_S e IQ1_M se etiquetan en la propia model card como "for the desperate" y "mostly desperate", lo que indica calidad muy baja.
- El fichero mmproj para vision no esta en este repositorio i1, sino en el repositorio estatico; hay que descargarlo aparte para usar las capacidades multimodales.
- Aunque la licencia es Apache 2.0, el modelo base es un merge de componentes de terceros; conviene revisar las licencias de los modelos originales antes de uso comercial.
- No hay benchmarks publicados que respalden las etiquetas de capacidades (coding, stem, long-context); deben validarse en el caso de uso concreto.

## Enlaces

- Repositorio Hugging Face (i1-GGUF): https://huggingface.co/mradermacher/Ornith-DeepThought-9B-i1-GGUF
- Modelo base: https://huggingface.co/DanMurdoch/Ornith-DeepThought-9B
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Ornith-DeepThought-9B-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Ornith-DeepThought-9B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
