# jakeatx/Qwen4-35B-A3B-ATX-10GB-3.1bpw-GGUF

## Resumen

Qwen4-35B-A3B-ATX-10GB-3.1bpw-GGUF es una cuantizacion de Qwen4-35B-A3B, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado originalmente por el equipo Qwen (Alibaba). Esta version concreta la publica el usuario jakeatx en Hugging Face y esta empaquetada en formato GGUF para su uso con llamAmpere, un fork de llama.cpp orientado a tarjetas NVIDIA Ampere (RTX 30-series) con 10 GB de VRAM.

El objetivo de esta cuantizacion es permitir ejecutar un modelo de 35.896.231.808 parametros totales en una GPU de gama consumer de 10 GB (RTX 3080) manteniendo una ventana de contexto de 262.144 tokens. Para ello aplica una mezcla de precisiones (6,5 bits, 5 bits, 3 bits, 2,5 bits y 8 bits segun el tipo de tensor) y delega los expertos enrutados a la RAM del sistema, con una cache automatica de expertos en VRAM.

Es relevante porque demuestra una estrategia de cuantizacion agresiva (3,1 bits por peso de media) con una perdida de calidad medida y acotada, y porque requiere un runtime no estandar (llamAmpere v0.8.1 o superior), lo que condiciona su adopcion. El pipeline declarado es image-text-to-text, con soporte opcional de imagenes y video mediante un proyector multimodal separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, con cabeza MTP integrada y tabla de embeddings N-gram por capa |
| Parametros totales | 35.896.231.808 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K) en tarjetas de 10 GB; hasta 1M en tarjetas de 24 GB |
| Tipos de cuantizacion | Mezcla por tensor: AI6.5NL (6,5 bits), AmpInt+ (5 bits y 3 bits), AmpInt+ 2,5 bits, Q8_0, BF16; media de 3,1 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo de 13.949.677.952 bytes) |
| Tamano del repo | 13,9 GB |
| Runtime requerido | llamAmpere v0.8.1 o superior (no carga en llama.cpp estandar) |
| Cache KV | 4-bit SJ-KVaRN |
| Tabla N-gram externa | Requerida; opciones de 8 bits (21,76 GB), 5 bits (15,36 GB) o 4 bits (11,52 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 35.896.231.808 parametros totales, del que no se detalla en la informacion disponible el numero de parametros activos por token ni la composicion del dataset de entrenamiento. La model card del autor de la cuantizacion menciona una cabeza MTP (multi-token prediction) integrada en el archivo, una tabla de embeddings N-gram por capa de 20B que se distribuye por separado, y el uso de "hyper-connections" cuantizadas en Q8_0.

La innovacion tecnica principal de esta publicacion no esta en el entrenamiento sino en la cuantizacion: los tensores sensibles (atencion, expertos compartidos y cabeza de salida) se mantienen en 6,5 y 5 bits, mientras que los expertos enrutados se reparten en 80 tensores de 2,5 bits y 40 de 3 bits con ponderacion Hessiana. El resultado es un archivo de 3,1 bits por peso medio que, segun el autor, reduce la divergencia KL un 18% frente a Unsloth UD-IQ2_S (0,047 frente a 0,057) con un tamano ligeramente menor. No se dispone de informacion sobre el proceso de alineacion (RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag conversational en el repositorio).
- Razonamiento en modo thinking, con parametros de muestreo recomendados: temperature=1.0, top_p=0.95, top_k=20.
- Procesamiento de imagenes y video mediante el proyector multimodal opcional mmproj-Qwen4-35B-A3B-BF16.gguf.
- Generacion de codigo y tareas agenticas, segun las categorias evaluadas en la medicion de KLD (coding, agentic, RAG).
- Recuperacion aumentada (RAG) sobre contextos largos de hasta 262.144 tokens.
- Servidor compatible con la API de OpenAI en http://127.0.0.1:8080.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos en una RTX 3080: la ventana de 262.144 tokens permite cargar informes completos, expedientes o bases de codigo en una sola pasada sin fragmentar el contexto, manteniendo los expertos en RAM del sistema.
- Asistencia de codigo en local: el modelo puede generar y revisar codigo con el contexto de un repositorio mediano, y su integracion como servidor compatible con OpenAI facilita conectarlo a editores y herramientas de desarrollo.
- Pipelines de RAG de gran volumen: los 256K tokens de contexto reducen la necesidad de trocear documentos, y la tabla N-gram en NVMe mantiene el consumo de VRAM bajo.
- Procesamiento de imagenes y video en local: con el proyector mmproj se pueden describir capturas, transcribir contenido visual o analizar fotogramas sin enviar datos a servicios externos.
- Despliegue en estaciones de trabajo con una sola GPU consumer: equipos con RTX 3080 de 10 GB y 14 GB o mas de RAM libre pueden servir el modelo como API interna para prototipos y pruebas.
- Evaluacion de cuantizaciones agresivas: util como referencia para investigadores que comparan tecnicas de cuantizacion (mezcla por tensor, cache KV 4-bit) frente a alternativas como Unsloth UD-IQ2.
- Asistentes conversacionales de contexto largo: conversaciones multi-turno con historial extenso sin perdida de coherencia, gracias a la cache KV comprimida a 4 bits.

## Benchmarks y rendimiento

La model card proporciona mediciones de divergencia KL frente al modelo BF16 de referencia, sobre 48.600 tokens evaluados (16.200 de codigo, 16.200 agenticos y 16.200 de RAG), usando cache KV SJ-KVaRN de 4 bits en ambos lados:

| Modelo | Tamano | Tabla N-gram | KLD media | Mismo token top-1 | KLD codigo | KLD agentico | KLD RAG |
|---|---|---:|---:|---:|---:|---:|---:|
| ATX 10 GB 3.1 bpw (este repo) | 13,95 GB | 8 bits | 0,047 | 92,8% | 0,063 | 0,052 | 0,025 |
| ATX 10 GB 3.1 bpw | 13,95 GB | 4 bits | 0,047 | 92,8% | 0,064 | 0,053 | 0,025 |
| Unsloth UD-IQ2_M | 15,09 GB | 4 bits | 0,045 | 93,0% | 0,061 | 0,051 | 0,024 |
| Unsloth UD-IQ2_S | 14,02 GB | 4 bits | 0,057 | 92,1% | 0,079 | 0,064 | 0,029 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 10 GB como objetivo (cap de 9.216 MiB con pantalla conectada, aproximadamente 1 GB reservado al escritorio); quedan unos 4,7 GB para la cache de expertos activos junto a la cache KV de 256K.
- En tarjetas sin pantalla conectada hay unos 500 MB adicionales de margen para la cache de expertos.
- GPU recomendadas: RTX 3080 10 GB (objetivo principal); en tarjetas de 24 GB se puede mantener todo el modelo en GPU con contexto de hasta 1M.
- RAM del sistema: al menos el tamano del archivo (13,95 GB) libre por encima del sistema operativo, ya que los expertos enrutados residen en RAM.
- Almacenamiento: la tabla N-gram se transmite desde SSD NVMe por defecto (21,76 GB en 8 bits, 15,36 GB en 5 bits, 11,52 GB en 4 bits).
- Despliegue: exclusivamente llamAmpere v0.8.1 o superior (Linux y Windows), con llama-server y flags --cpu-moe, --moe-cache auto, -fa on, -ctk sjkvarn4, -ctv sjkvarn4. No es compatible con llama.cpp estandar ni, segun la informacion disponible, con vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD media | Licencia | Runtime |
|---|---|---|---|---|---|
| ATX 10 GB 3.1 bpw (este repo) | 35,9B totales | 262.144 | 0,047 | Apache 2.0 | llamAmpere |
| Unsloth UD-IQ2_M | 35,9B totales (base) | no disponible | 0,045 | Apache 2.0 (base) | llama.cpp |
| Unsloth UD-IQ2_S | 35,9B totales (base) | no disponible | 0,057 | Apache 2.0 (base) | llama.cpp |

La comparacion se limita a variantes de cuantizacion del mismo modelo base Qwen4-35B-A3B, ya que no se dispone de datos de benchmarks frente a otros modelos de la misma categoria. Frente a UD-IQ2_S, esta version reduce la KLD un 18% con un archivo mas pequeno (13,95 GB frente a 14,02 GB); frente a UD-IQ2_M queda ligeramente por detras en KLD (0,047 frente a 0,045) pero con un archivo 1,14 GB menor.

## Limitaciones y advertencias

- Dependencia de un runtime no estandar: los archivos no cargan en llama.cpp oficial y requieren llamAmpere v0.8.1 o superior, lo que limita la portabilidad y el soporte comunitario.
- La tabla N-gram externa es obligatoria y anade entre 11,52 y 21,76 GB de descarga y almacenamiento, ademas de depender de un SSD NVMe para su transmision bajo demanda.
- La cuantizacion a 3,1 bits por peso media implica perdida de calidad medible: KLD de 0,047 y 92,8% de coincidencia en el token top-1 frente al BF16, con mayor degradacion en tareas de codigo (KLD 0,063).
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles en la informacion proporcionada; conviene validar el rendimiento en castellano antes de usarlo en produccion.
- Parametros activos y composicion del dataset de entrenamiento no disponibles, lo que dificulta estimar coste computacional por token.
- El rendimiento depende de la RAM del sistema y de la velocidad del NVMe; en equipos con poca RAM o discos lentos la latencia puede degradarse de forma significativa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el runtime deben verificarse por separado antes de un despliegue en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-10GB-3.1bpw-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de complementos (tabla N-gram y proyector multimodal): https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-Companions-GGUF
- Runtime llamAmpere: https://github.com/JakeATX/llamAmpere
- Releases de llamAmpere: https://github.com/JakeATX/llamAmpere/releases
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
