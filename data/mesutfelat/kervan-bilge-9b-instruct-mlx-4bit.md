# mesutfelat/Kervan-Bilge-9B-Instruct-MLX-4bit

## Resumen

Kervan-Bilge-9B-Instruct-MLX-4bit es una cuantizacion de 4 bits en formato MLX de Kervan-Bilge-9B-Instruct, un modelo de chat orientado al turco con capacidad opcional de razonamiento y llamada a herramientas. Lo publica el usuario de Hugging Face mesutfelat como modelo comunitario independiente derivado del modelo base de TUBITAK BILGEM, y esta pensado para ejecutarse en Macs con Apple silicon mediante la libreria mlx-lm. El repo ocupa 5,4 GB, la licencia es bilge-community-1.0 y los idiomas declarados son turco (tr) e ingles (en).

El problema que resuelve es la ejecucion local de un modelo de 9B parametros con buen soporte de turco en hardware de Apple, donde las opciones de cuantizacion tradicionales (GGUF para llama.cpp) o los formatos de GPU no son la via natural. La model card del autor compara esta version de 4 bits con las de 8 y 6 bits del mismo linaje y muestra una perdida medible de calidad en preguntas de conocimiento y en llamadas a herramientas, por lo que la propia tarjeta recomienda la variante de 6 bits cuando el espacio en disco lo permite.

Es relevante ahora como ejemplo de ecosistema de cuantizacion especializada por plataforma: ajustes de precision por capa (pesos a 4 bits, cabeza de salida a 8 bits y capas de normalizacion en bf16), compatibilidad con el servidor OpenAI-style de mlx-lm y un tokenizador y plantilla de chat copiados sin cambios del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (segun tag del repo); detalles de capas no disponibles |
| Parametros totales | 9B segun el nombre del modelo; recuento no verificado |
| Parametros activos | No aplica (no se indica arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits en MLX; pesos a 4 bits con cabeza de salida a 8 bits en grupos de 64; capas de normalizacion en bf16 |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (otros terminos; incorpora Apache 2.0 con condiciones adicionales) |
| Formato de pesos | MLX safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base mas alla de la etiqueta qwen3 del repositorio y de los datos de configuracion que afectan a la conversion. La cuantizacion se realizo con mlx_lm.convert: los pesos se almacenan a 4 bits, la cabeza de salida se mantiene a 8 bits en grupos de 64 (lo que anade unos 0,3 GB) y las capas de normalizacion permanecen en bf16. El parametro rope_theta se duplica en el nivel superior de config.json para que mlx-lm 0.31.1 lo encuentre, sin cambiar su valor. tokenizer_config.json declara el formato de llamada a herramientas para que mlx_lm.server devuelva tool_calls.

El tokenizador y la plantilla de chat son los archivos originales: segun el autor, 1.208 textos en turco producen los mismos tokens y 83 conversaciones, con y sin herramientas y razonamiento, generan el mismo prompt. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en turco e ingles.
- Modo de razonamiento opcional, desactivado por defecto; se activa con enable_thinking=True en la plantilla de chat.
- Llamada a herramientas (tool calling) mediante el formato declarado en tokenizer_config.json, con devolucion en el campo tool_calls cuando se usa mlx_lm.server.
- Uso como agente con pasos encadenados mediante el ciclo de solicitudes de herramientas del servidor.
- Ajuste de muestreo recomendado por el autor: temperature 0.6 y top_p 0.9, con limite explicito de tokens.
- Prompt de sistema predeterminado que declara el nombre y el origen del modelo si el usuario no aporta uno.
- Matematicas e instrucciones basicas: en las comprobaciones publicadas, la version de 4 bits responde correctamente 37 de 60 preguntas de matematicas y 35 de 60 de instrucciones.

## Casos de uso

- Asistente conversacional local en turco para desarrollo en Mac con Apple silicon: se puede lanzar con mlx_lm.chat y funciona sin GPU dedicada, aprovechando el chip unificado del mac.
- Agentes con llamadas a herramientas en entornos de escritorio: mlx_lm.server expone una API estilo OpenAI e interpreta el campo tools, por lo que se puede integrar en un cliente compatible que compruebe cada llamada antes de ejecutarla.
- Prototipado de aplicaciones bilingues turco-ingles: el modelo declara ambos idiomas y la plantilla de chat original se conserva intacta, lo que facilita sustituir el modelo original por esta version cuantizada sin cambiar los prompts.
- Procesamiento por lotes en portatiles con memoria limitada: el repo de 5,4 GB permite cargar el modelo dejando 1 o 2 GB libres para el contexto segun el autor.
- Evaluacion y depuracion de pipelines de tool calling: al ser una version de 4 bits con perdida conocida (117 de 160 aciertos frente a 130 del original), sirve para probar robustez de los validadores de argumentos antes de pasar a la version de 6 u 8 bits.
- Generacion de respuestas en modo razonamiento sobre consultas tecnicas en turco: activando enable_thinking=True se obtiene texto de razonamiento integrado en la respuesta, aunque mlx-lm 0.31.1 no lo separa en un campo distinto.
- Despliegue offline en entornos sin conectividad y con requisitos de soberania de datos sobre texto en turco, siempre que se acepten los terminos de uso aceptable de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card aporta comprobaciones propias de fidelidad frente al modelo original, que el autor califica explicitamente como verificaciones pequenas y no como benchmarks:

| Metricas de fidelidad | 8 bits | 6 bits | 4 bits | Original |
|---|---|---|---|---|
| Tamano | 9,6 GB | 7,3 GB | 5,4 GB | 18,1 GB |
| Mismo siguiente token que el original | 99,9% | 99,1% | 97,0% | 100,0% en 16 bits |
| Peticiones de herramienta | 125/160 | 127/160 | 117/160 | 130/160 |
| Conocimiento | 113/200 | 115/200 | 106/200 | 115/200 |
| Chat | 53/90 | 54/90 | 55/90 | 54/90 |
| Matematicas | No disponible | No disponible | 37/60 | 35/60 |
| Instrucciones | No disponible | No disponible | 35/60 | 34/60 |

La metrica de mismo siguiente token se evaluo sobre 18.432 tokens de preguntas y respuestas en turco, con el original calculado en precision de 32 bits; a su propia precision de 16 bits llega al 100,0 %. La comparacion publicada con Defne se realizo sobre los pesos originales, no sobre estas versiones cuantizadas.

## Requisitos de hardware

- Huella en disco: 5,4 GB para los pesos de este repositorio.
- Memoria: el autor recomienda reservar 1 o 2 GB adicionales para el contexto; la memoria unificada debe cubrir los pesos mas ese margen.
- Plataforma: Macs con Apple silicon; la libreria declarada es mlx y el autor indica que tuesta con mlx 0.31.1 y mlx-lm 0.31.1.
- Equivalente en cuantizacion: existe una version GGUF para equipos que no sean Mac y una imagen Ollama (ollama run mfelat/kervan).
- GPU dedicadas: no aplicable a este formato; no hay VRAM estimada ni soporte declarado en esta ficha para CUDA.
- Opciones de despliegue: mlx_lm.chat como CLI, la API Python de mlx_lm y mlx_lm.server para una API compatible con OpenAI.
- Latencia y throughput: no disponibles.
- Otros entornos: LM Studio no fue probado segun la model card.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Mismo siguiente token | Herramientas | Conocimiento | Licencia |
|---|---|---|---|---|---|---|
| Kervan-Bilge-9B-Instruct-MLX-4bit | MLX 4 bits | 5,4 GB | 97,0% | 117/160 | 106/200 | bilge-community-1.0 |
| Kervan-Bilge-9B-Instruct-MLX-6bit | MLX 6 bits | 7,3 GB | 99,1% | 127/160 | 115/200 | bilge-community-1.0 |
| Kervan-Bilge-9B-Instruct-MLX-8bit | MLX 8 bits | 9,6 GB | 99,9% | 125/160 | 113/200 | bilge-community-1.0 |
| Kervan-Bilge-9B-Instruct (original) | 16 bits | 18,1 GB | 100,0% | 130/160 | 115/200 | bilge-community-1.0 |

Comparativas adicionales: no disponibles. La model card menciona una comparacion con Defne ejecutada sobre los pesos originales, pero los resultados no se incluyen en la informacion proporcionada.

## Limitaciones y advertencias

- La version de 4 bits pierde calidad respecto a la de 6 y 8 bits en llamadas a herramientas (117 frente a 127 y 125) y en conocimiento (106 frente a 115 y 113); el autor recomienda la variante de 6 bits para uso general.
- El modelo se repite en ocasiones, por lo que conviene fijar un limite de tokens en cada generacion.
- Comete errores en llamadas a herramientas: la model card advierte de comprobar cada llamada antes de ejecutarla.
- Puede equivocarse al describir su propio origen y puede dar consejos inseguros, segun las notas de seguridad del autor.
- Limitacion idiomatica: solo se declaran turco e ingles; no hay datos sobre rendimiento en castellano.
- Licencia: bilge-community-1.0 incorpora Apache 2.0 con terminos adicionales y condiciones de uso aceptable que se aplican tanto al modelo como a sus salidas; hay que revisar LICENSE, NOTICE y TRADEMARK.md antes de usarlo comercialmente.
- No es una version oficial de Bilge: no ha sido aprobada, probada, certificada ni respaldada por TUBITAK ni por TUBITAK BILGEM.
- Con el razonamiento activado en mlx-lm 0.31.1, el texto de razonamiento queda dentro de la respuesta en lugar de en un campo aparte, lo que exige postprocesarlo si se integra en una app.
- El repro presenta etiquetas think en la plantilla de chat; el texto de razonamiento se emite cuando enable_thinking=True.
- Formato especifico de Apple silicon: para x86, CUDA u otros entornos hay que recurrir a las versiones GGUF u Ollama, que no se han evaluado en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mesutfelat/Kervan-Bilge-9B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/mesutfelat/Kervan-Bilge-9B-Instruct
- Version MLX de 8 bits: https://huggingface.co/mesutfelat/Kervan-Bilge-9B-Instruct-MLX-8bit
- Version MLX de 6 bits: https://huggingface.co/mesutfelat/Kervan-Bilge-9B-Instruct-MLX-6bit
- Version GGUF: https://huggingface.co/mesutfelat/Kervan-Bilge-9B-Instruct-GGUF
- Ollama: `ollama run mfelat/kervan`
- Licencia Bilge: https://bilge.gov.tr/license
