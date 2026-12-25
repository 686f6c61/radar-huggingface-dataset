# mesutfelat/Kervan-Bilge-9B-Instruct-MLX-6bit

## Resumen

Kervan-Bilge-9B-Instruct-MLX-6bit es la version cuantizada a 6 bits en formato MLX del modelo Kervan-Bilge-9B-Instruct, un modelo de chat e instrucciones orientado primero al turco (con ingles como segundo idioma) desarrollado por la comunidad a partir de Bilge-9B-base, obra de TÜBİTAK BİLGEM. El modelo resuelve el caso de uso de conversacion asistida en turco con soporte opcional de modo de razonamiento ("thinking") y de llamada a herramientas, empaquetado especificamente para ejecutarse en Macs con silicio de Apple mediante la libreria mlx-lm.

La relevancia actual reside en que permite ejecutar un modelo de 9B parametros con calidad cercana al original en un portatil Apple sin GPU dedicada: el repositorio ocupa 7,3 GB, frente a los 18,1 GB del modelo original en 16 bits. El autor recomienda esta variante de 6 bits por ser practicamente sin perdidas (99,1 % de coincidencia en el siguiente token mas probable respecto al original) frente a la de 4 bits, que degrada mas la precision en llamadas a herramientas y conocimiento.

Se trata de un modelo independiente de la comunidad: no es una publicacion oficial de Bilge ni ha sido aprobado, probado ni certificado por TÜBİTAK o TÜBİTAK BİLGEM. La model card advierte explicitamente de defectos conocidos: repeticiones, errores en llamadas a herramientas, confusiones sobre su propio origen y consejos potencialmente inseguros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3 (tag `qwen3`); detalles de capas y atencion no disponibles |
| Parametros totales | 9B segun el nombre del modelo; recuento no verificado |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits en grupos de 64; capas de normalizacion en bf16; existen variantes MLX de 8 y 4 bits y versiones GGUF |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | `bilge-community-1.0` (TÜBİTAK Bilge Community License, basada en Apache 2.0 con terminos adicionales) |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`); tamano del repo 7,3 GB |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen3 y sigue una arquitectura transformer densa de aproximadamente 9.000 millones de parametros. Esta version concreta no reentrena ni afina el modelo: aplica una cuantizacion a 6 bits en grupos de 64 mediante `mlx_lm.convert`, manteniendo las capas de normalizacion en bf16. Tambien repite el valor de `rope_theta` en el nivel superior de `config.json` (sin cambiar su valor) para que mlx-lm 0.31.1 lo localice, y anade en `tokenizer_config.json` el nombre del formato de llamada a herramientas para que `mlx_lm.server` devuelva `tool_calls`. El tokenizador y la plantilla de chat son los originales: el autor verifico que 1.208 textos en turco producen los mismos tokens y que 83 conversaciones (con y sin herramientas y modo thinking) generan el mismo prompt.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. El modelo original incorpora un modo de razonamiento opcional, desactivado por defecto, que se activa con `enable_thinking=True` en la plantilla de chat; en mlx-lm 0.31.1 el razonamiento se devuelve dentro del texto de la respuesta entre etiquetas think, no en un campo separado.

## Capacidades

- Generacion de texto conversacional en turco e ingles, con formato de chat instructivo.
- Modo de razonamiento opcional ("thinking"), desactivado por defecto y activable via plantilla de chat.
- Llamada a herramientas / function calling: `mlx_lm.server` expone una API compatible con OpenAI y devuelve las llamadas en `tool_calls` cuando se envian herramientas.
- Capacidad de seguir instrucciones y responder preguntas de conocimiento (evaluada por el autor con 200 preguntas de conocimiento y 90 de chat sobre el modelo original).
- Razonamiento matematico basico (37/60 en la variante de 4 bits frente a 35/60 del original, como referencia de daño por cuantizacion).
- Plantilla de sistema por defecto que declara el nombre y el origen del modelo si el usuario no proporciona mensaje de sistema.
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Asistente conversacional en turco para Mac: ejecucion local con `mlx_lm.chat` en un equipo Apple silicon, adecuado para desarrollar prototipos de chat en turco sin depender de la nube.
- Integracion con herramientas mediante API local: levantar `mlx_lm.server` y consumir el endpoint compatible con OpenAI desde una aplicacion, validando cada `tool_calls` antes de ejecutarlo.
- Automatizacion de tareas internas con funcion calling en turco: el modelo puede proponer llamadas a funciones (consultas, calculos, envio de mensajes) en un flujo de agente de un solo paso, con la advertencia de revisar las llamadas por sus errores documentados.
- Evaluacion y prototipado de pipelines de IA en local: util para investigadores que necesitan un modelo turco-first de 9B sin conexion, con la ventaja de reproducir casi exactamente (99,1 %) el siguiente token del modelo original.
- Generacion de respuestas de chat en ingles y turco para entornos educativos o de demostracion, con el modo de razonamiento activado para preguntas que requieran pasos intermedios.
- Despliegue en entornos con memoria limitada: la reduccion de 18,1 GB a 7,3 GB permite probar flujos conversacionales completos en portatiles de 16 GB de memoria unificada dejando 1-2 GB libres para el contexto.
- Comparativa de cuantizacion: servir como referencia para medir el impacto de 4, 6 y 8 bits en calidad de tool calling y conocimiento en un modelo turco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica comprobaciones internas de fidelidad de la cuantizacion, no benchmarks comparativos:

| Metrica | Original | MLX 8-bit | MLX 6-bit | MLX 4-bit |
|---|---:|---:|---:|---:|
| Tamano | 18,1 GB | 9,6 GB | 7,3 GB | 5,4 GB |
| Mismo siguiente token que el original | - | 99,9 % | 99,1 % | 97,0 % |
| Solicitudes de herramienta correctas | 130/160 | 125/160 | 127/160 | 117/160 |
| Conocimiento | 115/200 | 113/200 | 115/200 | 106/200 |
| Chat | 54/90 | 53/90 | 54/90 | 55/90 |
| Matematicas | 35/60 | no disponible | no disponible | 37/60 |
| Instrucciones | 34/60 | no disponible | no disponible | 35/60 |

Notas del autor: la metrica "mismo siguiente token" se calculo sobre 18.432 tokens de preguntas y respuestas en turco, con el original en precision de 32 bits (en 16 bits alcanza el 100,0 %). Las demas columnas corresponden a preguntas ya resueltas correctamente por el original, con respuestas greedy y modo thinking desactivado. El autor lo describe como pequeñas comprobaciones de dano, no como benchmarks. La comparacion publicada frente a Defne se realizo sobre los pesos originales, no sobre estas versiones.

## Requisitos de hardware

- VRAM/memoria unificada: el repo ocupa 7,3 GB en disco; el autor recomienda dejar 1-2 GB adicionales de memoria para el contexto.
- Dispositivo objetivo: Macs con silicio de Apple (la libreria mlx solo funciona en esta plataforma). No hay estimaciones para GPU NVIDIA o AMD.
- GPU recomendadas: no aplica; el modelo esta empaquetado para MLX en Apple silicon. No se dispone de datos especificos de chip Minimo (M1, M2, M3, M4) en la informacion proporcionada.
- Cabe en portatil Apple con 16 GB de memoria unificada dejando margen para el contexto; el modelo original de 18,1 GB no cabria.
- Opciones de despliegue: `mlx_lm.chat` (CLI), `mlx_lm.server` (API compatible con OpenAI), `mlx_lm.load`/`generate` en Python. Probado con mlx 0.31.1 y mlx-lm 0.31.1. LM Studio no fue probado. Para plataformas no Apple existen versiones GGUF y el paquete `ollama run mfelat/kervan`.
- Latencia y throughput: no disponibles.
- Ajustes de muestreo recomendados: temperature 0,6 y top_p 0,9, con limite de tokens (`max_tokens`) porque el modelo a veces se repite.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento interno | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kervan-Bilge-9B-Instruct-MLX-6bit | 7,3 GB | no disponible | 127/160 tools, 115/200 conocimiento, 54/90 chat | bilge-community-1.0 | MLX (Hugging Face) |
| Kervan-Bilge-9B-Instruct-MLX-8bit | 9,6 GB | no disponible | 125/160 tools, 113/200 conocimiento, 53/90 chat | bilge-community-1.0 | MLX (Hugging Face) |
| Kervan-Bilge-9B-Instruct-MLX-4bit | 5,4 GB | no disponible | 117/160 tools, 106/200 conocimiento, 55/90 chat | bilge-community-1.0 | MLX (Hugging Face) |
| Kervan-Bilge-9B-Instruct original | 18,1 GB | no disponible | 130/160 tools, 115/200 conocimiento, 54/90 chat | bilge-community-1.0 | Pesos originales |
| Defne | no disponible | no disponible | comparacion publicada con el original, cifras no disponibles | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo se repite a veces; el autor recomienda fijar siempre un limite de tokens y usar temperature 0,6 y top_p 0,9.
- Comete errores en llamadas a herramientas: hay que comprobar cada `tool_calls` antes de ejecutarlo.
- Puede equivocarse sobre su propio origen y dar consejos inseguros; la plantilla por defecto anade un mensaje de sistema que declara nombre y procedencia.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: si, el autor lo senala explicitamente.
- Idiomas: solo turco e ingles; no hay informacion sobre otros idiomas.
- Longitud de contexto: no disponible.
- Licencia: `bilge-community-1.0` incorpora Apache 2.0 con terminos adicionales y contiene condiciones de uso aceptable (Acceptable Use) que se aplican al modelo y a sus salidas. Debe revisarse antes de uso comercial.
- No es una publicacion oficial de Bilge: no ha sido aprobada, probada, certificada ni respaldada por TÜBİTAK o TÜBİTAK BİLGEM.
- Requiere macOS con Apple silicon para la version MLX; LM Studio no ha sido probado.
- En mlx-lm 0.31.1, con thinking activado el razonamiento queda dentro del texto de la respuesta entre etiquetas think, no en un campo separado.
- El recuento de parametros no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mesutfelat/Kervan-Bilge-9B-Instruct-MLX-6bit
- Modelo base: https://huggingface.co/mesutfelat/Kervan-Bilge-9B-Instruct
- Variante MLX 8-bit: https://huggingface.co/mesutfelat/Kervan-Bilge-9B-Instruct-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/mesutfelat/Kervan-Bilge-9B-Instruct-MLX-4bit
- Version GGUF: https://huggingface.co/mesutfelat/Kervan-Bilge-9B-Instruct-GGUF
- Ollama: `ollama run mfelat/kervan`
- Licencia Bilge: https://bilge.gov.tr/license
