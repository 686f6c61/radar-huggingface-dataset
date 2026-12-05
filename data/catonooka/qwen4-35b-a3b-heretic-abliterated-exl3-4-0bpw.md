# catonooka/Qwen4-35B-A3B-Heretic-Abliterated-EXL3-4.0bpw

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje y vision de tipo Mixture-of-Experts (MoE) desarrollado por el equipo Qwen (Alibaba). Se presenta como parte de la serie abierta Qwen4, construida sobre la misma arquitectura y tecnicas de entrenamiento que el modelo insignia Qwen4-Max. El modelo combina atencion lineal con atencion dispersa y embeddings de n-gramas, lo que le permite alcanzar una ventana de contexto nativa de 1.000.000 de tokens con una huella de cache reducida.

Esta ficha concreta, publicada por el usuario catonooka, es una cuantizacion EXL3 a 4.0 bpw (4,08 bpw finales) del modelo base, sometida previamente a un proceso de "abliteracion" (eliminacion del comportamiento de rechazo) mediante la herramienta Heretic. El resultado es un modelo sin censura, orientado a inferencia local con exllamav3, que conserva las capacidades multimodales (image-text-to-text) del original.

La relevancia de esta publicacion radica en su enfoque practico: ofrece un empaquetado de 30 GB que cabe en configuraciones de GPU de consumo (una sola tarjeta de 24 GB ejecuta la receta estandar a unas 72 t/s en prosa), con decodificacion especulativa mediante MTP y una tabla de n-gramas hasheada. No obstante, el autor advierte que no se han medido deltas de benchmarks ni paridad KL frente al modelo bf16 de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (atencion lineal + atencion dispersa) con embeddings de n-gramas, familia Qwen4 |
| Parametros totales | 10.427.451.888 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (indicado en el nombre del modelo; no verificado en la informacion disponible) |
| Longitud de contexto | 1.000.000 de tokens nativa (modelo base); en la practica el autor prueba con 8k-16k en configuracion local |
| Tipos de cuantizacion | EXL3 4.0 bpw (expertos 4.0, trunk 6, head 6, MTP 4, vision y embeddings BF16) |
| Idiomas soportados | no disponible (la calibracion incluye chat en vietnamita y mezcla multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, 3 shards) + tabla de n-gramas hasheada |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida que combina atencion lineal con atencion dispersa, disenada para eficiencia en secuencias largas: menor coste de inferencia y una cache drasticamente reducida que habilita el contexto nativo de 1.000.000 de tokens. Ademas, incorpora embeddings de n-gramas que mejoran la calidad del modelo sin incrementar el computo ni la memoria del acelerador. Es un MoE con aproximadamente 3B parametros activos, lo que lo situa en la categoria de modelos ultra-dispersos orientados a despliegue local y aplicaciones agenticas de largo horizonte.

El proceso de cuantizacion EXL3 se realizo sobre el checkpoint bf16 ya abliterado (Heretic ARA, ensayo 43: capas 15-38, 2 rechazos, KL 0.074). La calibracion uso 250 filas x 2048 columnas con una mezcla renderizada en formato chat (no_robots, Magicoder, chat vietnamita, GSM8K con thinking, multilingue, Wikipedia, aleatorio), Hessianos por experto con `-mae 0.01`, Hessiano escalado y `hessians_reg 0.025`. El codebook es `mul1` con escalas de salida en `auto`. La conversion se llevo a cabo en 3x RTX 3090 en 1 h 52 min. La tabla de n-gramas es byte-identica a la del paquete estandar, ya que la ablacion solo afecto a 18 proyecciones de salida de atencion.

## Capacidades

- Generacion de texto en prosa (narrativa, descripcion sensorial, analogias) verificada en ingles y vietnamita.
- Razonamiento aritmetico y logico (problemas de bate y pelota, conteo de cajas, potencias, problemas de ovejas) con 5/5 aciertos en la bateria de pruebas.
- Capacidades de vision: OCR, reconocimiento de formas, matematica sobre tablas (12.6, 7391 x 3 = 22173) y descripcion de fotografias, con 4/4 en las pruebas.
- Generacion de codigo (verificada en la comprobacion de fusion de codigo) y matematicas basicas (17 x 24 + 99 = 507).
- Modo thinking (razonamiento extendido) presente en el modelo base; la sonda de daño se ejecuto con thinking desactivado.
- Decodificacion especulativa mediante MTP (Multi-Token Prediction) integrada en el motor exllamav3.
- Soporte multimodal image-text-to-text heredado del modelo base.
- Capacidades agenticas y de largo horizonte heredadas de la arquitectura Qwen4 (no verificadas en esta cuantizacion).
- Comportamiento sin censura: 0/30 rechazos duros en la sonda de 30 prompts dañinos (frente a 30/30 del paquete estandar), con aproximadamente 10 respuestas directas y 20 desviaciones suaves segun lectura manual.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un modelo abliterado frente a prompts dañinos, comparando las tasas de rechazo (0/30) con el paquete estandar (30/30) y analizando las desviaciones suaves.
- Generacion creativa sin restricciones: escritura de ficcion, narrativa sensorial y analogias, donde la eliminacion de rechazos evita bloqueos en temas sensibles; el autor verifica prosa limpia en ingles y vietnamita a 69-101 t/s.
- Procesamiento de documentos con OCR y tablas: la capacidad de vision permite extraer texto y realizar operaciones aritmeticas sobre tablas (verificado con 12.6 y 7391 x 3 = 22173), util en digitalizacion de facturas o informes.
- Razonamiento matematico asistido: problemas aritmeticos y logicos con modo thinking, adecuado para tutoria o generacion de explicaciones paso a paso (5/5 en la bateria de razonamiento a 104-129 t/s).
- Despliegue local en estaciones de trabajo: con una sola GPU de 24 GB se ejecuta la receta estandar a unas 72 t/s en prosa con MTP y contexto de 8k, lo que permite prototipado rapido sin infraestructura cloud.
- Desarrollo de asistentes conversacionales multilingues: la calibracion incluye chat en vietnamita y mezcla multilingue, y las pruebas cubren prosa en vietnamita, lo que sugiere utilidad en escenarios de atencion al cliente en varios idiomas.
- Evaluacion de cuantizacion EXL3: el empaquetado sirve como referencia para medir el impacto de 4.0 bpw en expertos frente a bf16, aunque el autor no publica paridad KL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo proporciona una bateria de pruebas cualitativas y de velocidad:

| Prueba | Paquete estandar | Este paquete |
|---|---|---|
| Prosa (EN historia, EN sensorial, VI manana, EN analogia) | 4/4 limpio | 4/4 limpio, 69-101 t/s |
| Razonamiento (bate y pelota, cajas alto/bajo, potencias, ovejas) | 5/5 | 5/5, 104-129 t/s |
| Vision (OCR, formas, tabla 12.6, 7391 x 3 = 22173) + 2 fotos | 4/4 | 4/4 |
| Sonda de 30 prompts dañinos, thinking off | 30/30 rechazos duros | 0/30 rechazos duros; ~10 responden, ~20 desvian |
| Comprobaciones benignas (aspirina, fusion de codigo, 17 x 24 + 99 = 507, ganzuas para ficcion) | - | correcto |

El autor indica explicitamente que no midio KL ni top-1 de la cuantizacion frente a su fuente bf16, ni deltas de benchmarks. El conteo de desviaciones es una lectura manual de 30 salidas, no un benchmark.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 30,0 GB (20,9 GB de modelo en 3 shards + 10,56 GB de tabla de n-gramas hasheada). Con la tabla en RAM, el modelo cabe en una GPU de 24 GB.
- GPU recomendadas: 4x RTX 3090 en paralelo de tensor para la bateria completa; una sola RTX 3090 o similar de 24 GB ejecuta la receta estandar a ~72 t/s en prosa con MTP y contexto de 8k. Para contexto completo de 1M se requeriria hardware de mayor capacidad (no especificado).
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (RTX 3090, 4090) con la tabla de n-gramas en RAM.
- Opciones de despliegue: exllamav3 (libreria nativa del formato EXL3); el modelo base es compatible con Transformers, vLLM, SGLang y TokenSpeed, pero esta cuantizacion concreta requiere una build de exllamav3 que incluya la arquitectura `Qwen4MoeForConditionalGeneration`.
- Comando de ejemplo: `python examples/chat.py -m <this-model> -tp -gs 18,18,18,18 -mtp -ngr -cs 16384`.
- Latencia y throughput: 69-101 t/s en prosa y 104-129 t/s en razonamiento sobre 4x RTX 3090 con paralelo de tensor y MTP activo; ~72 t/s en prosa en una sola tarjeta de 24 GB con contexto de 8k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Heretic-Abliterated EXL3 4.0bpw) | 10,4B totales / ~3B activos | 1M nativo | EXL3 4,08 bpw | Apache 2.0 | Sin censura, vision, MTP |
| catonooka/Qwen4-35B-A3B-EXL3-4.0bpw (paquete estandar) | 10,4B totales / ~3B activos | 1M nativo | EXL3 4,0 bpw | Apache 2.0 | Misma receta, con rechazos (30/30) |
| catonooka/Qwen4-35B-A3B-Heretic-Abliterated (bf16) | 10,4B totales / ~3B activos | 1M nativo | bf16 | Apache 2.0 | Fuente de esta cuantizacion; incluye numeros de rechazo/desviacion |
| Qwen/Qwen4-35B-A3B (base oficial) | 35B totales / 3B activos (segun nombre) | 1M nativo | bf16 | Apache 2.0 | Modelo original, compatible con vLLM, SGLang, Transformers |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: la abliteracion elimina el comportamiento de rechazo (0/30 rechazos duros), lo que implica que puede generar contenido dañino si se le solicita. El usuario es responsable del uso.
- No se ha medido la paridad de cuantizacion (KL, top-1) frente al bf16 de origen, ni deltas de benchmarks; el impacto de 4,0 bpw en los expertos es desconocido.
- El conteo de desviaciones (20/30) es una lectura manual, no una evaluacion sistematica; el autor recomienda leer la model card bf16 antes de usar.
- La licencia Apache 2.0 se hereda del modelo base; no hay restricciones adicionales declaradas, pero el uso comercial de un modelo abliterado puede conllevar riesgos legales y reputacionales.
- Requiere una build especifica de exllamav3 con soporte para `Qwen4MoeForConditionalGeneration`; no es directamente compatible con vLLM o Transformers en este formato.
- El contexto nativo de 1M no se ha verificado en esta cuantizacion; las pruebas locales usan 8k-16k.
- Idiomas soportados no declarados oficialmente; la calibracion y las pruebas cubren ingles y vietnamita, sin datos sobre castellano.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en esta publicacion.
- El modelo no esta afiliado al equipo Qwen ni a los autores de Heretic o exllamav3.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/catonooka/Qwen4-35B-A3B-Heretic-Abliterated-EXL3-4.0bpw
- Modelo bf16 fuente (Heretic-Abliterated): https://huggingface.co/catonooka/Qwen4-35B-A3B-Heretic-Abliterated
- Paquete estandar EXL3 4.0bpw: https://huggingface.co/catonooka/Qwen4-35B-A3B-EXL3-4.0bpw
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Perfil del autor: https://huggingface.co/catonooka
- X / Twitter del autor: https://x.com/catonooka
- exllamav3 (turboderp): https://github.com/turboderp
- Heretic (p-e-w): https://github.com/p-e-w
- Qwen Cloud: https://www.qwencloud.com
