# litert-community/K2-Horizon-7B

## Resumen

K2-Horizon-7B en formato LiteRT-LM es una cuantizacion del checkpoint IFM/K2-Horizon-7B preparada por la comunidad litert-community para su ejecucion con LiteRT-LM de Google AI Edge. Se distribuye como un unico archivo `.litertlm` de 6.659.506.176 bytes (6,66 GB) con pesos en int4 e int8, disenado para correr en la GPU de un Mac con Apple silicon (via WebGPU sobre Metal) o en la CPU de un equipo Linux x86-64.

El modelo base tiene 7.000 millones de parametros aproximadamente (el nombre del checkpoint lo indica, aunque no se detallan parametros exactos) y su contexto original es de 524.288 tokens. Sin embargo, el archivo LiteRT-LM empaquetado limita la ventana a 4.096 tokens compartidos entre entrada y respuesta, lo que supone una reduccion drastica respecto al modelo original.

Su rasgo distintivo es el modo de razonamiento previo a la respuesta: el modelo emite una cadena de pensamiento en un canal separado antes de contestar, estilo modelo de razonamiento. La licencia es Apache 2.0 y solo declara soporte de ingles. No admite tool calling ni function calling y no se ha probado en telefonos ni en Windows.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura exacta no detallada en la model card; checkpoint base IFM/K2-Horizon-7B) |
| Parametros totales | 7B (segun el nombre del checkpoint; cifra exacta no disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens en este archivo; 524.288 tokens en el checkpoint original |
| Tipos de cuantizacion | int4 e int8 (pesos empaquetados en el archivo .litertlm) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`, archivo unico de 6.659.506.176 bytes; sha256 `5f3d424d79a2f8f7107a1646aa6f911ab530d3f1aba4e42733765b4548e46d6a`) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del checkpoint base IFM/K2-Horizon-7B mas alla de que es un modelo de generacion de texto de 7B con modo de razonamiento previo a la respuesta y una ventana original de 524.288 tokens. No se detallan el numero de tokens de entrenamiento, la composicion del corpus, ni si se aplico RLHF, DPO u otra tecnica de alineamiento.

El rasgo tecnico destacable es el mecanismo de pensamiento en canal separado: LiteRT-LM entrega el razonamiento del modelo por un canal distinto del texto de respuesta, y la opcion `filter_channel_content_from_kv_cache` (activada por defecto en LiteRT-LM 0.21.0) intenta descartar los pensamientos de la cache KV. No obstante, la plantilla de chat incluida en el archivo vuelve a escribir el pensamiento en el contexto, de modo que los pensamientos de turnos anteriores siguen consumiendo parte de los 4.096 tokens disponibles. El archivo fue validado en la GPU de un Apple M4 Max con macOS 27.0 (LiteRT-LM 0.20.1 y 0.21.0) y en CPU Linux x86-64.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento: el modelo piensa antes de responder y expone esa cadena de pensamiento en un canal separado.
- Razonamiento aritmetico y de sentido comun de nivel conversacional; en la prueba publicada resolvio correctamente un problema de intervalos horarios.
- Generacion de explicaciones paso a paso detras de la respuesta cuando se solicita.
- Conversaciones multi-turno con limite practico de 4.096 tokens entre entrada, pensamiento y respuesta.
- Ejecucion local en GPU integrada de Apple silicon (WebGPU/Metal) y en CPU x86-64, sin dependencia de la nube.
- Sin soporte de tool calling ni function calling: la plantilla de chat del archivo rechaza herramientas.
- Sin capacidades declaradas de vision, audio ni otros modalidades.

## Casos de uso

- Razonamiento aritmetico y logico en local: el modelo resuelve problemas de varios pasos con decodificacion greedy y muestra el calculo, como en el ejemplo de duracion de un trayecto (9:40 a 13:15). Resulta adecuado para prototipos de asistencia sin conexion en un Mac.
- Evaluacion rapida de modelos de razonamiento en portatiles: al caber en un archivo unico de 6,66 GB y ejecutarse sobre Metal, permite medir la calidad de un modelo de razonamiento en Apple silicon sin montar infraestructura GPU.
- Generacion de explicaciones didacticas: el canal de pensamiento separado permite inspeccionar el razonamiento del modelo con `--show-thought`, util para depurar prompts o auditar respuestas.
- Asistentes de escritorio con privacidad: al correr en local en Linux x86-64 o en un Mac, evita enviar preguntas a servicios externos, apropiado para borradores y consultas de corta duracion.
- Prototipado de agentes con razonamiento acotado: aunque no admite herramientas, el modo de pensamiento sirve para generar borradores de planes que luego se ejecutan con codigo externo.
- Evaluacion comparativa de cuantizacion: la model card reporta la precision frente al checkpoint original, por lo que el archivo sirve como referencia para medir la perdida de calidad de un pipeline int4/int8.
- No es adecuado para respuestas largas con muchos datos factuales (ver limitaciones), ni para tareas que requieran herramientas o ventanas superiores a 4.096 tokens.

## Benchmarks y rendimiento

| Benchmark | Version cuantizada | Referencia | Notas |
|---|---|---|---|
| GSM8K (primeras 100 preguntas, decodificacion greedy, esfuerzo bajo) | 96/100 (Apple M4 Max GPU, LiteRT-LM 0.20.1 y 0.21.0) | 93/100 (checkpoint original en float32, Transformers en CPU) | Sin diferencia significativa segun test del signo bilateral exacto (p = 0,25) |
| GSM8K (primeras 100 preguntas) | 93/100 (Linux x86-64 CPU, LiteRT-LM 0.20.1) | 93/100 (original en float32) | Sin diferencia significativa (p = 1) |
| WikiText-2, perplejidad | Medida en Transformers (float32, CPU) sobre 32 ventanas de 512 tokens con los pesos de este archivo des-cuantizados | Valor numerico no disponible en el texto proporcionado | La model card no muestra la cifra final |

Con 100 preguntas no se puede descartar una perdida pequena de precision frente al checkpoint original. No hay resultados publicados para MMLU, HumanEval ni otros benchmarks.

## Requisitos de hardware

- VRAM/tamano en disco: el archivo pesa 6,66 GB; en LiteRT-LM 0.20.1 el proceso consumio mas memoria que el tamano del archivo en ambas maquinas probadas. No se probo en equipos con 16 GB de memoria o menos.
- GPU recomendadas: Apple silicon (validado en Apple M4 Max con macOS 27.0 usando WebGPU/Metal). No se ha probado en NVIDIA, AMD ni GPU bajo Linux.
- Cabe en GPU de consumo: si, en GPU integrada de Apple silicon de alta gama; no hay datos para GPUs NVIDIA RTX.
- CPU: validado en Linux x86-64 con LiteRT-LM 0.20.1 y 0.21.0. No probado en CPU de Mac ni en Windows.
- Moviles: no probado; el archivo (6,66 GB) supera el mayor archivo que han ejecutado en sus telefonos Android de pruebas y no se ha probado en iPhone.
- Despliegue: LiteRT-LM 0.20.1 o 0.21.0 (requiere Python 3.11 o superior; validado con Python 3.12 y 3.14). El modelo se descarga con `hf download litert-community/K2-Horizon-7B K2-Horizon-7B.litertlm`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Ejecucion local |
|---|---|---|---|---|---|
| K2-Horizon-7B (LiteRT-LM, este archivo) | 7B | 4.096 tokens (original 524.288) | `.litertlm` int4/int8 | Apache 2.0 | Apple silicon GPU y CPU Linux x86-64 |
| IFM/K2-Horizon-7B (checkpoint original) | 7B | 524.288 tokens | No disponible en la informacion | Apache 2.0 (segun metadatos del base model) | No disponible |
| Otros modelos de 7B con razonamiento | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de terceros para establecer comparaciones cuantitativas con modelos equivalentes.

## Limitaciones y advertencias

- Ventana efectiva reducida: el archivo limita a 4.096 tokens entre entrada, pensamiento y respuesta. Un prompt de 7.514 tokens fallo con `RESOURCE_EXHAUSTED`. Tras ese error conviene abrir una conversacion nueva.
- Pensamiento largo: el pensamiento consume parte de `max_output_tokens` (2.048 en el script de ejemplo, dentro de los 4.096 tokens del archivo), mientras que la tarjeta del modelo original pide al menos 32.768 tokens de salida para no truncar el razonamiento.
- Persistencia del pensamiento en el contexto: en chats multi-turno los pensamientos previos siguen ocupando tokens; la opcion `filter_channel_content_from_kv_cache` de LiteRT-LM 0.21.0 no lo evita porque la plantilla de chat los reescribe.
- Alucinaciones factuales: en una respuesta de 3.207 caracteres sobre puentes colgantes se detectaron datos erroneos, presentes tambien en el checkpoint original; hay que verificar hechos en respuestas largas.
- Sin tool calling: la plantilla de chat rechaza herramientas, lo que impide function calling y agentes basados en API.
- Idiomas: solo ingles declarado; el rendimiento en castellano no esta documentado.
- Cobertura de plataformas: no probado en CPU de Mac, Windows, GPU Linux ni moviles.
- Memoria: el proceso supero el tamano del archivo (6,66 GB) en LiteRT-LM 0.20.1; no se valido en maquinas de 16 GB o menos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del checkpoint base IFM/K2-Horizon-7B, no detallada aqui.
- Tamano de muestra en evaluacion: 100 preguntas de GSM8K; la significancia estadistica no permite descartar perdidas menores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/K2-Horizon-7B
- Checkpoint base: https://huggingface.co/IFM/K2-Horizon-7B
- LiteRT-LM (repo oficial): https://github.com/google-ai-edge/LiteRT-LM
