# Andy5k/Qwen4-35B-A3B-Mix-GGUF

## Resumen

Qwen4-35B-A3B-Mix-GGUF es una mezcla experimental de cuantizaciones GGUF del modelo Qwen4-35B-A3B, publicada por el usuario Andy5k el 23 de diciembre de 2026. No se trata de un modelo nuevo ni de un reentrenamiento: para cada uno de los 911 tensores del modelo se ha copiado byte a byte la version mas pequeña encontrada en tres cuantizaciones preexistentes (Unsloth, QUASAR-QAT e ISTA-DASLab), sin recuantizar ni modificar pesos.

El modelo base, Qwen/Qwen4-35B-A3B, es un transformer de arquitectura MoE (Mixture of Experts) con 35.896.231.808 parametros totales, segun los metadatos del Hub. Incorpora mecanismos como atencion lineal, atencion dispersa, hyper-connections y una capa MTP (multi-token prediction), segun se desprende de la tabla de tensores de la model card. La mezcla reduce el tamano del archivo a 9,28 GB (pesos en GPU: 8,49 GB), aproximadamente un 5% menos que las dos cuantizaciones IQ1_S de referencia, con una media de 1,97 bits por peso.

La relevancia de esta ficha es acotada: el propio autor la describe como experimental y no evaluada con benchmarks. Carga y responde preguntas sencillas, pero no hay evidencia de que iguale la calidad de las cuantizaciones originales. Se distribuye bajo licencia Apache 2.0 y los archivos pesan 22,2 GB en total, incluyendo dos proyectores de vision opcionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal, atencion dispersa, hyper-connections y capa MTP |
| Parametros totales | 35.896.231.808 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ2_XXS, IQ1_M, IQ2_S, IQ4_XS, IQ4_NL, Q4_K, Q5_K, Q8_0, Q4_1 (proyector opcional), F16, BF16, F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dividido en dos shards: 9,28 GB y 11,52 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE. La tabla de tensiones de la model card revela componentes de atencion lineal (proyecciones de entrada y salida), atencion dispersa (query, key, value y output), un indexador de atencion en BF16, hyper-connections (down en Q8_0, up en Q4_K), proyecciones n-gram (BF16 y F16), expertos compartidos (Q5_K y F32), router en F32 y una capa MTP independiente con 30 tensores. Los expertos enrutados suman 40 capas principales con cuantizaciones IQ1_S, IQ2_XXS e IQ1_M en las matrices gate, up y down.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO). La mezcla en si no implica entrenamiento: el autor copio el tensor mas pequeño de cada fuente. En caso de empate de tamano se prefirio Unsloth y, en segundo lugar, QUASAR. Los recuentos de tensores por fuente son: 822 de Unsloth UD-IQ1_S, 79 de QUASAR IQ1_S y 10 de ISTA-DASLab GSQ-RCO IQ2_S. El proyector de vision F16 proviene de Unsloth sin cambios; el proyector Q4_1 fue recuantizado por un agente de IA a partir del F16, con 83 matrices en Q4_1 y las matrices MLP down en F16.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y respuesta a preguntas sencillas, segun el smoke test declarado por el autor.
- Soporte de vision mediante los archivos `mmproj-F16.gguf` y `mmproj-Q4_1.gguf` (proyectores del modelo base, no parte de la mezcla).
- Capacidades de agente y tool calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el Hub no declara idiomas.
- Modo de razonamiento extendido (thinking mode): no disponible.
- Capa MTP (multi-token prediction) incluida en la mezcla, lo que podria habilitar decodificacion especulativa si el runtime lo soporta; no hay pruebas publicadas con este archivo.

## Casos de uso

- Pruebas de carga y compatibilidad en runtimes GGUF: sirve para verificar que un motor (llama.cpp, Ollama, Splash) carga una mezcla de tensores de distintas fuentes sin errores de nombres, formas o metadatos. El repo incluye `manifest.json` con SHA-256 por tensor y un script `build_mix.py`.
- Experimentacion con cuantizaciones sub-2 bits: util para investigadores que quieran medir el impacto de mezclar IQ1_S, IQ2_XXS e IQ1_M en un mismo archivo frente a una cuantizacion uniforme.
- Despliegue en entornos con memoria muy limitada: con 8,49 GB de pesos en GPU (excluyendo embedding de tokens y capa MTP), cabe en GPUs consumer de 12 GB o incluso 10 GB con margen reducido para el contexto, aunque la calidad no esta garantizada.
- Pruebas de vision en la frontera de la cuantizacion: el proyector Q4_1 (475.962.368 bytes) permite evaluar la degradacion de embeddings de imagen (11,9% de diferencia media frente a la referencia fp32, frente a 1,4% del BF16) en tareas como lectura de facturas sencillas.
- Integracion en pipelines de evaluacion comparativa: al mantener el tokenizer y la plantilla de chat de Unsloth, puede sustituir a los GGUF IQ1_S originales en un banco de pruebas para medir si la mezcla degrada o no las respuestas.
- Uso educativo sobre el formato GGUF: la tabla de tipos de cuantizacion por parte del modelo (expertos, atencion, router, normas) y el script de construccion en Python estandar lo convierten en un ejemplo practico de estructura interna de un MoE cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el modelo es experimental y no esta evaluado, y que solo se comprobo que carga y responde preguntas sencillas. Tampoco hay datos de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,49 GB solo de pesos (excluyendo token embedding y capa MTP), mas memoria de trabajo y KV cache. El archivo principal ocupa 9,28 GB y el segundo shard (tabla n-gram, IQ4_NL) 11,52 GB en disco.
- Proyector de vision opcional: 0,90 GB (F16) o 0,48 GB (Q4_1) adicionales si se usa vision.
- GPU recomendadas: no disponible. Por tamano, encaja en GPUs consumer de 12 GB (por ejemplo, RTX 3060 12 GB o RTX 4070) y con mas holgura en 16 GB (RTX 4060 Ti 16 GB, RTX 5080) o 24 GB (RTX 4090). No hay datos de pruebas en A100, H100 ni otras GPUs de centro de datos.
- Cabe en consumer GPU: si, estimacion de 8,49 GB de pesos mas overhead; la viabilidad con contexto largo no esta verificada.
- Opciones de despliegue: llama.cpp (el proyector Q4_1 no ha sido probado), Splash (version 1.9.2 usa `mmproj-F16.gguf` y no carga proyectores Q4_1 para Qwen4; el Q4_1 requiere un build parcheado), Ollama y vLLM no confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano de archivo | Pesos en GPU | Bits por peso | Licencia | Estado |
|---|---|---|---|---|---|
| **Qwen4-35B-A3B-Mix (esta ficha)** | 9,28 GB | 8,49 GB | 1,97 | Apache 2.0 | Experimental, sin benchmarks |
| unsloth/Qwen4-35B-A3B-GGUF (UD-IQ1_S) | 9,75 GB | 8,97 GB | 2,08 | Apache 2.0 (modelo base) | Cuantizacion de referencia, fuente de 822 tensores |
| QUASAR-QAT/Qwen4-35B-A3B-GGUF (IQ1_S) | 9,74 GB | 8,94 GB | 2,07 | Apache 2.0 (modelo base) | Cuantizacion de referencia, fuente de 79 tensores |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (IQ2_S) | 13,39 GB | 11,87 GB | 2,75 | Apache 2.0 (modelo base) | Cuantizacion de referencia, fuente de 10 tensores |

La mezcla ahorra aproximadamente un 5% de espacio frente a las dos IQ1_S originales. El autor recomienda usar una de esas tres cuantizaciones si se busca una version pequeña fiable.

## Limitaciones y advertencias

- Modelo experimental y no evaluado con benchmarks: no hay evidencia de que iguale la calidad de las cuantizaciones de las que procede.
- Es una mezcla manual de tensores de tres fuentes distintas; no se ha validado el comportamiento conjunto de tensores cuantizados de forma independiente.
- La cuantizacion a ~2 bits (IQ1_S, IQ2_XXS, IQ1_M) implica una degradacion de precision considerable en los expertos; se espera mayor riesgo de alucinacion y errores de razonamiento, aunque no hay mediciones publicadas.
- Creada integramente por un agente de IA (Claude Sonnet 5.6 en DeepSeek Harness), con revisión humana limitada segun la model card.
- El proyector Q4_1 tiene una diferencia media del 11,9% en embeddings de imagen frente a la referencia fp32 (frente a 1,4% del BF16); si la calidad visual importa, usar `mmproj-F16.gguf`.
- El proyector Q4_1 no carga en Splash 1.9.2 y no ha sido probado con llama.cpp.
- No se declaran idiomas soportados ni longitud de contexto; no hay datos sobre soporte multilingue o tool calling.
- Licencia Apache 2.0 heredada del modelo base; el uso comercial esta permitido bajo los terminos de dicha licencia, pero no hay garantias de calidad funcional.
- Los metadatos heredados de Unsloth se modificaron (nombre `general.name` y etiquetas de imatrix/cuantizador eliminadas), lo que puede confundir a herramientas que inspeccionen el archivo.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/Andy5k/Qwen4-35B-A3B-Mix-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fuente 1 (Unsloth, UD-IQ1_S): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Fuente 2 (QUASAR-QAT, IQ1_S): https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-GGUF
- Fuente 3 (ISTA-DASLab, GSQ-RCO IQ2_S): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
