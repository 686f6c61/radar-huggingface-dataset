# IDONTCARELETMEIN/deaftones-8B-bnb-nf4

## Resumen

deaftones-8B-bnb-nf4 es la versión cuantizada a 4 bits (NF4 con doble cuantización y cómputo en bf16) del modelo multimodal de audio y texto deaftones-8B, publicado por el usuario IDONTCARELETMEIN. El modelo está especializado en diseño de sonido: recibe una descripción textual de un sonido (y opcionalmente una grabación del preset sonando) junto con el nombre de un sintetizador (Serum 2, Vital o Diva) y genera el preset correspondiente en formato de texto `.idc`, precedido de su razonamiento.

La arquitectura combina un codificador de audio, un adaptador de audio y fusionadores deepstack con un modelo de lenguaje Qwen3 de aproximadamente 9.050 millones de parámetros totales. En esta variante solo se cuantizan las capas lineales del modelo de lenguaje; el codificador de audio, el adaptador, los fusionadores y la `lm_head` permanecen en bf16.

Su relevancia práctica es doble: por un lado, es un caso de uso muy específico de generación estructurada de patches de sintetizador; por otro, la cuantización NF4 reduce el peso en memoria de 16,9 GiB en bf16 a 7,3 GiB, lo que permite ejecutarlo en tarjetas gráficas de consumo con unos 8 GB de VRAM. La licencia es Apache 2.0 y el único idioma declarado es el inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo multimodal audio-texto: codificador de audio + adaptador + fusionadores deepstack + LLM Qwen3 (transformer denso) |
| Parámetros totales | 9.052.463.488 (dato real de safetensors) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits NF4 con doble cuantización y cómputo bf16 (bitsandbytes); el modelo base también ofrece bf16 e int8 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 7,8 GB) |

## Arquitectura y entrenamiento

El modelo es un sistema multimodal que procesa audio y texto. La parte de audio pasa por un codificador y un adaptador que proyectan las representaciones acústicas al espacio del modelo de lenguaje; los fusionadores deepstack integran esa información en varias capas del LLM. El núcleo generativo es Qwen3, un transformer denso cuyos pesos lineales son los únicos afectados por la cuantización NF4 en esta variante.

El entrenamiento se orienta a una tarea de generación estructurada: dado un prompt con el sintetizador objetivo y una descripción del sonido deseado (o una grabación del preset), el modelo produce primero su razonamiento con etiquetas think y después el preset en formato `.idc`. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; esa información no está disponible en la documentación proporcionada. La innovación destacable de esta variante concreta es la cuantización selectiva: solo se cuantizan las capas lineales del LLM, preservando en bf16 los módulos de audio y la cabeza de salida para no degradar la coherencia del preset generado.

## Capacidades

- Generación de presets de sintetizador en formato `.idc` para Serum 2, Vital y Diva a partir de una descripción textual del sonido.
- Razonamiento explícito previo a la respuesta, emitido con etiquetas think, que explica las decisiones de diseño del patch.
- Comprensión de audio: acepta una grabación del preset sonando como entrada adicional para guiar la generación.
- Generación de texto estructurado de longitud media-alta (la configuración de ejemplo permite hasta 4800 tokens nuevos).
- Procesamiento de lenguaje natural en inglés; no se declaran capacidades multilingües.
- No se documentan capacidades de tool calling, function calling ni razonamiento agéntico multi-paso.
- No se documentan capacidades de visión ni de audio general más allá del caso de uso de presets.

## Casos de uso

- Diseño de sonido asistido en producción musical: un productor describe el timbre deseado ("pluck de sierra desafinada, ancho y brillante, ataque nítido, decay corto") y el modelo devuelve el preset listo para cargar en Vital, Serum 2 o Diva, ahorrando el ajuste manual de decenas de parámetros.
- Replicación de sonidos a partir de una referencia: se adjunta una grabación del preset sonando y el modelo genera un patch equivalente para el sintetizador indicado, útil para igualar el sonido de una referencia comercial.
- Generación masiva de variaciones de presets: integrado en un script, permite producir lotes de patches con pequeñas variaciones de descripción para explorar un espacio tímbrico amplio en poco tiempo.
- Educación y aprendizaje de síntesis: el razonamiento previo al preset explica por qué se eligen determinados osciladores, filtros y envolventes, lo que sirve como material didáctico para estudiantes de diseño sonoro.
- Creación de bancos de sonido para librerías: un estudio puede generar y curar colecciones temáticas de presets (pads, bajos, leads) con descripciones estandarizadas y revisión humana posterior.
- Prototipado rápido en bandas sonoras y videojuegos: dado un brief de dirección de arte sonora, el modelo produce candidatos de patch en segundos, acelerando la iteración antes de la mezcla final.
- Despliegue en estaciones de trabajo modestas: con unos 8 GB de VRAM, el modelo cabe en tarjetas de consumo, lo que permite ejecutarlo localmente en el ordenador de un músico sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta mediciones de memoria y latencia de inferencia:

| Precisión | Memoria | 400 tokens en RTX A6000 |
|---|---:|---:|
| bf16 | 16,9 GiB | No disponible |
| nf4 (esta variante) | 7,3 GiB | 21 s |
| int8 | 10,4 GiB | 58 s |

## Requisitos de hardware

- VRAM estimada: 7,3 GiB para los pesos en NF4; en la práctica unos 8 GB de memoria gráfica para dejar espacio a una respuesta completa.
- GPU recomendadas: RTX A6000 para las mediciones publicadas; cualquier GPU con 8 GB o más de VRAM para uso en consumo.
- Cabe en GPU de consumo: sí, con aproximadamente 8 GB de VRAM (por ejemplo, gamas con 8 GB o más).
- Opciones de despliegue: `transformers` con `bitsandbytes` (versión 0.50.2 o superior para GPUs AMD en Windows) y `trust_remote_code=True`; requiere GPU. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 21 s para generar 400 tokens en una RTX A6000 con NF4, frente a 58 s en int8; no se publica throughput para bf16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deaftones-8B-bnb-nf4 | 9.052 millones | No disponible | 4 bits NF4 | Apache 2.0 | Hugging Face |
| deaftones-8B (base) | 9.052 millones | No disponible | bf16, int8 | Apache 2.0 | Hugging Face |
| Alternativas especializadas en generación de presets | No disponible | No disponible | No disponible | No disponible | No disponible |

No se conocen en la información proporcionada otros modelos comparables de la misma categoría (generación de presets de sintetizador a partir de texto y audio); la comparación más directa es con su propio modelo base en bf16 e int8, que ocupa 16,9 GiB y 10,4 GiB respectivamente.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: el modelo puede generar parámetros o estructuras de preset plausibles pero incorrectos; los presets deben validarse cargándolos en el sintetizador antes de usarlos en producción.
- Limitaciones de idioma: solo se declara inglés; las descripciones en otros idiomas pueden degradar la calidad de la salida.
- Longitud de contexto: no disponible; conviene no asumir ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no está afiliado, respaldado ni conectado con Xfer Records (Serum), Vital Audio (Vital) ni u-he (Diva), cuyas marcas están registradas.
- Requiere `trust_remote_code=True` y código personalizado, lo que implica ejecutar código del repositorio; conviene auditar el código antes de desplegarlo.
- Dependencia de `bitsandbytes` y de GPU; no hay ruta de inferencia en CPU documentada.
- El formato de salida `.idc` es específico del ecosistema del modelo; su compatibilidad exacta con cada versión de los sintetizadores no está detallada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IDONTCARELETMEIN/deaftones-8B-bnb-nf4
- Modelo base: https://huggingface.co/IDONTCARELETMEIN/deaftones-8B
