# dealignai/Qwen4-35B-A3B-UNCENSORED-JANGHT2.3

## Resumen

Qwen4-35B-A3B-UNCENSORED-JANGHT2.3 es una distribucion no censurada del modelo Qwen4-35B-A3B, publicada por dealignai sobre el checkpoint intermedio OsaurusAI/Qwen4-35B-A3B-JANGHT2.3 (a su vez derivado de Qwen/Qwen4-35B-A3B). Se trata de un modelo MoE con vision-lenguaje y video, orientado a inferencia en Apple Silicon mediante la libreria MLX, en el que se ha eliminado el comportamiento de rechazo (abliteration) manteniendo razonamiento, tool calling y capacidades multimodales.

La particularidad tecnica principal es su empaquetado JANGHT2.3 (Mixed Trellis + Hadamard) a 2,314 bits por peso, que reduce el peso residente en memoria unificada a 9,86 GiB. El modelo completo declara 56,8B parametros totales incluyendo una tabla Engram/PLE de 20,5B parametros que reside en SSD y se transmite bajo demanda mediante pread, con solo 3B parametros activos por token en el MoE. El repositorio safetensors contiene 26.419.461.779 parametros, coherente con los pesos efectivamente descargables.

Es relevante ahora porque demuestra un patron de despliegue poco habitual: modelos de gran tamano con memoria externa en NVMe y decodificacion especulativa integrada (MTP nativo y RadixArk DFlash2), ejecutables en Macs de 16-24 GB de RAM unificada. Para desarrolladores que trabajan en local con hardware Apple, reduce drasticamente la barrera de VRAM frente a alternativas densas equivalentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision-lenguaje, MTP nativo y tabla Engram/PLE en SSD (familia qwen4_moe) |
| Parametros totales | 56,8B declarados (incl. 20,5B Engram/PLE); 26.419.461.779 en safetensors |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 1M tokens (segun tag `1m-context` de la model card) |
| Tipos de cuantizacion | JANGHT2.3 a 2,314 bpw (Mixed Trellis + Hadamard); tabla PLE en q4/g32; cabecera MTP en 4-bit; drafter DFlash2 en BF16 |
| Idiomas soportados | en, zh, ja, ko, de, fr, es |
| Licencia | dealignai-community-v0.3 (etiquetada como `other`) |
| Formato de pesos | safetensors (MLX); existen releases hermanos GGUF y NVFP4 |
| Tamano del repo | 24,5 GB (22,78 GiB de huella en disco segun model card) |
| Memoria residente en RAM | 9,86 GiB (10,60 GiB con DFlash2 activo) |
| Tabla Engram/PLE | 11,92 GiB en SSD, nunca cargada en RAM |
| Libreria | mlx |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con 3B parametros activos por token sobre un total declarado de 56,8B. La innovacion estructural mas destacable es la separacion de una tabla Engram/PLE de 20,5B parametros que no se carga en memoria unificada: se almacena en SSD (11,92 GiB, cuantizada a q4/g32) y se transmite bajo demanda mediante llamadas pread. El resto del nucleo, incluidos los pesos de vision (`visual.*`) y la capa MTP nativa (`mtp.*`), permanece residente en RAM a 9,86 GiB.

Sobre el entrenamiento original de Qwen4-35B-A3B no se proporciona informacion en la documentacion disponible (numero de tokens, composicion del dataset, fases de RLHF/DPO). La intervencion de dealignai consiste en una ablacion de rechazo (abliteration) que elimina el comportamiento de negativa preservando, segun pruebas en vivo sobre Apple M5 Max, el razonamiento, el tool calling agentico y la vision. El empaquetado JANGHT2.3 aplica cuantizacion Mixed Trellis con transformada de Hadamard a 2,314 bpw. Se incluyen dos mecanismos de decodificacion especulativa: MTP nativo con cabecera de propuesta calibrada a 4 bits y el drafter RadixArk DFlash2 en BF16 (block_size=8, verificado bit-exacto por SHA-256). La vision se mantiene bit-exacta respecto al modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) conmutable.
- Vision-lenguaje: descripcion de imagenes, OCR y seguimiento de instrucciones visuales; pesos de vision sin modificar y verificados bit-exactos.
- Video multi-fotograma: procesamiento secuencial de frames con ordenacion temporal y OCR sobre cada frame.
- Tool calling y function calling para flujos agenticos.
- Razonamiento agentico con estado a lo largo de conversaciones largas (probado con una sesion de estres de 36 turnos).
- Capacidades multilingues en ingles, chino, japones, coreano, aleman, frances y espanol.
- Decodificacion especulativa integrada: MTP nativo (commit/verify 2,836) y DFlash2 (acceptLen 4,022 en M5 Max).
- Contexto declarado de hasta 1M tokens.
- Comportamiento sin rechazo (uncensored) en las respuestas.

## Casos de uso

- Asistente local en Mac: el modelo cabe en 9,86 GiB de RAM unificada, por lo que puede ejecutarse en un Mac de 16-24 GB como asistente conversacional permanente sin depender de la nube, manteniendo contexto largo gracias a la ventana declarada de 1M tokens.
- Procesamiento de documentos con OCR: la vision bit-exacta y el OCR verificado en pruebas en vivo permiten extraer texto de capturas, formularios y digitalizaciones dentro de un pipeline local, sin enviar documentos a terceros.
- Analisis de video por fotogramas: la capacidad de video multi-fotograma con ordenacion temporal sirve para resumir tutoriales, revisar grabaciones de vigilancia o extraer pasos de un proceso grabado.
- Agentes con tool calling: la integracion de function calling y razonamiento multi-paso permite construir agentes que consulten APIs, ejecuten comandos y encadenen acciones, con la decodificacion especulativa de DFlash2 reduciendo la latencia percibida en produccion.
- Generacion de codigo en local: con velocidades medidas de 49,5 tok/s en codigo (DFlash2, M5 Max) y 130,4 tok/s en M5 Ultra, es viable como autocompletado o asistente de programacion integrado en el IDE sin conexion.
- Investigacion sobre alineacion y censura: al ser una version abliterated, sirve para estudiar diferencias de comportamiento respecto al modelo base en tareas de rechazo, sesgo y seguridad, comparando respuestas con y sin la ablacion.
- Despliegue con presupuesto de memoria ajustado: el patron de tabla PLE en SSD es replicable para servir modelos grandes en equipos con poca RAM, usando Osaurus (v1.0.17+) o vMLX como runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente aporta mediciones de velocidad de inferencia en Apple Silicon:

| Metrica | M5 Max | M5 Ultra (vMLX Tree-Verify DFlash2) |
|---|---|---|
| Autoregresivo (AR) | 40,3-40,9 tok/s | 66,6-67,2 tok/s |
| MTP nativo | hasta 75,8 tok/s (prose 42,2 / code 57,4 / easyC 55,3 / easyP 75,8) | 50,4-95,5 tok/s |
| DFlash2 | hasta 122,2 tok/s (prose 36,3 / code 49,5 / easyC 122,2 / easyP 93,9) | 80,8 prose / 130,4 code / 306,3 easyC / 358,7 easyP |
| acceptLen DFlash2 | 4,022 (106,7% del base 3,77) | 11,55 (pico, 5,3x AR) |
| commit/verify MTP | 2,836 (100,2% del base 2,83) | no disponible |

## Requisitos de hardware

- RAM unificada: 9,86 GiB residentes; 10,60 GiB con DFlash2 activo. Recomendado Mac Apple Silicon de 16-24 GB o superior.
- Almacenamiento: 22,78 GiB de huella total en disco, incluyendo los 11,92 GiB de la tabla Engram/PLE que se transmiten desde NVMe. Se recomienda SSD NVMe rapido, ya que la latencia de lectura afecta al throughput.
- GPU: disenado para Apple Silicon (verificado en M5 Max y M5 Ultra). No esta pensado para GPU NVIDIA en este formato; para Blackwell existe el release hermano NVFP4 (46,9 GB) y para otros entornos el release GGUF (Q8_0, Q6_K, Q4_K_M, IQ2_XXS).
- Cabe en GPU de consumo: si, en el ecosistema Apple Silicon; en NVIDIA consumer seria necesario usar el release GGUF o NVFP4 segun VRAM.
- Despliegue: Osaurus v1.0.17+ y vMLX (ambos soportados de forma nativa); para el release GGUF, llama.cpp u Ollama; para el NVFP4, runtimes compatibles con Blackwell.
- Latencia y throughput: medidos entre 40 tok/s (AR) y 358,7 tok/s (DFlash2 easyP en M5 Ultra); ver tabla de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UNCENSORED-JANGHT2.3 | 56,8B totales / 3B activos (26,4B en safetensors) | 1M | 9,86 GiB RAM + 11,92 GiB SSD | dealignai-community-v0.3 | MLX (Hugging Face) |
| Qwen4-35B-A3B-UNCENSORED-JANG_6M | mismo base | 1M | 29,0 GiB RAM (Mac 48 GB+) | dealignai-community-v0.3 | MLX |
| Qwen4-35B-A3B-UNCENSORED-JANG_4M | mismo base | 1M | 21,3 GiB RAM (Mac 32-36 GB+) | dealignai-community-v0.3 | MLX |
| Qwen4-35B-A3B-UNCENSORED-NVFP4 | mismo base | 1M | 46,9 GB (Blackwell) | dealignai-community-v0.3 | NVFP4 |
| Qwen4-35B-A3B-UNCENSORED-GGUF | mismo base | 1M | segun cuantizacion (Q8 a IQ2) | dealignai-community-v0.3 | GGUF |

Las alternativas de otros fabricantes con parametros y contexto comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion del rechazo puede producir respuestas ante solicitudes que el modelo base declinaria; requiere filtros y politicas de uso en produccion.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de fidelidad ni benchmarks de calidad en la informacion disponible.
- Cuantizacion muy agresiva (2,314 bpw): aunque la vision se declara bit-exacta, la perdida de calidad en texto y razonamiento respecto al base no esta medida en la documentacion.
- Dependencia del SSD: la tabla Engram/PLE se transmite bajo demanda; un disco lento degrada el throughput y puede provocar picos de latencia.
- Ecosistema restringido: el formato es MLX y requiere Osaurus v1.0.17+ o vMLX; no es directamente portable a vLLM, TGI o llama.cpp sin usar los releases hermanos.
- Idiomas: solo se declaran siete idiomas; el rendimiento fuera de ellos no esta verificado.
- Licencia no estandar: dealignai-community-v0.3 impone condiciones propias, incluida la peticion de credito a DealignAI al alojar, cuantizar o derivar; debe revisarse antes de uso comercial.
- Fecha de publicacion futura en los metadatos (2026-12-05) y solo 403 descargas y 3 likes: ecosistema de validacion muy reducido, con poca evidencia independiente.
- Las mediciones de rendimiento proceden del propio autor sobre hardware M5 Max y M5 Ultra; no hay replicacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-JANGHT2.3
- Modelo base intermedio: https://huggingface.co/OsaurusAI/Qwen4-35B-A3B-JANGHT2.3
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release hermano JANG_6M: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-JANG_6M
- Release hermano JANG_4M: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-JANG_4M
- Release hermano NVFP4: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Release hermano GGUF: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF
- Licencia: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-JANGHT2.3/blob/main/LICENSE
- Perfil del autor en Hugging Face: https://huggingface.co/dealignai
- Perfil del autor en X: https://x.com/dealignai
