# marcolau3344/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF es una cuantizacion en formato GGUF del modelo xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic, publicada por el usuario marcolau3344. El nombre del modelo combina referencias a DeepSeek (V4-Pro), a la familia Qwen (3.5) y a una intervencion de tipo heretic/abliterated orientada a eliminar los mecanismos de rechazo del modelo base. Los metadatos del Hub indican 4.326.350.848 parametros de pesos completos, lo que situa al modelo en la categoria de 4B, y la model card lo describe como un modelo de vision con capacidades de razonamiento, matematicas y STEM.

La model card original identifica a mradermacher como el autor de las cuantizaciones (quantized_by: mradermacher) y menciona que se trata de cuantizaciones ponderadas con imatrix del repositorio base xtools-at. El repositorio incluye un conjunto amplio de variantes de cuantizacion, desde IQ1_S (1,7 GB) hasta Q6_K, lo que permite desplegar el modelo en hardware muy diverso, desde equipos de gama baja hasta GPUs profesionales.

La relevancia de esta ficha radica en que documenta un modelo derivado de una cadena de transformaciones (destilacion, SFT, abliteration) sobre una base de 4B, con licencia Apache 2.0 y soporte para seis idiomas (en, zh, ko, ja, es, ru). No obstante, la informacion disponible es limitada: no se publican resultados de benchmarks ni detalles completos del entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, segun tags qwen3_5); modelo de vision segun model card |
| Parametros totales | 4.326.350.848 (~4,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-IQ3_XS, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, i1-IQ1_S, entre otras; incluye fichero imatrix |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); repositorio base en transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas del Hub, que apuntan a la familia Qwen 3.5 (tag qwen3_5) y a un modelo de tipo vision (la model card indica explicitamente "This is a vision model"). El modelo base se describe como una destilacion (tag distillation) con SFT, orientada a razonamiento, matematicas y STEM, e incluye la etiqueta mtp (multi-token prediction). No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La intervencion "heretic/abliterated/decensored" del modelo base implica una modificacion de los pesos orientada a suprimir el comportamiento de rechazo, una tecnica habitual en la comunidad open source que altera direcciones de activacion asociadas a la negativa a responder. Esta cuantizacion concreta se ha generado con cuantizacion ponderada e imatrix (fichero imatrix incluido en el repositorio), lo que mejora la calidad de las cuantizaciones de baja precision respecto a cuantizaciones estaticas equivalentes.

## Capacidades

- Generacion de texto conversacional multi-turno (tag conversational).
- Razonamiento explicito mediante etiquetas think (segun tags reasoning y el patron habitual de la familia Qwen).
- Capacidades matematicas y STEM (tags math, stem).
- Capacidades de vision, al tratarse segun la model card de un modelo de vision (los ficheros mmproj, si existen, se alojan en el repositorio estatico enlazado).
- Destilacion de conocimiento desde un modelo mayor (tag distillation).
- Soporte multilingue en ingles, chino, coreano, japones, espanol y ruso.
- Comportamiento sin censura (uncensored/decensored/abliterated): el modelo no aplica los rechazos tipicos del modelo base.
- Compatibilidad con endpoints (tag endpoints_compatible) y con text-generation-inference.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Despliegue en equipos de gama baja: las cuantizaciones IQ2/IQ3 (1,9-2,3 GB) permiten ejecutar el modelo en portatiles con 8 GB de RAM mediante llama.cpp u Ollama, lo que facilita prototipado local sin GPU dedicada.
- Asistente de razonamiento y matematicas en local: el modelo esta orientado a STEM y matematicas, por lo que puede usarse para resolver problemas paso a paso con etiquetas think en entornos sin conexion, preservando la privacidad de los datos.
- Analisis de imagenes en flujo local: al tratarse de un modelo de vision, puede emplearse para descripcion de imagenes o extraccion de informacion de capturas, siempre que se descarguen los ficheros mmproj correspondientes del repositorio estatico.
- Generacion de contenido sin restricciones editoriales: el caracter abliterated lo hace adecuado para investigacion sobre alineacion, red teaming y estudio de comportamientos de rechazo, comparando respuestas con el modelo base sin modificar.
- Traduccion y asistencia multilingue: con soporte para seis idiomas (incluido espanol), puede usarse como traductor local o asistente de redaccion en entornos con requisitos de soberania de datos.
- Integracion en pipelines de TGI: la etiqueta text-generation-inference y endpoints_compatible permite desplegarlo como endpoint compatible con la API de OpenAI en infraestructura propia, util para pruebas de integracion.
- Experimentacion con cuantizaciones: la disponibilidad de mas de veinte variantes GGUF (desde IQ1_S hasta Q6_K) permite medir el impacto de la cuantizacion en calidad y velocidad dentro de un mismo modelo, util para investigacion de eficiencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano de fichero GGUF): IQ1_S/IQ1_M ~1,7 GB; IQ2 ~1,9-2,1 GB; IQ3 ~2,2-2,6 GB; IQ4/Q4 ~2,7-2,8 GB; Q5 ~3,2-3,5 GB (estimado); Q6_K ~3,8-4,2 GB (estimado).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones Q4; RTX 3060/4060 (8-12 GB) para Q4-Q6 con contexto amplio; A100/H100 no son necesarias para un modelo de 4B, pero permiten mayor throughput y contexto.
- Cabe en GPU consumer: si, en la mayoria de GPUs consumer modernas (GTX 1660 6 GB en adelante) con cuantizaciones Q4 o inferiores; las cuantizaciones IQ1/IQ2 caben incluso en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (TGI), y cualquier runtime compatible con GGUF; para vision, usar los ficheros mmproj del repositorio estatico.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF | ~4,3B | no disponible | Apache 2.0 | GGUF | Vision, abliterated, multilingue (6 idiomas) |
| Qwen2.5-3B-Instruct (referencia de la familia) | 3B | 32K (tipico en la familia) | Apache 2.0 | safetensors, GGUF | Sin capacidades de vision en la variante base; alineado |
| Llama-3.2-3B-Instruct | 3B | 128K | Llama 3.2 Community | safetensors, GGUF | Multilingue limitado, alineado |
| Phi-3.5-mini-instruct | 3,8B | 128K | MIT | safetensors, GGUF | Fuerte en razonamiento y codigo, sin vision |

Nota: los datos de contexto y rendimiento de los modelos comparables no se han verificado en la informacion proporcionada y se incluyen solo como referencia de categoria; no se dispone de benchmarks del modelo principal para una comparacion cuantitativa.

## Limitaciones y advertencias

- Alucinacion: como todo modelo de 4B, presenta mayor riesgo de generar informacion incorrecta con apariencia de veracidad, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; la intervencion abliterated puede alterar el comportamiento del modelo de formas no medidas.
- Sin censura: el caracter uncensored/decensored implica que el modelo puede generar contenido inapropiado, ofensivo o peligroso; no es adecuado para aplicaciones de cara al publico sin filtros externos.
- Contexto e idioma: la longitud de contexto no esta documentada; el soporte de espanol existe pero no se ha evaluado su calidad relativa frente al ingles o el chino.
- Licencia: Apache 2.0 permite uso comercial, pero la cadena de modelos base (xtools-at y sus dependencias) podria imponer condiciones adicionales no reflejadas en la model card; conviene verificar la licencia del modelo base original.
- Procedencia dudosa: el nombre del modelo combina referencias a DeepSeek y Qwen sin que la model card aclare la relacion exacta; los tags y metadatos no permiten verificar la composicion real del entrenamiento.
- Produccion: sin benchmarks publicados ni evaluaciones de robustez, no se recomienda su uso en produccion critica sin una evaluacion propia.
- Vision: los ficheros mmproj no estan en este repositorio, sino en el repositorio estatico enlazado; sin ellos, las capacidades de vision no estan operativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/marcolau3344/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
