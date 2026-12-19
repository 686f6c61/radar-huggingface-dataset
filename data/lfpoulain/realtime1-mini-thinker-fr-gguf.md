# lfpoulain/Realtime1-Mini-Thinker-FR-GGUF

## Resumen

Realtime1-Mini-Thinker-FR-GGUF es una version cuantizada y adaptada al frances del modelo multimodal de audio a texto Realtime1-Mini-Thinker de Fish Audio, publicada por el desarrollador independiente lfpoulain (Les Freres Poulain) para su uso en asistentes de voz locales. El modelo recibe audio directamente (voz) y produce texto o llamadas a herramientas (tool calling) en una sola etapa, eliminando la cadena clasica de transcripcion + LLM + sintesis. Esta pensado para ejecutarse integramente en local con llama.cpp, sin dependencia de la nube.

La relevancia de esta ficha radica en que reduce el tamano del modelo original (20,6 GB en su version comprimida de referencia) a 10,3 GB (variante E192) y 7,5 GB (variantes E128), mediante poda de expertos y cuantizacion calibrada con datos en frances. El modelo base es un transformer MoE (mixture of experts) con 26.187.756.160 parametros totales segun los metadatos del Hub, ventana de contexto de 16.384 tokens y licencia fish-audio-community-license-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con encoder de audio; 40 capas, 256 expertos por capa |
| Parametros totales | 26.187.756.160 (metadatos del Hub); tras poda de expertos, el tamano en disco es de 10,3 GB (E192) o 7,5 GB (E128) en cuantizacion IQ2_S |
| Parametros activos | 8 expertos activos por token en E192 y E128 estandar; 6 expertos activos por token en la variante E128-K6 |
| Longitud de contexto | 16.384 tokens (segun la model card, con el encoder de audio cargado) |
| Tipos de cuantizacion | IQ2_S para los expertos (aproximadamente 2,5 bits por peso), IQ3_XXS para `ffn_down_exps`, Q8_0 para atencion, experto compartido y salida; encoder de audio en Q8_0 |
| Idiomas soportados | Frances (fr) |
| Licencia | fish-audio-community-license-1.1 (licencia "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Fish Audio con 256 expertos por capa y 40 capas, que activa 8 expertos por token en el modelo original. La variante publicada por lfpoulain aplica tres transformaciones sobre la version BF16 publicada por ggml-org: (1) cuantizacion calibrada con una matriz de importancia generada a partir de aproximadamente 93.000 tokens de conversaciones de asistente vocal en frances, con 21 herramientas de Cornelius (luces, termostatos, alarmas, recordatorios, meteo, autobuses, memoria, busqueda web, camara, imagenes, reproductor de audio, etc.), correcciones, seguimientos, calculos y cultura general; (2) reduccion del vocabulario eliminando 105.176 tokens de escrituras no latinas (chino, japones, coreano, cirilico, arabe, griego, thai), un -42 % del vocabulario, manteniendo los tokens especiales y los 256 bytes base; (3) poda de expertos: en cada una de las 40 capas se eliminan expertos para reducir el tamano (el texto de la model card se corta en este punto, por lo que no se detalla el numero exacto de expertos eliminados en E192 y E128).

El modelo procesa audio de entrada directamente mediante un encoder de audio (archivo `mmproj-Realtime1-Mini-Thinker-Q8_0.gguf`, 0,7 GB) y genera texto o llamadas a herramientas. Segun los datos de la model card, en pruebas con Cornelius el modelo responde entre 0,1 y 0,4 segundos despues de que el usuario termina una frase. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset original ni si se aplico RLHF o DPO.

## Capacidades

- Entrada de audio directa (speech-to-text con comprension semantica) y salida de texto o llamadas a herramientas.
- Tool calling / function calling: la model card menciona que el modelo llama correctamente a las herramientas de Cornelius (21 herramientas en el conjunto de calibracion).
- Razonamiento multi-paso orientado a agentes: el modelo esta etiquetado como `voice-assistant` y `tool-calling`, y el nombre "Thinker" sugiere capacidad de razonamiento (no se detalla el mecanismo en la informacion disponible).
- Conversacion multi-turno en frances.
- Capacidades multilingues: limitadas al frances en esta version (el vocabulario no latino fue eliminado).
- Capacidad de respuesta en tiempo real: latencia de 0,1 a 0,4 s tras el fin de frase segun la model card.
- No se mencionan capacidades de vision, generacion de audio (TTS) ni otros modos.

## Casos de uso

- Asistente de voz local para el hogar: el modelo recibe directamente la voz del usuario y devuelve texto o llamadas a herramientas para controlar dispositivos (luces, termostatos, alarmas) sin pasar por la nube, gracias a su pipeline audio-text-to-text y su soporte de tool calling.
- Control de domotica por voz: con 21 herramientas predefinidas (luces, termostatos, recordatorios, meteo, autobuses), el modelo puede interpretar ordenes habladas en frances y emitir la llamada a la herramienta correspondiente en una sola etapa, reduciendo la latencia frente a arquitecturas con transcripcion intermedia.
- Automatizacion de recordatorios y alarmas: el modelo puede gestionar conversaciones multi-turno con contexto de 16.384 tokens para programar, modificar y cancelar alarmas y recordatorios mediante tool calling.
- Consulta de informacion en tiempo real (meteo, transporte, busqueda web): el modelo puede invocar herramientas de busqueda web y meteo para responder preguntas habladas en frances.
- Memoria conversacional en asistentes personales: el contexto de 16.384 tokens permite mantener el hilo de conversaciones con referencias a interacciones previas, adecuado para un asistente que "recuerda lo que se le ha dicho".
- Integracion en pipelines de agentes locales con llama.cpp: al ser un GGUF compatible con `llama-server`, puede desplegarse en un mini-PC con GPU integrada de 16 GB y servir como cerebro de agentes que combinan voz, herramientas y respuesta en frances.
- Prototipado de asistentes de voz sin cloud: para desarrolladores que quieren experimentar con asistentes de voz 100 % locales en frances, las variantes E128 (7,5 GB) permiten ejecucion en equipos con menos VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona pruebas cualitativas con Cornelius (respuesta en 0,1 a 0,4 s tras el fin de frase y llamadas correctas a las herramientas), pero no incluye tablas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia (con contexto de 16.384 tokens y encoder de audio cargado, segun la model card):
  - Variante E192 (`Realtime1-Mini-Thinker-FR-E192-IQ2_S.gguf`, 10,3 GB): aproximadamente 12,8 GB de VRAM.
  - Variante E128 (`Realtime1-Mini-Thinker-FR-Light-E128-IQ2_S.gguf`, 7,5 GB): aproximadamente 9,6 GB de VRAM.
  - Variante E128-K6 (`Realtime1-Mini-Thinker-FR-Light-E128-K6-IQ2_S.gguf`, 7,5 GB): aproximadamente 9,9 GB de VRAM en RTX 4090.
  - Encoder de audio (`mmproj-Realtime1-Mini-Thinker-Q8_0.gguf`, 0,7 GB): obligatorio para las tres variantes.
- GPU recomendadas: la model card cita un mini-PC con GPU integrada de 16 GB como objetivo principal; la variante E128-K6 se midio en una RTX 4090. No se indican datos para A100, H100 u otras GPU de datacenter.
- Cabe en GPU consumer: si, en GPUs con al menos 10-13 GB de VRAM efectiva (la E128 en torno a 9,6 GB y la E192 en torno a 12,8 GB). No se especifican modelos concretos de GPU consumer aparte de la RTX 4090.
- Opciones de despliegue: llama.cpp, en concreto `llama-server` con el flag `--mmproj` para el encoder de audio. Ejemplo de la model card: `llama-server -m Realtime1-Mini-Thinker-FR-Light-E128-K6-IQ2_S.gguf --mmproj mmproj-Realtime1-Mini-Thinker-Q8_0.gguf -c 16384 --temp 0.6`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: latencia de respuesta de 0,1 a 0,4 s tras el fin de frase segun la model card; no se proporcionan cifras de throughput (tokens por segundo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Realtime1-Mini-Thinker-FR-GGUF (este) | 26.187.756.160 totales (metadatos Hub); 10,3 GB / 7,5 GB en disco tras poda y cuantizacion | 16.384 tokens | Frances | fish-audio-community-license-1.1 | GGUF | Audio-text-to-text, tool calling, poda de expertos, cuantizacion calibrada en frances |
| fishaudio/realtime1-mini-thinker (modelo base) | no disponible en la informacion proporcionada | no disponible | no disponible | fish-audio-community-license-1.1 (segun el modelo derivado) | no disponible | Version de referencia de Fish Audio; 20,6 GB en su version comprimida de referencia segun la model card |
| No disponible | no disponible | no disponible | no disponible | no disponible | no disponible | No se han identificado en la informacion proporcionada otros modelos comparables de audio-text-to-text con tool calling en frances |

## Limitaciones y advertencias

- La licencia fish-audio-community-license-1.1 es una licencia "other" de comunidad; no se detallan en la informacion disponible las restricciones exactas para uso comercial, por lo que debe revisarse el archivo LICENSE antes de usarlo en produccion.
- El modelo esta limitado al frances: se eliminaron 105.176 tokens de escrituras no latinas del vocabulario (-42 %), por lo que no soporta chino, japones, coreano, cirilico, arabe, griego ni thai.
- La cuantizacion agresiva (IQ2_S, aproximadamente 2,5 bits por peso en los expertos) puede degradar la precision frente al modelo base BF16; la model card no publica benchmarks comparativos que cuantifiquen esta perdida.
- La poda de expertos reduce la capacidad del modelo respecto al original; el texto de la model card se corta antes de detallar el numero exacto de expertos eliminados en cada variante.
- El modelo no esta patrocinado, respaldado ni publicado por Fish Audio, segun la propia model card; es una adaptacion de terceros.
- Riesgo de alucinacion: no se documenta en la informacion disponible; como modelo de lenguaje generativo, es un riesgo inherente, especialmente en tool calling con herramientas no vistas durante la calibracion.
- La variante E128-K6 es experimental (6 expertos activos por token en lugar de 8) y no incluye adaptadores LoRA; los resultados E128 publicados corresponden a la version estandar de 8 expertos activos.
- No se dispone de informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lfpoulain/Realtime1-Mini-Thinker-FR-GGUF
- Modelo base: https://huggingface.co/fishaudio/realtime1-mini-thinker
- Proyecto Cornelius: https://github.com/lfpoulain/Cornelius
- Proyecto Localive: https://github.com/lfpoulain/localive
- Canal de Les Freres Poulain: https://www.youtube.com/@LesFreresPoulain
- Descarga variante E128-K6: https://huggingface.co/lfpoulain/Realtime1-Mini-Thinker-FR-GGUF/resolve/main/Realtime1-Mini-Thinker-FR-Light-E128-K6-IQ2_S.gguf?download=true
- Descarga encoder de audio: https://huggingface.co/lfpoulain/Realtime1-Mini-Thinker-FR-GGUF/resolve/main/mmproj-Realtime1-Mini-Thinker-Q8_0.gguf?download=true
