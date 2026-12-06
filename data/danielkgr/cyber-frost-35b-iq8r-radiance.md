# Danielkgr/Cyber-Frost-35B-iq8r-radiance

## Resumen

Cyber-Frost-35B IQ8R Radiance es un contenedor cuantizado de un solo fichero (formato `.rad`, RAD2) del modelo Blackfrost-AI/Cyber-Frost-35B, que a su vez es un ajuste fino orientado a seguridad de Qwen/Qwen4-35B-A3B. Lo publica el usuario Danielkgr como empaquetado listo para el motor de inferencia Radiance. El modelo es un transformer de mezcla de expertos (MoE) con 35B parametros totales y unos 3B activos por token, 40 capas, 256 expertos enrutados (8 activos por token) y un experto compartido, ademas de un cabezal MTP para decodificacion especulativa y una torre de vision.

La relevancia de esta ficha no esta en el modelo base (ya existente) sino en el formato de despliegue: el autor reporta unas cinco veces mas velocidad de decodificacion que los mismos pesos en GGUF Q6_K sobre llama.cpp, en el mismo par de tarjetas Radeon AI PRO R9700. El contenedor pesa 54,86 GiB, conserva un contexto de 262.144 tokens y mantiene vision y MTP. Es, por tanto, una pieza de infraestructura para servir un MoE de seguridad en hardware AMD RDNA4, no un modelo nuevo.

Conviene subrayar que no es un GGUF y no carga en llama.cpp, Ollama, LM Studio, vLLM ni transformers: solo funciona en el motor Radiance. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp (transformer MoE): 40 capas, 256 expertos enrutados, 8 activos por token, 1 experto compartido, 1 capa MTP de borrador, torre de vision |
| Parametros totales | 35B (aproximado, segun nombre y model card) |
| Parametros activos | aproximadamente 3B por token |
| Longitud de contexto | 262.144 tokens (convertido con `--max-ctx 262144` y servido a esa longitud) |
| Tipos de cuantizacion | Rotated int8 (W8A8) en expertos y tronco; int8 en cabezal de salida; FP8 E4M3 en tabla n-gram por capa; 2-bit en cabezal MTP; BF16 en mezcladores de hiperconexion y resto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (Radiance, formato RAD2), fichero unico de 58.903.330.816 bytes (54,86 GiB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de tipo qwen4exp con 40 capas y 256 expertos enrutados, de los que se activan 8 por token, mas un experto compartido. Incorpora un cabezal MTP (multi-token prediction) que actua como borrador para decodificacion especulativa, y conserva una torre de vision, por lo que el pipeline declarado es image-text-to-text. El checkpoint original en BF16 ocupa 113,6 GB repartidos en 33 shards, en la revision `a628c974`.

La conversion a este contenedor es sin datos (data-free): no hay conjunto de calibracion, ni GPTQ, ni matriz de importancia. Se aplica la receta estandar `qwen4-35b-a3b-i8.recipe` de Radiance, con redondeo a vecino mas cercano, cuantizando en int8 rotado (W8A8) los expertos enrutados, el experto compartido y las lineales del tronco; el cabezal de salida en int8; la tabla n-gram por capa en FP8 E4M3; el cabezal MTP en 2-bit; y manteniendo en BF16 los mezcladores de hiperconexion y el resto. El convertidor es `rad-convert` de la rama de soporte Qwen4-35B-A3B de Radiance (PR 807).

No se dispone de informacion sobre el dataset de entrenamiento del ajuste de seguridad (Blackfrost-AI/Cyber-Frost-35B) ni sobre si hubo RLHF o DPO; esa informacion no aparece en la model card proporcionada.

## Capacidades

- Generacion de texto y razonamiento, con modo de esfuerzo de razonamiento configurable (la muestra usa "reasoning effort low").
- Analisis de seguridad de codigo: identificacion de vulnerabilidades con referencia a CWE y propuesta de version corregida (demostrado en la muestra con una funcion C).
- Enfoque de seguridad ofensiva y defensiva (red-team, purple-team) segun las etiquetas del modelo.
- Uso de herramientas (tool-use / function calling).
- Capacidades de vision (image-text-to-text), aunque el autor indica que la entrada de imagen no se ha probado en este contenedor.
- Decodificacion especulativa mediante cabezal MTP (tres tokens especulativos en las mediciones).
- Contexto largo: recuperacion de hechos en prompts de hasta 249k tokens (3 de 3 hechos recuperados en la prueba del autor).
- Capacidades multilingues: no disponible (no se declaran idiomas).

## Casos de uso

- Revision de codigo de seguridad en CI/CD: el modelo puede analizar funciones y ficheros en busca de vulnerabilidades, citar el CWE correspondiente y devolver parches; su tool-use y su contexto de 262k permiten pasarle modulos enteros en una sola peticion.
- Asistente de red-team: generacion y explicacion de tecnicas de explotacion y pruebas de penetracion en entornos autorizados, apoyandose en el ajuste de seguridad del modelo base.
- Triaje de alertas de seguridad: clasificacion y resumen de hallazgos de escaneres con razonamiento multi-paso y salida estructurada via function calling.
- Analisis de documentos tecnicos largos: con 262.144 tokens de contexto puede procesar informes, RFCs o volcados de configuracion completos y responder preguntas sobre ellos (el autor verifico recuperacion de hechos al 10%, 50% y 90% de un prompt de 249k tokens).
- Despliegue en hardware AMD RDNA4: servir el modelo en estaciones con Radeon AI PRO R9700 usando Radiance, con API compatible con OpenAI chat completions en el puerto 8000, para equipos que no disponen de GPUs NVIDIA.
- Generacion asistida de codigo seguro: sugerencias de reescritura de funciones inseguras (por ejemplo, validacion de longitud antes de `memcpy`) integradas en el editor o en revisiones de pull request.
- Evaluacion de modelos en investigacion: comparar el rendimiento de cuantizacion int8 rotada frente a GGUF Q6_K sobre los mismos pesos y tarjetas, dado el salto de 47,5 t/s a unos 250 t/s reportado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparaciones de perplejidad o KL frente al checkpoint BF16 en la informacion disponible. El autor lo indica explicitamente. Las unicas mediciones son de velocidad y recuperacion en contexto largo:

| Prueba | Resultado |
|---|---|
| Velocidad de decodificacion, build PR 807 | 252,9 t/s mediana; 248,2 t/s agrupada |
| Velocidad de decodificacion, Radiance 2.5.0 con `checkpoint-slots: 32` | 238,5 a 244,0 t/s mediana; 206,8 a 212,1 t/s agrupada |
| Velocidad de decodificacion, muestra publicada (Radiance 2.5.0) | 214,3 t/s (2.142 tokens en 9,99 s) |
| Mismos pesos en GGUF Q6_K con llama.cpp, mismas tarjetas | 47,5 t/s |
| Carga en frio hasta primer token | aproximadamente 11 s |
| Recuperacion en contexto largo | 3 de 3 hechos recuperados en un prompt de 249k tokens (al 10%, 50% y 90%) |

Condiciones: 2 x Radeon AI PRO R9700 (32 GB cada una, PCIe x16 + x4), tensor parallel 2, cache KV int8, tres tokens especulativos. Son numeros de desarrollo en una sola maquina, no garantias.

## Requisitos de hardware

- VRAM estimada: el fichero ocupa 54,86 GiB; con cache KV int8 y contexto largo se necesita mas. Las mediciones se hicieron en 2 x 32 GB (64 GB totales) con tensor parallel 2.
- GPU recomendadas: Radeon AI PRO R9700 (RDNA4) en par; es el hardware de referencia del autor.
- No cabe en una GPU de consumo convencional: el peso del contenedor ya supera los 24 GB de una RTX 4090, y el motor Radiance esta orientado a AMD RDNA4.
- Opciones de despliegue: exclusivamente el motor Radiance (build del PR 807 o imagen `stilldeadcode/radiance:2.5.0`), servido via `docker run` con API compatible con OpenAI en el puerto 8000. No es compatible con vLLM, llama.cpp, Ollama, LM Studio ni transformers.
- Latencia y throughput: aproximadamente 250 t/s de decodificacion en el par de R9700; carga en frio de unos 11 s hasta el primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| Cyber-Frost-35B IQ8R Radiance (este) | 35B totales, ~3B activos (MoE) | 262.144 | `.rad` / Radiance | Apache 2.0 | Cuantizacion int8 rotada, MTP, vision; ~250 t/s en 2 x R9700 |
| Blackfrost-AI/Cyber-Frost-35B | 35B totales, ~3B activos (MoE) | no disponible | BF16 safetensors (113,6 GB, 33 shards) | no disponible | Modelo base del ajuste de seguridad; sin cuantizar |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos (MoE) | no disponible | pesos originales | no disponible | Modelo fundacional sobre el que se construye Cyber-Frost |

No se dispone de datos de rendimiento comparado (benchmarks) entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: el fichero `.rad` solo carga en el motor Radiance; no funciona en llama.cpp, Ollama, LM Studio, vLLM ni transformers.
- Sin validacion estandar: no se ha ejecutado ningun benchmark, perplejidad ni comparacion KL frente al checkpoint BF16, por lo que la perdida de calidad por la cuantizacion int8 rotada no esta cuantificada.
- Vision no probada: aunque el pipeline es image-text-to-text y la torre de vision se conserva, el autor indica que la entrada de imagen no se ha testeado en este contenedor.
- Idiomas no declarados: no hay informacion sobre cobertura multilingue.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; en tareas de seguridad, una CWE o un parche incorrecto puede tener consecuencias graves si no se revisa.
- Sesgos: no disponibles; no se documentan evaluaciones de sesgo del ajuste de seguridad.
- Uso dual: las capacidades de red-team pueden emplearse de forma maliciosa; requiere politicas de uso y supervision humana en produccion.
- Licencia Apache 2.0 declarada, pero conviene verificar las condiciones del modelo base (Qwen4-35B-A3B) y del ajuste de Blackfrost-AI antes de un uso comercial.
- Numeros de rendimiento de una sola maquina y configuracion de desarrollo; no deben tomarse como garantia de produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Danielkgr/Cyber-Frost-35B-iq8r-radiance
- Modelo base (ajuste de seguridad): https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo fundacional: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Contenedor hermano mayor (180B): https://huggingface.co/Danielkgr/CYBER-FROST-3.8-iq3t-radiance
- Imagen del motor Radiance en Docker Hub: https://hub.docker.com/r/stilldeadcode/radiance
