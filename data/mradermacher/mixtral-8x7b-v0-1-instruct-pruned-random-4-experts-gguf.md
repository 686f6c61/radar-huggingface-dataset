# mradermacher/Mixtral-8x7B-v0.1-instruct-pruned-random-4-experts-GGUF

## Resumen

Mixtral-8x7B-v0.1-instruct-pruned-random-4-experts es una variante podada del conocido Mixtral-8x7B de Mistral AI, publicada por el usuario Na0s y cuantizada a GGUF por mradermacher. El modelo original es un transformer de arquitectura mezcla de expertos (MoE) con 8 expertos por capa y 2 activos por token; en esta version se han eliminado expertos de forma aleatoria hasta dejar 4 por capa, lo que reduce el numero total de parametros de aproximadamente 46.700 millones a unos 24.150 millones. El objetivo declarado por el autor del modelo base es ofrecer una version mas ligera que pueda ejecutarse en hardware mas modesto manteniendo parte de las capacidades del Mixtral original.

La ficha que nos ocupa corresponde a la publicacion GGUF realizada por mradermacher, que ofrece 14 cuantizaciones estaticas distintas (desde Q2_K de 8,9 GB hasta Q8_0 de 25,8 GB), pensadas para su uso con llama.cpp y derivados (Ollama, LM Studio, etc.). El modelo base sobre el que se construye es una version "instruct" afinada a partir de Mixtral-8x7B-v0.1, aunque la model card disponible no detalla el proceso de ajuste ni los datos utilizados.

La relevancia de esta ficha es principalmente practica: permite ejecutar una variante reducida de Mixtral en GPUs de consumo con cuantizaciones agresivas, a costa de una perdida de calidad respecto al modelo original que no ha sido cuantificada publicamente. No se han publicado benchmarks ni evaluaciones formales en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mezcla de expertos (MoE), podado a 4 expertos por capa |
| Parametros totales | 24.153.690.112 (segun safetensors del modelo base) |
| Parametros activos | no disponible (el modelo original activa 2 expertos de 8; esta variante no especifica cuantos activa) |
| Longitud de contexto | no disponible (el Mixtral original soporta 32.768 tokens; no confirmado en esta variante) |
| Tipos de cuantizacion | Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (segun la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es una variante podada de Mixtral-8x7B-v0.1-instruct. Mixtral original es un transformer decoder-only con atencion por ventana deslizante y mezcla de expertos: cada capa contiene 8 redes feed-forward expertas y un router que selecciona 2 por token. En esta variante, el autor (Na0s) ha eliminado aleatoriamente 4 de los 8 expertos de cada capa, dejando 4 expertos por capa. El resultado es un modelo con aproximadamente la mitad de parametros totales (24,15 mil millones frente a los ~46,7 mil millones del original), pero cuya dinamica de enrutamiento y numero de expertos activos no se documenta en la informacion disponible.

No se dispone de informacion sobre el proceso de ajuste instructivo, el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta el impacto del podado aleatorio en la calidad del modelo, ni si se realizo un ajuste posterior para recuperar capacidades. La model card de mradermacher solo indica que se trata de cuantizaciones estaticas del modelo de Na0s, sin aportar detalles adicionales sobre el entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del ajuste instructivo del modelo base.
- Razonamiento y respuesta a instrucciones, con la calidad esperada de una variante podada de Mixtral (no evaluada publicamente).
- Generacion de codigo y matematicas, presumiblemente conservadas parcialmente tras el podado, aunque sin datos que lo confirmen.
- Soporte de tool calling y function calling: no confirmado en esta variante; el Mixtral original no lo soporta de forma nativa en su version 0.1.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: limitadas al ingles segun la model card, aunque el Mixtral original tiene cierto multilingueismo no garantizado aqui.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Prototipado local de asistentes conversacionales: con la cuantizacion Q4_K_M (14,7 GB) el modelo cabe en una GPU de 24 GB y permite iterar rapidamente en el desarrollo de chatbots en ingles sin depender de APIs externas.
- Experimentacion academica con modelos MoE podados: util para estudiar el impacto del podado aleatorio de expertos en la calidad de las respuestas, comparando contra el Mixtral original en tareas controladas.
- Generacion de texto en entornos con recursos limitados: la cuantizacion Q2_K (8,9 GB) permite ejecutar el modelo en GPUs de 12 GB o incluso en CPU con llama.cpp, aunque con perdida notable de calidad.
- Educacion y demostraciones: sirve para ilustrar el funcionamiento de arquitecturas MoE y el efecto de las cuantizaciones GGUF en un entorno docente, dado su tamano manejable.
- Procesamiento por lotes de texto en ingles: tareas de resumen, clasificacion o extraccion de informacion donde no se requiera la maxima calidad y se priorice el coste por token.
- Base para afinado posterior (fine-tuning): al ser una variante mas ligera, puede servir como punto de partida para ajustes especificos en dominios concretos, aunque la licencia no confirmada supone un riesgo para uso comercial.
- Despliegue en edge devices con Ollama o LM Studio: la disponibilidad de multiples cuantizaciones facilita probar el modelo en estaciones de trabajo con GPUs consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 9 y 10 GB con Q2_K, 14-15 GB con Q4_K_M, 17-18 GB con Q5_K_M, 20 GB con Q6_K y 26 GB con Q8_0. Hay que anadir overhead de contexto KV cache, que para 32K tokens puede suponer varios GB adicionales.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) para las mismas cuantizaciones; A100 40/80 GB o H100 para Q8_0 y contextos largos; RTX 4080 (16 GB) para Q4_K_S o IQ4_XS.
- Cabe en GPU consumer: si, en RTX 3090/4090 con cuantizaciones Q4 y Q5; en GPUs de 12-16 GB con Q2_K o IQ3; en GPUs de 8 GB no cabe en VRAM y requeriria offload a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, text-generation-webui. No es compatible directamente con vLLM o TGI en formato GGUF sin conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dependeran del hardware, la cuantizacion y el uso de offload.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Mixtral-8x7B-v0.1-instruct-pruned-random-4-experts (esta ficha) | 24,15 B | no disponible | no disponible | GGUF | Hugging Face (mradermacher) |
| Mixtral-8x7B-v0.1 (original) | ~46,7 B (12,9 B activos) | 32.768 | Apache 2.0 | safetensors, GGUF | Hugging Face (Mistral AI) |
| Mistral-7B-Instruct-v0.2 | 7,24 B | 32.768 | Apache 2.0 | safetensors, GGUF | Hugging Face (Mistral AI) |
| Qwen1.5-14B-Chat | 14,2 B | 32.768 | Apache 2.0 (mayoria) | safetensors, GGUF | Hugging Face (Alibaba) |

La comparativa es aproximada: no hay datos de rendimiento publicados para esta variante podada, por lo que no se puede afirmar si supera o no a Mistral-7B o Qwen1.5-14B en tareas concretas. La principal diferencia frente al Mixtral original es el menor tamano total (24 B frente a 46,7 B) y la incertidumbre sobre la calidad tras el podado aleatorio.

## Limitaciones y advertencias

- El podado aleatorio de expertos puede degradar significativamente la calidad del modelo; no se han publicado evaluaciones que cuantifiquen esta perdida.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan presumiblemente los del Mixtral original y los de los datos de ajuste instructivo, no auditados aqui.
- Riesgo de alucinacion: no evaluado; en modelos podados sin ajuste posterior, el riesgo puede ser mayor que en el original.
- Limitacion de idioma: la model card solo declara ingles; el rendimiento en castellano no esta garantizado.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. El Mixtral original es Apache 2.0, pero el modelo base de Na0s no especifica licencia, lo que constituye un riesgo legal para produccion.
- Contexto: no se confirma la ventana de 32K del Mixtral original; el podado podria haber afectado a la configuracion.
- Numero de expertos activos no documentado: afecta al rendimiento real y a la estimacion de VRAM en funcionamiento.
- Modelo de 2024 con actualizacion de repositorio en 2026: puede haber quedado desactualizado frente a alternativas mas recientes.
- No apto para produccion sin una evaluacion previa de calidad y sin aclarar la licencia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mixtral-8x7B-v0.1-instruct-pruned-random-4-experts-GGUF
- Modelo base (Na0s): https://huggingface.co/Na0s/Mixtral-8x7B-v0.1-instruct-pruned-random-4-experts
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Mixtral-8x7B-v0.1-instruct-pruned-random-4-experts-i1-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Mixtral-8x7B-v0.1-instruct-pruned-random-4-experts-GGUF
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
