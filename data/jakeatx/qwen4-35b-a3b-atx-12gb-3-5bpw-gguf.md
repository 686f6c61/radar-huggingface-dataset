# jakeatx/Qwen4-35B-A3B-ATX-12GB-3.5bpw-GGUF

## Resumen

Qwen4-35B-A3B-ATX-12GB-3.5bpw-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B, desarrollada por jakeatx y orientada especificamente a tarjetas graficas de la generacion Ampere (RTX 30-series) con 12 GB de VRAM, como la RTX 3060 12 GB, la RTX 3080 12 GB o la RTX 3080 Ti. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.896.231.808 parametros totales, publicado originalmente por Qwen con licencia Apache 2.0 y capacidad multimodal image-text-to-text.

La aportacion principal de esta ficha no es el modelo en si, sino el formato de cuantizacion ATX, que empaqueta los 35.9B parametros a 3.5 bits por peso en un unico archivo de 15.51 GB (14.44 GiB). Para ello emplea formatos propietarios (AI6.5NL, AmpInt+, SJ-KVaRN) que solo carga el runtime llamAmpere v0.8.1 o superior, un fork de llama.cpp. No es compatible con llama.cpp estandar.

El objetivo declarado es ejecutar el modelo con una ventana de contexto de 262.144 tokens (256K) en tarjetas de 12 GB, manteniendo los expertos enrutados en RAM del sistema y una cache de expertos en VRAM gestionada automaticamente. Es relevante para desarrolladores que quieran probar un MoE de 35B con contexto muy largo en hardware de consumo, asumiendo la dependencia de un runtime no estandar y de una tabla de embeddings N-gram externa de entre 11.5 y 21.8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), segun tags del repo; detalles internos no disponibles |
| Parametros totales | 35.896.231.808 (35.9B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K) en 12 GB; hasta 1M en tarjetas de 24 GB segun el autor |
| Tipos de cuantizacion | 3.5 bpw global; layout mixto: AI6.5NL (6.5 bits) y AmpInt+ (5 bits) en atencion, expertos compartidos y cabeza de salida; AmpInt+ 3 bits en los 120 tensores de expertos MoE enrutados; Q8_0 en embeddings y hyper-connections; BF16 en normas y gates |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo de 15.506.420.096 bytes, SHA-256 `6d5586d92696ebf36f5b480450b8ae826e4df5d404650819a0b76983eacaaa94`); tabla N-gram externa en GGUF separado; mmproj BF16 para vision |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.9B parametros totales y un numero no especificado de parametros activos por token. La model card del autor menciona 120 tensores de expertos MoE enrutados, expertos compartidos y una cabeza MTP (multi-token prediction) integrada en el archivo cuantizado. Tambien describe una tabla de embeddings N-gram por capa de aproximadamente 20B de parametros, distribuida como archivo externo (PLE, per-layer embedding), y el uso de hyper-connections, un mecanismo de conexion residual alternativo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica de esta publicacion es la cuantizacion ATX: pesos sensibles en 6.5 y 5 bits, expertos enrutados en 3 bits con ponderacion Hessiana, embeddings en Q8_0 y normas en BF16, todo empaquetado a 3.5 bpw efectivos. El runtime llamAmpere anade una cache de expertos en VRAM automatica, una cache KV de 4 bits denominada SJ-KVaRN y streaming bajo demanda de la tabla N-gram desde SSD NVMe sin ocupar VRAM. El autor reporta una divergencia KL media de 0.034 frente a la referencia BF16 y un 94.1% de coincidencia en el token top-1, medidas sobre 48.600 tokens evaluados en tareas de codigo, agentes y RAG.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag `conversational`.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con el proyector mmproj BF16 opcional; tambien se menciona soporte de video.
- Modo de razonamiento tipo thinking, con muestreo recomendado de temperature=1.0, top_p=0.95 y top_k=20.
- Prediccion multi-token (cabeza MTP integrada), que puede habilitar decodificacion especulativa.
- Contexto largo de hasta 262.144 tokens en 12 GB y hasta 1M en 24 GB.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente, aunque el autor incluye evaluacion en tareas "agentic".

## Casos de uso

- Analisis de documentos extensos en una RTX 3060 12 GB: con 256K tokens de contexto se pueden ingerir manuales tecnicos, expedientes o bases de codigo completas en una sola pasada, sin troceado ni recuperacion externa.
- Asistente de codigo local con vision: el modelo puede recibir capturas de pantalla de errores o diagramas junto al codigo fuente y generar explicaciones o parches, usando el proyector mmproj BF16.
- RAG de alta precision sobre corpus largos: el autor reporta una KLD de 0.019 en tareas RAG, la mas baja de su evaluacion, lo que lo hace adecuado para respuesta sobre documentos recuperados con citas de contexto amplio.
- Prototipado de agentes en estaciones de trabajo con GPU de consumo: la API compatible con OpenAI que expone llama-server permite integrarlo en frameworks de agentes existentes sin cambiar el codigo cliente.
- Evaluacion e investigacion de cuantizacion: util para estudiar el impacto de la cuantizacion mixta (3 bits en expertos, 6.5 bits en atencion) sobre la calidad, con metricas KLD y top-1 publicadas y reproducibles.
- Despliegue en entornos con presupuesto de VRAM estricto: al mantener los expertos en RAM del sistema y transmitir la tabla N-gram desde NVMe, permite servir un MoE de 35.9B en hardware que de otro modo no lo soportaria, a costa de latencia mayor.
- Procesamiento de video o imagenes por lotes: el pipeline image-text-to-text permite describir, clasificar o extraer informacion de fotogramas y capturas en pipelines automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica unicamente metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Modelo | Tamano tronco | Tabla N-gram | KLD media | Top-1 coincidente | KLD codigo | KLD agentes | KLD RAG |
|---|---|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B ATX 12 GB 3.5 bpw (este repo) | 15.51 GB | 8 bits | 0.034 | 94.1% | 0.046 | 0.035 | 0.019 |
| Qwen4-35B-A3B ATX 12 GB 3.5 bpw | 15.51 GB | 4 bits | 0.034 | 93.9% | 0.047 | 0.037 | 0.018 |
| Unsloth UD-Q2_K_XL | 16.16 GB | 4 bits | 0.038 | 93.6% | 0.053 | 0.042 | 0.018 |
| Unsloth UD-IQ3_XXS | 17.21 GB | 4 bits | 0.032 | 94.0% | 0.045 | 0.036 | 0.017 |

Medido sobre 9 ejecuciones y 48.600 tokens puntuados (16.200 de codigo, 16.200 de agentes y 16.200 de RAG) con cache KV SJ-KVaRN de 4 bits en ambas partes. El autor afirma que esta cuantizacion supera a UD-Q2_K_XL en KLD (0.034 frente a 0.038, aproximadamente un 11% mejor) y en top-1 (94.1% frente a 93.6%), aunque queda ligeramente por detras de UD-IQ3_XXS en KLD (0.032).

## Requisitos de hardware

- VRAM: 12 GB con margen; el autor dimensiona el ajuste para un limite de 11.264 MiB con pantalla conectada (unos 1 GB reservado al escritorio). En tarjeta sin pantalla hay unos 500 MB adicionales para la cache de expertos.
- Distribucion de memoria en 12 GB: pesos no expertos (~1.9 GiB), cache KV de 256K a 4 bits (~1.3 GiB) y buffers de computo en GPU, dejando unos 6.7 GB para la cache de expertos en VRAM.
- RAM del sistema: al menos el tamano del archivo (15.51 GB) libres ademas de lo que use el sistema operativo, porque los expertos enrutados residen en RAM.
- Almacenamiento: SSD NVMe recomendado; la tabla N-gram (11.52 a 21.76 GB) se transmite bajo demanda desde disco.
- GPU objetivo: RTX 3060 12 GB, RTX 3080 12 GB, RTX 3080 Ti 12 GB. En tarjetas de 24 GB el autor indica soporte de GPU completa hasta 1M de contexto.
- Despliegue: exclusivamente mediante llamAmpere v0.8.1 o superior (Linux y Windows). No carga en llama.cpp estandar. Se sirve con `llama-server` y expone API compatible con OpenAI en `http://127.0.0.1:8080`. No se menciona soporte para vLLM, Ollama ni TGI.
- Parametros de ejecucion recomendados: `-c 262144 -np 1 -fa on -ctk sjkvarn4 -ctv sjkvarn4 --cpu-moe --moe-cache auto`. La opcion `--fit on` (por defecto) reduce el contexto automaticamente si el escritorio ocupa VRAM adicional.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD media | Top-1 | Licencia | Runtime |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B ATX 12 GB 3.5 bpw (este repo) | 35.9B | 256K en 12 GB | 0.034 | 94.1% | Apache 2.0 | llamAmpere (no estandar) |
| Qwen4-35B-A3B ATX 12 GB 3.5 bpw con tabla 4 bits | 35.9B | 256K en 12 GB | 0.034 | 93.9% | Apache 2.0 | llamAmpere (no estandar) |
| Unsloth UD-Q2_K_XL | 35.9B | no disponible | 0.038 | 93.6% | Apache 2.0 (heredada) | llama.cpp estandar |
| Unsloth UD-IQ3_XXS | 35.9B | no disponible | 0.032 | 94.0% | Apache 2.0 (heredada) | llama.cpp estandar |

La comparativa se limita a otras cuantizaciones del mismo modelo base, ya que no hay datos de benchmarks frente a modelos de otros desarrolladores. La ventaja de esta ficha es el tamano (15.51 GB) y el contexto de 256K en 12 GB; su desventaja es la dependencia de un runtime no estandar.

## Limitaciones y advertencias

- Requiere llamAmpere v0.8.1 o superior; los archivos no cargan en llama.cpp estandar ni, presumiblemente, en otras herramientas que lean GGUF convencional.
- Necesita descargar por separado la tabla N-gram externa (entre 11.52 y 21.76 GB) y, para vision, el proyector mmproj BF16; sin ellos el modelo no funciona correctamente.
- Los expertos enrutados residen en RAM del sistema: se necesita al menos 15.51 GB libres de RAM ademas del sistema operativo, y la latencia dependera del ancho de banda de memoria y del SSD.
- Cuantizacion agresiva: los 120 tensores de expertos estan a 3 bits, lo que puede degradar tareas sensibles aunque la KLD publicada sea baja. El autor reconoce que UD-IQ3_XXS obtiene mejor KLD (0.032 frente a 0.034).
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de veracidad ni de sesgos.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera del ingles o el chino sin evaluacion propia.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay validacion independiente de las metricas del autor.
- La licencia Apache 2.0 permite uso comercial, pero el ecosistema de herramientas (llamAmpere) es un proyecto personal sin garantias de soporte a largo plazo.
- No se han publicado datos de benchmarks estandar ni de throughput; el rendimiento real en produccion debe medirse en el hardware objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-12GB-3.5bpw-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de archivos complementarios (tabla N-gram y mmproj): https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-Companions-GGUF
- Runtime llamAmpere: https://github.com/JakeATX/llamAmpere
- Releases de llamAmpere: https://github.com/JakeATX/llamAmpere/releases
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
