# mradermacher/trashpanda-110m-apache-GGUF

## Resumen

trashpanda-110m-apache es un modelo de lenguaje de tipo base (no instruido) desarrollado por ata-systems, distribuido bajo licencia Apache 2.0 y orientado a generacion de codigo y texto en ingles. Con 109.529.856 parametros (aproximadamente 110 millones), se situa en la categoria de modelos ultraligeros, pensados para ejecucion en hardware modesto, prototipado rapido y tareas de autocompletado o clasificacion. La arquitectura declarada en las etiquetas es de tipo llama, es decir, un transformer decoder-only, aunque no se han publicado detalles sobre el numero de capas, dimensiones ocultas o cabezas de atencion en la informacion disponible.

La version aqui descrita es una cuantizacion GGUF realizada por mradermacher, que ofrece el modelo en multiples niveles de compresion (desde Q2_K hasta f16) para su uso con llama.cpp y herramientas compatibles. Esta cuantizacion no anade capacidades nuevas: replica el comportamiento del modelo base ata-systems/trashpanda-110m-apache en formatos mas ligeros y portables, con tamanos que van desde 0,2 GB hasta 0,3 GB por fichero.

Su relevancia actual es limitada pero concreta: sirve como modelo de referencia para experimentacion con tecnicas de cuantizacion, para pipelines de CI que necesitan un modelo pequeno y determinista, y como base para fine-tuning en tareas muy especificas donde el coste computacional es un factor critico. No esta pensado para competicion con modelos de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (tipo llama, segun etiquetas) |
| Parametros totales | 109.529.856 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta "llama", que indica un transformer decoder-only con atencion causal. No se especifican el numero de capas, la dimension del modelo, el numero de cabezas de atencion ni la longitud de contexto nativa. Tampoco se documentan los datos de entrenamiento: no hay referencia al numero de tokens, la composicion del corpus, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Las etiquetas "base-model" y "code" sugieren que el modelo fue entrenado desde cero o continuado sobre un corpus que incluye codigo, pero no se aporta ninguna cifra al respecto.

La innovacion tecnica destacable en esta publicacion no reside en el modelo en si, sino en el proceso de cuantizacion: mradermacher ha generado cuantizaciones estaticas (no ponderadas ni con imatrix) en doce variantes, cubriendo desde 2 hasta 16 bits por peso. El autor indica que las cuantizaciones ponderadas o con imatrix no estan disponibles por el momento. El proceso de conversion se ha realizado desde el formato Hugging Face (hf) y los tensores de salida estan cuantizados, segun los metadatos del README.

## Capacidades

- Generacion de texto en ingles: al ser un modelo base, completa secuencias y puede usarse para tareas de continuacion, pero no sigue instrucciones de forma fiable.
- Generacion de codigo: la etiqueta "code" indica entrenamiento orientado a codigo, aunque no se especifican lenguajes ni benchmarks.
- Autocompletado y prediccion de siguiente token: adecuado por su tamano reducido y baja latencia.
- Extraccion de caracteristicas y embeddings: utilizable como encoder de frases o para tareas de clasificacion tras fine-tuning.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Autocompletado en editores de codigo: con 110M de parametros y cuantizacion Q4_K_M (0,2 GB), el modelo puede ejecutarse en CPU o en GPU de gama baja para sugerir continuaciones de linea en tiempo real, con latencia inferior a la de modelos de mayor tamano.
- Prototipado de pipelines de NLP: sirve como modelo de sustitucion en fases de desarrollo para validar arquitecturas de inferencia (llama.cpp, servidores compatibles con GGUF) antes de escalar a modelos mayores.
- Fine-tuning para tareas de clasificacion: al ser un modelo base pequeno, es viable ajustarlo en una sola GPU consumer para tareas como deteccion de toxicidad, etiquetado de codigo o analisis de sentimiento en ingles.
- Pruebas de cuantizacion y benchmarking: las doce variantes GGUF permiten comparar calidad frente a tamano en un mismo modelo, util para investigar el impacto de la cuantizacion en modelos pequenos.
- Generacion de codigo boilerplate en entornos con recursos limitados: en dispositivos embebidos o contenedores sin GPU, la version Q2_K (0,2 GB) puede generar fragmentos simples de codigo o texto tecnico.
- Educacion y experimentacion: adecuado para cursos o talleres donde se necesita un modelo que quepa en un portatil y que permita entender el ciclo completo de cuantizacion, carga e inferencia con llama.cpp.
- Filtrado y preprocesado de datos: puede usarse para puntuar o filtrar grandes volumenes de texto en ingles por perplejidad, dado su bajo coste por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,3 GB (Q2_K) y 0,5 GB (f16) aproximadamente, incluyendo overhead de contexto y buffers de llama.cpp.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; tambien funciona en CPU sin GPU dedicada.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1050, RTX 2060, RTX 3060, RTX 4090) e incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), servidores compatibles con la API de llama.cpp, y cualquier runtime que soporte GGUF. No se ha validado con vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible. Por el tamano del modelo, se espera un throughput alto en CPU y muy alto en GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| trashpanda-110m-apache (este) | 109,5M | no disponible | Apache 2.0 | GGUF, safetensors | Base, orientado a codigo, solo ingles |
| SmolLM-135M | 135M | 2.048 tokens | Apache 2.0 | safetensors, GGUF | Base e instruct, multilingue parcial |
| Qwen2.5-0.5B | 494M | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Base e instruct, multilingue, mayor capacidad |
| TinyLlama-1.1B | 1,1B | 2.048 tokens | Apache 2.0 | safetensors, GGUF | Base e instruct, mayor calidad, mas recursos |

La comparacion con SmolLM-135M es la mas directa por rango de parametros, aunque este ultimo cuenta con version instruct y contexto documentado. Qwen2.5-0.5B y TinyLlama-1.1B ofrecen mayor capacidad a cambio de mas recursos. Los datos de contexto y rendimiento de trashpanda no estan disponibles, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- Modelo base sin alineacion: no sigue instrucciones de forma fiable; requiere prompting de continuacion o fine-tuning para tareas conversacionales.
- Solo ingles: no se ha entrenado ni validado para otros idiomas, por lo que su uso en castellano producira resultados deficientes.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar contenido factualmente incorrecto, especialmente en tareas de conocimiento.
- Sesgos: no se documenta ninguna evaluacion de sesgos; al ser un modelo pequeno y sin informacion sobre el corpus, el riesgo de sesgos de genero, raza o ideologia no puede descartarse.
- Longitud de contexto desconocida: no se especifica la ventana nativa, lo que impide garantizar un rendimiento correcto en contextos largos.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion, sin restricciones adicionales conocidas.
- Cuantizaciones estaticas: el autor advierte que no hay versiones ponderadas ni imatrix, y que las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar notablemente la perplejidad.
- Sin garantias de produccion: no hay benchmarks, ni evaluaciones de robustez, ni documentacion de entrenamiento; su uso en produccion deberia acompanarse de validacion propia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/trashpanda-110m-apache-GGUF
- Modelo base: https://huggingface.co/ata-systems/trashpanda-110m-apache
- Pagina de conveniencia del cuantizador: https://hf.tst.eu/model#trashpanda-110m-apache-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
