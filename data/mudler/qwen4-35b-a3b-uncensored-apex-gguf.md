# mudler/Qwen4-35B-A3B-Uncensored-APEX-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-APEX-GGUF es una coleccion de cuantizaciones GGUF del checkpoint OpenUncensored/Qwen4-35B-A3B-Uncensored, una modificacion de terceros del modelo Qwen4-35B-A3B de Qwen. La publica mudler (equipo LocalAI) dentro del proyecto APEX, un esquema de cuantizacion que asigna precision por rol de tensor y por capa en lugar de aplicar un unico formato a todos los pesos. El modelo es un Mixture-of-Experts (MoE) multimodal de tipo image-text-to-text con 56.376.690.560 parametros totales en el checkpoint de pesos completos y, segun el nombre del modelo, 3B de parametros activos por token.

La relevancia de esta publicacion es practica: permite ejecutar un MoE multimodal de clase 35B en hardware local (el autor cita una NVIDIA DGX Spark con 122 GB de memoria unificada) mediante siete niveles de cuantizacion que van de 26,22 GB a 38,01 GB, mas un proyector de vision BF16 de 0,90 GB. El autor advierte explicitamente de que se trata de una preview sin evaluar: los ficheros solo han pasado pruebas de humo, no benchmarks de perplejidad, divergencia KL, calidad de tarea ni velocidad comparativa.

El repo ocupa 795,5 GB porque contiene todos los niveles y artefactos; en inferencia solo se descarga un fichero de lenguaje y, si se necesita vision, el proyector. La licencia declarada es Apache 2.0, heredada del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal image-text-to-text, con bloque MTP (multi-token prediction) incluido |
| Parametros totales | 56.376.690.560 (metadatos del Hub para los pesos completos) |
| Parametros activos | 3B segun la nomenclatura del modelo (A3B); no disponible como metadato verificado en la informacion proporcionada |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF APEX en 7 niveles: Balanced (38,01 GB, Q5_K en gates enrutados de capas intermedias), I-Balanced (38,01 GB, Q5_K con imatrix), Quality (35,43 GB, IQ4_XS), I-Quality (35,43 GB, IQ4_XS con imatrix), Compact (29,28 GB, Q3_K), I-Compact (29,28 GB, Q3_K con imatrix), I-Mini (26,22 GB, IQ2_S con imatrix). Proyector de vision BF16 (0,90 GB). Tensiones `nextn` fijadas a Q8_0; `blk.1.ple_conv1d.weight` en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector mmproj en GGUF BF16 |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts multimodal de Qwen con 56,38B parametros totales y, por nomenclatura, 3B activos por token. El checkpoint de OpenUncensored es una modificacion de terceros del Qwen4-35B-A3B original orientada a eliminar comportamientos de rechazo; el autor de esta cuantizacion no ha verificado ese comportamiento ("We did not test refusal behavior"). La cuantizacion se hizo a partir de los pesos indexados de un checkpoint fijado por commit, incluyendo las tensiones MTP.

La innovacion tecnica principal es el esquema APEX: asigna precision por rol de tensor y capa en lugar de un formato unico. Por eso el nivel Balanced es mas grande que Quality (Q5_K frente a IQ4_XS en los expertos enrutados intermedios). Los niveles con prefijo `I-` usan estadisticas de calibracion imatrix de APEX v2 generadas sobre los bloques 0-39 del propio checkpoint; en los bloques 9 y 11, uno de los 256 slots de experto quedo sin muestras en cada una de las tres matrices de expertos enrutados. El bloque MTP `blk.40` no tiene cobertura imatrix: los siete niveles conservan las seis tensiones `nextn`, con `eh_proj`, `hc_head_down` y `hc_head_up` fijadas a Q8_0, mas fijaciones Q8_0 adicionales en matrices de atencion, expertos y mezcla del bloque 40. El proyector de vision BF16 proviene de la release GGUF del publicador OpenUncensored, no del repositorio del modelo base. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni etapas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento en un modelo MoE de 56,38B parametros totales.
- Entrada de imagen junto con texto (pipeline image-text-to-text) mediante el proyector `mmproj-Qwen4-35B-A3B-Uncensored-BF16.gguf`; el proyector no es un modelo de lenguaje autonomo.
- Decodificacion especulativa mediante el bloque MTP integrado, con el tipo `draft-mtp` de llama-server. En la prueba del autor, el servidor acepto 107 de 270 tokens redactados en una peticion (solo en el nivel Compact).
- Conversacion multi-turno con plantilla Jinja (`--jinja`).
- Compatibilidad con endpoints (tag `endpoints_compatible` del Hub).
- Capacidad de tool calling / function calling y de agentes: no disponible como dato verificado en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el Hub no declara idiomas.
- Modo de razonamiento o thinking: no disponible como dato verificado.

## Casos de uso

- Asistente conversacional local en estacion de trabajo: con el nivel Compact (29,28 GB) o I-Mini (26,22 GB) el modelo cabe en una GPU de 48 GB o en memoria unificada de 122 GB, y se sirve con `llama-server --jinja` para conversaciones multi-turno sin depender de la nube.
- Analisis de imagenes en local: cargando el proyector BF16 de 0,90 GB con `llama-mtmd-cli` o con llama-server, se pueden describir imagenes, leer capturas de pantalla o revisar diagramas tecnicos; en la prueba del autor, el nivel Compact identifico correctamente un cuadrado rojo arriba a la izquierda y un circulo azul abajo a la derecha.
- Generacion de codigo asistida en IDE: el modelo se integra como backend compatible con la API de OpenAI de llama-server o LocalAI, con la ventaja de que los pesos y el contexto no salen de la maquina; conviene validar calidad porque no hay benchmarks publicados.
- Prototipado de agentes y pipelines con decodificacion especulativa: el bloque MTP permite usar `--spec-type draft-mtp` en llama-server para reducir latencia en generaciones largas, aunque el autor no ha medido la ganancia de velocidad.
- Despliegue en entornos con requisitos de soberania de datos: al ser Apache 2.0 y ejecutable con llama.cpp, se puede empaquetar en contenedores para entornos sanitarios, juridicos o industriales donde no se permite enviar datos a APIs externas.
- Evaluacion de cuantizaciones: los siete niveles con y sin imatrix permiten al investigador comparar el impacto de Q5_K, IQ4_XS, Q3_K e IQ2_S sobre el mismo checkpoint, aunque el propio autor advierte de que los nombres de nivel no son rankings de calidad.
- Investigacion sobre comportamiento de rechazo: al ser una modificacion "Uncensored", sirve para estudiar como cambia la tasa de rechazo frente al Qwen4-35B-A3B original, siempre que el investigador mida ese comportamiento por su cuenta, ya que el cuantizador no lo ha probado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que los ficheros son una "unevaluated preview": solo han pasado pruebas de humo, sin perplejidad, divergencia KL, calidad de tarea ni velocidad comparativa. Las unicas medidas publicadas son de humo: respuesta coherente sobre dispersion atmosferica en los siete niveles con un prompt determinista, y aceptacion de 107 de 270 tokens redactados con MTP en el nivel Compact.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, en GB decimales): Balanced e I-Balanced 38,01 GB; Quality e I-Quality 35,43 GB; Compact e I-Compact 29,28 GB; I-Mini 26,22 GB. Hay que sumar la memoria del contexto KV y los buffers de runtime, no cuantificados en la informacion proporcionada.
- Proyector de vision: 0,90 GB adicionales en BF16 si se usa entrada de imagen.
- Hardware del autor: NVIDIA DGX Spark con 122 GB de memoria unificada, suficiente para MoEs de clase 30-50B.
- GPU recomendadas: no disponibles como lista verificada; por tamano de pesos, los niveles Compact e I-Mini encajan en GPUs de 32-48 GB (por ejemplo A6000, L40S o RTX 6000 Ada) y los niveles Balanced y Quality en GPUs de 48-80 GB (A100 80 GB, H100). No cabe en GPUs de consumo de 24 GB en ninguno de los niveles publicados.
- Opciones de despliegue: llama.cpp (revision verificada `59b716523`; versiones anteriores no estan verificadas), con `llama-cli`, `llama-server --jinja --spec-type draft-mtp` y `llama-mtmd-cli` para vision. No se mencionan vLLM, TGI ni Ollama en la informacion proporcionada.
- Latencia y throughput: no disponibles; el autor no publica medidas de velocidad ni de ganancia por decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| mudler/Qwen4-35B-A3B-Uncensored-APEX-GGUF | 56,38B totales (3B activos por nomenclatura) | no disponible | GGUF APEX, 7 niveles de 26,22 a 38,01 GB | Apache 2.0 | Preview sin evaluar; multimodal con proyector BF16 |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | Pesos completos y release GGUF propia | no disponible | Checkpoint base de esta cuantizacion; modificacion de terceros del Qwen4-35B-A3B |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | Pesos completos | no disponible | Modelo upstream de Qwen; sin la modificacion "Uncensored" |

No se dispone de datos de benchmarks ni de contexto para comparar rendimiento entre estas alternativas. Tampoco se han identificado en la informacion proporcionada otros modelos MoE multimodales de tamano comparable cuantizados con esquema APEX.

## Limitaciones y advertencias

- Preview sin evaluar: no hay perplejidad, divergencia KL, calidad de tarea ni velocidad comparativa; los nombres de nivel (Balanced, Quality, Compact, I-Mini) no son rankings de calidad.
- El bloque MTP `blk.40` no tiene cobertura imatrix y conserva todas las tensiones `nextn`; en los bloques 9 y 11, un slot de experto de 256 quedo sin muestras en las tres matrices de expertos enrutados.
- La modificacion "Uncensored" del checkpoint base no ha sido probada por el cuantizador: no hay medicion de tasa de rechazo ni de posibles efectos sobre seguridad o sesgos. Al eliminar salvaguardas de rechazo, el modelo puede producir contenido inapropiado y requiere filtros y politicas de uso en produccion.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks, no se puede estimar la fiabilidad en tareas factuales o de codigo.
- Idiomas soportados: no disponibles; el Hub no declara idiomas, por lo que el rendimiento multilingue es desconocido.
- Longitud de contexto: no disponible; el consumo real de memoria depende del contexto elegido y de los buffers.
- Compatibilidad de runtime: solo verificada con llama.cpp en la revision `59b716523`; builds anteriores no estan verificadas.
- El proyector de vision proviene de la release GGUF de OpenUncensored, no del repositorio del modelo base, y su precision general no esta establecida: la prueba de humo solo cubre una imagen sintetica sencilla.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el checkpoint modificado tienen sus propias condiciones que conviene revisar antes de desplegar.
- Tamano del repo: 795,5 GB en total; hay que descargar solo el nivel elegido y, si se usa vision, el proyector.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/mudler/Qwen4-35B-A3B-Uncensored-APEX-GGUF
- Checkpoint base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored (commit fijado: 0b86787a3396095bc19ab2746ac58040ee53cc01)
- Release GGUF del publicador (proyector de vision): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF (commit 81a0b3d826fcfb27cdc3a04ee91df94218a451d7)
- Modelo upstream de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Proyecto APEX: https://github.com/localai-org/apex-quant
- LocalAI: https://github.com/mudler/LocalAI
- llama.cpp (revision verificada): https://github.com/ggml-org/llama.cpp/commit/59b716523f1ba73be12a9f0f51eb4c072b7fa523
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Apoyo al autor: https://www.patreon.com/cw/mudler | https://www.buymeacoffee.com/mudler | https://github.com/sponsors/mudler
