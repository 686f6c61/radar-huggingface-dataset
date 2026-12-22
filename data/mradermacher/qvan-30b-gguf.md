# mradermacher/QVan-30B-GGUF

## Resumen

QVan-30B-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo QVan-30B, publicado por el usuario mradermacher a partir del modelo base vantbhp/QVan-30B. Se trata de un modelo multimodal de aproximadamente 27.000 millones de parametros (etiquetado como "30B") orientado a lengua vietnamita y escritura chu-nom/han-nom, con capacidades declaradas de vision-lenguaje, reconocimiento y sintesis de voz y redaccion academica. La model card lo vincula a la familia Qwen3 y a una tecnica denominada "turboquant", con referencia al preprint arXiv:2612.20962.

El interes de esta publicacion es practico: el repositorio original en pesos completos ocupa cientos de gigabytes, mientras que las cuantizaciones GGUF permiten ejecutar el modelo en hardware de consumo o en servidores modestos mediante llama.cpp y derivados. El repositorio ofrece 12 cuantizaciones estaticas (desde Q2_K de 11,3 GB hasta Q8_0 de 28,8 GB) mas dos ficheros mmproj para el componente multimodal.

La licencia es CC BY-NC-SA 4.0, lo que restringe el uso comercial, y el pipeline declarado en el Hub es text-to-speech, aunque las etiquetas indican un modelo multimodal mas amplio. No se han publicado en la informacion disponible datos de contexto, arquitectura interna ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetado como familia Qwen3; se menciona "turboquant" sin detalle) |
| Parametros totales | 27.016.584.704 (metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mas mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | Vietnamita (vi), ingles (en), chino (zh) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors/transformers |
| Tamano del repo | 190,7 GB |
| Pipeline declarado | text-to-speech |
| Cuantizador | mradermacher (variantes i1/imatrix en repositorio separado) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Las etiquetas de la model card apuntan a la familia Qwen3 y a una tecnica llamada "turboquant", asociada al preprint arXiv:2612.20962, pero no se describe en que consiste ni como afecta al entrenamiento o a la inferencia. Tampoco se indica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo que si se deduce de las etiquetas es que el modelo es multimodal: incluye un componente de vision-lenguaje (los ficheros mmproj en GGUF) y capacidades de voz (speech-to-text y text-to-speech). El pipeline del Hub figura como text-to-speech, lo que sugiere que la tarea principal registrada es la sintesis de voz, aunque el conjunto de etiquetas abarca mas modalidades. El enfasis declarado en vietnamita, chu-nom y han-nom indica un entrenamiento orientado a patrimonio cultural y escritura historica vietnamita, un nicho poco cubierto por los modelos generalistas.

Las cuantizaciones de este repositorio son estaticas (quantize_version 2, convert_type hf) y se generaron a partir de los pesos en transformers del modelo base. Existe un repositorio hermano con cuantizaciones ponderadas/imatrix (QVan-30B-i1-GGUF) que suele ofrecer mejor calidad a igual tamano.

## Capacidades

- Generacion de texto conversacional en vietnamita, ingles y chino.
- Procesamiento de escritura chu-nom y han-nom, orientado a patrimonio cultural y documentos historicos.
- Vision-lenguaje: interpretacion de imagenes mediante el componente mmproj incluido en el repositorio.
- Reconocimiento de voz a texto (speech-to-text) segun las etiquetas declaradas.
- Sintesis de voz (text-to-speech), tarea registrada como pipeline principal en el Hub.
- Redaccion academica, segun la etiqueta "academic-writing".
- Capacidades multimodales combinadas (texto, imagen y voz) en un unico modelo.
- No se documenta soporte explicito de tool calling, function calling ni modos de razonamiento extendido en la informacion disponible.

## Casos de uso

- Digitalizacion y transcripcion de documentos en chu-nom/han-nom: el modelo puede procesar imagenes de manuscritos o textos historicos vietnamitas y generar transcripciones o traducciones, aprovechando su especializacion declarada en estas escrituras.
- Asistencia a la investigacion en patrimonio cultural: investigadores pueden usar el modelo para resumir, traducir o anotar corpus historicos vietnamitas, con salida en vietnamita, ingles o chino.
- Redaccion academica asistida: la etiqueta "academic-writing" sugiere uso para borradores, revision de estilo o generacion de secciones en contextos universitarios, especialmente en vietnamita.
- Accesibilidad mediante sintesis de voz: al declararse pipeline text-to-speech, puede integrarse en aplicaciones que conviertan texto vietnamita en audio para lectura o asistencia.
- Transcripcion de audio a texto: para actas, entrevistas o material oral en vietnamita, usando la capacidad speech-to-text declarada.
- Analisis de imagenes con descripcion textual: el componente mmproj permite consultas visuales (descripcion de imagenes, extraccion de texto en imagenes) en un entorno local con llama.cpp.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (17 GB) o Q5_K_M (19,6 GB) permiten ejecutar el modelo en GPUs de consumo de gama alta o en CPU con suficiente RAM, sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni el componente mmproj): Q2_K ~11,3 GB; Q3_K_M ~13,7 GB; IQ4_XS ~15,6 GB; Q4_K_S ~15,8 GB; Q4_K_M ~17,0 GB; Q5_K_M ~19,6 GB; Q6_K ~22,3 GB; Q8_0 ~28,8 GB. Anadir entre 0,7 y 1,0 GB para el fichero mmproj si se usa la parte multimodal.
- GPU recomendadas: para Q4_K_M o Q5_K_M, una RTX 4090 (24 GB) o una RTX 3090 (24 GB) permiten cargar el modelo completo con margen limitado para el contexto; para Q8_0 se requiere una A100 40 GB, H100 o similar, o bien descarga parcial a CPU.
- Cabe en GPU de consumo: si, en tarjetas de 16-24 GB con cuantizaciones Q3 a Q5; en tarjetas de 12 GB solo con Q2_K o Q3_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el repositorio base usa transformers. No se documenta soporte de vLLM o TGI para estos GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa: no hay benchmarks publicados ni especificaciones de contexto del modelo base. Como referencia estructural, se comparan caracteristicas verificables frente a otros modelos de tamano similar en formato GGUF.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| QVan-30B-GGUF | ~27,0 B | No disponible | CC BY-NC-SA 4.0 | GGUF | Multimodal (vision, voz), foco vietnamita/chu-nom |
| Qwen3-30B-A3B (referencia de familia) | ~30 B (MoE) | No disponible en esta ficha | Apache 2.0 | GGUF/safetensors | Modelo generalista de la misma familia declarada |
| Llama 3.1 8B Instruct | 8 B | 128k | Llama 3.1 Community | GGUF/safetensors | Menor tamano, generalista, sin foco vietnamita |
| Gemma 2 27B | 27 B | 8k | Gemma Terms | GGUF/safetensors | Tamano comparable, generalista, sin multimodalidad de voz |

La comparativa debe tomarse como orientativa: no hay datos de rendimiento de QVan-30B que permitan afirmar superioridad o inferioridad frente a estas alternativas.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial y obligacion de compartir derivados bajo la misma licencia. Es un caveat critico para produccion.
- No se han publicado benchmarks, por lo que el rendimiento real en tareas concretas es desconocido.
- No se documenta la longitud de contexto, dato esencial para planificar aplicaciones de contexto largo.
- El pipeline declarado (text-to-speech) no refleja necesariamente todas las capacidades del modelo; conviene verificar el comportamiento real de cada modalidad.
- La especializacion en vietnamita y chu-nom implica que el rendimiento en otros idiomas, incluido el espanol, puede ser limitado.
- Riesgo de alucinacion no cuantificado; en tareas de transcripcion de escrituras historicas conviene validacion humana.
- El repositorio ocupa 190,7 GB en total; descargar solo la cuantizacion necesaria para evitar consumo innecesario de disco.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad; para uso serio se recomienda Q4_K_M o superior, o las variantes imatrix del repositorio i1.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/QVan-30B-GGUF
- Modelo base: https://huggingface.co/vantbhp/QVan-30B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/QVan-30B-i1-GGUF
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#QVan-30B-GGUF
- Preprint referenciado: arXiv:2612.20962 (sin URL directa en la informacion disponible)
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
