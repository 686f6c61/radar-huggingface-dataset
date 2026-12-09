# aiguancez/Qwen4-35B-A3B-Uncensored-NVFP4-DQ8-Basalt

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4-DQ8-Basalt es una distribucion cuantizada y sin censura del modelo Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen de Alibaba. La ficha corresponde a una publicacion de la comunidad (usuario aiguancez) que parte del maestro BF16 sin censura de OpenUncensored y lo empaqueta en el formato propietario Basalt, un contenedor de un solo archivo pensado para el motor de inferencia Basalt.

El modelo conserva la arquitectura MoE del Qwen4-35B-A3B original, con 35.000 millones de parametros totales y un subconjunto activo por token (el sufijo A3B indica aproximadamente 3.000 millones de parametros activos). Incorpora ademas una torre de vision basada en Qwen3-VL y una capa borrador MTP para decodificacion especulativa, ambas incluidas en el paquete.

La relevancia de esta publicacion es doble: por un lado ofrece una ventana de contexto de 1.048.576 tokens con un presupuesto de razonamiento de hasta 131.072 tokens; por otro, emplea una cuantizacion mixta (expertos en NVFP4 y capas densas en Q8_0) que reduce el peso a 42,56 GiB, lo que permite ejecutarlo en configuraciones de dos GPU de consumo. Su principal limitacion es que requiere el motor Basalt en su rama main y no es compatible con llama.cpp, vLLM ni Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B) con torre de vision Qwen3-VL y capa borrador MTP |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | aproximadamente 3.000 millones (A3B) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Expertos en NVFP4 (type 40, escala FP32 por experto); capas densas, embeddings y PLE en Q8_0 |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | qwen-research (licencia de investigacion Qwen) |
| Formato de pesos | Basalt (`.basalt`, contenedor unico de 16 secciones, 42,56 GiB) |
| Tamano del repositorio | 45,7 GB |
| Presupuesto maximo de razonamiento | 131.072 tokens |
| Salida maxima | 262.144 tokens |
| Motor requerido | Basalt main (posterior a PR #1242) con `-DBASALT_MODELS=qwen4exp` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y unos 3.000 millones activos por token, lo que equilibra capacidad y coste de inferencia. Sobre esa base, la publicacion anade dos componentes: una torre de vision derivada de Qwen3-VL (activable mediante la configuracion `vision`) y una capa borrador MTP (multi-token prediction) que habilita decodificacion especulativa cuando se activa la opcion `spec` del motor.

El proceso de generacion de este artefacto parte del maestro BF16 sin censura de OpenUncensored (105,8 GiB en 33 fragmentos safetensors) y aplica el convertidor oficial de Basalt con los flags `--nvfp4 --dense-q8-0 --stream-shards --workers 8`. No se realizo una cuantizacion intermedia en GGUF ni FP8: se convierte directamente desde BF16. Se preservan la torre de vision, la capa MTP y la estructura hc8. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si el ajuste sin censura empleo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento configurable (hasta 131.072 tokens de presupuesto de razonamiento).
- Procesamiento de imagenes mediante la torre de vision Qwen3-VL integrada.
- Decodificacion especulativa mediante la capa MTP, que acelera la generacion cuando se activa.
- Manejo de contextos extremadamente largos (hasta 1M tokens), validado con pruebas de recuperacion de aguja en pajar (16/16 aciertos con prompt de 977.091 tokens).
- Capacidades multilingues limitadas a chino e ingles.
- Generacion sin censura: el ajuste comunitario elimina los filtros de rechazo del modelo base.
- No se dispone de informacion explicita sobre soporte de tool calling o function calling en la model card.

## Casos de uso

- Analisis de documentos extensos: con 1M tokens de contexto puede ingerir libros completos, expedientes o bases de codigo y responder preguntas sobre ellos sin fragmentacion, apoyandose en la recuperacion validada a 977.000 tokens.
- Investigacion sobre modelos sin censura: util para estudiar el comportamiento de modelos sin alineacion de seguridad en entornos controlados de laboratorio.
- Procesamiento de imagenes y texto combinados: la torre Qwen3-VL permite tareas de descripcion, extraccion de datos de capturas o analisis de documentos escaneados junto con razonamiento textual.
- Generacion de contenido creativo sin restricciones editoriales: el ajuste sin censura resulta adecuado para ficcion, guiones o material que los filtros estandar rechazarian.
- Razonamiento extendido en tareas de investigacion: el presupuesto de 131.072 tokens de pensamiento permite cadenas de razonamiento largas para problemas complejos de matematicas o logica.
- Despliegue en hardware de consumo: la cuantizacion mixta (42,56 GiB) permite ejecutarlo en configuraciones de dos GPU como RTX 5090 y RTX 5060 Ti, segun las pruebas del autor.
- Procesamiento por lotes de corpus en chino e ingles: el throughput de lectura medido (hasta 14.098 tok/s a 512K) lo hace viable para preprocesado masivo de texto en esos dos idiomas.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks academicos (MMLU, HumanEval, GSM8K). Si aporta mediciones de rendimiento del motor en un entorno concreto (RTX 5090 D 24G + RTX 5060 Ti 16G en modo peer, `kv=int8`, `expert-cache=auto`, `--no-prompt-split`):

| Contexto | Lectura (tok/s) | Decodificacion en profundidad (tok/s) | Decodificacion en texto corto (tok/s) | Tiempo de carga |
|---|---|---|---|---|
| 512K | 14.098 | 103,2 | 272,0 | 28,7 s |
| 768K | 11.757 | 73,9 | 272,8 | 28,7 s |
| 1M | 9.829 | 99,9 | 184,2 | 48,7 s |

Prueba de aguja en pajar a 1M: 16/16 aciertos con prompt de 977.091 tokens, lectura de 10.051 tok/s y decodificacion de 98,4 tok/s. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el paquete pesa 42,56 GiB; se necesita ademas espacio para cache KV (configurado en int8) y cache de expertos. Con 1M de contexto el consumo crece de forma significativa.
- Configuracion validada por el autor: RTX 5090 D (24 GB) + RTX 5060 Ti (16 GB) en modo peer, suficiente para operar a 1M de contexto con `expert-cache=auto` y `vram-elastic`.
- Modo monogpu: la model card indica cambiar `gpu` a `"0"` y `gpu-mode` a `"single"`, reduciendo `max-context`; no se especifica la VRAM minima en ese escenario.
- GPU profesionales (A100, H100) no estan documentadas para este formato, pero el requisito real es el motor Basalt, no un tipo de GPU concreto.
- Opciones de despliegue: exclusivamente el motor Basalt (rama main con `BASALT_MODELS=qwen4exp`). No es compatible con llama.cpp, vLLM, TGI ni Ollama, ya que el formato `.basalt` es propietario.
- Latencia y throughput: segun las mediciones del autor, entre 184 y 272 tok/s en decodificacion de texto corto y entre 74 y 103 tok/s en decodificacion profunda, con lectura de 9.829 a 14.098 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-NVFP4-DQ8-Basalt (este) | 35B totales / ~3B activos | 1.048.576 | NVFP4 + Q8_0 (Basalt) | qwen-research | Solo motor Basalt |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | BF16 y otras | qwen-research | Ecosistema amplio |
| Qwen4-35B-A3B-Uncensored (OpenUncensored) | 35B totales / ~3B activos | no disponible | BF16 | no disponible | safetensors |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo frente a estas alternativas. La diferencia principal radica en el formato (Basalt frente a safetensors) y en la cuantizacion mixta, que reduce el peso de 105,8 GiB a 42,56 GiB.

## Limitaciones y advertencias

- Requiere el motor Basalt en su rama main (posterior a PR #1242) compilado con `-DBASALT_MODELS=qwen4exp`; las versiones 0.6.2 y anteriores no pueden cargar el modelo.
- El formato `.basalt` es propietario y no es compatible con el ecosistema estandar (llama.cpp, vLLM, Ollama, TGI), lo que limita su portabilidad.
- Solo soporta chino e ingles; no hay soporte documentado de otros idiomas.
- El ajuste sin censura elimina los filtros de seguridad del modelo base, lo que implica riesgo de generar contenido danino, ofensivo o ilegal; su uso debe restringirse a entornos controlados y conforme a la legislacion local.
- La licencia qwen-research restringe el uso comercial; es necesario revisar los terminos de la licencia Qwen antes de cualquier despliegue productivo.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la model card.
- No se documentan sesgos especificos ni evaluaciones de seguridad del ajuste sin censura.
- El rendimiento medido corresponde a una configuracion de hardware concreta (RTX 5090 D + RTX 5060 Ti); en otros entornos las cifras pueden variar.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aiguancez/Qwen4-35B-A3B-Uncensored-NVFP4-DQ8-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Maestro sin censura BF16: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Motor Basalt: https://github.com/jesdga95/basalt
