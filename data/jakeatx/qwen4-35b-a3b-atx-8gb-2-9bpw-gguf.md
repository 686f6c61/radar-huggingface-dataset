# jakeatx/Qwen4-35B-A3B-ATX-8GB-2.9bpw-GGUF

## Resumen

Qwen4-35B-A3B-ATX-8GB-2.9bpw-GGUF es una cuantizacion extrema del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario jakeatx. Se trata de un transformer de tipo mezcla de expertos (MoE) con 35.896.231.808 parametros totales y aproximadamente 3B parametros activos por token (de ahi la denominacion A3B), cuantizado a 2,9 bits por peso para que quepa en tarjetas graficas de 8 GB de VRAM de la generacion Ampere (RTX 3070, 3070 Ti, 3060 Ti).

La particularidad de esta publicacion es que no usa llama.cpp estandar, sino un fork denominado llamAmpere que introduce formatos de cuantizacion propios (AmpInt+, AI6.5NL) y una cache automatica de expertos en VRAM, manteniendo los expertos enrutados en RAM del sistema. Con ello consigue ejecutar el modelo con una ventana de contexto de 212.992 tokens (unos 208K) en una GPU de 8 GB, algo impensable con cuantizaciones convencionales.

El modelo base es multimodal (image-text-to-text), con capacidades de vision y video mediante un proyector mmproj opcional, y soporta modo thinking con etiquetas think. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales, aunque la dependencia de un runtime no estandar limita su portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con hiper-conexiones, tabla de embeddings N-gram por capa y cabeza MTP integrada |
| Parametros totales | 35.896.231.808 (35,9B) |
| Parametros activos | Aproximadamente 3B por token (denominacion A3B) |
| Longitud de contexto | 212.992 tokens (~208K) en 8 GB VRAM; hasta 1M en tarjetas de 24 GB |
| Tipos de cuantizacion | 2,9 bpw global: 5-bit AmpInt+ y 6,5-bit AI6.5NL (atencion, expertos compartidos, cabeza de salida), 2,5-bit AmpInt+ con peso Hessiano (120 tensores de expertos enrutados), Q8_0 (embeddings e hiper-conexiones), BF16 (norms y gates) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (requiere llamAmpere, no compatible con llama.cpp estandar) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35,9B parametros totales y unos 3B activos por token. Incorpora dos elementos estructurales poco habituales: una tabla de embeddings N-gram por capa de aproximadamente 20B de parametros que se distribuye como fichero externo (companion), y una cabeza de decodificacion especulativa MTP (multi-token prediction) integrada en el propio fichero GGUF como capa `blk.40.*`, actualizada a la version del 7 de diciembre de Qwen sin incrementar el tamano del fichero ni el uso de VRAM.

La cuantizacion de jakeatx es selectiva: mantiene en 5 y 6,5 bits las partes mas sensibles (atencion, expertos compartidos y cabeza de salida) y comprime agresivamente a 2,5 bits los 120 tensores de expertos enrutados con ponderacion Hessiana. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card reporta una divergencia KL media frente a la referencia BF16 medida sobre 48.600 tokens puntuados en tareas de codigo, agenticas y RAG, usando cache KV SJ-KVaRN de 4 bits en ambos casos.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto muy larga (hasta 212.992 tokens en 8 GB).
- Razonamiento en modo thinking con etiquetas think; muestreo recomendado temperature=1.0, top_p=0.95, top_k=20.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf` opcional.
- Soporte de video a traves del mismo proyector multimodal.
- Decodificacion especulativa integrada mediante cabeza MTP, sin fichero drafter separado, en llamAmpere v0.8.2.2 o superior.
- API compatible con OpenAI servida por `llama-server` en `http://127.0.0.1:8080`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.

## Casos de uso

- Asistente conversacional local en equipos con GPU de 8 GB: el modelo permite mantener conversaciones largas con hasta 208K tokens de contexto en una RTX 3070, aprovechando la cache de expertos en RAM del sistema para no agotar la VRAM.
- Analisis de documentos extensos y RAG: la ventana de contexto permite ingerir manuales, expedientes o bases de conocimiento completas en una sola pasada, con la tabla N-gram transmitida desde SSD NVMe sin consumir VRAM.
- Procesamiento de imagenes y video en local: con el proyector mmproj se pueden describir capturas, transcribir contenido visual o resumir clips sin enviar datos a servicios en la nube, util en entornos con requisitos de privacidad.
- Desarrollo y depuracion de codigo en estaciones de trabajo modestas: el modelo conserva atencion y cabeza de salida en 5-6,5 bits, lo que preserva calidad en generacion de codigo segun las metricas KLD reportadas para la categoria coding.
- Despliegue de agentes con contexto largo: la cabeza MTP integrada acelera la decodificacion sin fichero adicional, adecuada para bucles agenticos multi-paso que acumulan historial extenso.
- Laboratorio de investigacion en cuantizacion: el repositorio documenta con detalle el esquema de bits por tensor y las metricas KLD, lo que lo convierte en una referencia practica para estudiar el impacto de cuantizaciones sub-3 bits en modelos MoE.
- Prototipado de asistentes multimodales en Windows o Linux: los binarios de llamAmpere cubren ambas plataformas y el servidor expone una API compatible con OpenAI, lo que simplifica la integracion con clientes existentes.

## Benchmarks y rendimiento

La model card proporciona metricas de divergencia KL frente a la referencia BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Metrica | Valor |
|---|---|
| Tamano del tronco | 12,93 GB (12,04 GiB) |
| Tokens evaluados | 48.600 (16.200 codigo + 16.200 agenticas + 16.200 RAG) |
| KLD medio | no disponible en el extracto proporcionado |
| Coincidencia de top token | no disponible en el extracto proporcionado |
| KLD por categoria (codigo, agenticas, RAG) | no disponible en el extracto proporcionado |
| KLD tabla N-gram 8-bit vs BF16 | dentro de 0,0003 KLD |
| KLD tabla N-gram 5-bit vs BF16 | aproximadamente 0,0002 KLD |
| KLD tabla N-gram 4-bit vs BF16 | +0,0004 a +0,0008 KLD |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 8 GB es el objetivo minimo; el fichero esta dimensionado para un limite de 7.168 MiB en tarjetas de 8 GB con escritorio, dejando unos 3,1 GB para la cache de expertos calientes y la cache KV SJ-KVaRN de 4 bits a 208K de contexto.
- GPU recomendadas: RTX 3070, RTX 3070 Ti y RTX 3060 Ti de 8 GB (arquitectura Ampere). En tarjetas de 24 GB se puede mantener el modelo completo en GPU con contexto de hasta 1M.
- RAM del sistema: al menos el tamano del fichero (12,93 GB) libres por encima del sistema operativo, ya que los expertos enrutados residen en RAM.
- Almacenamiento: SSD NVMe recomendado para la tabla N-gram externa (21,76 GB en 8 bits, 15,36 GB en 5 bits o 11,52 GB en 4 bits), que se transmite bajo demanda.
- Despliegue: exclusivamente mediante llamAmpere v0.8.1 o superior (v0.8.2.2 o superior recomendada para la cabeza MTP integrada). No es compatible con llama.cpp estandar, vLLM, TGI ni Ollama.
- Ajuste automatico: la opcion `--fit on` (activa por defecto) reduce el contexto si el escritorio consume VRAM adicional; en modo headless hay unos 500 MB mas de margen para la cache de expertos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Runtime | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ATX-8GB-2.9bpw (este) | 35,9B totales, ~3B activos | 212.992 en 8 GB; hasta 1M en 24 GB | 2,9 bpw GGUF propietario | llamAmpere | Apache 2.0 |
| Qwen4-35B-A3B (base BF16) | 35,9B totales, ~3B activos | no disponible | BF16 | llama.cpp, vLLM, TGI | Apache 2.0 |
| Cuantizaciones GGUF convencionales del mismo base | 35,9B totales, ~3B activos | limitado por VRAM disponible | Q4_K_M, Q5_K_M, etc. | llama.cpp | Apache 2.0 |

No se dispone de datos de benchmarks comparativos con otras alternativas en la informacion proporcionada. La comparativa se limita a parametros, contexto y requisitos de runtime.

## Limitaciones y advertencias

- Dependencia de un runtime no estandar: los ficheros no cargan en llama.cpp oficial ni en la mayoria de servidores de inferencia habituales (vLLM, TGI, Ollama), lo que ata el despliegue al proyecto llamAmpere.
- Cuantizacion muy agresiva: los expertos enrutados a 2,5 bits pueden degradar tareas que dependan de conocimiento factual fino; la model card solo reporta KLD, no evaluaciones de tareas completas.
- Latencia condicionada por la RAM: al residir los expertos en memoria del sistema, el rendimiento depende del ancho de banda de la RAM y del estado de la cache de expertos.
- Requiere descargar un fichero companion obligatorio (tabla N-gram) de entre 11,52 y 21,76 GB, ademas del modelo principal.
- La tabla N-gram se transmite desde SSD por defecto; un disco lento puede penalizar la latencia de prefill.
- Idiomas soportados no documentados en la informacion disponible; no se puede garantizar calidad fuera de los idiomas del modelo base.
- Riesgo de alucinacion inherente a los modelos de lenguaje, potencialmente amplificado por la compresion de pesos; no se han publicado evaluaciones de fidelidad factual.
- Sesgos conocidos del modelo base no documentados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia de los binarios de llamAmpere por separado.
- El modo de decodificacion especulativa con la cabeza MTP usa una distribucion de muestreo ligeramente distinta a la muestreo exacto, segun advierte la propia model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-8GB-2.9bpw-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de ficheros companion (tabla N-gram y proyector mmproj): https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-Companions-GGUF
- Runtime llamAmpere (repositorio): https://github.com/JakeATX/llamAmpere
- Runtime llamAmpere (releases): https://github.com/JakeATX/llamAmpere/releases
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
