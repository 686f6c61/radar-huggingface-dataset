# mradermacher/Nejtron-50M-Base-GGUF

## Resumen

Nejtron-50M-Base-GGUF es la version cuantizada en formato GGUF del modelo Nejtron-1-50M-Base, un modelo de lenguaje base de 51,9 millones de parametros desarrollado por Jadro-ML y entrenado sobre el dataset TinyStories (roneneldan/TinyStories). La cuantizacion ha sido realizada por mradermacher, un conocido publicador de versiones GGUF de modelos open source, y se distribuye bajo licencia Apache 2.0.

Se trata de un modelo extremadamente pequeno, disenado para generar texto narrativo sencillo en ingles a partir de historias cortas de vocabulario limitado. Su relevancia radica en que permite ejecutar inferencia en practicamente cualquier dispositivo, incluyendo CPU, moviles y sistemas embebidos, con un peso de entre 100 y 200 MB segun la cuantizacion. Es util como banco de pruebas para investigacion en modelos pequenos, experimentos de destilacion, ensenanza de conceptos de LLM y prototipado rapido de pipelines de generacion de texto.

Al estar basado en TinyStories y ser un modelo base (sin ajuste por instrucciones), su ambito de aplicacion es acotado: generacion de cuentos infantiles y texto narrativo simple en ingles, no siendo adecuado para tareas de razonamiento complejo, codigo o conversacion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo llama (segun tags del repositorio) |
| Parametros totales | 51.919.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base original en safetensors segun transformers |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo llama, con 51,9 millones de parametros totales. La informacion disponible no detalla el numero de capas, dimensiones de atencion ni cabezas, por lo que estos datos se consideran no disponibles. El modelo fue entrenado por Jadro-ML sobre el dataset TinyStories de Ronen Eldan, un corpus sintetico de historias cortas en ingles disenado para estudiar el aprendizaje de lenguaje en modelos pequenos con vocabulario y gramatica controlados.

No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO. Al tratarse de un modelo base, no ha pasado por fases de ajuste por instrucciones ni alineamiento conversacional. La version distribuida en este repositorio es una cuantizacion estatica realizada por mradermacher a partir del modelo original en transformers, sin cuantizaciones ponderadas ni imatrix disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto narrativo sencillo en ingles, orientado a historias cortas con vocabulario limitado.
- Continuacion de texto y completado de prompts narrativos propios de TinyStories.
- Capacidad muy limitada de razonamiento y matemeticas, derivada del entrenamiento en un corpus sintetico restringido.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Multilingue: no, unicamente ingles.
- Sin modo de pensamiento (thinking mode), vision ni audio.
- Compatible con endpoints de inferencia (tag endpoints_compatible en el repositorio).

## Casos de uso

- Generacion de cuentos infantiles sinteticos: el modelo puede producir historias cortas en ingles con vocabulario simple, util para generar datasets sinteticos de entrenamiento o para aplicaciones educativas de bajo coste.
- Prototipado de pipelines de inferencia GGUF: al pesar entre 100 y 200 MB, es ideal para validar integraciones con llama.cpp, Ollama o servidores compatibles con GGUF antes de pasar a modelos mayores.
- Investigacion en modelos pequenos: sirve como referencia reproducible para estudiar el comportamiento de transformers de ~50M de parametros, curvas de escalado o efectos de la cuantizacion en calidad de generacion.
- Docencia y formacion: permite explicar conceptos de tokenizacion, cuantizacion y ejecucion local de LLM en entornos academicos sin requerir GPU.
- Inferencia en dispositivos con recursos muy limitados: puede ejecutarse en CPU, Raspberry Pi, moviles o sistemas embebidos para tareas de generacion de texto offline de baja exigencia.
- Pruebas de cuantizacion comparativa: el repositorio ofrece 12 variantes de cuantizacion (desde Q2_K hasta f16), lo que permite comparar perplejidad y calidad de generacion entre niveles de compresion.
- Filtrado o generacion de datos sinteticos en ingles: puede utilizarse como generador de frases o parrafos simples en pipelines de aumentacion de datos, siempre con revision posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,1 GB (Q2_K, Q3_K) y 0,2 GB (Q8_0, f16), segun el tamano de los ficheros del repositorio.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobredimensionada; el modelo cabe holgadamente en GPUs integradas y en memoria compartida.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y en la mayoria de iGPU.
- Tambien ejecutable en CPU sin GPU dedicada, e incluso en dispositivos embebidos.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF (por ejemplo, llama-cpp-python), y transformers para el modelo base original en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia muy baja en CPU y practicamente instantanea en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nejtron-50M-Base-GGUF | 51,9M | no disponible | Apache 2.0 | GGUF | Entrenado en TinyStories, ingles, modelo base |
| Modelos TinyStories originales (Eldan y Li) | ~1M-33M | no disponible | no disponible | safetensors/PyTorch | Referencia academica del dataset; no disponible en este repositorio |
| Modelos tipo GPT-2 small | 124M | 1024 | MIT (segun variante) | safetensors, GGUF | Mas grandes y con contexto conocido; comparativa cualitativa, no disponible en la informacion |
| Modelos SmolLM-135M | 135M | 2048 | Apache 2.0 | safetensors, GGUF | Ajustado por instrucciones y con mejor cobertura; comparativa cualitativa, no disponible en la informacion |

No se dispone de comparativas cuantitativas publicadas en la informacion proporcionada. Los modelos alternativos se citan como referencia de categoria y sus datos deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue ordenes ni mantiene conversaciones; solo completa texto.
- Entrenado exclusivamente en TinyStories: el vocabulario y la gramatica estan muy restringidos y no generaliza a dominios fuera de historias infantiles.
- Solo ingles: no soporta castellano ni otros idiomas.
- Riesgo alto de alucinacion y de generar texto incoherente fuera de su dominio de entrenamiento.
- Longitud de contexto no documentada; se recomienda no asumir ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base original y el dataset TinyStories deben revisarse por separado para confirmar compatibilidad.
- Las cuantizaciones Q2_K y Q3_K degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso real.
- No hay cuantizaciones ponderadas ni imatrix disponibles en el momento de la publicacion, segun indica el autor de la cuantizacion.
- No apto para produccion en tareas de razonamiento, codigo, matemeticas o atencion al cliente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Nejtron-50M-Base-GGUF
- Modelo base original: https://huggingface.co/Jadro-ML/Nejtron-1-50M-Base
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Pagina de resumen del autor de la cuantizacion: https://hf.tst.eu/model#Nejtron-50M-Base-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
