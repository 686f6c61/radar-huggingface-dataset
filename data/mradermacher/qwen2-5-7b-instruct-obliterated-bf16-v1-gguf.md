# mradermacher/Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1-GGUF

## Resumen

Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1-GGUF es la version cuantizada en formato GGUF del modelo OBLITERATUS/Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1, una variante "abliterated" (con las direcciones de rechazo eliminadas del espacio de activaciones) del Qwen2.5-7B-Instruct de Alibaba. La cuantizacion la ha realizado el usuario mradermacher, que publica un conjunto de ficheros GGUF con distintos niveles de compresion para facilitar la inferencia local en CPU y GPU.

El modelo base conserva la arquitectura transformer densa de Qwen2.5-7B-Instruct, con 7.615.616.512 parametros en pesos completos (segun metadatos del Hub) y fue ajustado para instrucciones. La modificacion "abliterated" busca reducir los comportamientos de rechazo del modelo original sin necesidad de reentrenamiento completo, lo que resulta relevante para aplicaciones de investigacion sobre seguridad, alineacion y evaluacion de sesgos.

La relevancia practica de esta ficha radica en que ofrece una via de despliegue local sencilla (via llama.cpp, Ollama o LM Studio) de una variante modificada de un modelo de 7B ampliamente utilizado, con licencia Apache 2.0 heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (segun la model card; no se detallan otros) |
| Licencia | Apache 2.0 (heredada del modelo base Qwen2.5-7B-Instruct) |
| Formato de pesos | GGUF (cuantizaciones estaticas) y BF16 en el modelo base |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct, un transformer denso de 7.6 mil millones de parametros desarrollado por Alibaba y ajustado para seguir instrucciones. La variante OBLITERATED aplica una tecnica de "abliteration" que consiste en identificar y eliminar las direcciones de activacion asociadas al rechazo (refusal directions) en las capas del modelo, de modo que el modelo deja de negarse a responder a ciertas peticiones que el modelo original rechazaria.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF, DPO u otras tecnicas de alineacion en el modelo base. La cuantizacion GGUF realizada por mradermacher es estatica (static quants), sin usar imatrix; existe una version alternativa con cuantizaciones ponderadas por imatrix publicada en otro repositorio del mismo autor.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del ajuste de instrucciones de Qwen2.5-7B-Instruct.
- Razonamiento y resolucion de problemas de forma general, con la caveat de que la abliteration puede afectar al rendimiento en tareas que requieren rechazo de contenido.
- Generacion de codigo y matematicas (capacidades heredadas del modelo base, no verificadas en la informacion proporcionada para esta variante).
- Soporte de conversaciones multi-turno mediante el formato de chat de Qwen2.5.
- Capacidad de ejecucion local en hardware de consumo gracias a las cuantizaciones GGUF.
- No se documenta en la informacion proporcionada soporte explicito de tool calling, function calling, agentes, vision, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el efecto de la abliteration en el comportamiento de rechazo, comparando respuestas con el Qwen2.5-7B-Instruct original en entornos controlados de laboratorio.
- Evaluacion de sesgos y robustez: util para probar como cambia la respuesta del modelo ante prompts sensibles tras eliminar las direcciones de rechazo, en el marco de auditorias de modelos.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (4.8 GB) o Q5_K_M (5.5 GB) permiten ejecutar el modelo en GPUs de consumo como RTX 3060, RTX 4060 o superiores mediante llama.cpp u Ollama.
- Prototipado rapido de asistentes conversacionales en ingles: el modelo puede usarse en entornos de desarrollo para generar respuestas de chat sin depender de APIs externas.
- Experimentos academicos de interpretabilidad: la variante abliterated facilita estudiar las representaciones internas relacionadas con el rechazo en modelos de lenguaje.
- Generacion de texto en pipelines offline: integrable en herramientas locales de procesamiento de lenguaje natural donde no se requiere conexion a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: aproximadamente 3.1 GB (Q2_K), 4.8 GB (Q4_K_M), 5.5 GB (Q5_K_M), 8.2 GB (Q8_0) y 15.3 GB (f16), mas overhead de contexto y KV cache.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100, H100. Las cuantizaciones Q4 y Q5 caben en GPUs de consumo de 8 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM usando cuantizaciones Q4 o inferiores; en CPU con RAM suficiente tambien es viable.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El modelo base en BF16 puede servirse con vLLM o TGI, aunque esta ficha se centra en el formato GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1-GGUF (este) | 7.6B | No disponible | Apache 2.0 | GGUF | Variante abliterated cuantizada |
| Qwen2.5-7B-Instruct (original) | 7.6B | No disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Modelo base sin modificacion de rechazo |
| Qwen2.5-7B-Instruct-GGUF (mradermacher u otros) | 7.6B | No disponible | Apache 2.0 | GGUF | Cuantizaciones del modelo original sin abliteration |

No se dispone de datos comparativos de rendimiento en benchmarks entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina mecanismos de rechazo del modelo, lo que puede provocar respuestas a peticiones que el modelo original rechazaria; debe usarse con cautela en produccion y en entornos no controlados.
- Riesgo de alucinacion presente, como en cualquier modelo de 7B; la modificacion de rechazo no mitiga este problema.
- La model card solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- La licencia Apache 2.0 se hereda del modelo base, pero la model card indica "license: other" con enlace a la licencia de Qwen2.5-7B-Instruct; conviene revisar los terminos exactos antes de uso comercial.
- La cuantizacion Q3_K_M se marca como "lower quality" en la tabla del autor; para produccion se recomienda Q4_K_M o superior.
- No se documentan capacidades de tool calling, agentes ni vision en esta variante.
- El repositorio ocupa 68.1 GB en total por incluir todas las cuantizaciones; descargar solo el fichero GGUF necesario.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/mradermacher/Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1-GGUF
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1-i1-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1-GGUF
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
