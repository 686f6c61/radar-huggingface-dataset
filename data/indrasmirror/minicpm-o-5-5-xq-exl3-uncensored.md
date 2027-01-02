# IndrasMirror/MiniCPM-o-5.5-XQ-EXL3-Uncensored

## Resumen

MiniCPM-o-5.5-XQ-EXL3-Uncensored es una cuantización en formato EXL3 (ExLlamaV3) del modelo multimodal MiniCPM-o 5.5 de OpenBMB, publicada por el usuario IndrasMirror y orientada al motor de inferencia Xolotl-Ada. El modelo base es un Mixture of Experts de 35.000 millones de parámetros totales con 3.000 millones activos, capaz de procesar y generar simultáneamente texto, imagen y audio en modo full-duplex, es decir, escuchando mientras habla.

La publicación incluye dos ficheros de pesos cuantizados en precisión mixta (18 GB y 16 GB), los módulos de percepción y voz extraídos del modelo original en safetensors, y un fichero opcional de ablación que elimina los rechazos en tiempo de ejecución. La cuantización asigna a cada experto su propia tasa de bits (entre 2 y 6 bits), elegida a partir de datos de texto, código, voz e imagen, con una divergencia KL de 0,014 a 0,022 respecto al modelo en BF16.

Su relevancia radica en que permite ejecutar un modelo any-to-any con 262.000 tokens de contexto sobre una RTX 4090 de 24 GB y una segunda GPU pequeña, algo inaccesible con los pesos originales. No obstante, depende de un motor específico (Xolotl-Ada) y no es compatible con llama.cpp, Ollama ni LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts multimodal (any-to-any, full-duplex) con modulos de percepcion y voz |
| Parametros totales | 35B segun la model card |
| Parametros activos | 3B segun la model card |
| Longitud de contexto | 262.144 tokens (262K); la conversacion en vivo recuerda 32K posiciones |
| Tipos de cuantizacion | EXL3 de precision mixta, 2 a 6 bits por experto; dos ficheros: 18 GB y 16 GB |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xolotl` (EXL3, requiere Xolotl-Ada), `.safetensors` (sentidos y voces), `.abl3` (ablacion opcional) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un Mixture of Experts de 35.000 millones de parámetros con 3.000 millones activos, diseñado para interacciones full-duplex: procesa de forma concurrente entrada y salida de audio, además de imagen y texto. La cuantización XQ-EXL3 conserva los módulos sensoriales (oído, vista, voz y síntesis de sonido) como pesos safetensors separados de 2,9 GB, y las voces en ficheros de 0,5 MB derivados de las grabaciones originales de OpenBMB.

Los pesos cuantizados no están ablacionados, por lo que, sin aplicar el fichero `.abl3` de 0,7 MB, el comportamiento es el del modelo original. La asignación de bits por experto (entre 2 y 6) se realizó con criterios de texto, código, voz e imagen, y la divergencia KL medida respecto al BF16 es de 0,014 para el fichero de 18 GB y 0,022 para el de 16 GB sobre 14 textos. La model card no detalla el volumen de tokens de entrenamiento ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto con 262.144 tokens de contexto.
- Procesamiento de imagen (visión) y audio, con salida de voz y síntesis de sonido.
- Conversación full-duplex: escucha mientras habla, manteniendo una ventana en memoria de 32K posiciones.
- Soporte de tool calling durante la conversación oral: en las pruebas los modelos llamaron a herramientas mientras hablaban y devolvieron el resultado.
- Razonamiento multimodal con detección de ruido, imágenes e interrupciones.
- Capacidades multilingües limitadas a inglés y chino.
- Modo de conversación en vivo con memoria de 32K posiciones; cada segundo de audio ocupa 17 posiciones y una imagen unas 70 adicionales.
- Bloqueo de habla hasta detectar voz: la model card indica que es una regla añadida por el autor.

## Casos de uso

- Asistencia por voz en tiempo real: el modelo escucha y responde de forma simultánea en full-duplex, con latencia estimada de 0,3 s por segundo de conversación, adecuado para atención al cliente telefónica o kioscos.
- Análisis de imagen con narración: el modelo describió lo que mostraba la cámara en las pruebas del autor, lo que permite aplicaciones de accesibilidad o inspección visual comentada.
- Agentes con herramientas durante una conversación oral: el soporte de tool calling mientras habla permite consultar APIs o sistemas internos y verbalizar la respuesta.
- Transcripción y diálogo multimedia: con los módulos de oído y voz separados, puede integrarse en pipelines de audio multi-turno con historial de 32K posiciones.
- Asistente de código con entrada multimodal: el contexto de 262K y el entrenamiento en código permiten manejar repositorios extensos, aunque la cuantización está optimizada para GPU de consumo.
- Generación de voz controlada: los ficheros `voice-en.safetensors` y `voice-zh.safetensors` permiten escenarios de lectura en inglés y chino sin dependencias externas.
- Prototipado en investigación any-to-any: la disponibilidad de dos tamaños (18 y 16 GB) con KL medida frente a BF16 permite reproducir experimentos en hardware modesto.

## Benchmarks y rendimiento

Los datos publicados corresponden a mediciones del autor y no a benchmarks académicos:

| Metrica | 18 GB | 16 GB |
|---|---:|---:|
| Contexto residente en la 4090 | 128K | 262K |
| Lectura de prompt | 4.400 a 5.600 tok/s | 4.600 a 6.400 tok/s |
| Escritura a 29K de contexto | 174 tok/s | 178 tok/s |
| Escritura a ~120K | 137 tok/s | 134 tok/s |
| Escritura a 248K | 14 tok/s | 102 tok/s |
| Memoria libre en la 4090 | 1,8 GB | 2,5 GB |
| Divergencia KL frente a BF16 (14 textos) | 0,014 | 0,022 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 18 GB o 16 GB para los pesos de texto, más 2,9 GB de módulos sensoriales, repartidos según la configuración de la model card: texto principal en GPU de 24 GB y módulos de percepción en una segunda GPU.
- GPU recomendadas: RTX 4090 de 24 GB como tarjeta principal, junto a una tarjeta secundaria pequeña (por ejemplo RTX 3060).
- Cabe en GPU de consumo: sí, en RTX 40 con 24 GB; también sustituyendo el fichero de 18 GB por el de 16 GB para conservar los 262K de contexto en una sola tarjeta.
- Opciones de despliegue: exclusivamente Xolotl-Ada (`xolotl-ada serve`), que expone una API estilo OpenAI y una interfaz `/live`. No carga en llama.cpp, Ollama ni LM Studio.
- Latencia y throughput: 0,3 s por segundo de conversación; la inferencia en texto alcanza hasta 178 tok/s en la zona de 29K de contexto, con caída a 14 tok/s a 248K en el fichero de 18 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o-5.5-XQ-EXL3-Uncensored | 35B MoE (3B activos) | 262K | texto, imagen, audio, voz full-duplex | Apache 2.0 | Hugging Face (ficheros `.xolotl`), solo via Xolotl-Ada |
| openbmb/MiniCPM-o-5_5 | 35B MoE (3B activos) | no disponible en la informacion | texto, imagen, audio, voz full-duplex | Apache 2.0 | Hugging Face, pesos originales |
| exllamav3 (framework) | n/a | n/a | n/a | no disponible | GitHub de turboderp |

La única alternativa directamente comparable presente en la información es el modelo base de OpenBMB, que sirve como referencia de fidelidad (KL 0,014 a 0,022).

## Limitaciones y advertencias

- Dependencia de motor: los pesos en formato `.xolotl` solo se cargan en Xolotl-Ada; no son compatibles con llama.cpp, Ollama ni LM Studio.
- Idiomas limitados a inglés y chino; no se menciona soporte de castellano.
- La conversación en vivo admite una sola persona hablando a la vez y una ventana de 32K posiciones, que se consume rápido con audio e imágenes.
- El fichero de ablación de rechazos es opcional: sin él, el comportamiento es el del modelo sin modificar; con él, el modelo puede producir contenido sin filtros de seguridad, lo que requiere evaluación de riesgos.
- Rendimiento comprobado únicamente en Linux y con la configuración descrita; los datos son del propio autor.
- En el fichero de 18 GB el throughput cae a 14 tok/s con 248K de contexto, frente a 102 tok/s en el de 16 GB.
- Riesgo de alucinación no cuantificado en la información disponible; tampoco se reportan sesgos conocidos.

## Enlaces

- Hugging Face: https://huggingface.co/IndrasMirror/MiniCPM-o-5.5-XQ-EXL3-Uncensored
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Repositorio Xolotl: https://github.com/Indras-Mirror/Xolotl/blob/main/src/ada/README.md
- Guía del modelo: https://github.com/Indras-Mirror/Xolotl/blob/main/src/ada/docs/models/minicpm-o-5.5.md
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
