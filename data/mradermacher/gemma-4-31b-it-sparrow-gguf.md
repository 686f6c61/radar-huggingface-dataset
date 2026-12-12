# mradermacher/gemma-4-31b-it-sparrow-GGUF

## Resumen

`mradermacher/gemma-4-31b-it-sparrow-GGUF` es una cuantizacion estatica en formato GGUF del modelo `scronkfinkle/gemma-4-31b-it-sparrow`, una variante "abliterated" o "decensored" de Gemma 4 31B en su version instruction-tuned. El trabajo de cuantizacion lo firma mradermacher, un mantenedor habitual de pesos GGUF en Hugging Face, y el resultado se publica bajo licencia Apache 2.0 con fecha de diciembre de 2026.

El modelo parte de una base de aproximadamente 30.700 millones de parametros (30,7 B), lo que lo situa en la gama de modelos densos de gran tamano orientados a inferencia local en hardware de gama alta. La etiqueta "abliterated" indica que se han aplicado tecnicas de supresion de direcciones de rechazo en el espacio de activaciones, de modo que el modelo responde a peticiones que el Gemma original rechazaria por politicas de seguridad.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo base grande (Gemma 4 31B), una modificacion de alineamiento (abliteration) y un empaquetado en multiples cuantizaciones GGUF (desde Q2_K hasta Q8_0, ademas de un proyector multimodal mmproj). Esto lo hace util para quienes quieren ejecutar un modelo de 31 B sin censura en llama.cpp u Ollama, pero tambien exige advertencias claras sobre sesgos, calidad y responsabilidad de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredero de la familia Gemma 4; detalles exactos no disponibles) |
| Parametros totales | 30.697.345.596 (~30,7 B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (segun la model card; el modelo base Gemma suele ser multilingue, pero no se declara) |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un transformer denso de ~30,7 B de parametros, derivado de Gemma 4 31B instruction-tuned. No se especifican numero de capas, dimensiones ocultas, mecanismo de atencion (si usa atencion lineal, ventanas deslizantes o atencion completa) ni tamano de vocabulario. Tampoco se documenta el proceso de entrenamiento original de Gemma 4 (numero de tokens, composicion del corpus, fases de RLHF o DPO).

Lo que si se documenta es la modificacion respecto al modelo original: la variante "sparrow" es una version "abliterated" o "decensored", es decir, se ha eliminado o atenuado la direccion de rechazo en el espacio de activaciones para que el modelo no se niegue a responder a ciertas peticiones. Esta tecnica suele implicar intervenciones en las capas medias del transformer y puede degradar ligeramente capacidades generales. El empaquetado GGUF incluye ademas un proyector multimodal (mmproj) en dos precisiones, lo que sugiere que el modelo base conserva capacidad de vision, aunque no se detalla en la model card.

## Capacidades

- Generacion de texto conversacional en ingles, con modo instruction-tuned heredado de Gemma 4.
- Razonamiento de proposito general y respuesta a preguntas, con la salvedad de que la abliteration puede alterar el comportamiento en temas sensibles.
- Capacidad multimodal probable (el repo incluye ficheros `mmproj`), aunque no se documenta que modalidades cubre exactamente.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la model card solo declara ingles (`en`); el comportamiento en otros idiomas no esta verificado.
- Modo "thinking" o etiquetas think: no disponible en la informacion proporcionada.
- Respuesta sin rechazo a peticiones que el modelo original bloquearia (comportamiento "uncensored").

## Casos de uso

- Investigacion sobre alineamiento y abliteration: comparar las respuestas del modelo con las del Gemma 4 31B original para estudiar como cambia el comportamiento al eliminar la direccion de rechazo, usando las distintas cuantizaciones para ajustar el coste computacional.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o dialogos que aborden temas que los modelos alineados suelen declinar, ejecutando el Q4_K_M en una GPU de 24 GB o en CPU con llama.cpp.
- Prototipado local en ingles: despliegue en Ollama o llama.cpp para asistentes de texto en ingles donde se prioriza la ausencia de filtros sobre la seguridad por defecto, con la cuantizacion Q4_K_S como opcion rapida.
- Evaluacion de cuantizaciones: usar el conjunto de ficheros (Q2_K a Q8_0) para medir la degradacion de perplejidad y calidad conversacional a distintos niveles de compresion, aprovechando la grafica de referencia de ikawrakow enlazada en la model card.
- Analisis de sesgos: estudiar como la abliteration afecta a la toxicidad, los estereotipos y la coherencia en temas delicados, comparando con el Gemma 4 base.
- Inferencia multimodal experimental: cargar el `mmproj` junto con el modelo principal en llama.cpp para probar tareas de imagen-texto, siempre que el runtime lo soporte, aunque la documentacion es escasa.
- Fine-tuning o destilacion sobre la variante sin censura: usar el modelo como profesor o base para experimentos de investigacion que requieran un modelo de 31 B sin rechazo, teniendo en cuenta la licencia Apache 2.0 declarada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin cache KV):
  - Q2_K: ~12,0 GB
  - Q3_K_S: ~13,9 GB
  - Q4_K_S: ~17,9 GB
  - Q4_K_M: ~18,8 GB
  - Q5_K_M: ~21,9 GB
  - Q6_K: ~25,3 GB
  - Q8_0: ~32,7 GB
- A la VRAM anterior hay que sumar la cache KV y el overhead del runtime, que crecen con la longitud de contexto; no se dispone de cifras exactas de contexto maximo.
- GPU recomendadas: para Q4_K_M y superiores, una RTX 4090 (24 GB) o A100/H100 de 40-80 GB; para Q2_K y Q3_K, una RTX 3090/4090 o una RTX 4080 de 16 GB con offload parcial.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con Q4_K_M o Q5_K_M; en GPUs de 16 GB solo con cuantizaciones Q2/Q3 y offload parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers, pero esta ficha se refiere al empaquetado GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-4-31b-it-sparrow-GGUF (este) | ~30,7 B | no disponible | apache-2.0 | GGUF | Abliterated, multimodal probable, solo en |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | ~30 B (MoE, ~3 B activos) | no disponible | no disponible | GGUF | Abliterated, MoE mas eficiente en inferencia |
| mradermacher/Qwen3.8-9B-Distill-uncensored-heretic | ~9 B | no disponible | no disponible | GGUF | Mucho mas pequeno, mas facil de ejecutar en consumer |
| Gemma 4 31B IT original | ~30,7 B | no disponible | licencia Gemma 4 | safetensors/GGUF | Version alineada, con rechazo a ciertas peticiones |

La comparativa es limitada porque no se dispone de datos de benchmarks ni de contexto para ninguno de los modelos citados. La principal diferencia practica frente al Qwen3-30B-A3B es que este ultimo es MoE (solo ~3 B activos), lo que reduce el coste de inferencia, mientras que el modelo de esta ficha es denso y requiere mover los ~30,7 B en cada token.

## Limitaciones y advertencias

- La abliteration puede degradar capacidades generales (razonamiento, coherencia, matematicas) respecto al Gemma 4 31B original; no hay benchmarks que cuantifiquen esa perdida.
- Riesgo elevado de alucinacion y de respuestas toxicas o inexactas en temas sensibles, al haberse eliminado el mecanismo de rechazo.
- Solo se declara ingles; el comportamiento en castellano u otros idiomas no esta verificado y puede ser deficiente.
- La licencia declarada es Apache 2.0, pero la model card enlaza a la licencia de Gemma 4; conviene revisar los terminos de uso comercial de Gemma antes de desplegar en produccion.
- La model card no documenta el contexto maximo, el proceso de entrenamiento ni los datos de la abliteration, lo que dificulta evaluar su calidad de forma rigurosa.
- El repo ocupa 213,9 GB por incluir todas las cuantizaciones; descargar solo el fichero necesario.
- Uso responsable: la ausencia de filtros traslada al operador la responsabilidad legal y etica sobre el contenido generado.
- No se dispone de informacion sobre tool calling, agentes ni modo thinking, por lo que no deberia asumirse su soporte.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/gemma-4-31b-it-sparrow-GGUF
- Modelo base: https://huggingface.co/scronkfinkle/gemma-4-31b-it-sparrow
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/gemma-4-31b-it-sparrow-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#gemma-4-31b-it-sparrow-GGUF
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de README de TheBloke para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- GitHub de mradermacher: https://github.com/mradermacher
