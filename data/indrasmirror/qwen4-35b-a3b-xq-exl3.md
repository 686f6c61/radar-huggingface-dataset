# IndrasMirror/Qwen4-35B-A3B-XQ-EXL3

## Resumen

Qwen4-35B-A3B-XQ-EXL3 es una cuantizacion mixta en EXL3 del modelo MoE Qwen4-35B-A3B de Qwen, publicada por el usuario IndrasMirror. La particularidad de esta version es que cada uno de los 10.240 expertos enrutados se cuantiza de forma independiente con una tasa de bits propia entre 2,5 y 6 bits, lo que permite dos variantes (15,4 GiB y 19,0 GiB de expertos) pensadas para caber en una GPU RTX 40 de 24 GB.

El repositorio anade un fichero de "uncensoring" independiente de 656 KB que el motor Xolotl-Ada aplica en tiempo de ejecucion sustrayendo direcciones en las capas 8 a 33, de modo que sin ese fichero el modelo se comporta como el Qwen4 original. El pipeline declarado es image-text-to-text, por lo que conserva la torre de vision, el tokenizador y los borradores especulativos (MTP y DFlash 2) dentro de los ficheros de modelo.

Es relevante porque demuestra que un MoE de 35B totales y 3B activos puede servirse en una GPU de consumo con contexto de hasta 524.288 tokens manteniendo una fidelidad alta frente a Q8_0 (KL de 0,032 en 13 textos para la variante de 19 GiB). El coste es la dependencia de un motor propio (Xolotl-Ada) y de un formato de pesos no estandar (.xolotl).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y bloques GDN; incluye torre de vision, MTP drafter y DFlash 2 drafter |
| Parametros totales | 35B (segun la denominacion del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B |
| Longitud de contexto | Hasta 524.288 tokens con `--max-context` y KV int8; 131.072 en el ejemplo de arranque por defecto |
| Tipos de cuantizacion | EXL3 de precision mixta por experto (2,5 a 6 bits), KV int8 opcional, vision dinamica |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xolotl` (formato propietario de Xolotl-Ada); fichero de uncensoring `.abl2`; overrides y LoRA en GGUF y `.lst` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 10.240 expertos enrutados y 3B parametros activos por token. Dividir la cuantizacion experto a experto permite asignar mas bits a los expertos mas sensibles y menos a los redundantes, lo que reduce el error de cuantizacion frente a una rejilla uniforme. La model card reporta una tabla comparativa frente a Q8_0: la variante de 15 GiB obtiene KL de 0,039 en 13 textos con un 94,4 % de coincidencia en el token top, y la de 19 GiB baja a 0,032 y 95,0 %. Sobre los 16 textos completos los valores son 0,134 y 0,130 respectivamente, con un 90,8 % y un 91,3 % de coincidencia.

El autor advierte de que tres de los 16 textos son transcripciones de sesiones de agente que el propio Q8_0 predice mal, y que al ser el enrutado tan uniforme, incluso Q8_0 en dos tarjetas distintas difiere en 0,087 en esa metrica, por lo que el ultimo valor de KL debe leerse contra esa referencia y no contra cero. Respecto al entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF o DPO) no hay informacion disponible en la model card. La cuantizacion incluye alrededor de 11 GB de tabla de n-gramas que permanece en el almacenamiento y no se carga en VRAM.

El proceso de uncensoring se aplica en una fase posterior: el fichero `.abl2` elimina hasta dos direcciones de la salida de cada bloque de atencion o GDN y de cada bloque de expertos, en las capas 8 a 33, en tiempo de ejecucion. El propio autor cuantifica el efecto: sobre 100 prompts daninos, las respuestas rechazadas pasan de 95 sin el fichero a 0 con el fichero, con un coste de degradacion de KL de 0,039 a 0,051 en la variante de 15 GiB. Opcionalmente se pueden mezclar fine-tunes de terceros (Swift-Qwen4-35B-A3B, Kvark-Sparkle-2.1 y Unbound v1.2) mediante variables de entorno, sin VRAM adicional ni coste por token.

## Capacidades

- Generacion de texto autoregresiva con contexto muy largo, hasta 524.288 tokens con KV en int8.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text), con torre de vision incluida y modo de resolucion dinamica.
- Razonamiento en modo "thinking" (la model card menciona etiquetas think) con modo desactivable.
- Decodificacion especulativa integrada mediante MTP drafter y DFlash 2 drafter, con verificacion de los borradores contra el modelo.
- Soporte de salida estructurada con rendimiento notablemente superior al de conversacion abierta.
- Compatibilidad con APIs OpenAI y Anthropic en el servidor Xolotl-Ada.
- Capacidad modificada de seguir instrucciones daninas al cargar el fichero `.abl2` de uncensoring.
- Multilingue limitado a ingles y chino.

## Casos de uso

- Servicio local de chat en una estacion de trabajo con RTX 4090: la variante de 15 GiB cabe en 24 GB y ofrece 280-341 tok/s en conversacion y prosa, lo que permite ejecutar un asistente generalista sin dependencia de nube.
- Analisis de repositorios completos: con 524.288 tokens de contexto y 12.000-13.000 tok/s leyendo un prompt de 32K, el modelo puede ingerir codebases enteras para explicar arquitectura, detectar dependencias o resumir cambios.
- Generacion de salidas estructuradas (JSON, herramientas): la cifra de 769 tok/s en salida estructurada duplica el rendimiento de conversacion, lo que lo hace apto para ingestas de datos y pipelines de extraccion.
- Agentes de multiples pasos con trazas largas: la model card evalua explicitamente transcripciones de sesiones de agente, y la ventana extendida permite mantener el historial completo de la sesion.
- Despliegue de investigacion sobre texto chino-ingles: es uno de los pocos MoE cuantizados de 35B con soporte declarado para ambos idiomas y con documentacion de calidad de cuantizacion frente a Q8_0.
- Evaluacion de tecnicas de uncensoring y red-teaming: el fichero `.abl2` permite comparar el comportamiento seguro frente al no seguro con un simple interruptor sobre el mismo modelo.
- Generacion de codigo asistida con leer y explicar imagenes de diagramas o capturas de pantalla, aprovechando la torre de vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si publica metricas propias de fidelidad de cuantizacion y de velocidad:

| Fichero | Tamano | Expertos | KL (13 textos) | Top token (13) | KL (16) | Top token (16) |
|---|---|---|---|---|---|---|
| XQ-EXL3 15GiB | 32,8 GB | 15,4 GiB | 0,039 | 94,4 % | 0,134 | 90,8 % |
| XQ-EXL3 19GiB | 36,7 GB | 19,0 GiB | 0,032 | 95,0 % | 0,130 | 91,3 % |
| Basalt NVFP4 (referencia) | 34,4 GB | 16,9 GiB | 0,044 | 94,0 % | 0,151 | 90,2 % |

La referencia de KL es Q8_0 sobre 32.752 posiciones de texto reservado (codigo, sesiones de agente, razonamiento y web). Tras aplicar el fichero de uncensoring, la 15 GiB pasa de KL 0,039 a 0,051 (13 textos) y la 19 GiB de 0,036 a 0,044.

Rendimiento en RTX 4090 con fp16 en K/V y DFlash 2 (media de tres ejecuciones, tok/s):

| Configuracion | Conversacion | Salida estructurada | Prosa | Lectura 32K |
|---|---|---|---|---|
| 15 GiB, tabla en NVMe | 341 | 769 | 285 | 12.097 |
| 19 GiB, tabla en NVMe | 319 | 697 | 280 | 13.063 |
| 15 GiB, `--ple-io ram` | 346 | 769 | 280 | 11.994 |
| 19 GiB, `--ple-io ram` | 335 | 694 | 275 | 12.994 |
| Basalt NVFP4, `--ple-io ram` | 366 | 766 | 293 | 14.824 |

## Requisitos de hardware

- VRAM: 15,4 GiB (variante 15 GiB) o 19,0 GiB (variante 19 GiB) solo para los expertos; aproximadamente 11 GB adicionales de tabla de n-gramas permanecen en disco y no se cargan.
- GPU objetivo: una RTX 40 de 24 GB, segun la propia model card; los experimentos de velocidad se ejecutan en una RTX 4090.
- En las pruebas con uncensoring el total deja 1.700 MiB libres de la tarjeta, lo que confirma el margen con 24 GB.
- Almacenamiento: disco NVMe recomendado, puesto que los ficheros ocupan 32,8 GB y 36,7 GB respectivamente.
- Despliegue: motor Xolotl-Ada (servidor con APIs OpenAI y Anthropic). No hay soporte documentado para llama.cpp, vLLM, TGI ni Ollama, al no ser un formato GGUF; la publicacion hermana del autor en GGUF es un producto distinto (Qwen4-35B-A3B-XQ-Uncensored).
- Latencia y throughput: 280-346 tok/s en conversacion, 694-769 tok/s en salida estructurada y 11.994-14.824 tok/s leyendo prompts de 32K sobre RTX 4090. La variante NVFP4 de Basalt es un 6 % mas rapida en conversacion y un 24 % mas rapida leyendo prompts que la de 15 GiB.
- Cargar los fine-tunes opcionales suma unos 3 segundos al arranque y no consume VRAM adicional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-XQ-EXL3 15GiB | 35B totales / 3B activos | hasta 524K | `.xolotl` | Apache 2.0 | KL 0,039; 341 tok/s conv. |
| Qwen4-35B-A3B-XQ-EXL3 19GiB | 35B totales / 3B activos | hasta 524K | `.xolotl` | Apache 2.0 | KL 0,032; 319 tok/s conv. |
| jesdga/Qwen4-35B-A3B-Basalt (NVFP4) | 35B totales / 3B activos | no disponible | NVFP4 | no disponible | KL 0,044; 366 tok/s conv. |
| Qwen/Qwen4-35B-A3B (base, Q8_0) | 35B totales / 3B activos | no disponible | safetensors (asumido) | Apache 2.0 | Referencia de KL |

No hay datos disponibles de otros modelos de la misma categoria fuera de la familia Qwen4. La comparacion con Basalt procede de la propia model card y de la medicion de velocidad; el dato de licencia de Basalt no consta en la informacion disponible.

## Limitaciones y advertencias

- Sesgos: no hay datos del modelo base ni evaluaciones de sesgo en la model card. La cuantizacion de precision mixta y el uncensoring pueden alterar el comportamiento mas alla de las pruebas reportadas.
- Alucinacion: no se documenta evaluacion de alucinacion; tres transcripciones de agente del conjunto de evaluacion de KL ya son mal predichas por Q8_0, lo que sugiere debilidad en ese tipo de contenido.
- Idiomas: solo ingles y chino. El castellano no esta soportado oficialmente.
- Licencia: Apache 2.0, con uso comercial permitido, pero el fichero de uncensoring y los fine-tunes opcionales tienen sus propias condiciones que la publicacion no reproduce.
- El fichero `.abl2` reduce la tasa de rechazo ante prompts daninos de 95 a 0 sobre 100 casos; el uso es responsabilidad del operador.
- Dependencia de un motor propio (Xolotl-Ada, commit 21392bd315 o posterior para los overrides) y de un formato de pesos propietario, sin interoperabilidad demostrada con llama.cpp, vLLM u Ollama.
- El repositorio tiene 0 descargas y 0 me gusta en el momento de la consulta, con creacion el 24 de diciembre de 2026 y actualizacion dos dias despues: madurez baja y sin verificacion independiente de terceros.
- El nombre del repositorio corresponde al de un modelo base Qwen4 (no consta en la informacion de la busqueda web) y el pipeline image-text-to-text de un MoE de 3B activos conlleva preguntas abiertas sobre el rendimiento real de la torre de vision, que la model card no mide.
- La tabla de n-gramas ocupa unos 11 GB en disco: en unidades lentas, la lectura de contexto largo y la generacion pueden degradarse respecto a los valores medidos con NVMe.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/IndrasMirror/Qwen4-35B-A3B-XQ-EXL3
- Motor Xolotl-Ada (README): https://github.com/Indras-Mirror/Xolotl/blob/main/src/ada/README.md
- Publicacion hermana en GGUF: https://huggingface.co/IndrasMirror/Qwen4-35B-A3B-XQ-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Basalt NVFP4 (referencia): https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Swift-Qwen4-35B-A3B (override de atencion): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Kvark-Sparkle-2.1-35B-A3B (LoRA): https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B
- Qwen4-35B-A3B-Unbound-LoRA: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
