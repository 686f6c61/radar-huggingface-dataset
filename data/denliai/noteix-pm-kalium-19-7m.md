# DENLIAI/NOTEIX-PM-KALIUM-19.7M

## Resumen

NOTEIX PM — KALIUM 19.7M es un modelo generativo experimental de text-to-music desarrollado por DENLI AI (autores Ali Asghar Qadiri y Seyed Arad Hosseini) que convierte descripciones en lenguaje natural en secuencias MIDI de piano. La entrada es un prompt textual en persa o ingles y la salida es un archivo MIDI utilizable en software de produccion musical.

El modelo emplea una arquitectura decoder-only Transformer disenada desde cero, con 19,766,656 parametros (aproximadamente 19.79M), 8 capas, 8 cabezas de atencion, dimension de embedding de 448 y una ventana de contexto de 512 tokens. Su vocabulario es muy reducido (496 tokens), orientado especificamente a la representacion textual y musical del dominio piano/MIDI.

Su relevancia es limitada y de caracter experimental: se trata de un modelo pequeno (repo de 0.2 GB, sin descargas ni likes en el momento de la consulta), pensado para investigacion y prueba local en Python/PyTorch o Google Colab. No obstante, es un ejemplo de un pipeline completo text-to-MIDI de codigo abierto bajo licencia MIT, lo que facilita su estudio y modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parametros totales | 19.766.656 (19.79M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Persa (fa) e ingles (en), dentro del vocabulario del tokenizer |
| Licencia | MIT |
| Formato de pesos | PyTorch checkpoint (`best_model.pt`) + tokenizer JSON (`noteix_tokenizer.json`) |
| Capas Transformer | 8 |
| Cabezas de atencion | 8 |
| Dimension de embedding | 448 |
| Tamano de vocabulario | 496 tokens |
| Framework | PyTorch |
| Entrada | Prompt de texto |
| Salida | Secuencia MIDI (archivo MIDI) |
| Tarea principal | Generacion de musica de piano |

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only autoregresivo con 8 capas, 8 cabezas de atencion, dimension de embedding 448 y un contexto de 512 tokens. Operacionaliza la generacion musical como prediccion de una secuencia de tokens discretos sobre un vocabulario de solo 496 tokens, que codifica tanto elementos del prompt textual como eventos MIDI (notas, tiempos y estructura). La generacion sigue el esquema habitual de decodificacion autoregresiva con control de muestreo mediante Temperature y Top-P.

La documentacion indica que la arquitectura NOTEIX y su ingenieria se disenaron e implementaron desde cero, y que el desarrollo incluyo fases de preentrenamiento y fine-tuning. No se han publicado detalles sobre el numero de tokens de entrenamiento, la composicion del dataset musical, el origen de las partituras MIDI utilizadas, ni sobre el uso de tecnicas de alineamiento como RLHF o DPO. Tampoco se describe ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de musica de piano en formato MIDI condicionada por un prompt de texto.
- Soporte de prompts en persa y en ingles dentro del vocabulario del tokenizer.
- Generacion de melodias con distintos estilos, estados de animo y caracteristicas musicales descritas textualmente.
- Control de la diversidad de la salida mediante parametros de muestreo Temperature y Top-P.
- Ejecucion local en sistemas personales con Python y PyTorch, y en Google Colab.
- Compatibilidad del MIDI generado con software de edicion y produccion musical (DAW).
- No dispone de vision, audio directo, tool calling, function calling ni modo de razonamiento explicitado.
- No se documenta soporte para agentes, multi-step reasoning ni capacidades multilingues mas alla de fa/en.

## Casos de uso

- Composicion asistida de piano: el modelo genera una pieza MIDI a partir de una descripcion de estilo, atmosfera y caracteristicas del tema, que luego se importa en un DAW para editar, orquestar o refinar.
- Generacion de variaciones rapidas para compositores: con distintos valores de Temperature y Top-P sobre un mismo prompt se obtienen variantes de una idea musical sin reescribir el prompt.
- Prototipado de musica para proyectos audiovisuales: se generan demos MIDI de piano que se convierten a audio mediante FluidSynth y FFmpeg para evaluar la idea antes de grabar.
- Investigacion academica en generacion simbolica musical: el modelo, de 19.79M de parametros y licencia MIT, sirve como baseline o caja de estudio para experimentos de text-to-MIDI sobre un vocabulario muy reducido (496 tokens).
- Docencia y aprendizaje sobre modelos generativos: su tamano contenido permite mostrar el pipeline completo (tokenizacion, inferencia autoregresiva, decodificacion a MIDI) en un entorno de aula con recursos moderados.
- Integracion en herramientas creativas ligeras: aplicaciones que ofrecen generacion de acompanamiento o ejercicios de piano sin depender de modelos grandes, usando un checkpoint de 0.2 GB y ejecucion local.
- Pruebas de concepto de prompts bilingues (persa/ingles) para evaluar el comportamiento del modelo en ambos idiomas dentro de su vocabulario.
- Generacion de material didactico de piano: produccion de piezas MIDI cortas para ejercicios de estudio, sujetas a revision humana dada la variabilidad de la salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 19.79M de parametros, un checkpoint en precision completa ocupa del orden de decenas de MB, muy por debajo del tamano del repositorio (0.2 GB), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no disponibles en la documentacion; el perfil del modelo (menos de 20M de parametros) permite ejecucion en GPU convencionales (por ejemplo, series RTX consumer) e incluso en CPU.
- Cabida en GPU consumer: si, dado el reducido numero de parametros; no se especifican modelos concretos.
- Opciones de despliegue: inferencia directa en Python con PyTorch mediante `inference.py`; el autor documenta ejecucion local y en Google Colab. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Conversion de audio: MIDI a MP3 mediante FluidSynth y FFmpeg (no forma parte del modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables directos de text-to-MIDI para piano de tamano analogo.

| Modelo | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NOTEIX PM — KALIUM 19.7M | 19.766.656 | 512 | MIDI | MIT | Hugging Face, PyTorch |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor califica el modelo como experimental; el rendimiento no es uniforme entre estilos ni entre descripciones.
- Control de BPM: la velocidad generada puede no coincidir con la solicitada en el prompt.
- Duracion variable: la longitud del fragmento generado no esta garantizada.
- Silencio inicial: en algunas salidas la musica comienza con varios segundos de retraso.
- Estructura musical: el modelo no siempre produce una estructura coherente de introduccion, desarrollo y final.
- Calidad musical variable: la melodia, la armonia y la coherencia entre notas fluctuam entre salidas.
- Fidelidad al prompt: el modelo puede ignorar parte de los detalles descritos en texto.
- Vocabulario muy reducido (496 tokens), lo que limita la cobertura de prompts fuera del dominio vocabular soportado.
- Salida exclusivamente MIDI: no genera directamente audio WAV o MP3; requiere sintetizador (FluidSynth/FFmpeg).
- Instrumentacion: el modelo esta centrado en piano y no esta disenado para produccion multiinstrumental.
- Alcance de idioma: persa e ingles dentro del vocabulario del tokenizer; otros idiomas no estan soportados.
- Riesgo de generacion musical incoherente o no musical (equivalente a alucinacion en este dominio), dado el caracter experimental y la ausencia de benchmarks publicados.
- Requiere codigo propio: los archivos `best_model.pt` y `noteix_tokenizer.json` no son una aplicacion autonoma; se necesita la arquitectura y el script de inferencia (documentado como `inference.py`).
- Licencia MIT: permite uso comercial, pero el modelo es experimental y carece de evaluacion de calidad para produccion.
- No se documentan sesgos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/DENLIAI/NOTEIX-PM-KALIUM-19.7M
- Model card (README embebido en la URL anterior)
- No se han encontrado en la busqueda otros enlaces (paper, blog, repositorio o demo) aparte del repositorio de Hugging Face.
