# mradermacher/Nejtron-100M-Base-GGUF

## Resumen

Nejtron-100M-Base-GGUF es la distribucion en formato GGUF del modelo base Nejtron-100M-Base, publicado por el usuario mradermacher a partir de los pesos originales de Jadro-ML. Se trata de un modelo de lenguaje de arquitectura tipo llama con 105.404.160 parametros (aproximadamente 100 millones), entrenado sobre el dataset TinyStories de Ronen Eldan. Su proposito no es la produccion generalista, sino servir como modelo pequeno de referencia para experimentacion, generacion de historias simples en ingles y pruebas de pipelines de cuantizacion e inferencia local.

El modelo es un base model, es decir, no ha pasado por un proceso de alineacion tipo RLHF o DPO, por lo que no esta pensado para seguir instrucciones ni para mantener conversaciones. Su relevancia actual radica en que permite ejecutar inferencia en practicamente cualquier hardware, incluidos dispositivos de bajos recursos, y en que su reducido tamano lo convierte en una pieza util para validar flujos de trabajo con llama.cpp, Ollama u otros motores compatibles con GGUF antes de escalar a modelos mayores.

La ficha describe la version cuantizada distribuida por mradermacher, que ofrece 12 variantes de cuantizacion estatica entre Q2_K y f16, con tamanos que van de 0,1 GB a 0,3 GB. La licencia es Apache 2.0, lo que facilita su uso y redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo llama (segun tags del repositorio) |
| Parametros totales | 105.404.160 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo sigue una arquitectura transformer de tipo llama, con 105.404.160 parametros totales. No se han publicado en la informacion proporcionada detalles sobre el numero de capas, dimensiones ocultas, numero de cabezas de atencion ni longitud de contexto nativa. El modelo base fue desarrollado por Jadro-ML y esta etiquetado como base model, sin proceso de alineacion posterior.

El entrenamiento se realizo sobre el dataset roneneldan/TinyStories, un corpus sintetico de historias cortas en ingles disenado para estudiar el aprendizaje temprano de capacidades linguisticas en modelos pequenos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni sobre el uso de tecnicas como RLHF, DPO o decodificacion especulativa. La version descrita aqui es una conversion a GGUF realizada por mradermacher mediante cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf), sin cuantizaciones ponderadas ni imatrix disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto en ingles, orientada a historias cortas y narrativa simple, dado el dataset de entrenamiento.
- Modelo base sin alineacion: no sigue instrucciones ni mantiene formato conversacional de forma fiable.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles; no se declaran otros idiomas.
- No dispone de modo thinking, vision ni audio.
- Adecuado para experimentacion con tecnicas de generacion y para validar motores de inferencia GGUF.

## Casos de uso

- Experimentacion educativa: el modelo permite estudiar como un transformer pequeno aprende estructuras narrativas a partir de TinyStories, con inferencia en CPU y sin necesidad de GPU.
- Validacion de pipelines GGUF: sirve para comprobar que llama.cpp, Ollama u otros motores cargan correctamente cuantizaciones Q4_K_M, Q5_K_M o Q8_0 antes de desplegar modelos mayores.
- Generacion de historias cortas para ninos: dado su entrenamiento en TinyStories, puede producir relatos simples en ingles con vocabulario limitado, util para prototipos de aplicaciones de cuentacuentos.
- Pruebas de rendimiento en hardware modesto: con 0,1-0,3 GB de pesos, permite medir latencia y throughput en Raspberry Pi, telefonos o CPUs integradas.
- Benchmark de cuantizacion: las 12 variantes permiten comparar la degradacion de perplejidad entre Q2_K, IQ4_XS, Q6_K y f16 en un mismo modelo.
- Prototipado de interfaces de texto: util para desarrollar y depurar frontends de generacion de texto sin coste de GPU ni dependencia de APIs externas.
- Docencia sobre modelos de lenguaje: permite explicar tokenizacion, atencion y generacion autoregresiva con un modelo que cabe en memoria de cualquier portatil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,1 GB (Q2_K) y 0,3 GB (f16) solo para los pesos; el overhead del runtime es minimo.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) e incluso en GPUs integradas.
- Opciones de despliegue: llama.cpp, Ollama, y motores compatibles con GGUF; el repositorio declara endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia en tiempo real incluso en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Nejtron-100M-Base-GGUF | 105.404.160 | no disponible | Apache 2.0 | GGUF | Hugging Face |
| TinyStories-1M (original) | ~1M | no disponible | no disponible | safetensors | Hugging Face |
| TinyLlama-1.1B | ~1.1B | 2048 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face |

La comparativa con TinyStories-1M y TinyLlama-1.1B se ofrece como referencia de categoria (modelos pequenos y modelos entrenados con TinyStories), pero no se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre un corpus sintetico de historias infantiles, el modelo refleja los sesgos de ese dataset y carece de cobertura de dominios generales.
- Riesgo de alucinacion: alto en cualquier tarea fuera del dominio de historias cortas; al ser un base model sin alineacion, no distingue entre hechos y ficcion.
- Limitaciones de contexto e idioma: solo ingles declarado; la longitud de contexto no esta documentada, por lo que no debe asumirse una ventana amplia.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base subyacente y el dataset TinyStories deben verificarse por separado si se redistribuye.
- Caveat para produccion: no es adecuado para atencion al cliente, generacion de codigo ni tareas que requieran seguir instrucciones; su uso en produccion debe limitarse a generacion creativa controlada o experimentacion.
- Las cuantizaciones Q2_K y Q3_K_S degradan notablemente la calidad; para uso real se recomienda Q4_K_M o superior.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Nejtron-100M-Base-GGUF
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-100M-Base
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Pagina de descargas del autor: https://hf.tst.eu/model#Nejtron-100M-Base-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
