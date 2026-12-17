# APERTURESyndicate-OU/ASAI-Reply-Mini

## Resumen

ASAI Reply Mini es un modelo de lenguaje de 113,27 millones de parametros desarrollado por APERTURESyndicate-OU y entrenado desde cero con su propio tokenizador BPE de 32.768 tokens para ingles y ruso. No es un asistente generalista: es un modelo de tareas especializado que cubre cinco funciones concretas dentro de una aplicacion de chat (titulos de conversacion, movimientos de jugador en escenas de rol, primeros movimientos de escena, sugerencias de nuevo chat y preguntas de seguimiento), cada una invocada mediante una etiqueta de tarea propia en el prompt.

Su relevancia radica en la eficiencia y en el enfoque: con 14 capas, anchura 768, atencion con GQA (12 cabezas de consulta y 4 de clave-valor) y embeddings atados, se ejecuta en CPU sin GPU (menos de 1 GB de memoria, 240 tokens/s de generacion en Q8_0 con 8 hilos AVX2) y supera ampliamente a modelos instruct generalistas de tamano similar en estas tareas concretas, segun las metricas publicadas por el autor. Se distribuye bajo licencia Apache 2.0 en safetensors (bf16) y GGUF (bf16 y q8_0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder compatible con Qwen3 (`Qwen3ForCausalLM`): 14 capas, anchura 768, 12 cabezas de consulta / 4 de clave-valor (GQA), SwiGLU 2048, RoPE, RMSNorm, QK-norm, embeddings atados |
| Parametros totales | 113.270.272 (113,27 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | bf16 y Q8_0 (GGUF de 122 MB); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles y ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), GGUF (bf16 y q8_0) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder denso con arquitectura compatible con Qwen3 (`Qwen3ForCausalLM`), lo que permite cargarlo con la clase estandar de Transformers. Consta de 14 capas de anchura 768, atencion con 12 cabezas de consulta y 4 de clave-valor (GQA), capa feed-forward SwiGLU de dimension 2048, RoPE, RMSNorm, QK-norm y embeddings atados entre entrada y salida. El tokenizador es propio, BPE de 32.768 tokens, entrenado para ingles y ruso.

El preentrenamiento se realizo desde cero sobre 8.190 millones de tokens con una composicion aproximada del 55 % en ingles, 40 % en ruso y 5 % en otros diez idiomas, a partir de datasets publicos como FineWeb-Edu, FineWeb-2, FineWeb2-HQ, PG19, Cosmopedia, Wikisource, Wikipedia y WildChat-4.8M. El ajuste fino empleo 268.752 ejemplos de tarea; el checkpoint publicado corresponde a la primera de dos epocas (la segunda sobreajustaba). Todo el entrenamiento se hizo en una unica RTX 3060 de 12 GB. No se menciona en la informacion disponible el uso de RLHF ni DPO.

## Capacidades

- Generacion de texto en ingles y ruso con formato de salida controlado por etiquetas de tarea: `<title>`, `<replies>`, `<first_moves>`, `<welcome>` y `<followups>`.
- Generacion de titulos de conversacion de 3 a 6 palabras a partir del primer mensaje del usuario (hasta 600 caracteres).
- Generacion de tres movimientos de jugador en escenas de rol (decir, hacer, preguntar) a partir de hasta 4 turnos previos de hasta 700 caracteres cada uno.
- Generacion de tres formas de abrir una escena nueva a partir del saludo del personaje.
- Generacion de cuatro sugerencias de nuevo chat a partir de hechos de memoria (hasta 8, de 160 caracteres) y chats recientes con titulo, etiquetas y resumen.
- Generacion de tres mensajes de seguimiento tras una respuesta del asistente, evitando respuestas genericas como "tell me more".
- Decodificacion greedy como modo de referencia; el modelo no esta pensado para generacion creativa abierta ni para razonamiento general.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Titulacion automatica de conversaciones: al recibir el primer mensaje del usuario, el modelo genera un titulo de 3 a 6 palabras en el idioma de la conversacion. Es adecuado porque la tarea es corta, determinista y se evalua con un 94,2 % de cumplimiento de longitud y un 98,4 % de idioma correcto en 500 casos.
- Sugerencias de movimientos en juegos de rol conversacionales: con el historial reciente (hasta 4 turnos) y la premisa de la escena, produce tres opciones de accion para el jugador. Su ventana de 2048 tokens cubre escenas tipicas y su coste en CPU permite generarlas en aproximadamente 0,2 s en escenas cortas y 1 s en escenas de 1.500 tokens.
- Apertura de escenas nuevas: tras el saludo inicial del personaje, genera tres propuestas de primer movimiento para reducir la friccion al empezar una partida o una conversacion de rol.
- Sugerencias de nuevo chat en asistentes: combinando hechos de memoria del usuario y resumenes de chats recientes, propone cuatro prompts de arranque. Es util en aplicaciones con muchos usuarios porque el modelo cabe en menos de 1 GB de memoria y puede ejecutarse en el servidor sin GPU.
- Preguntas de seguimiento tras una respuesta del asistente: genera tres mensajes de continuacion no genericos, con un 99,7 % de cumplimiento de formato y un 98,7 % de no genericidad en 300 casos, lo que lo hace apto para integrarse en la interfaz de chat como sugerencias clicables.
- Despliegue en dispositivos con recursos limitados: al ejecutarse en CPU con llama.cpp (Q8_0, 122 MB), es viable en portatiles, servidores sin GPU o entornos de borde donde no se puede asumir una GPU dedicada.
- Procesamiento por lotes de metadatos de conversacion: para backends que necesitan titular miles de conversaciones historicas o generar resumenes de sugerencias, el throughput de lectura de 1.800 tokens/s en CPU con 8 hilos permite procesar volumenes moderados sin infraestructura especializada.

## Benchmarks y rendimiento

Evaluacion de formato con decodificacion greedy sobre entradas no vistas durante el entrenamiento:

| Tarea | n | Lineas correctas | Idioma correcto | Todas las lineas cortas | Otro |
|---|---|---|---|---|---|
| Movimientos de jugador (`replies`), EN / RU | 185 / 257 | 100 % / 100 % | 100 % / 100 % | 84 % / 95 % | |
| Primeros movimientos, EN / RU | 179 / 265 | 100 % / 100 % | 100 % / 100 % | 91 % / 97 % | |
| Sugerencias de nuevo chat (`welcome`) | 298 | 100 % | 100 % | 100 % | Sin repetir titulo de chat previo: 100 % |
| Seguimientos (`followups`) | 300 | 99,7 % | 99,7 % | 99,7 % | No genericos: 98,7 % |
| Titulos | 500 | — | 98,4 % | 3-6 palabras: 94,2 % | No responde al mensaje: 99,8 % |

Comparativa con modelos instruct generalistas de tamano similar (mismos inputs, greedy; porcentaje de respuestas que pasan todas las comprobaciones de formato):

| Tarea | ASAI Reply Mini (113M) | SmolLM2-135M-Instruct | SmolLM2-360M-Instruct |
|---|---|---|---|
| Titulos, n=300 | 93 % | 23 % | 50 % |
| Seguimientos, n=120 | 99 % | 12 % | 28 % |
| Movimientos de jugador (RU), n=40 | 90 % | 0 % | 10 % |
| Primeros movimientos (RU), n=20 | 90 % | 0 % | 10 % |

El autor advierte que esta comparativa mide el ajuste a la tarea, no la calidad general: SmolLM2 es un asistente general y no escribe en ruso.

Rendimiento del modelo base (antes del ajuste fino, zero-shot): HellaSwag 30,4; ARC-Easy 48,0; PIQA 58,9; XStoryCloze EN 58,0 / RU 51,0.

Velocidad (Q8_0, `llama-bench` de llama.cpp, 8 hilos de CPU con AVX2, sin GPU): 1.800 tokens/s leyendo un prompt de 1.500 tokens y 240 tokens/s escribiendo. Tres movimientos para una escena completa de 1.500 tokens tardan aproximadamente 1 segundo; para una escena corta, unos 0,2 s. El uso de memoria se mantiene por debajo de 1 GB.

## Requisitos de hardware

- VRAM estimada: no requiere GPU. En CPU, el uso de memoria es inferior a 1 GB con Q8_0 (122 MB de pesos mas estado de inferencia).
- GPU recomendadas: no aplica para inferencia; el entrenamiento se realizo en una RTX 3060 de 12 GB.
- Cabe en cualquier GPU de consumo, aunque no es necesario; tambien es viable en CPU de escritorio, portatiles y entornos de borde.
- Opciones de despliegue: `transformers` (safetensors bf16), llama.cpp (`llama-server` con GGUF), y la etiqueta `text-generation-inference`/`endpoints_compatible` del Hub sugiere compatibilidad con TGI y endpoints gestionados. No se documenta soporte especifico de vLLM u Ollama.
- Latencia y throughput: 1.800 tokens/s de prefill y 240 tokens/s de generacion en CPU con 8 hilos AVX2 y Q8_0; aproximadamente 0,2 s por respuesta en escenas cortas y 1 s en escenas de 1.500 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Enfoque |
|---|---|---|---|---|---|
| ASAI Reply Mini | 113,27 M | 2048 | Apache 2.0 | EN, RU | Modelo de tareas de chat (5 tareas con etiquetas) |
| SmolLM2-135M-Instruct | 135 M | 2048 | Apache 2.0 | EN (principalmente) | Asistente general instruct |
| SmolLM2-360M-Instruct | 360 M | 2048 | Apache 2.0 | EN (principalmente) | Asistente general instruct |
| Qwen3 (variantes pequenas) | No disponible en la informacion | No disponible | Apache 2.0 (segun la arquitectura compatible) | Multilingue | Asistente general con modo de razonamiento |

En las tareas especificas de ASAI Reply Mini, el modelo supera a SmolLM2-135M-Instruct y SmolLM2-360M-Instruct en cumplimiento de formato e idioma ruso, aunque el autor subraya que la comparacion no evalua capacidad general. Frente a modelos generalistas, la ventaja es de especializacion y coste computacional, no de conocimiento o razonamiento.

## Limitaciones y advertencias

- Es un modelo de tareas, no un asistente general: no debe usarse para conversacion abierta, razonamiento complejo, matematicas ni generacion de codigo.
- El ajuste de seguridad esta incompleto: la edicion publica se entreno con 1.259 escenas de riesgo verificadas, frente a las 5.000 adicionales previstas para la edicion interna. El autor indica que existen escenas de riesgo en las que el modelo aun produce sugerencias inseguras y recomienda anadir barreras de proteccion si se expone a personas.
- Solo soporta ingles y ruso; no hay soporte documentado de otros idiomas.
- Ventana de contexto limitada a 2048 tokens; los prompts de escena deben respetar los limites indicados (hasta 4 turnos de 700 caracteres, primer mensaje de 600 caracteres, etc.).
- La decodificacion de referencia es greedy; no se han publicado evaluaciones sistematicas con muestreo.
- No se documenta soporte de tool calling, agentes ni multimodalidad.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones adicionales, pero el estado incompleto del ajuste de seguridad traslada al integrador la responsabilidad de moderar las salidas.
- El checkpoint publicado corresponde a la primera de dos epocas de ajuste fino (la segunda sobreajustaba), lo que puede implicar margen de mejora no aprovechado.

## Enlaces

- Hugging Face: https://huggingface.co/APERTURESyndicate-OU/ASAI-Reply-Mini
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos.
