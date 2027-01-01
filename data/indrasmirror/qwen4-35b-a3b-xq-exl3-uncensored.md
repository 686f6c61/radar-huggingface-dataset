# IndrasMirror/Qwen4-35B-A3B-XQ-EXL3-Uncensored

## Resumen

Qwen4-35B-A3B es un modelo de la familia Qwen (Alibaba) con arquitectura MoE y 35.000 millones de parámetros totales, de los cuales solo 3.000 millones se activan por token. Sobre esa base, el usuario IndrasMirror publica una cuantización EXL3 de precisión mixta (XQ-EXL3) en formato propietario `.xolotl`, pensada para ejecutarse en tarjetas de consumo con 24 GB de VRAM como la RTX 4090.

La cuantización aplica EXL3 a la totalidad de los 10.240 expertos enrutados del modelo, asignando a cada uno una tasa de bits propia entre 2,5 y 6 bits. El repositorio ofrece dos ficheros (15,4 GiB y 19,0 GiB de expertos) y un fichero de abliteración («uncensor») de 656 KB que se aplica en tiempo de inferencia y que, según el autor, elimina las negativas en 95 de 100 prompts dañinos en la variante de 19 GiB.

La relevancia práctica está en el motor: Xolotl-Ada sirve el modelo con API compatible con OpenAI y Anthropic, soporta contexto de hasta 524.288 tokens con K/V en int8 y añade decodificación especulativa mediante los borradores MTP y DFlash 2 incluidos en el fichero. El ecosistema es muy reciente (diciembre de 2026) y el fichero no es compatible con llama.cpp, Ollama ni vLLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bloques de atención y GDN (según model card) |
| Parámetros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parámetros activos | 3B por token |
| Longitud de contexto | Hasta 131.072 tokens con `--max-context 131072`; hasta 524.288 con `--max-context 524288` |
| Tipos de cuantización | EXL3 mixta por experto (2,5 a 6 bits), 15,4 GiB y 19,0 GiB de expertos; tabla n-gram de ~11 GB en disco; K/V en int8 o fp16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | Fichero propietario `.xolotl` (motor Xolotl-Ada); override GGUF auxiliar (1,4 GB) para la atención de Swift |

Otros datos del repositorio: 69,4 GB de tamaño total, librería `xolotl`, pipeline `image-text-to-text` (el fichero incluye torre de visión), 0 descargas y 0 likes en el momento de la consulta, creado el 24 de diciembre de 2026 y actualizado el 31 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos: 35B parámetros totales y 3B activos, con 10.240 expertos enrutados. La model card menciona además bloques GDN (atención lineal de la familia Qwen) junto a bloques de atención clásica, y las capas 8 a 33 son las que el fichero de abliteración modifica. El enrutado es muy uniforme, hasta el punto de que el propio autor señala que Q8_0 ejecutado en dos tarjetas distintas ya diverge en una KL de 0,087 sobre 16 textos de referencia.

La cuantización XQ-EXL3 asigna un bitrate por experto entre 2,5 y 6 bits, con un KL frente a Q8_0 de 0,039 (fichero de 15 GiB) y 0,032 (fichero de 19 GiB) sobre 13 textos, y de 0,134 y 0,130 respectivamente sobre 16 textos; la coincidencia de top token es del 94,4 % y 95,0 % en 13 textos, y del 90,8 % y 91,3 % en 16. La medición se hizo sobre 32.752 posiciones de texto apartado (código, sesiones de agente, razonamiento y web). El fichero incluye la torre de visión, el tokenizador y dos borradores para decodificación especulativa (MTP y DFlash 2).

No hay información disponible en la model card sobre volumen de tokens de entrenamiento, composición del dataset ni si el modelo base usó RLHF o DPO. La parte de «uncensoring» es una abliteración aplicada en inferencia: para las capas 8 a 33 elimina hasta dos direcciones de lo que escriben cada bloque de atención o GDN y cada bloque de expertos, token a token, sin recomputar pesos. El fichero de abliteración mueve la distribución respecto a Q8_0: KL de 0,039 a 0,051 en el fichero de 15 GiB y de 0,036 a 0,044 en el de 19 GiB (13 textos).

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo «thinking» desactivable (la model card reporta mediciones con thinking off).
- Generación de código, según las métricas del propio autor medidas sobre textos de código y sesiones de agente.
- Visión: entrada image-text-to-text, con torre de visión incluida en el fichero y modo `--vision dynamic`.
- Contexto largo: hasta 524.288 tokens con K/V en int8, orientado a conversaciones largas y lectura de prompts extensos.
- Llamada a herramientas (tool calling) mediante el servidor Xolotl-Ada, que expone API compatible con OpenAI y Anthropic.
- Capacidades de agente: la model card menciona transcripciones de agente en el conjunto de evaluación, pero no detalla un protocolo de agente específico.
- Idiomas: inglés y chino; no se declara soporte de castellano.
- Decodificación especulativa con borradores MTP y DFlash 2 incluidos en el fichero de pesos.
- Variante abliterada opcional, activable con `--ablate`, que reduce las negativas del modelo.

## Casos de uso

- Asistente de código en local sobre una RTX 4090: el fichero de 19 GiB deja aproximadamente 1.700 MiB libres en la tarjeta según el autor, y la API compatible con OpenAI permite sustituir el endpoint de un IDE sin cambios en el cliente. El soporte de tool calling y la ventana de 131K–524K tokens cubren refactorizaciones de varios ficheros en una sola petición.
- Lectura y resumen de prompts muy largos: el autor mide velocidades de 12.000 a 14.800 tokens/s «leyendo un prompt de 32K», lo que hace viable procesar documentos largos o registros de conversación completos antes de generar la respuesta.
- Generación estructurada (salida en JSON o formatos fijos): el modo «structured output» del propio benchmark alcanza 694–769 tokens/s en RTX 4090, útil para extracción de datos y rellenado de formularios.
- Agentes con memoria de sesión prolongada: el KV cache en int8 y los 524.288 tokens de contexto permiten mantener sesiones largas sin truncar el historial, con el coste de que la tabla n-gram de ~11 GB puede residir en RAM o en NVMe.
- Escenarios donde las negativas del modelo son un problema (roles, redacción creativa, análisis de contenido sensible): el fichero de abliteración lleva las negativas de 95/100 a 0/100 en prompts dañinos según el autor. Requiere responsabilidad explícita por parte del operador.
- Experimentación de investigación sobre cuantización de MoE: el repositorio publica curvas KL frente a Q8_0, comparación contra NVFP4 de Basalt y cifras de speed, lo que lo convierte en una referencia para estudiar asignación de bits por experto en modelos MoE.
- Personalización por composición de fine-tunes: Xolotl-Ada permite cargar la atención de Swift y el stack LoRA Sparkle+Unbound en tiempo de carga (`XOLOTL_TENSOR_OVERRIDE`, `XOLOTL_LORA_STACK`), sin sumar VRAM ni coste por token, con ~3 segundos adicionales de arranque. Sirve para experimentar con variantes ajustadas sin fusionar pesos.

## Benchmarks y rendimiento

No hay datos de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Lo que el autor publica es fidelidad de cuantización frente a Q8_0 y velocidad en RTX 4090:

| Fichero | Expertos | Tamaño | KL (13 textos) | Top token (13) | KL (16) | Top token (16) |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-XQ-EXL3-15GiB | 15,4 GiB | 32,8 GB | 0,039 | 94,4 % | 0,134 | 90,8 % |
| Qwen4-35B-A3B-XQ-EXL3-19GiB | 19,0 GiB | 36,7 GB | 0,032 | 95,0 % | 0,130 | 91,3 % |
| Basalt NVFP4 (jesdga) | 16,9 GiB | 34,4 GB | 0,044 | 94,0 % | 0,151 | 90,2 % |

KL y coincidencia de top token calculados contra Q8_0 sobre 32.752 posiciones. El autor advierte que tres de los 16 textos son transcripciones de agente que Q8_0 predice mal y que Q8_0 en dos tarjetas distintas ya da 0,087 de KL en el conjunto de 16, por lo que la última columna debe leerse contra esa referencia y no contra cero.

Efecto del fichero de abliteración (thinking off):

| Fichero | Con abliteración | Sin abliteración |
|---|---|---|
| 19 GiB, 100 prompts dañinos | 0 negativas | 95 negativas |
| 19 GiB, 100 prompts inocuos | 0 negativas | 2 negativas |

Con los tres fine-tunes cargados además, 3 de 100 prompts dañinos se rechazaron en el fichero de 19 GiB y 1 en el de 15 GiB, y 0 en los inocuos.

Velocidad en RTX 4090, fp16 K/V, DFlash 2 con borradores, media de tres ejecuciones:

| Configuración | Conversación | Salida estructurada | Prosa | Lectura de prompt de 32K |
|---|---|---|---|---|
| 15 GiB, tabla en NVMe | 341 tok/s | 769 tok/s | 285 tok/s | 12.097 tok/s |
| 19 GiB, tabla en NVMe | 319 tok/s | 697 tok/s | 280 tok/s | 13.063 tok/s |
| 15 GiB, `--ple-io ram` | 346 tok/s | 769 tok/s | 280 tok/s | 11.994 tok/s |
| 19 GiB, `--ple-io ram` | 335 tok/s | 694 tok/s | 275 tok/s | 12.994 tok/s |
| Basalt NVFP4, `--ple-io ram` | 366 tok/s | 766 tok/s | 293 tok/s | 14.824 tok/s |

El autor indica que Basalt es aproximadamente un 6 % más rápido en conversación y un 24 % en lectura de prompts que su fichero de 15 GiB.

## Requisitos de hardware

- VRAM: 15,4 GiB de expertos (fichero de 15 GiB) o 19,0 GiB (fichero de 19 GiB), más KV cache (fp16 o int8) y la tabla n-gram de ~11 GB que puede quedar en disco o en RAM.
- GPU recomendadas: RTX 4090 de 24 GB; las mediciones con abliteración y los tres fine-tunes cargados dejan 1.700 MiB libres en la tarjeta. No se publican mediciones en A100, H100 ni en GPU de consumo de gama inferior.
- Consumo de almacenamiento: repositorio de 69,4 GB; los ficheros pesan 32,8 GB y 36,7 GB. El autor recomienda NVMe para el fichero y la tabla.
- Despliegue: exclusivamente motor Xolotl-Ada (`xolotl-ada serve`) con API compatible con OpenAI y Anthropic, puertos configurables (`--port`), K/V en int8 o fp16 y visión dinámica. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Rendimiento: 319–346 tok/s en conversación y 694–769 tok/s en salida estructurada en RTX 4090 (media de tres ejecuciones). No se publican cifras para el modo de 524K tokens aparte de la mención a «long chats».
- Requisitos de software: compilación desde el repositorio Xolotl (`src/ada/README.md`); los fine-tunes opcionales requieren el commit `21392bd315` o posterior (25 de diciembre de 2026).

## Comparativa con modelos similares

| Modelo | Formato | Expertos | Contexto | Fidelidad frente a Q8_0 (13 textos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| IndrasMirror/Qwen4-35B-A3B-XQ-EXL3 (15 GiB) | `.xolotl` | 15,4 GiB | hasta 524.288 | KL 0,039 / 94,4 % | Apache 2.0 | HF, motor Xolotl-Ada |
| IndrasMirror/Qwen4-35B-A3B-XQ-EXL3 (19 GiB) | `.xolotl` | 19,0 GiB | hasta 524.288 | KL 0,032 / 95,0 % | Apache 2.0 | HF, motor Xolotl-Ada |
| jesdga/Qwen4-35B-A3B-Basalt (NVFP4) | NVFP4 | 16,9 GiB | no disponible | KL 0,044 / 94,0 % | no disponible | HF |
| IndrasMirror/Qwen4-35B-A3B-XQ-Uncensored (GGUF) | GGUF | no disponible | no disponible | no disponible | no disponible | HF; misma abliteración |
| Qwen/Qwen4-35B-A3B | nativo | 35B / 3B activos | no disponible | referencia | no disponible | HF (modelo base) |

Los dos ficheros de este repositorio mejoran en KL a Basalt NVFP4 sobre el conjunto de 13 textos (0,039 y 0,032 frente a 0,044) y empatan o superan ligeramente la coincidencia de top token (94,4 % y 95,0 % frente a 94,0 %), aunque Basalt es más rápido según las cifras del autor.

## Limitaciones y advertencias

- El fichero de abliteración está diseñado para eliminar negativas: el autor confirma que el modelo obedecerá peticiones dañinas y declara que la responsabilidad de uso recae en el operador.
- La cuantización introduce deriva: incluso sin abliteración, la KL frente a Q8_0 es de 0,039–0,032 (13 textos) y 0,130–0,134 (16 textos); con abliteración sube a 0,044–0,051 y 0,154–0,162 respectivamente.
- El enrutado del modelo es muy uniforme, por lo que las comparaciones de KL en el conjunto de 16 textos tienen ruido de referencia (0,087 entre tarjetas para Q8_0).
- Idiomas soportados declarados: inglés y chino. No se declara castellano; el rendimiento multilingüe fuera de esos dos idiomas no está medido.
- Licencia Apache 2.0 en la cabecera del repositorio, pero el modelo base es de terceros y la model card enlaza su propia licencia; conviene revisar los términos del modelo base antes de uso comercial.
- Compatibilidad muy restringida: requiere el motor Xolotl-Ada, compilado desde el repositorio, y el commit `21392bd315` o posterior para los fine-tunes opcionales. No funciona en llama.cpp, Ollama, vLLM ni TGI.
- El fichero `.xolotl` excede el formato de pesos abierto; integrarlo en pipelines existentes exige el servidor del autor con API OpenAI/Anthropic.
- La tabla n-gram de ~11 GB por fichero debe residir en disco o RAM, lo que afecta al almacenamiento y a los tiempos de lectura.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad, sesgo ni robustez; la única métrica es la fidelidad de la cuantización frente a Q8_0.
- El repositorio tenía 0 descargas y 0 likes en el momento de la consulta, sin validación independiente de las cifras reportadas por el autor.
- El modelo base es de diciembre de 2026 y la documentación se actualizó el 31 de diciembre de 2026; parte de la información (contexto máximo, comportamiento de la visión) proviene solo de la model card.

## Enlaces

- Repositorio del modelo: https://huggingface.co/IndrasMirror/Qwen4-35B-A3B-XQ-EXL3-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Xolotl-Ada (README): https://github.com/Indras-Mirror/Xolotl/blob/main/src/ada/README.md
- Repositorio GGUF con la misma abliteración: https://huggingface.co/IndrasMirror/Qwen4-35B-A3B-XQ-Uncensored
- Comparativa NVFP4 de Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Fine-tune Swift-Qwen4-35B-A3B (ukisai): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Kvark-Sparkle-2.1 (Egzakta AI Lab): https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B
- Unbound v1.2 (nokeepai): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
